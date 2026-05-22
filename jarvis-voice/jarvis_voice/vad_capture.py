"""Streaming mic capture with end-of-utterance silence detection.

Replaces the fixed `time.sleep(turn_capture_seconds)` window used by the
converse loop and post-wake capture. The old approach forced every turn
to be exactly N seconds long — short answers wasted N-x seconds of dead
air, long answers got truncated.

`VadCapture.capture()` opens an InputStream, streams 20 ms frames through
an energy gate calibrated against the first ~250 ms of audio (a per-call
noise-floor estimate), and stops as soon as it sees a sustained silence
window after at least some real speech. Hard cap at `max_seconds` so a
quiet room or stuck stream can't hang the loop.

Energy-based rather than webrtcvad/silero because:
  - Zero new deps (already pulling sounddevice + numpy)
  - Same threshold semantics as `BargeInDetector`, so tuning carries over
  - Robust enough for desktop dictation; can be swapped later if needed

Callers want shape parity with `Recorder.stop()` — returns a flat float32
mono numpy array at the configured sample rate. Empty array on failure.
"""
from __future__ import annotations

import logging
import threading
import time
from collections import deque
from typing import Callable, Optional

import numpy as np
import sounddevice as sd

log = logging.getLogger("jarvis_voice.vad_capture")


# Why we keep these as constants and not config: they're algorithm-internal
# tuning, not user-facing knobs. The user-facing knobs are end_silence_ms,
# min_speech_ms, and max_seconds — those live in config.
_FRAME_MS = 20                  # 20 ms frames = the de-facto VAD frame size
_NOISE_FLOOR_MS = 250           # First N ms of audio = noise floor estimate
_ENERGY_MULT = 3.0              # Speech threshold = max(floor_rms * mult, abs_floor)
_ABS_FLOOR = 0.010              # Absolute RMS floor (mic-level normalized)
_MAX_NOISE_THRESHOLD = 0.060    # Cap so a noisy warmup window doesn't deafen the gate


