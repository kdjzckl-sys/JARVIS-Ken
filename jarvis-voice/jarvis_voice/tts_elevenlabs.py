"""ElevenLabs streaming TTS backend. Cloud neural voice, drop-in for Piper.

Why this exists:
  - Piper is offline, free, and instant, but it's a local neural voice — good,
    not great. ElevenLabs is the voice Kenneth wants JARVIS to actually speak in.
  - This backend is the *mouth only*. The brain (orchestrator, intent routing,
    vault retrieval) stays local and untouched. We just swap who synthesizes.

How it stays a true drop-in:
  - ElevenLabs' `pcm_<rate>` output format returns RAW little-endian int16 mono
    PCM — exactly what AudioOut.play_stream already consumes from Piper. So we
    feed the same AudioOut, which means barge-in, acoustic echo cancellation,
    and the orb amplitude tap all keep working with zero changes downstream.
  - Same public API as PiperTTS / SapiTTS: say / say_with_barge_in / interrupt /
    is_speaking / shutdown. The Speaker facade can't tell the difference.

Resilience:
  - The HTTP connection is opened EAGERLY (before handing the byte stream to
    AudioOut) so auth / quota / network failures raise out of the say() call.
    The Speaker facade catches that and falls back to its configured fallback
    backend (Piper). Net effect: online → ElevenLabs voice; offline or quota
    exhausted → JARVIS keeps talking on local Piper, never goes mute.
  - No new dependency — raw urllib streaming, same as the SMS/email channels.
    The `elevenlabs` SDK would buy us nothing for stream-and-play.

Cost note: ElevenLabs bills per character. The free tier (~10k chars/mo) will
not survive daily briefs — budget the Starter/Creator tier. The Piper fallback
is your hard cap: blow the quota and it degrades instead of erroring.
"""
from __future__ import annotations

import json
import logging
import os
import ssl
import threading
import urllib.error
import urllib.parse
import urllib.request
from typing import Callable, Iterator, Optional

from .audio_out import AudioOut, BargeInDetector, PLAY_BARGED_IN, PLAY_DONE, PLAY_INTERRUPTED
from .config import ConverseConfig, TtsConfig

log = logging.getLogger("jarvis_voice.tts_elevenlabs")

# How many bytes to pull per network read. 4 KB ≈ 85 ms of audio at 24 kHz
# int16 — small enough that playback starts fast, big enough to avoid syscall
# churn. AudioOut starts playing the moment the first chunk lands.
_READ_CHUNK = 4096

# Per-request ceiling. A long brief shouldn't take more than a few seconds to
# stream; longer than this and something's wrong upstream — fail to Piper.
_HTTP_TIMEOUT_S = 30


# Named ElevenLabs voices — the analog of PIPER_VOICES. Lets config use a
# friendly name instead of a raw ID, and (more importantly) keeps the voice ID
# in version control, since config.yaml is gitignored. Add a voice by dropping
# its ID from the ElevenLabs voice library here. `tts.elevenlabs_voice_id`
# accepts EITHER a key from this dict OR a raw voice ID (pass-through).
ELEVENLABS_VOICES: dict[str, dict[str, str]] = {
    "charles": {
        "id": "zNsotODqUhvbJ5wMG7Ei",
        "label": "Charles — Expressive, Mature and Clear (British male)",
    },
}


def _resolve_voice_id(value: str) -> str:
    """Map a friendly catalog name to its ID; pass a raw ID through unchanged."""
    v = (value or "").strip()
    entry = ELEVENLABS_VOICES.get(v.lower())
    return entry["id"] if entry else v


