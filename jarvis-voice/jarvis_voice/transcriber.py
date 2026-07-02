"""Local Whisper wrapper for capture transcription. Default: faster-whisper.

Lazy-loaded: the model is constructed on first transcribe() call so the
daemon starts fast.
"""
from __future__ import annotations

from typing import Iterable, Protocol

import numpy as np

from .config import WhisperConfig


class Transcriber(Protocol):
    def transcribe(self, audio: np.ndarray, sample_rate: int) -> str: ...

    def warmup(self) -> None:
        """Eagerly load the model so the first transcribe() pays ~0 latency."""
        ...


def make_transcriber(cfg: WhisperConfig) -> Transcriber:
    if cfg.backend == "faster-whisper":
        return FasterWhisperTranscriber(cfg)
    raise ValueError(f"Unknown whisper backend: {cfg.backend}")


class FasterWhisperTranscriber:
    def __init__(self, cfg: WhisperConfig) -> None:
        self._cfg = cfg
        self._model = None

    def warmup(self) -> None:
        """Load the model now (idempotent). Called from a boot background thread
        so the first post-wake capture doesn't eat the ~12s cold load."""
        if self._model is None:
            self._load()

    def _load(self):
        from faster_whisper import WhisperModel
        compute = self._cfg.compute_type
        if self._cfg.device == "cuda" and compute == "int8":
            compute = "float16"
        self._model = WhisperModel(
            self._cfg.model,
            device=self._cfg.device,
            compute_type=compute,
        )
        return self._model

    def transcribe(self, audio: np.ndarray, sample_rate: int) -> str:
        if audio.size == 0:
            return ""
        if self._model is None:
            self._load()
        assert self._model is not None
        segments: Iterable = self._model.transcribe(
            audio,
            language=self._cfg.language,
            vad_filter=self._cfg.vad_filter,
            beam_size=1,
            condition_on_previous_text=False,
        )[0]
        return " ".join(seg.text.strip() for seg in segments).strip()
