"""Piper neural TTS backend. Offline, free, ~50–60 MB per voice model.

Why Piper instead of SAPI:
  - George Desktop (the British male SAPI voice) was removed from Windows 11.
  - Piper has multiple British male voices that sound like real humans.
  - Still fully offline once the model is downloaded.

Models are cached under  %USERPROFILE%/.jarvis-voice/piper-models/
First use of a voice downloads the .onnx + .onnx.json files (~60 MB total).
"""
from __future__ import annotations

import logging
import os
import threading
import urllib.request
from pathlib import Path
from typing import Callable, Iterator, Optional

import numpy as np
import sounddevice as sd

from .audio_out import AudioOut, BargeInDetector, PLAY_BARGED_IN, PLAY_DONE, PLAY_INTERRUPTED
from .config import ConverseConfig, TtsConfig

log = logging.getLogger("jarvis_voice.tts_piper")


# British voice catalog. Add more by appending to this dict — pick the
# folder from https://huggingface.co/rhasspy/piper-voices/tree/v1.0.0/en
PIPER_VOICES: dict[str, dict[str, str]] = {
    "alan": {
        "url_base": "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_GB/alan/medium/",
        "model": "en_GB-alan-medium.onnx",
        "config": "en_GB-alan-medium.onnx.json",
        "label": "British male — Alan",
    },
    "northern": {
        "url_base": "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_GB/northern_english_male/medium/",
        "model": "en_GB-northern_english_male-medium.onnx",
        "config": "en_GB-northern_english_male-medium.onnx.json",
        "label": "British male — Northern English",
    },
    "southern-female": {
        "url_base": "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_GB/southern_english_female/low/",
        "model": "en_GB-southern_english_female-low.onnx",
        "config": "en_GB-southern_english_female-low.onnx.json",
        "label": "British female — Southern English",
    },
}


def _models_dir() -> Path:
    home = Path(os.environ.get("USERPROFILE") or os.path.expanduser("~"))
    d = home / ".jarvis-voice" / "piper-models"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _download_file(url: str, dest: Path) -> None:
    """Fetch URL to dest, with a tiny progress logger."""
    log.info("Downloading %s ...", url)
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(url) as r, open(tmp, "wb") as f:
        total = int(r.headers.get("content-length", "0"))
        read = 0
        chunk_size = 1024 * 64
        next_log = total // 4 if total else 5_000_000
        while True:
            chunk = r.read(chunk_size)
            if not chunk:
                break
            f.write(chunk)
            read += len(chunk)
            if total and read >= next_log:
                pct = int(100 * read / total)
                log.info("  %d%% (%.1f / %.1f MB)", pct, read / 1e6, total / 1e6)
                next_log += total // 4
    tmp.replace(dest)
    log.info("Saved to %s (%.1f MB)", dest, dest.stat().st_size / 1e6)


def _ensure_voice_files(voice_key: str) -> tuple[Path, Path]:
    """Return (model_path, config_path), downloading on demand."""
    if voice_key not in PIPER_VOICES:
        raise ValueError(
            f"Unknown Piper voice '{voice_key}'. "
            f"Options: {sorted(PIPER_VOICES)}"
        )
    meta = PIPER_VOICES[voice_key]
    dest_dir = _models_dir()
    model_path = dest_dir / meta["model"]
    config_path = dest_dir / meta["config"]
    if not model_path.exists():
        _download_file(meta["url_base"] + meta["model"], model_path)
    if not config_path.exists():
        _download_file(meta["url_base"] + meta["config"], config_path)
    return model_path, config_path


