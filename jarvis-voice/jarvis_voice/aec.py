"""Acoustic echo cancellation via libspeexdsp (ctypes-loaded).

Why ctypes: the `speexdsp-python` PyPI package has no wheels for Python
3.13+, so we can't pip our way to a real AEC. Speexdsp itself is a small,
BSD-licensed C library that ships on every Linux distro and is buildable
on Windows via vcpkg / MSYS2. ctypes lets us talk to it without a
Python-version-pinned binding.

Where the DLL comes from (user setup, one-time):
  Windows  → `vcpkg install speexdsp:x64-windows`, then copy
             `libspeexdsp-1.dll` into `jarvis-voice/vendor/` (created on demand).
             Or download a prebuilt from MSYS2 / Xiph releases.
  Linux    → already at `libspeexdsp.so.1` on every modern distro.
  macOS    → `brew install speex` then `libspeexdsp.1.dylib`.

If the library isn't found at construction, the canceller stays in a
disabled state and `process_near()` is a pass-through. Callers can
always instantiate one and not worry about None-checks — the price of
absent AEC is just the existing RMS-threshold behavior, which is the
current ceiling.

Architecture notes:
  - One canceller instance per process. Pass it into AudioOut + BargeInDetector.
  - AudioOut.play_stream() feeds every playback chunk as the "far end"
    reference via `feed_reference()`. We resample to mic rate on the way
    in so the canceller only ever sees one sample rate.
  - BargeInDetector's mic callback calls `process_near()` per frame
    before computing RMS, replacing raw mic energy with echo-cancelled
    energy. The threshold semantics in config stay the same — the gate
    just gets dramatically tighter.

Limits we're knowingly shipping:
  - Linear interpolation resampling of the reference (np.interp). Good
    enough for AEC adaptation; you lose ~1–2 dB of cancellation vs a
    proper polyphase filter. Adding scipy for one resample isn't worth it.
  - No double-talk detector beyond what speexdsp does internally. If both
    sides talk simultaneously, cancellation degrades — typical of consumer AEC.
  - No noise suppression chain (speex_preprocess) yet — that's a v2 stack
    on top of this.
"""
from __future__ import annotations

import collections
import ctypes
import ctypes.util
import logging
import os
import platform
import threading
from pathlib import Path
from typing import Optional

import numpy as np

log = logging.getLogger("jarvis_voice.aec")


# speex_echo_ctl request constant — see speexdsp's echo.h.
_SPEEX_ECHO_SET_SAMPLING_RATE = 24


# ─────────────────────────────────────────────────────────────────────────
# DLL loading
# ─────────────────────────────────────────────────────────────────────────


def _candidate_lib_paths() -> list[str]:
    """Search order for libspeexdsp on the current platform."""
    sys_name = platform.system()
    vendor = Path(__file__).resolve().parents[1] / "vendor"
    candidates: list[str] = []
    if sys_name == "Windows":
        # Prefer our vendored DLL — predictable across machines.
        candidates += [
            str(vendor / "libspeexdsp-1.dll"),
            str(vendor / "libspeexdsp.dll"),
            str(vendor / "speexdsp.dll"),
            "libspeexdsp-1.dll",  # falls through to PATH
            "libspeexdsp.dll",
            "speexdsp.dll",
        ]
    elif sys_name == "Darwin":
        candidates += [
            str(vendor / "libspeexdsp.1.dylib"),
            "libspeexdsp.1.dylib",
            "libspeexdsp.dylib",
            "/opt/homebrew/lib/libspeexdsp.1.dylib",
            "/usr/local/lib/libspeexdsp.1.dylib",
        ]
    else:  # Linux + everything else POSIX-ish
        candidates += [
            str(vendor / "libspeexdsp.so.1"),
            "libspeexdsp.so.1",
            "libspeexdsp.so",
        ]
    # ctypes.util.find_library gets a shot too, last (it's the system finder).
    found = ctypes.util.find_library("speexdsp")
    if found:
        candidates.append(found)
    return candidates


def _try_load(dll_path: Optional[str] = None) -> Optional[ctypes.CDLL]:
    """Return a loaded CDLL or None if speexdsp isn't available."""
    paths = [dll_path] if dll_path else _candidate_lib_paths()
    for p in paths:
        if not p:
            continue
        try:
            return ctypes.CDLL(p)
        except OSError:
            continue
    return None


