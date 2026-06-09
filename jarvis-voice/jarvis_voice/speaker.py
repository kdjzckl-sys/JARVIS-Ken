"""Speaker — single voice-out facade.

Wraps the configured TTS backend (Piper or ElevenLabs) behind one
say() / interrupt() / say_with_barge_in() API. Callers don't need to
care which backend is alive — they hand off a string.

Backends:
  - "piper"      — primary; offline neural TTS, no API key.
  - "elevenlabs" — cloud streaming TTS; requires ELEVENLABS_API_KEY.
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
        self._tts_amp_callback = tts_amp_callback
        self._aec = aec
        self._lock = threading.Lock()
        self._backend = self._build_backend(cfg.backend)
        if self._backend is None:
            raise RuntimeError(
                f"TTS backend {cfg.backend!r} failed to init. Check config + deps."
            )

    def _build_backend(self, name: str):
        name = (name or "").lower()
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
        log.error("Unknown TTS backend %r. Use 'piper' or 'elevenlabs'.", name)
        return None

    def say(
        self,
        text: str,
        on_done: Optional[Callable[[], None]] = None,
        voice: Optional[str] = None,
    ) -> None:
        if not text.strip():
            return
        bus = get_bus()
        with self._lock:
            bus.update(main="speaking")
            try:
                if voice and getattr(self._backend, "supports_voice", False):
                    self._backend.say(text, on_done=on_done, voice=voice)
                else:
                    self._backend.say(text, on_done=on_done)
            finally:
                bus.update(main="idle")

    def say_with_barge_in(
        self,
        text: str,
        *,
        on_barge_in: Optional[Callable[[], None]] = None,
    ) -> str:
        if not text.strip():
            return PLAY_DONE
        bus = get_bus()
        with self._lock:
            bus.update(main="speaking")
            try:
                say_bi = getattr(self._backend, "say_with_barge_in", None)
                if callable(say_bi):
                    return say_bi(text, on_barge_in=on_barge_in)
                self._backend.say(text)
                return PLAY_DONE
            finally:
                bus.update(main="idle")

    def interrupt(self) -> None:
        intr = getattr(self._backend, "interrupt", None)
        if callable(intr):
            try:
                intr()
            except Exception:
                log.exception("Backend interrupt failed.")

    @property
    def is_speaking(self) -> bool:
        getter = getattr(self._backend, "is_speaking", None)
        if isinstance(getter, bool):
            return getter
        if callable(getter):
            try:
                return bool(getter())
            except Exception:
                return False
        return False

    def shutdown(self) -> None:
        try:
            self._backend.shutdown()
        except Exception:
            pass
