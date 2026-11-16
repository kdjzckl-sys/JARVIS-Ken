"""Kokoro-82M synthesis worker. Offline by construction.

Run ONLY with the Kokoro venv interpreter (see install.py), isolated:
    <KOKORO_HOME>/venv/Scripts/python.exe -I -B synth.py < request.json

request (stdin, JSON):
    {"text": "...", "voice": "am_michael", "out": "C:/.../s1.wav",
     "speed": 1.0, "variant": "fp32", "verify": "fast"|"full"}
reply (stdout, one JSON line):
    {"ok": true, "out": ..., "sample_rate": 24000, "seconds": 3.42, "voice": ..., "model": ...,
     "load_s": .., "synth_s": .., "rtf": .., "peak_mb": ..}
    {"ok": false, "error": "..."}   (exit 1)

    ... synth.py --selftest-offline   proves the socket guard is armed (exit 0 = guard holds)
    ... synth.py --voices             lists the voice ids in the pinned voices file

Guarantees:
  * Network: the socket layer is disabled BEFORE any third-party import. Any connect, DNS lookup or
    create_connection from Python code raises. (Native code is not covered by this guard; neither
    onnxruntime nor espeak-ng opens sockets. The parent also gives this process no secrets.)
  * Weights: the model and voices files must match the sha256 pins in weights.json (repo = source of
    truth). install.json may only repeat those pins. "fast" trusts a size+mtime match with the
    install-time stamp; "full" (and any stamp mismatch) re-hashes the bytes. The voices file is
    always fully re-hashed (28 MB) and loaded with numpy's allow_pickle=False default.
"""
import socket as _socket


def _no_network(*_a, **_k):
    raise OSError("kokoro synth.py: network is disabled in this process")


for _name in ("connect", "connect_ex", "sendto"):
    setattr(_socket.socket, _name, _no_network)
_socket.create_connection = _no_network
_socket.getaddrinfo = _no_network
_socket.gethostbyname = _no_network
_socket.gethostbyname_ex = _no_network

import hashlib  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import wave  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WEIGHTS = HERE / "weights.json"
MAX_CHARS = 2000
VOICE_RE = re.compile(r"^[a-z]{2}_[a-z]{2,16}$")


def home() -> Path:
    h = os.environ.get("JARVIS_KOKORO_HOME")
    if h:
        return Path(h)
    lad = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    return Path(lad) / "jarvis" / "kokoro"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def peak_mb() -> float | None:
    if os.name != "nt":
        return None
    try:
        import ctypes
        from ctypes import wintypes

        class PMC(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                        ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                        ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]
        c = PMC()
        c.cb = ctypes.sizeof(PMC)
        k32 = ctypes.WinDLL("kernel32")
        psapi = ctypes.WinDLL("psapi")
        k32.GetCurrentProcess.restype = wintypes.HANDLE
        psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]
        if psapi.GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(c), c.cb):
            return round(c.PeakWorkingSetSize / 1e6, 1)
    except Exception:
        return None
    return None


def verified_path(name: str, pins: dict, stamps: dict, mode: str) -> Path:
    pin = pins["files"].get(name)
    if not pin:
        raise ValueError(f"{name} is not pinned in weights.json")
    p = home() / "models" / name
    if not p.is_file():
        raise FileNotFoundError(f"{name} not installed (run install.py)")
    st = p.stat()
    if st.st_size != pin["size"]:
        raise ValueError(f"{name}: size {st.st_size} != pinned {pin['size']}")
    stamp = stamps.get(name) or {}
    if stamp.get("sha256") not in (None, pin["sha256"]):
        raise ValueError(f"{name}: install.json disagrees with the weights.json pin")
    fast_ok = stamp.get("sha256") == pin["sha256"] and stamp.get("size") == st.st_size and stamp.get("mtime_ns") == st.st_mtime_ns
    if mode == "full" or not fast_ok:
        got = sha256_file(p)
        if got != pin["sha256"]:
            raise ValueError(f"{name}: sha256 {got} != pinned {pin['sha256']}")
    return p