def _configure_signatures(lib: ctypes.CDLL) -> None:
    """Bind argtypes/restypes for the speexdsp echo cancellation API."""
    lib.speex_echo_state_init.argtypes = [ctypes.c_int, ctypes.c_int]
    lib.speex_echo_state_init.restype = ctypes.c_void_p

    lib.speex_echo_state_destroy.argtypes = [ctypes.c_void_p]
    lib.speex_echo_state_destroy.restype = None

    lib.speex_echo_cancellation.argtypes = [
        ctypes.c_void_p,
        ctypes.POINTER(ctypes.c_int16),
        ctypes.POINTER(ctypes.c_int16),
        ctypes.POINTER(ctypes.c_int16),
    ]
    lib.speex_echo_cancellation.restype = None

    lib.speex_echo_ctl.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p]
    lib.speex_echo_ctl.restype = ctypes.c_int


# ─────────────────────────────────────────────────────────────────────────
# Resampler — linear, in-place, np-only
# ─────────────────────────────────────────────────────────────────────────


def _resample_int16(pcm: np.ndarray, src_rate: int, dst_rate: int) -> np.ndarray:
    """Linear-interp resample int16 PCM to a target rate.

    Linear is audibly ugly for playback but fine for an AEC reference —
    the adaptive filter sees a delay-free correlated signal and tunes
    against it. For real playback you'd want polyphase; we don't play
    the resampled output, so we don't pay that price.
    """
    if src_rate == dst_rate or pcm.size == 0:
        return pcm
    src_len = pcm.shape[0]
    dst_len = int(round(src_len * dst_rate / src_rate))
    if dst_len <= 0:
        return np.zeros(0, dtype=np.int16)
    x_src = np.linspace(0.0, 1.0, src_len, endpoint=False, dtype=np.float64)
    x_dst = np.linspace(0.0, 1.0, dst_len, endpoint=False, dtype=np.float64)
    y = np.interp(x_dst, x_src, pcm.astype(np.float64))
    return np.clip(y, -32768.0, 32767.0).astype(np.int16)


# ─────────────────────────────────────────────────────────────────────────
# Public class
# ─────────────────────────────────────────────────────────────────────────


