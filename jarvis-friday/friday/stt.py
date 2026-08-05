"""Local transcription. faster-whisper, CPU int8, same model jarvis-voice uses.

Nothing leaves the box to become text. The model is loaded once, lazily, and
guarded by a lock because both capture channels feed the same instance.
"""
from __future__ import annotations

import threading

import numpy as np

from .config import WhisperConfig

# Whisper hallucinates these on silence/noise. Dropping them is the difference
# between a clean transcript and a meeting log full of "Thank you."
_NOISE = {
    "", ".", "thank you.", "thanks for watching!", "thank you for watching.",
    "you", "bye.", "[blank_audio]", "(silence)", "thanks for watching.",
    "subscribe!", "thank you very much.",
}


class Transcriber:
    def __init__(self, cfg: WhisperConfig):
        self._cfg = cfg
        self._model = None
        self._lock = threading.Lock()

    def warmup(self) -> None:
        with self._lock:
            self._load()

    def _load(self):
        if self._model is None:
            from faster_whisper import WhisperModel
            compute = self._cfg.compute_type
            if self._cfg.device == "cuda" and compute == "int8":
                compute = "float16"
            self._model = WhisperModel(self._cfg.model, device=self._cfg.device,
                                       compute_type=compute)
        return self._model

    def transcribe(self, audio: np.ndarray) -> str:
        if audio is None or audio.size == 0:
            return ""
        with self._lock:
            model = self._load()
            segments, _info = model.transcribe(
                audio,
                language=self._cfg.language,
                vad_filter=False,
                beam_size=1,
                condition_on_previous_text=False,
            )
            text = " ".join(s.text.strip() for s in segments).strip()
        return "" if text.lower() in _NOISE else text
