"""TTS factory + SAPI backend.

Two backends:
  - SapiTTS  — pyttsx3 + SAPI5. Windows-only. Limited British voices on
    Win11 (Hazel female; George is no longer shipped).
  - PiperTTS — neural, offline, multi-voice. ~60 MB per voice. Recommended
    for British male voices on Windows 11.

Pick via config.tts.backend ("piper" | "sapi"). Both expose the same
say(text, on_done=…) and shutdown() interface.
"""
from __future__ import annotations

import logging
import threading
from typing import Callable, Optional, Protocol

from .config import TtsConfig

log = logging.getLogger("jarvis_voice.tts")


class TTSBackend(Protocol):
    def say(self, text: str, on_done: Optional[Callable[[], None]] = None) -> None: ...
    def shutdown(self) -> None: ...


def TTS(cfg: TtsConfig) -> TTSBackend:
    """Factory — returns whichever backend the config asks for."""
    backend = (cfg.backend or "piper").lower()
    if backend == "piper":
        from .tts_piper import PiperTTS
        return PiperTTS(cfg)
    if backend == "elevenlabs":
        from .tts_elevenlabs import ElevenLabsTTS
        return ElevenLabsTTS(cfg)
    if backend == "sapi":
        return SapiTTS(cfg)
    raise ValueError(
        f"Unknown tts.backend: {cfg.backend!r}. Use 'piper', 'elevenlabs', or 'sapi'."
    )


# ─────────────────────────────────────────────────────────────────────────
# SAPI backend (Windows-only)
# ─────────────────────────────────────────────────────────────────────────


class SapiTTS:
    def __init__(self, cfg: TtsConfig) -> None:
        import pyttsx3
        self._cfg = cfg
        self._engine = pyttsx3.init()
        self._engine.setProperty("rate", cfg.rate)
        self._engine.setProperty("volume", cfg.volume)
        self._voice_id = self._pick_voice()
        if self._voice_id:
            self._engine.setProperty("voice", self._voice_id)
        self._lock = threading.Lock()

    def _pick_voice(self) -> Optional[str]:
        try:
            voices = self._engine.getProperty("voices") or []
        except Exception:
            log.exception("Couldn't enumerate SAPI voices.")
            return None

        if not voices:
            log.warning("No SAPI voices found. Falling back to system default.")
            return None

        log.info("Available SAPI voices:")
        for v in voices:
            try:
                langs = ",".join(
                    (lang.decode() if isinstance(lang, bytes) else lang)
                    for lang in (v.languages or [])
                )
            except Exception:
                langs = ""
            log.info("  - %s [%s] (%s)", v.name, langs, v.id)

        for pattern in self._cfg.preferred_voices:
            p = pattern.lower()
            for v in voices:
                name = (v.name or "").lower()
                if p in name:
                    log.info("Selected voice: %s (matched '%s')", v.name, pattern)
                    return v.id
                try:
                    langs = [
                        (lang.decode() if isinstance(lang, bytes) else lang).lower()
                        for lang in (v.languages or [])
                    ]
                except Exception:
                    langs = []
                if any(p in lang for lang in langs):
                    log.info(
                        "Selected voice: %s (locale matched '%s')", v.name, pattern
                    )
                    return v.id

        log.warning(
            "No preferred SAPI voice matched %s. Falling back to system default.",
            self._cfg.preferred_voices,
        )
        return None

    def say(self, text: str, on_done: Optional[Callable[[], None]] = None) -> None:
        if not text.strip():
            return
        with self._lock:
            log.info("Speaking: %s", text[:120] + ("…" if len(text) > 120 else ""))
            try:
                self._engine.say(text)
                self._engine.runAndWait()
            except Exception:
                log.exception("SAPI playback failed.")
            finally:
                if on_done:
                    try:
                        on_done()
                    except Exception:
                        log.exception("TTS on_done handler raised")

    def shutdown(self) -> None:
        try:
            self._engine.stop()
        except Exception:
            pass