class AcousticEchoCanceller:
    """speexdsp echo cancellation, wrapped behind a small API.

    Lifetime: one per process. Safe to share across the AudioOut +
    BargeInDetector pair — the underlying speex state is single-threaded,
    so a Python lock guards `process_near` and the ring write/read pair.
    """

    def __init__(
        self,
        *,
        mic_sample_rate: int = 16000,
        frame_ms: int = 20,
        filter_ms: int = 200,
        ref_buffer_ms: int = 800,
        dll_path: Optional[str] = None,
    ) -> None:
        self.mic_sample_rate = int(mic_sample_rate)
        self.frame_samples = int(self.mic_sample_rate * frame_ms / 1000)
        self.filter_samples = int(self.mic_sample_rate * filter_ms / 1000)
        self.enabled: bool = False
        self._lib: Optional[ctypes.CDLL] = None
        self._state: Optional[int] = None
        self._lock = threading.Lock()
        max_frames = max(8, int(ref_buffer_ms / frame_ms))
        self._ref_queue: collections.deque[bytes] = collections.deque(maxlen=max_frames)
        self._partial: bytes = b""  # leftover bytes from a partial reference frame

        self._lib = _try_load(dll_path)
        if self._lib is None:
            log.warning(
                "libspeexdsp not found — AEC disabled. Drop "
                "libspeexdsp-1.dll into jarvis-voice/vendor/ to enable. "
                "Looked at: %s",
                ", ".join(filter(None, _candidate_lib_paths())) or "(empty)",
            )
            return
        try:
            _configure_signatures(self._lib)
            self._state = self._lib.speex_echo_state_init(
                self.frame_samples, self.filter_samples,
            )
            if not self._state:
                raise OSError("speex_echo_state_init returned NULL")
            sr = ctypes.c_int(self.mic_sample_rate)
            rc = self._lib.speex_echo_ctl(
                self._state, _SPEEX_ECHO_SET_SAMPLING_RATE, ctypes.byref(sr),
            )
            if rc != 0:
                log.warning("speex_echo_ctl(SET_SAMPLING_RATE) returned %d.", rc)
            self.enabled = True
            log.info(
                "AEC online — frame=%d samples (%dms), filter=%d samples (%dms), rate=%dHz.",
                self.frame_samples, frame_ms, self.filter_samples, filter_ms,
                self.mic_sample_rate,
            )
        except Exception:
            log.exception("Failed to initialize speexdsp echo state — AEC disabled.")
            self._state = None
            self._lib = None
            self.enabled = False

    # ------------------------------------------------------------------
    # Reference (far-end / loudspeaker) feed
    # ------------------------------------------------------------------

    def feed_reference(self, pcm_bytes: bytes, source_sample_rate: int) -> None:
        """Push playback PCM into the reference queue.

        AudioOut calls this once per output chunk. If `source_sample_rate`
        differs from the mic rate, we resample to the mic rate so the
        canceller sees a single rate end-to-end.
        """
        if not self.enabled or not pcm_bytes:
            return
        arr = np.frombuffer(pcm_bytes, dtype=np.int16)
        if source_sample_rate != self.mic_sample_rate:
            arr = _resample_int16(arr, source_sample_rate, self.mic_sample_rate)
        if arr.size == 0:
            return
        resampled = arr.tobytes()
        bytes_per_frame = self.frame_samples * 2  # int16 = 2 bytes
        with self._lock:
            # Splice with any leftover partial frame from last feed.
            blob = self._partial + resampled
            i = 0
            while i + bytes_per_frame <= len(blob):
                self._ref_queue.append(blob[i:i + bytes_per_frame])
                i += bytes_per_frame
            self._partial = blob[i:]

    def reset(self) -> None:
        """Drop pending reference frames. Call when playback ends."""
        with self._lock:
            self._ref_queue.clear()
            self._partial = b""

    # ------------------------------------------------------------------
    # Mic (near-end) processing
    # ------------------------------------------------------------------

    def process_near(self, near_bytes: bytes) -> bytes:
        """Run AEC on a single frame of mic input. Returns the same length.

        If no reference frame is queued (we're not currently speaking, or
        playback hasn't reached the speakers yet), returns the input
        unchanged — by definition there's nothing to cancel.
        """
        if not self.enabled or self._state is None:
            return near_bytes
        bytes_per_frame = self.frame_samples * 2
        if len(near_bytes) != bytes_per_frame:
            # AEC frames must be exactly the configured size. A misaligned
            # callback isn't our fault; return raw and let the caller deal.
            return near_bytes
        with self._lock:
            if not self._ref_queue:
                return near_bytes
            far_bytes = self._ref_queue.popleft()
        out = (ctypes.c_int16 * self.frame_samples)()
        near_buf = (ctypes.c_int16 * self.frame_samples).from_buffer_copy(near_bytes)
        far_buf = (ctypes.c_int16 * self.frame_samples).from_buffer_copy(far_bytes)
        try:
            self._lib.speex_echo_cancellation(self._state, near_buf, far_buf, out)
        except Exception:
            log.exception("speex_echo_cancellation raised — passing through.")
            return near_bytes
        return bytes(out)

    # ------------------------------------------------------------------
    # Float32 convenience — BargeInDetector reads float32 from sounddevice
    # ------------------------------------------------------------------

    def process_near_float(self, near_float: np.ndarray) -> np.ndarray:
        """Convenience wrapper: float32 in, float32 out.

        Converts to int16 PCM bytes, runs the cancellation, converts back.
        The round-trip costs a couple microseconds — negligible vs the
        speexdsp work itself.
        """
        if not self.enabled or near_float.size != self.frame_samples:
            return near_float
        pcm = (np.clip(near_float, -1.0, 1.0) * 32767.0).astype(np.int16)
        out_bytes = self.process_near(pcm.tobytes())
        out_arr = np.frombuffer(out_bytes, dtype=np.int16).astype(np.float32) / 32768.0
        return out_arr

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def close(self) -> None:
        if self._state is not None and self._lib is not None:
            try:
                self._lib.speex_echo_state_destroy(self._state)
            except Exception:
                log.exception("speex_echo_state_destroy raised.")
        self._state = None
        self._lib = None
        self.enabled = False


def build_if_enabled(*, enabled: bool, **kwargs) -> Optional[AcousticEchoCanceller]:
    """Helper for main.py — returns None when disabled in config."""
    if not enabled:
        return None
    aec = AcousticEchoCanceller(**kwargs)
    if not aec.enabled:
        # Construction logs the reason; return None so callers don't lug
        # around a disabled-state object pretending to be useful.
        aec.close()
        return None
    return aec
