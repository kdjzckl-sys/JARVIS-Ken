"""Speaker — single voice-out facade.

Wraps a primary backend (Piper) and an optional fallback (SAPI) behind one
say() / interrupt() / say_with_barge_in() API.

Why a wrapper:
  - The voice-out callers (briefing, resume, converse) shouldn't care which
    backend is alive. They hand off a string; the speaker picks the best
    available voice.
  - `interrupt()` semantics need to land on the backend that's actively
    speaking, not whichever was tried last.
  - Keeps the option open to plug a streaming network backend back in
    later without touching the call sites.

Backends:
  - "piper" — primary; offline neural TTS, no API key.
  - "sapi"  — Windows-only fallback (Hazel female on most Win11 builds).
"""
from __future__ import annotations

import logging
import threading
from typing import Callable, Optional

from .audio_out import PLAY_BARGED_IN, PLAY_DONE, PLAY_INTERRUPTED
from .config import ConverseConfig, TtsConfig
from .status_bus import get_bus

log = logging.getLogger("jarvis_voice.speaker")


class Speaker:
    """Primary + fallback TTS in one. Always non-fatal on backend failures."""

    def __init__(
        self,
        cfg: TtsConfig,
        *,
        converse_cfg: Optional[ConverseConfig] = None,
        audio_device: Optional[int] = None,
        tts_amp_callback: Optional[Callable[[float], None]] = None,
        aec=None,
    ) -> None:
        self._cfg = cfg
        self._converse = converse_cfg
        self._audio_device = audio_device
        # Tap target for live TTS amplitude in [0, 1]. Only the Piper +
        # barge-in path reports values today — SAPI / sd.play paths stay
        # silent. Caller is expected to throttle.
        self._tts_amp_callback = tts_amp_callback
        # Optional acoustic echo canceller — Piper path passes this down to
        # AudioOut + BargeInDetector. SAPI ignores (uninterruptible anyway).
        self._aec = aec
        self._lock = threading.Lock()
        self._primary = self._build_backend(cfg.backend)
        self._fallback = None
        if cfg.fallback_backend and cfg.fallback_backend != cfg.backend:
            try:
                self._fallback = self._build_backend(cfg.fallback_backend)
            except Exception as e:
                log.warning(
                    "Fallback backend %r failed to init: %s. Continuing without fallback.",
                    cfg.fallback_backend,
                    e,
                )
        if self._primary is None and self._fallback is None:
            raise RuntimeError(
                "No TTS backend available. Check config.tts.backend and required "
                "credentials / dependencies."
            )
        self._active = self._primary or self._fallback

    # ------------------------------------------------------------------
    # Backend init
    # ------------------------------------------------------------------

    def _build_backend(self, name: str):
        name = (name or "").lower()
        try:
            if name == "piper":
                from .tts_piper import PiperTTS
                return PiperTTS(
                    self._cfg,
                    audio_device=self._audio_device,
                    converse_cfg=self._converse,
                    amp_callback=self._tts_amp_callback,
                    aec=self._aec,
                )
            if name == "elevenlabs":
                from .tts_elevenlabs import ElevenLabsTTS
                return ElevenLabsTTS(
                    self._cfg,
                    audio_device=self._audio_device,
                    converse_cfg=self._converse,
                    amp_callback=self._tts_amp_callback,
                    aec=self._aec,
                )
            if name == "sapi":
                from .tts import SapiTTS
                return SapiTTS(self._cfg)
        except Exception as e:
            log.warning("Backend %r failed to init: %s", name, e)
            return None
        log.warning("Unknown TTS backend %r — skipping.", name)
        return None

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def say(
        self,
        text: str,
        on_done: Optional[Callable[[], None]] = None,
        voice: Optional[str] = None,
    ) -> None:
        """Speak text, blocking until done. Fallback on primary failure.

        `voice` optionally overrides the backend voice for this one utterance
        (used to give agent readbacks a per-business voice). Only backends that
        advertise `supports_voice` receive it; others speak in their default.
        """
        if not text.strip():
            return
        bus = get_bus()
        with self._lock:
            self._active = self._primary or self._fallback
            bus.update(main="speaking")
            try:
                for backend in self._candidates():
                    try:
                        if voice and getattr(backend, "supports_voice", False):
                            backend.say(text, on_done=on_done, voice=voice)
                        else:
                            backend.say(text, on_done=on_done)
                        self._active = backend
                        return
                    except Exception:
                        log.exception("Backend %s failed; trying next.", type(backend).__name__)
                        continue
                log.error("All TTS backends failed. Text was: %s", text[:200])
            finally:
                bus.update(main="idle")

    def say_with_barge_in(
        self,
        text: str,
        *,
        on_barge_in: Optional[Callable[[], None]] = None,
    ) -> str:
        """Speak with voice barge-in armed. Returns PLAY_DONE / PLAY_INTERRUPTED / PLAY_BARGED_IN.

        Piper supports streaming + barge-in via PiperTTS.say_with_barge_in.
        SAPI is blocking and uninterruptible — falling through to it just
        delivers the speech without barge-in.
        """
        if not text.strip():
            return PLAY_DONE
        bus = get_bus()
        with self._lock:
            bus.update(main="speaking")
            try:
                for backend in self._candidates():
                    say_bi = getattr(backend, "say_with_barge_in", None)
                    if callable(say_bi):
                        try:
                            status = say_bi(text, on_barge_in=on_barge_in)
                            self._active = backend
                            return status
                        except Exception:
                            log.exception("Backend %s barge-in failed; falling back.", type(backend).__name__)
                            continue
                    try:
                        backend.say(text)
                        self._active = backend
                        return PLAY_DONE
                    except Exception:
                        log.exception("Backend %s failed; trying next.", type(backend).__name__)
                        continue
                log.error("All TTS backends failed (barge-in mode). Text was: %s", text[:200])
                return PLAY_INTERRUPTED
            finally:
                bus.update(main="idle")

    def interrupt(self) -> None:
        """Cut the current utterance. No-op if nothing is speaking."""
        active = self._active
        if active is None:
            return
        intr = getattr(active, "interrupt", None)
        if callable(intr):
            try:
                intr()
            except Exception:
                log.exception("Backend interrupt failed.")

    @property
    def is_speaking(self) -> bool:
        active = self._active
        if active is None:
            return False
        getter = getattr(active, "is_speaking", None)
        return bool(getter) if isinstance(getter, bool) else bool(
            getter() if callable(getter) else False
        )

    def shutdown(self) -> None:
        for b in (self._primary, self._fallback):
            if b is None:
                continue
            try:
                b.shutdown()
            except Exception:
                pass

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _candidates(self):
        if self._primary is not None:
            yield self._primary
        if self._fallback is not None and self._fallback is not self._primary:
            yield self._fallback
