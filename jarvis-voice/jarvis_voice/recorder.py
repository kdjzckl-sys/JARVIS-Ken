"""Mic capture into an in-memory numpy buffer while a hotkey is held."""
from __future__ import annotations

import threading
from collections import deque
from typing import Callable, Optional

import numpy as np
import sounddevice as sd


class Recorder:
    """One-shot recorder. start() opens the mic, stop() returns the audio.

    Used by the hotkey-capture path. Separate from ClapListener which runs
    continuously — these two coexist (different sounddevice streams).
    """

    def __init__(
        self,
        *,
        sample_rate: int = 16000,
        device: Optional[int] = None,
        max_seconds: int = 120,
        amp_callback: Optional[Callable[[float], None]] = None,
    ) -> None:
        self.sample_rate = sample_rate
        self.device = device
        self.max_seconds = max_seconds
        self._stream: Optional[sd.InputStream] = None
        self._chunks: deque[np.ndarray] = deque()
        self._lock = threading.Lock()
        self._frames = 0
        # Receives RMS in [0, 1] per audio block. Caller is responsible for
        # throttling / smoothing — sounddevice fires this on each block.
        self._amp_callback = amp_callback

    def _callback(self, indata, frames, _t, status) -> None:  # noqa: ANN001
        if status:
            pass
        with self._lock:
            self._chunks.append(indata.copy())
            self._frames += frames
            stop_now = self._frames >= self.sample_rate * self.max_seconds
        if self._amp_callback is not None:
            try:
                mono = indata[:, 0] if indata.ndim == 2 else indata
                if mono.size:
                    rms = float(np.sqrt(np.mean(np.square(mono.astype(np.float32)))))
                    # Soft compress: typical speech sits around 0.05–0.20 RMS;
                    # scale so a normal voice fills the bar without clipping at peaks.
                    self._amp_callback(min(1.0, rms * 4.0))
            except Exception:
                pass
        if stop_now:
            raise sd.CallbackStop

    def start(self) -> None:
        if self._stream is not None:
            return
        with self._lock:
            self._chunks.clear()
            self._frames = 0
        self._stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
            device=self.device,
            callback=self._callback,
        )
        self._stream.start()

    def stop(self) -> np.ndarray:
        if self._stream is None:
            return np.zeros(0, dtype=np.float32)
        try:
            self._stream.stop()
            self._stream.close()
        finally:
            self._stream = None
        # Decay mic_amp to zero so the orb doesn't visually keep listening
        # after the mic closes.
        if self._amp_callback is not None:
            try:
                self._amp_callback(0.0)
            except Exception:
                pass
        with self._lock:
            if not self._chunks:
                return np.zeros(0, dtype=np.float32)
            audio = np.concatenate(list(self._chunks), axis=0).flatten().astype(
                np.float32
            )
            self._chunks.clear()
            self._frames = 0
        return audio

    @property
    def is_recording(self) -> bool:
        return self._stream is not None
