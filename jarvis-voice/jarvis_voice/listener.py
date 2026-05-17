"""Wake-word listener. Replaces the earlier clap detector.

Uses openWakeWord with the pretrained "hey_jarvis" model by default.
The user says "Hey Jarvis" — model fires above the configured threshold —
we call on_wake() on a worker thread.

Why this and not clap:
  - Clap detection is amplitude-based and brittle to room acoustics.
  - Wake-word models are trained on the actual phoneme sequence, so
    false positives from doors/keyboard drop dramatically.
  - Fully offline. Pretrained models ship with the openwakeword package.

Available pretrained models (set in config.wake_word.model):
  - hey_jarvis  (default)
  - alexa
  - hey_mycroft
  - hey_rhasspy
  - ok_nabu
  - timer
  - weather
"""
from __future__ import annotations

import logging
import threading
import time
from typing import Callable, Optional

import numpy as np
import sounddevice as sd

from .config import AudioConfig, WakeWordConfig

log = logging.getLogger("jarvis_voice.listener")

# openWakeWord requires 16-kHz int16 mono in 80-ms chunks
_OWW_SAMPLE_RATE = 16000
_OWW_CHUNK_SAMPLES = 1280  # 80 ms at 16 kHz


class WakeWordListener:
    """Always-on mic. Calls on_wake() when the wake word is detected.

    The callback is dispatched from the audio thread — keep on_wake quick;
    in this project we hand off to a worker thread inside the callback.
    """

    def __init__(
        self,
        audio_cfg: AudioConfig,
        wake_cfg: WakeWordConfig,
        on_wake: Callable[[], None],
    ) -> None:
        self._audio = audio_cfg
        self._wake = wake_cfg
        self._on_wake = on_wake
        self._buffer = np.zeros(0, dtype=np.int16)
        self._cooldown_until: float = 0.0
        self._paused = False
        self._stream: Optional[sd.InputStream] = None
        self._lock = threading.Lock()
        # diagnostic — quiet log every 5s of current top-score-seen
        self._diag_top: float = 0.0
        self._diag_next: float = 0.0

        # Lazy-ish: importing this brings tflite/onnxruntime into memory.
        # Doing it here so failures surface at startup with a clear message.
        try:
            from openwakeword.model import Model
            import openwakeword
            import openwakeword.utils as oww_utils
        except ImportError as e:
            raise RuntimeError(
                "openwakeword not installed. Run: pip install openwakeword"
            ) from e

        # openwakeword ships no models bundled — they're fetched on demand.
        # Check for the three files we need (preprocessor + embedder + wake word)
        # and download all defaults if any are missing.
        import os
        models_dir = os.path.join(
            os.path.dirname(os.path.abspath(openwakeword.__file__)),
            "resources",
            "models",
        )
        required = [
            "melspectrogram.onnx",
            "embedding_model.onnx",
            f"{wake_cfg.model}_v0.1.onnx",
        ]
        missing = [f for f in required if not os.path.exists(os.path.join(models_dir, f))]
        if missing:
            log.info(
                "Wake-word model files missing (%s). Downloading...",
                ", ".join(missing),
            )
            os.makedirs(models_dir, exist_ok=True)
            oww_utils.download_models()
            log.info("Wake-word models downloaded.")

        log.info("Loading wake-word model '%s' ...", wake_cfg.model)
        # inference_framework="onnx" uses onnxruntime (Windows-friendly).
        self._model = Model(
            wakeword_models=[wake_cfg.model],
            inference_framework="onnx",
        )
        log.info("Wake-word model ready.")

    # ------------------------------------------------------------------
    def _on_chunk(self, indata: np.ndarray, frames: int, _t, status) -> None:  # noqa: ANN001
        if status:
            # input overflow on slow CPUs — common, not fatal
            pass
        now = time.monotonic()
        if self._paused or now < self._cooldown_until:
            return

        # sounddevice gives us float32 in [-1, 1]; openWakeWord wants int16.
        mono = indata[:, 0] if indata.ndim == 2 else indata
        chunk_i16 = (mono * 32768.0).clip(-32768, 32767).astype(np.int16)
        self._buffer = np.concatenate([self._buffer, chunk_i16])

        # Process every 80 ms.
        while len(self._buffer) >= _OWW_CHUNK_SAMPLES:
            block = self._buffer[:_OWW_CHUNK_SAMPLES]
            self._buffer = self._buffer[_OWW_CHUNK_SAMPLES:]
            try:
                scores = self._model.predict(block)
            except Exception:
                log.exception("Wake model predict failed")
                continue

            score = float(scores.get(self._wake.model, 0.0))
            if score > self._diag_top:
                self._diag_top = score
            if now >= self._diag_next:
                log.info(
                    "[wake] 5s top score for '%s'=%.3f  threshold=%.2f",
                    self._wake.model,
                    self._diag_top,
                    self._wake.threshold,
                )
                self._diag_top = 0.0
                self._diag_next = now + 5.0

            if score >= self._wake.threshold:
                log.info(
                    "Wake word '%s' fired (score=%.3f). Waking.",
                    self._wake.model,
                    score,
                )
                self._cooldown_until = now + self._wake.cooldown_s
                # reset openWakeWord's state so we don't double-fire on momentum
                try:
                    self._model.reset()
                except Exception:
                    pass
                try:
                    self._on_wake()
                except Exception:
                    log.exception("on_wake handler raised")
                break  # don't keep scoring this batch after firing

    # ------------------------------------------------------------------
    def pause(self) -> None:
        """Briefly stop processing (used while JARVIS speaks)."""
        self._paused = True

    def resume(self) -> None:
        self._paused = False

    def start(self) -> None:
        if self._stream is not None:
            return
        self._stream = sd.InputStream(
            samplerate=_OWW_SAMPLE_RATE,
            channels=1,
            dtype="float32",
            device=self._audio.device,
            blocksize=_OWW_CHUNK_SAMPLES,
            callback=self._on_chunk,
        )
        self._stream.start()
        log.info(
            "Wake-word listener active. Say '%s'. threshold=%.2f, cooldown=%.1fs",
            self._wake.model.replace("_", " ").title(),
            self._wake.threshold,
            self._wake.cooldown_s,
        )

    def stop(self) -> None:
        if self._stream is None:
            return
        try:
            self._stream.stop()
            self._stream.close()
        finally:
            self._stream = None