class PiperTTS:
    """Piper neural TTS. API matches the SAPI TTS class.

    Two playback paths:
      - `say(text)` — blocking, uninterruptible. For short acks where
        latency matters more than barge-in.
      - `say_with_barge_in(text, ...)` — streams chunks through AudioOut
        so the user can speak over JARVIS and cut him off. Used by all
        voice-out flows (morning brief, resume, converse questions).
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
        voice_key = cfg.piper_voice
        log.info(
            "Loading Piper voice: %s (%s)",
            voice_key,
            PIPER_VOICES.get(voice_key, {}).get("label", "?"),
        )
        model_path, config_path = _ensure_voice_files(voice_key)

        # lazy import — piper-tts is only required when this backend is used
        from piper import PiperVoice
        from piper.config import SynthesisConfig
        self._voice = PiperVoice.load(model_path, config_path=config_path)
        self._syn_cfg = SynthesisConfig(
            length_scale=cfg.piper_length_scale,
            volume=cfg.volume,
        )
        # Voice pool — JARVIS speaks in his configured voice; agent readbacks
        # can request a different Piper voice (mapped by business in the
        # orchestrator). Additional voices load lazily on first use and cache.
        self._default_voice_key = voice_key
        self._voice_pool: dict[str, object] = {voice_key: self._voice}
        # Marker so the Speaker facade knows it can pass `voice=` to say().
        self.supports_voice = True
        self._lock = threading.Lock()
        # AudioOut handles barge-in streaming + amplitude tap. The non-barge-in
        # sd.play path in _synth_and_play stays silent on amplitude — short
        # acks only, so the trade is fine.
        self._audio_out = AudioOut(
            device=audio_device, amp_callback=amp_callback, aec=aec,
        )
        log.info(
            "Piper ready. Sample rate: %d Hz, length_scale: %.2f",
            self._voice.config.sample_rate,
            cfg.piper_length_scale,
        )

    # ------------------------------------------------------------------
    # Standard TTS protocol
    # ------------------------------------------------------------------

    def say(
        self,
        text: str,
        on_done: Optional[Callable[[], None]] = None,
        voice: Optional[str] = None,
    ) -> None:
        if not text.strip():
            return
        with self._lock:
            log.info(
                "Speaking%s: %s",
                f" [{voice}]" if voice and voice != self._default_voice_key else "",
                text[:120] + ("…" if len(text) > 120 else ""),
            )
            try:
                self._synth_and_play(text, self._get_voice(voice))
            except Exception:
                log.exception("Piper synthesis failed.")
            finally:
                if on_done:
                    try:
                        on_done()
                    except Exception:
                        log.exception("on_done handler raised")

    def _get_voice(self, voice_key: Optional[str]):
        """Loaded PiperVoice for voice_key, lazily loaded + cached. Falls back
        to the default voice on an unknown key or a load failure."""
        if not voice_key or voice_key == self._default_voice_key:
            return self._voice
        cached = self._voice_pool.get(voice_key)
        if cached is not None:
            return cached
        try:
            model_path, config_path = _ensure_voice_files(voice_key)
            from piper import PiperVoice
            v = PiperVoice.load(model_path, config_path=config_path)
            self._voice_pool[voice_key] = v
            log.info("Loaded additional Piper voice: %s", voice_key)
            return v
        except Exception:
            log.exception("Failed to load Piper voice %r; using default.", voice_key)
            return self._voice

    def shutdown(self) -> None:
        # nothing to clean up — sounddevice manages its own stream lifecycle
        pass

    # ------------------------------------------------------------------
    # Extensions — interrupt + barge-in
    # ------------------------------------------------------------------

    def interrupt(self) -> None:
        """Stop the current barge-in playback mid-stream."""
        self._audio_out.interrupt()

    @property
    def is_speaking(self) -> bool:
        return self._audio_out.is_playing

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
            sample_rate = self._voice.config.sample_rate
            pcm_iter = self._stream_pcm(text)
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
                pcm_iter, sample_rate, barge_in=barge,
            )
            if status == PLAY_BARGED_IN:
                log.info("Playback barged in by user.")
            elif status == PLAY_INTERRUPTED:
                log.info("Playback interrupted.")
            return status

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _synth_and_play(self, text: str, voice_obj=None) -> None:
        # synthesize() yields AudioChunk with audio_float_array (float32 numpy).
        # SynthesisConfig handles length_scale (speed) + volume — no manual
        # post-processing needed.
        vo = voice_obj if voice_obj is not None else self._voice
        chunks: list[np.ndarray] = []
        sample_rate: int = vo.config.sample_rate
        for chunk in vo.synthesize(text, syn_config=self._syn_cfg):
            arr = np.asarray(chunk.audio_float_array, dtype=np.float32)
            if arr.size > 0:
                chunks.append(arr)
            if getattr(chunk, "sample_rate", None):
                sample_rate = chunk.sample_rate

        if not chunks:
            log.warning("Piper produced no audio for input.")
            return
        audio = np.concatenate(chunks)
        sd.play(audio, samplerate=sample_rate)
        sd.wait()

    def _stream_pcm(self, text: str) -> Iterator[bytes]:
        """Yield int16 PCM byte chunks as Piper synthesizes them.

        AudioOut expects little-endian int16 mono. Piper yields float32 in
        [-1, 1]; we clip and scale per chunk to keep memory flat and let
        AudioOut start playing while later chunks are still being made.
        """
        for chunk in self._voice.synthesize(text, syn_config=self._syn_cfg):
            arr = np.asarray(chunk.audio_float_array, dtype=np.float32)
            if arr.size == 0:
                continue
            pcm = (np.clip(arr, -1.0, 1.0) * 32767.0).astype(np.int16)
            yield pcm.tobytes()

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
