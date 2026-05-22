"""Interruptible audio playback + voice barge-in detector.

Two responsibilities:

  1. `AudioOut.play_stream(pcm_iter, sample_rate)` — consume a generator of
     raw int16 PCM byte chunks and pipe them to the OS via sounddevice.
     `interrupt()` flips a stop_event that the playback loop checks between
     chunks — playback dies inside ~one chunk (~20–40 ms at typical sizes).

  2. `BargeInDetector` — while JARVIS is speaking, open a parallel
     InputStream and watch RMS energy. If the user speaks loudly enough,
     long enough, fire `on_barge_in()` so the caller can stop playback
     and immediately start capturing the user's turn.

Threshold tuning matters. The speaker's own audio bleeds into the mic; if
the threshold is too low, JARVIS interrupts himself. The defaults
(threshold=0.08 RMS, sustain=350 ms) target a moderate room. Raise both
if self-interrupt happens; lower if barge-in misses you.

Both classes are thread-safe in the narrow sense that the documented
public API can be called from any thread. They are not reentrant — one
playback at a time per AudioOut instance.
"""
from __future__ import annotations

import logging
import threading
import time
from typing import Callable, Iterable, Optional

import numpy as np
import sounddevice as sd

log = logging.getLogger("jarvis_voice.audio_out")


# Forward type only — concrete import deferred so this module stays
# usable on machines without speexdsp installed.
if False:  # pragma: no cover — type hinting only
    from .aec import AcousticEchoCanceller


# Status returned by play_stream so the caller knows whether to capture next.
PLAY_DONE = "done"
PLAY_INTERRUPTED = "interrupted"   # caller-driven interrupt() call
PLAY_BARGED_IN = "barged_in"       # voice barge-in fired


class AudioOut:
    """Plays PCM int16 chunks. Interruptible. Re-usable across utterances."""

    def __init__(
        self,
        device: Optional[int] = None,
        amp_callback: Optional[Callable[[float], None]] = None,
        aec: Optional["AcousticEchoCanceller"] = None,
    ) -> None:
        self._device = device
        self._stop = threading.Event()
        self._barged = threading.Event()
        self._lock = threading.Lock()
        self._is_playing = threading.Event()
        # Receives RMS in [0, 1] per played chunk. Caller throttles/smooths.
        self._amp_callback = amp_callback
        # Optional AEC reference sink. Every played chunk is forked here so
        # the mic side can subtract our own audio from the captured signal.
        # When None, playback is unchanged — no perf hit.
        self._aec = aec

    @property
    def is_playing(self) -> bool:
        return self._is_playing.is_set()

    def interrupt(self) -> None:
        """Stop the current utterance. Safe to call from any thread."""
        self._stop.set()

    def play_stream(
        self,
        pcm_iter: Iterable[bytes],
        sample_rate: int,
        *,
        barge_in: Optional["BargeInDetector"] = None,
    ) -> str:
        """Block until the stream is consumed, interrupted, or barge-in fires.

        Returns one of PLAY_DONE / PLAY_INTERRUPTED / PLAY_BARGED_IN.
        """
        with self._lock:
            self._stop.clear()
            self._barged.clear()
            self._is_playing.set()

            def _on_barge_in() -> None:
                self._barged.set()
                self._stop.set()

            if barge_in is not None:
                barge_in.start(_on_barge_in)

            stream = sd.OutputStream(
                samplerate=sample_rate,
                channels=1,
                dtype="int16",
                device=self._device,
                blocksize=0,   # let sounddevice pick
                latency="low",
            )
            stream.start()
            status = PLAY_DONE
            # Drop stale reference frames left over from a previous playback —
            # we don't want them paired against the start of this utterance.
            if self._aec is not None:
                try:
                    self._aec.reset()
                except Exception:
                    log.exception("AEC reset failed at play_stream start.")
            try:
                for chunk in pcm_iter:
                    if self._stop.is_set():
                        status = PLAY_BARGED_IN if self._barged.is_set() else PLAY_INTERRUPTED
                        break
                    if not chunk:
                        continue
                    # Chunks are little-endian int16 mono bytes (PiperTTS yields these).
                    arr = np.frombuffer(chunk, dtype=np.int16)
                    if arr.size == 0:
                        continue
                    # Fork the playback chunk to the AEC reference queue. We
                    # do this BEFORE writing to the speaker so the canceller
                    # has the far-end audio queued by the time it reaches
                    # the mic. The real propagation delay (driver+room) is
                    # short compared to the ref buffer (~800ms by default).
                    if self._aec is not None:
                        try:
                            self._aec.feed_reference(chunk, sample_rate)
                        except Exception:
                            log.exception("AEC feed_reference failed; continuing without it.")
                    if self._amp_callback is not None:
                        try:
                            # RMS of int16 normalized to [0, 1]. Compress as
                            # with the mic path so normal TTS volume reads
                            # somewhere in the upper-mid range, not flat.
                            f = arr.astype(np.float32) / 32768.0
                            rms = float(np.sqrt(np.mean(np.square(f))))
                            self._amp_callback(min(1.0, rms * 3.0))
                        except Exception:
                            pass
                    # sd.OutputStream.write blocks until the device drains; the
                    # stop check between writes is what gives us sub-chunk
                    # interrupt latency.
                    stream.write(arr)
            except Exception:
                log.exception("Playback failed.")
                status = PLAY_INTERRUPTED
            finally:
                try:
                    stream.stop()
                    stream.close()
                except Exception:
                    pass
                if barge_in is not None:
                    barge_in.stop()
                # Decay tts_amp to zero so the orb visually returns to
                # idle/listening immediately after the last chunk plays.
                if self._amp_callback is not None:
                    try:
                        self._amp_callback(0.0)
                    except Exception:
                        pass
                self._is_playing.clear()
            return status