class ElevenLabsTTS:
    """ElevenLabs streaming TTS. API matches PiperTTS so Speaker can swap it in.

    Two playback paths, both routed through the shared AudioOut so AEC + amp +
    barge-in behave identically to Piper:
      - `say(text)` — blocking, no barge-in. Short acks.
      - `say_with_barge_in(text, ...)` — streams with voice interrupt armed.
        Used by all voice-out flows (morning brief, resume, converse, recall).
    """

    def __init__(
        self,
        cfg: TtsConfig,
        *,
        audio_device: Optional[int] = None,
        converse_cfg: Optional[ConverseConfig] = None,
        amp_callback: Optional[Callable[[float], None]] = None,
        aec=None,
    ) -> None:
        self._cfg = cfg
        self._converse = converse_cfg
        self._aec = aec
        self._voice_id = _resolve_voice_id(cfg.elevenlabs_voice_id)
        self._model_id = (cfg.elevenlabs_model_id or "eleven_flash_v2_5").strip()
        self._api_key_env = (cfg.elevenlabs_api_key_env or "ELEVENLABS_API_KEY").strip()
        self._base_url = (cfg.elevenlabs_base_url or "https://api.elevenlabs.io").rstrip("/")
        self._sample_rate = int(cfg.elevenlabs_sample_rate or 24000)
        self._lock = threading.Lock()
        # urllib needs an explicit cert context on some Windows Python builds.
        self._ssl_ctx = ssl.create_default_context()
        # Same AudioOut Piper uses — owns barge-in, AEC reference, amplitude.
        self._audio_out = AudioOut(device=audio_device, amp_callback=amp_callback, aec=aec)
        # Defer the hard checks (key, voice_id) to call time so a missing key
        # at startup doesn't kill construction — it just makes every utterance
        # fall back to Piper via the Speaker facade.
        if not self._voice_id:
            log.warning(
                "ElevenLabs backend has no voice_id (tts.elevenlabs_voice_id). "
                "Every utterance will fall back to the configured fallback backend."
            )
        log.info(
            "ElevenLabs TTS ready (model=%s, voice=%s, %d Hz PCM). Key env: %s",
            self._model_id, self._voice_id or "UNSET", self._sample_rate, self._api_key_env,
        )

    # ------------------------------------------------------------------
    # Standard TTS protocol
    # ------------------------------------------------------------------

    def say(self, text: str, on_done: Optional[Callable[[], None]] = None) -> None:
        if not text.strip():
            return
        with self._lock:
            log.info("Speaking: %s", text[:120] + ("…" if len(text) > 120 else ""))
            # Open BEFORE the try so a connection failure raises straight out
            # to the Speaker facade (→ Piper fallback) WITHOUT firing on_done.
            # If we fired on_done here too, the fallback backend would fire it
            # again — double-call.
            resp = self._open_stream(text)
            try:
                self._audio_out.play_stream(
                    self._pcm_from_response(resp), self._sample_rate,
                )
            finally:
                if on_done:
                    try:
                        on_done()
                    except Exception:
                        log.exception("on_done handler raised")

    def say_with_barge_in(
        self,
        text: str,
        *,
        on_barge_in: Optional[Callable[[], None]] = None,
    ) -> str:
        """Speak with voice barge-in armed. Returns PLAY_DONE / PLAY_INTERRUPTED / PLAY_BARGED_IN."""
        if not text.strip():
            return PLAY_DONE
        with self._lock:
            log.info(
                "Speaking (barge-in armed): %s",
                text[:120] + ("…" if len(text) > 120 else ""),
            )
            # Open the connection BEFORE play_stream so an auth/quota/network
            # error raises here and the Speaker falls back to Piper, rather
            # than getting swallowed by play_stream's internal try/except.
            resp = self._open_stream(text)
            barge = self._build_barge_in()
            if barge is not None and on_barge_in is not None:
                user_hook = on_barge_in
                original_start = barge.start
                def _wrapped_start(cb: Callable[[], None]) -> None:
                    def _chained() -> None:
                        try:
                            user_hook()
                        finally:
                            cb()
                    original_start(_chained)
                barge.start = _wrapped_start  # type: ignore[assignment]
            status = self._audio_out.play_stream(
                self._pcm_from_response(resp), self._sample_rate, barge_in=barge,
            )
            if status == PLAY_BARGED_IN:
                log.info("Playback barged in by user.")
            elif status == PLAY_INTERRUPTED:
                log.info("Playback interrupted.")
            return status

    def interrupt(self) -> None:
        """Stop the current playback mid-stream."""
        self._audio_out.interrupt()

    @property
    def is_speaking(self) -> bool:
        return self._audio_out.is_playing

    def shutdown(self) -> None:
        # No persistent resources — sounddevice streams are per-utterance and
        # the HTTP response is closed by _pcm_from_response.
        pass

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _open_stream(self, text: str):
        """Open the ElevenLabs streaming response. Raises on any failure.

        Raising (rather than returning None) is deliberate: it's what makes the
        Speaker facade fall back to Piper on a bad key, exhausted quota, or a
        dropped connection.
        """
        key = (os.environ.get(self._api_key_env) or "").strip()
        if not key:
            raise RuntimeError(
                f"ElevenLabs API key not set ({self._api_key_env}). Falling back."
            )
        if not self._voice_id:
            raise RuntimeError("ElevenLabs voice_id not configured. Falling back.")

        params = urllib.parse.urlencode({"output_format": f"pcm_{self._sample_rate}"})
        url = f"{self._base_url}/v1/text-to-speech/{self._voice_id}/stream?{params}"
        payload = json.dumps({
            "text": text,
            "model_id": self._model_id,
        }).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={
                "xi-api-key": key,
                "Content-Type": "application/json",
                "Accept": "audio/pcm",
            },
            method="POST",
        )
        try:
            return urllib.request.urlopen(req, timeout=_HTTP_TIMEOUT_S, context=self._ssl_ctx)
        except urllib.error.HTTPError as e:
            # 401 bad key, 422 bad voice/model, 429 quota — read the body for the log.
            body = ""
            try:
                body = e.read().decode("utf-8", "replace")[:300]
            except Exception:
                pass
            log.error("ElevenLabs HTTP %s: %s", e.code, body or e.reason)
            raise RuntimeError(f"ElevenLabs HTTP {e.code}") from e
        except Exception as e:
            log.error("ElevenLabs request failed: %s", e)
            raise

    def _pcm_from_response(self, resp) -> Iterator[bytes]:
        """Yield even-length int16 PCM byte chunks from the streaming response.

        Network reads don't respect 2-byte sample boundaries — a chunk may end
        mid-sample. We carry the odd trailing byte into the next chunk so every
        yielded buffer is a whole number of int16 samples (AudioOut does
        np.frombuffer(int16), which requires even length).
        """
        remainder = b""
        try:
            while True:
                chunk = resp.read(_READ_CHUNK)
                if not chunk:
                    break
                buf = remainder + chunk
                n = len(buf) - (len(buf) % 2)
                if n:
                    yield buf[:n]
                remainder = buf[n:]
            # A single leftover byte (sub-sample) is dropped — inaudible.
        finally:
            try:
                resp.close()
            except Exception:
                pass

    def _build_barge_in(self) -> Optional[BargeInDetector]:
        cv = self._converse
        if cv is None or not cv.barge_in_enabled:
            return None
        return BargeInDetector(
            device=None,
            sample_rate=16000,
            threshold=cv.barge_in_threshold,
            sustain_ms=cv.barge_in_sustain_ms,
            aec=self._aec,
        )