def load(req: dict):
    pins = json.loads(WEIGHTS.read_text(encoding="utf-8"))
    try:
        stamps = json.loads((home() / "install.json").read_text(encoding="utf-8")).get("files", {})
    except (OSError, ValueError):
        stamps = {}
    variant = req.get("variant") or pins["default_variant"]
    if variant not in pins["variants"]:
        raise ValueError(f"unknown variant {variant!r}")
    mode = "full" if req.get("verify") == "full" else "fast"
    model_name = pins["variants"][variant]
    model = verified_path(model_name, pins, stamps, mode)
    voices = verified_path(pins["voices_file"], pins, stamps, "full")

    import onnxruntime as rt
    from kokoro_onnx import Kokoro

    so = rt.SessionOptions()
    so.enable_cpu_mem_arena = False   # this box runs near its RAM ceiling; trade a little speed for a flat footprint
    threads = int(req.get("threads") or 0)
    if threads > 0:
        so.intra_op_num_threads = threads
    sess = rt.InferenceSession(str(model), sess_options=so, providers=["CPUExecutionProvider"])
    return Kokoro.from_session(sess, str(voices)), f"kokoro-v1.0-{variant}"


def write_wav(path: Path, audio, rate: int) -> None:
    import numpy as np

    pcm = (np.clip(audio, -1.0, 1.0) * 32767.0).astype("<i2").tobytes()
    tmp = path.with_suffix(path.suffix + ".tmp")
    with wave.open(str(tmp), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm)
    os.replace(tmp, path)


def run(req: dict) -> dict:
    text = str(req.get("text") or "").strip()
    voice = str(req.get("voice") or "")
    out = Path(str(req.get("out") or ""))
    if not text:
        raise ValueError("empty text")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text is {len(text)} chars, max {MAX_CHARS}")
    if not VOICE_RE.match(voice):
        raise ValueError(f"bad voice id {voice!r}")
    if not out.is_absolute() or out.suffix.lower() != ".wav":
        raise ValueError("out must be an absolute .wav path")
    speed = float(req.get("speed") or 1.0)
    if not 0.5 <= speed <= 2.0:
        raise ValueError(f"speed {speed} outside 0.5..2.0")
    t0 = time.time()
    k, model = load(req)
    if voice not in k.get_voices():
        raise ValueError(f"voice {voice!r} is not in the pinned voices file")
    t1 = time.time()
    audio, rate = k.create(text, voice=voice, speed=speed, lang="en-us")
    t2 = time.time()
    out.parent.mkdir(parents=True, exist_ok=True)
    write_wav(out, audio, rate)
    secs = len(audio) / rate
    return {
        "ok": True, "out": str(out), "sample_rate": rate, "seconds": round(secs, 3), "voice": voice,
        "model": model, "speed": speed, "load_s": round(t1 - t0, 2), "synth_s": round(t2 - t1, 2),
        "rtf": round((t2 - t1) / secs, 3) if secs else None, "peak_mb": peak_mb(),
    }


def main() -> int:
    if "--selftest-offline" in sys.argv:
        probes = {
            "create_connection": lambda: _socket.create_connection(("pypi.org", 443), timeout=3),
            "getaddrinfo": lambda: _socket.getaddrinfo("huggingface.co", 443),
            "socket.connect": lambda: _socket.socket().connect(("1.1.1.1", 443)),
        }
        held = 0
        for name, fn in probes.items():
            try:
                fn()
                print(f"LEAK {name} succeeded")
            except OSError as e:
                held += "network is disabled" in str(e)
                print(f"held {name}: {e}")
        import urllib.request
        try:
            urllib.request.urlopen("https://pypi.org/simple/", timeout=3)
            print("LEAK urllib succeeded")
        except Exception as e:  # urllib wraps the OSError in URLError
            held += "network is disabled" in str(e)
            print(f"held urllib: {e}")
        ok = held == len(probes) + 1
        print("OK offline guard holds" if ok else "FAIL offline guard")
        return 0 if ok else 1
    if "--voices" in sys.argv:
        k, _ = load({})
        print(json.dumps(sorted(k.get_voices())))
        return 0
    try:
        req = json.loads(sys.stdin.read() or "{}")
        print(json.dumps(run(req)))
        return 0
    except Exception as e:
        print(json.dumps({"ok": False, "error": f"{type(e).__name__}: {str(e)[:300]}"}))
        return 1


if __name__ == "__main__":
    sys.exit(main())
