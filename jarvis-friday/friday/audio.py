"""Dual-source capture: your mic ("me") and the system output ("them").

The honest bit up front: capturing the *other* side of a call on Windows needs a
loopback input device. PortAudio's WASAPI loopback is not exposed by the
sounddevice build in this venv, so FRIDAY looks for a real loopback-capable
input by name — "Stereo Mix", "What U Hear", a VB-Audio virtual cable,
Voicemeeter. If it cannot find one, it runs MIC-ONLY and reports that state.
It never labels your own voice as the other party, and never pretends silence
on a channel it cannot hear.

Each stream is chunked by simple RMS voice-activity: audio accumulates while
someone is talking and the chunk closes after `end_silence_ms` of quiet (or at
`max_chunk_seconds`, whichever comes first). Chunks land on a queue as
`Chunk(speaker, audio, started_at)` for the STT worker.
"""
from __future__ import annotations

import queue
import threading
import time
from dataclasses import dataclass

import numpy as np
import sounddevice as sd

from .config import AudioConfig

ME = "me"
THEM = "them"


@dataclass
class Chunk:
    speaker: str
    audio: np.ndarray      # float32 mono at cfg.sample_rate
    started_at: float      # unix seconds
    seconds: float


@dataclass
class SourceStatus:
    speaker: str
    device_index: int | None
    device_name: str
    live: bool
    detail: str = ""


def _devices() -> list[dict]:
    try:
        return list(sd.query_devices())
    except Exception:
        return []


# Host-API preference. Windows exposes the same physical device several times,
# once per host API, and they are NOT interchangeable: WDM-KS in particular
# rejects the API PortAudio needs here ("Blocking API not supported yet"). The
# same "Stereo Mix" is fine on WASAPI or MME. So we rank, and we fall back.
_HOSTAPI_RANK = {"windows wasapi": 0, "windows directsound": 1, "mme": 2, "windows wdm-ks": 9}


def _hostapi_names() -> dict[int, str]:
    try:
        return {i: str(a["name"]).lower() for i, a in enumerate(sd.query_hostapis())}
    except Exception:
        return {}


def system_device_candidates(cfg: AudioConfig) -> list[tuple[int, str]]:
    """Every loopback-capable input that matches a hint, best host API first."""
    devs = _devices()
    apis = _hostapi_names()
    hits: list[tuple[int, int, int, str]] = []      # (hint rank, api rank, index, name)
    for rank, hint in enumerate(cfg.system_device_hints):
        h = hint.lower()
        for i, d in enumerate(devs):
            if d.get("max_input_channels", 0) <= 0:
                continue
            name = str(d.get("name", ""))
            if h not in name.lower():
                continue
            api = apis.get(d.get("hostapi", -1), "")
            hits.append((rank, _HOSTAPI_RANK.get(api, 5), i, f"{name} [{api}]"))
    hits.sort()
    seen, out = set(), []
    for _r, _a, i, name in hits:
        if i not in seen:
            seen.add(i)
            out.append((i, name))
    return out


def find_system_device(cfg: AudioConfig) -> tuple[int | None, str]:
    """Locate a loopback-capable input. Returns (index, human name/reason)."""
    if cfg.system_device is not None:
        try:
            d = sd.query_devices(cfg.system_device)
            return int(cfg.system_device), str(d["name"])
        except Exception as e:                                  # explicit, not silent
            return None, f"configured system_device {cfg.system_device!r} unusable: {e}"

    cands = system_device_candidates(cfg)
    if cands:
        return cands[0]
    return None, (
        "no loopback input found — FRIDAY can hear you but not the other side. "
        "Fix: enable 'Stereo Mix' in Windows Sound > Recording > (right-click) Show Disabled Devices, "
        "or install VB-Audio Virtual Cable and route the call's output through it."
    )