class BargeInDetector:
    """Listens on the mic while JARVIS speaks. Fires once on sustained speech.

    Threshold is RMS in float32 audio units (mic input is normalized to
    roughly [-1, 1]). Sustain is how long the energy must stay above
    threshold before counting as a real barge-in — short bumps from JARVIS's
    own audio bleed don't trigger.
    """

    def __init__(
        self,
        *,
        device: Optional[int],
        sample_rate: int,
        threshold: float,
        sustain_ms: int,
        warmup_ms: int = 250,
        aec: Optional["AcousticEchoCanceller"] = None,
    ) -> None:
        self._device = device
        self._sample_rate = sample_rate
        self._threshold = threshold
        self._sustain_ms = sustain_ms
        self._warmup_ms = warmup_ms
        self._stream: Optional[sd.InputStream] = None
        self._on_fire: Optional[Callable[[], None]] = None
        self._fired = False
        self._above_since: Optional[float] = None
        self._started_at: float = 0.0
        # When AEC is wired AND enabled, mic frames are echo-cancelled
        # before energy is measured. The threshold semantics in config stay
        # the same — the gate just becomes dramatically more selective.
        self._aec = aec

    def start(self, on_fire: Callable[[], None]) -> None:
        if self._stream is not None:
            return
        self._on_fire = on_fire
        self._fired = False
        self._above_since = None
        self._started_at = time.monotonic()
        try:
            self._stream = sd.InputStream(
                samplerate=self._sample_rate,
                channels=1,
                dtype="float32",
                device=self._device,
                blocksize=int(self._sample_rate * 0.02),  # 20 ms chunks
                callback=self._cb,
            )
            self._stream.start()
        except Exception:
            log.exception("BargeInDetector failed to start; barge-in disabled this turn.")
            self._stream = None

    def stop(self) -> None:
        if self._stream is None:
            return
        try:
            self._stream.stop()
            self._stream.close()
        except Exception:
            pass
        finally:
            self._stream = None
            self._on_fire = None

    def _cb(self, indata: np.ndarray, _frames: int, _t, status) -> None:  # noqa: ANN001
        if status:
            return
        if self._fired:
            return
        # Warmup window — first N ms of speech leaks our own audio into the
        # mic the loudest. Ignore that window so we don't self-interrupt.
        now = time.monotonic()
        if (now - self._started_at) * 1000 < self._warmup_ms:
            return
        mono = indata[:, 0] if indata.ndim == 2 else indata
        if mono.size == 0:
            return
        # Echo-cancel the mic frame first — if AEC isn't enabled or the
        # frame size doesn't match the canceller's window, this is a
        # zero-cost pass-through.
        if self._aec is not None:
            try:
                mono = self._aec.process_near_float(mono.astype(np.float32))
            except Exception:
                log.exception("AEC process_near_float raised — using raw mic.")
        rms = float(np.sqrt(np.mean(np.square(mono.astype(np.float32)))))
        if rms >= self._threshold:
            if self._above_since is None:
                self._above_since = now
            elif (now - self._above_since) * 1000 >= self._sustain_ms:
                self._fired = True
                cb = self._on_fire
                if cb is not None:
                    try:
                        cb()
                    except Exception:
                        log.exception("BargeInDetector on_fire raised")
        else:
            self._above_since = None