class VadCapture:
    """End-of-utterance-aware mic capture.

    Parameters
    ----------
    sample_rate
        Mic sample rate. Must match what the transcriber expects.
    device
        sounddevice device index, or None for default.
    max_seconds
        Hard cap on capture length. If we never see end-of-utterance
        silence, we return whatever we've got after this elapses.
    end_silence_ms
        How long the trailing silence window must be before we end the
        capture. 800–1500 ms is the comfortable range.
    min_speech_ms
        Minimum cumulative voiced audio required before end_silence_ms
        is allowed to terminate. Prevents premature end-of-utterance
        when the user is still drawing breath after the wake word.
    amp_callback
        Optional [0, 1] amplitude callback (UI orb). Called per frame.
    """

    def __init__(
        self,
        *,
        sample_rate: int = 16000,
        device: Optional[int] = None,
        max_seconds: float = 30.0,
        end_silence_ms: int = 1200,
        min_speech_ms: int = 200,
        amp_callback: Optional[Callable[[float], None]] = None,
    ) -> None:
        self.sample_rate = sample_rate
        self.device = device
        self.max_seconds = max_seconds
        self.end_silence_ms = end_silence_ms
        self.min_speech_ms = min_speech_ms
        self._amp_callback = amp_callback
        # 20 ms frames in samples
        self._frame_samples = int(sample_rate * _FRAME_MS / 1000)
        self._lock = threading.Lock()
        self._chunks: deque[np.ndarray] = deque()
        self._stop_event = threading.Event()
        self._stream: Optional[sd.InputStream] = None

        # State that the callback mutates and capture() reads.
        self._frames_seen = 0
        self._noise_rms_samples: list[float] = []
        self._threshold: float = _ABS_FLOOR
        self._voiced_ms_total = 0
        self._trailing_silence_ms = 0
        self._t0 = 0.0

    # ------------------------------------------------------------------
    # sounddevice callback
    # ------------------------------------------------------------------

    def _callback(self, indata, _frames, _t, status) -> None:  # noqa: ANN001
        if status:
            # Don't drop the frame; sounddevice often reports under/overflow
            # without losing data. Just log once at debug.
            pass

        mono = indata[:, 0] if indata.ndim == 2 else indata
        if mono.size == 0:
            return

        # Store the raw audio first — we always want the user's words even
        # if our gating misclassifies them.
        with self._lock:
            self._chunks.append(mono.copy())

        try:
            arr = mono.astype(np.float32, copy=False)
            rms = float(np.sqrt(np.mean(np.square(arr))))
        except Exception:
            rms = 0.0

        if self._amp_callback is not None:
            try:
                self._amp_callback(min(1.0, rms * 4.0))
            except Exception:
                pass

        elapsed_ms = (time.monotonic() - self._t0) * 1000

        # Noise floor calibration over the first _NOISE_FLOOR_MS.
        if elapsed_ms < _NOISE_FLOOR_MS:
            self._noise_rms_samples.append(rms)
            return

        # First frame past warmup — finalize threshold.
        if self._noise_rms_samples and self._threshold == _ABS_FLOOR:
            floor = float(np.median(self._noise_rms_samples))
            est = max(_ABS_FLOOR, floor * _ENERGY_MULT)
            self._threshold = min(_MAX_NOISE_THRESHOLD, est)
            log.debug(
                "VAD threshold = %.4f (noise floor %.4f, %d samples)",
                self._threshold, floor, len(self._noise_rms_samples),
            )

        # Classify this frame.
        if rms >= self._threshold:
            self._voiced_ms_total += _FRAME_MS
            self._trailing_silence_ms = 0
        else:
            self._trailing_silence_ms += _FRAME_MS

        # End condition — must have heard enough speech, then enough silence.
        if (
            self._voiced_ms_total >= self.min_speech_ms
            and self._trailing_silence_ms >= self.end_silence_ms
        ):
            self._stop_event.set()
            raise sd.CallbackStop

        # Max cap (belt-and-suspenders; the capture() loop also enforces it).
        if elapsed_ms / 1000 >= self.max_seconds:
            self._stop_event.set()
            raise sd.CallbackStop

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def capture(self) -> np.ndarray:
        """Block until end-of-utterance or max_seconds. Return float32 mono."""
        with self._lock:
            self._chunks.clear()
        self._stop_event.clear()
        self._noise_rms_samples = []
        self._threshold = _ABS_FLOOR
        self._voiced_ms_total = 0
        self._trailing_silence_ms = 0
        self._t0 = time.monotonic()

        try:
            self._stream = sd.InputStream(
                samplerate=self.sample_rate,
                channels=1,
                dtype="float32",
                device=self.device,
                blocksize=self._frame_samples,
                callback=self._callback,
            )
            self._stream.start()
        except Exception:
            log.exception("VadCapture failed to open mic stream.")
            return np.zeros(0, dtype=np.float32)

        # Wait for either the end-of-utterance event or the max cap. The
        # callback raises CallbackStop on either condition; this is a safety
        # net for environments where CallbackStop is swallowed.
        deadline = self._t0 + self.max_seconds + 0.5
        while not self._stop_event.is_set():
            if time.monotonic() >= deadline:
                break
            time.sleep(0.03)

        try:
            self._stream.stop()
            self._stream.close()
        except Exception:
            pass
        finally:
            self._stream = None

        if self._amp_callback is not None:
            try:
                self._amp_callback(0.0)
            except Exception:
                pass

        with self._lock:
            if not self._chunks:
                return np.zeros(0, dtype=np.float32)
            audio = np.concatenate(list(self._chunks), axis=0).flatten().astype(
                np.float32, copy=False,
            )
            self._chunks.clear()

        # If we never heard real speech, return empty — caller treats this
        # as "silence, end the session" rather than feeding noise to whisper.
        if self._voiced_ms_total < self.min_speech_ms:
            return np.zeros(0, dtype=np.float32)
        return audio