def find_mic_device(cfg: AudioConfig) -> tuple[int | None, str]:
    if cfg.mic_device is not None:
        try:
            d = sd.query_devices(cfg.mic_device)
            return int(cfg.mic_device), str(d["name"])
        except Exception as e:
            return None, f"configured mic_device {cfg.mic_device!r} unusable: {e}"
    try:
        idx = sd.default.device[0]
        if idx is None or idx < 0:
            return None, "no default input device"
        return int(idx), str(sd.query_devices(idx)["name"])
    except Exception as e:
        return None, f"no default input device: {e}"


def _to_mono_16k(block: np.ndarray, in_sr: int, out_sr: int) -> np.ndarray:
    """Downmix to mono and resample. Loopback devices are usually locked to the
    shared-mode rate (48 kHz) and will not open at 16 kHz, so this is the normal
    path, not an edge case."""
    mono = block.mean(axis=1) if block.ndim > 1 and block.shape[1] > 1 else block.reshape(-1)
    mono = mono.astype(np.float32, copy=False)
    if in_sr == out_sr:
        return mono
    try:
        from math import gcd
        from scipy.signal import resample_poly
        g = gcd(int(in_sr), int(out_sr))
        return resample_poly(mono, int(out_sr // g), int(in_sr // g)).astype(np.float32, copy=False)
    except Exception:
        step = max(1, int(round(in_sr / out_sr)))       # crude but never fatal
        return mono[::step]


class _Source(threading.Thread):
    """One capture stream, chunked by voice activity.

    Callback-mode, not blocking reads: several Windows host APIs (WDM-KS above
    all) reject PortAudio's blocking API outright. Callback mode works on all of
    them. Candidates are tried in order until one actually starts.

    The stop flag is `_halt`, never `_stop`: threading.Thread has its own
    `_stop()` method, which join() calls. Shadowing it with an Event made every
    real shutdown raise "TypeError: 'Event' object is not callable".
    """

    def __init__(self, speaker: str, candidates: list[tuple[int, str]], cfg: AudioConfig,
                 out: "queue.Queue[Chunk]", status: SourceStatus):
        super().__init__(name=f"friday-audio-{speaker}", daemon=True)
        self.speaker = speaker
        self.candidates = candidates
        self.cfg = cfg
        self.out = out
        self.status = status
        self._halt = threading.Event()
        self._blocks: "queue.Queue[np.ndarray]" = queue.Queue(maxsize=400)

    def stop(self) -> None:
        self._halt.set()

    def _open(self, device: int, sr: int) -> tuple[sd.InputStream, int]:
        """Open at `sr`, falling back to the device's native rate."""
        def cb(indata, _frames, _t, _status):
            try:
                self._blocks.put_nowait(indata.copy())
            except queue.Full:
                pass                                # drop a block rather than stall audio

        try:
            stream = sd.InputStream(device=device, samplerate=sr, channels=1,
                                    dtype="float32", blocksize=int(sr * 0.05), callback=cb)
            stream.start()
            return stream, sr
        except Exception:
            info = sd.query_devices(device)
            native = int(info.get("default_samplerate") or 48000)
            chans = min(2, max(1, int(info.get("max_input_channels") or 1)))
            stream = sd.InputStream(device=device, samplerate=native, channels=chans,
                                    dtype="float32", blocksize=int(native * 0.05), callback=cb)
            stream.start()
            return stream, native

    def run(self) -> None:
        out_sr = self.cfg.sample_rate
        stream = None
        in_sr = out_sr
        last_error = "no candidate device"

        for device, name in self.candidates:
            try:
                stream, in_sr = self._open(device, out_sr)
                time.sleep(0.35)
                if not stream.active:
                    raise RuntimeError("stream opened but never became active")
                self.status.device_index = device
                self.status.device_name = name
                self.status.live = True
                self.status.detail = "" if in_sr == out_sr else f"resampling {in_sr} -> {out_sr} Hz"
                break
            except Exception as e:
                last_error = f"{name}: {e}"
                if stream is not None:
                    try:
                        stream.close()
                    except Exception:
                        pass
                stream = None

        if stream is None:
            self.status.live = False
            self.status.detail = f"could not open any input — {last_error}"
            return

        silence_blocks = max(1, int(self.cfg.end_silence_ms / 50))
        max_samples = int(self.cfg.max_chunk_seconds * out_sr)
        buf: list[np.ndarray] = []
        quiet = 0
        started = 0.0

        try:
            while not self._halt.is_set():
                try:
                    raw = self._blocks.get(timeout=0.5)
                except queue.Empty:
                    continue
                mono = _to_mono_16k(raw, in_sr, out_sr)
                rms = float(np.sqrt(np.mean(np.square(mono)))) if mono.size else 0.0

                if rms >= self.cfg.silence_rms:
                    if not buf:
                        started = time.time()
                    buf.append(mono)
                    quiet = 0
                elif buf:
                    buf.append(mono)
                    quiet += 1

                total = sum(b.size for b in buf)
                if buf and (quiet >= silence_blocks or total >= max_samples):
                    audio = np.concatenate(buf)
                    buf, quiet = [], 0
                    if audio.size >= int(out_sr * 0.35):       # ignore coughs and clicks
                        self.out.put(Chunk(self.speaker, audio, started, audio.size / out_sr))
        except Exception as e:
            self.status.detail = f"stream stopped: {e}"
        finally:
            self.status.live = False
            try:
                stream.stop()
                stream.close()
            except Exception:
                pass


class Capture:
    """Owns both sources and exposes one chunk queue."""

    def __init__(self, cfg: AudioConfig):
        self.cfg = cfg
        self.chunks: "queue.Queue[Chunk]" = queue.Queue()
        self.sources: list[_Source] = []
        self.status: dict[str, SourceStatus] = {}

    def start(self) -> dict[str, SourceStatus]:
        mic_idx, mic_name = find_mic_device(self.cfg)
        sys_idx, sys_name = find_system_device(self.cfg)

        mic_cands = [(mic_idx, mic_name)] if mic_idx is not None else []
        sys_cands = ([(sys_idx, sys_name)] if self.cfg.system_device is not None and sys_idx is not None
                     else system_device_candidates(self.cfg))

        self.status[ME] = SourceStatus(ME, mic_idx, mic_name if mic_idx is not None else "-",
                                       False, "" if mic_idx is not None else mic_name)
        self.status[THEM] = SourceStatus(THEM, sys_idx, sys_name if sys_cands else "-",
                                         False, "" if sys_cands else sys_name)

        for speaker, cands in ((ME, mic_cands), (THEM, sys_cands)):
            if not cands:
                continue
            src = _Source(speaker, cands, self.cfg, self.chunks, self.status[speaker])
            src.start()
            self.sources.append(src)

        # Long enough for every candidate to be tried before the HUD paints its
        # first status — a wrong "mic-only" banner is worse than a slow one.
        deadline = time.time() + 1.5 + 0.6 * max(len(mic_cands), len(sys_cands))
        while time.time() < deadline:
            if all(not s.is_alive() or s.status.live or s.status.detail for s in self.sources):
                break
            time.sleep(0.1)
        return self.status

    def stop(self) -> None:
        for s in self.sources:
            s.stop()
        for s in self.sources:
            s.join(timeout=2.0)
        self.sources = []

    def hearing_them(self) -> bool:
        s = self.status.get(THEM)
        return bool(s and s.live)

    def banner(self) -> str | None:
        """One line the HUD shows when capture is degraded. None when healthy."""
        me, them = self.status.get(ME), self.status.get(THEM)
        if me is None or not me.live:
            return "MIC OFF — " + ((me.detail if me else "") or "no input device")
        if them is None or not them.live:
            return "SYSTEM AUDIO OFF — hearing only you. " + ((them.detail if them else "") or "")
        return None
