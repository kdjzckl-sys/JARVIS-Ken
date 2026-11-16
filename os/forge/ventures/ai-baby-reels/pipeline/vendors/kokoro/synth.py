"""Kokoro-82M synthesis worker. No network at synthesis time.

Run ONLY with the Kokoro venv interpreter (see install.py), isolated:
    <KOKORO_HOME>/venv/Scripts/python.exe -I -B -X utf8 synth.py < request.json

request (stdin, UTF-8 JSON):
    {"text": "...", "voice": "am_michael", "out": "C:/.../s1.wav",
     "speed": 1.0, "variant": "fp32", "verify": "fast"|"full", "threads": 0}
reply (stdout, one ASCII JSON line):
    {"ok": true, "out": ..., "sample_rate": 24000, "seconds": 3.42, "voice": ..., "model": ...,
     "load_s": .., "synth_s": .., "rtf": .., "peak_mb": ..}
    {"ok": false, "error": "..."}   (exit 1)

    ... synth.py --selftest-offline   proves the egress guard holds (localhost probes only; exit 0 = holds)
    ... synth.py --voices             lists the voice ids in the pinned voices file

Guarantees (ultron gate os/forge/audits/2026-11-15-kokoro-tts-gate.md, P2-1 / P2-2 / P3-1 / P3-2):
  * Network: a PEP 578 audit hook, installed before any third-party import, refuses socket
    connect/bind/sendto/sendmsg and DNS at both the Python and C `_socket` level, which is the path
    urllib, http.client, asyncio and pip-installable HTTP clients take. It is a tripwire for accidental
    egress, not a sandbox: code written to evade it can do so through ctypes (LoadLibraryW + handle=)
    or the stdlib `_overlapped` module, which raises no audit events, and so can native code. ultron
    verified 2026-11-15 that no DLL or PYD in the pinned closure imports a network library.
    onnxruntime's Windows telemetry is switched off. Output must be on a drive-letter path (no UNC, in
    any slash spelling -> no SMB).
  * Text: decoded as UTF-8 and limited to an en-us allowlist (no [[ ]] phoneme input, no SSML '<',
    no control or foreign-script characters) before it reaches espeak-ng, a C parser.
  * Weights: the model and voices files must match the sha256 pins in weights.json (repo = source of
    truth). install.json may only repeat those pins. "fast" trusts a size+mtime match with the
    install-time stamp; "full" (and any stamp mismatch) re-hashes the bytes. The voices file is
    always fully re-hashed (28 MB) and loaded with numpy's allow_pickle=False default.
"""
import sys

_NET_EVENTS = {"socket.connect", "socket.bind", "socket.sendto", "socket.sendmsg", "socket.getaddrinfo",
               "socket.gethostbyname", "socket.gethostbyaddr", "socket.getnameinfo"}
_NET_DLLS = ("ws2_32", "wsock32", "winhttp", "wininet", "urlmon", "dnsapi", "mswsock")


def _offline(event, args):
    if event in _NET_EVENTS:
        raise OSError(f"kokoro synth.py: network is disabled in this process ({event})")
    if event == "ctypes.dlopen" and args and any(d in str(args[0]).lower() for d in _NET_DLLS):
        raise OSError(f"kokoro synth.py: network is disabled in this process (ctypes {args[0]})")


sys.addaudithook(_offline)

import hashlib  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import time  # noqa: E402
import wave  # noqa: E402
from pathlib import Path  # noqa: E402

# phonemizer honours these to pick the espeak library; only the bundled, hashed-closure DLL may load.
for _k in ("PHONEMIZER_ESPEAK_LIBRARY", "PHONEMIZER_ESPEAK_PATH"):
    os.environ.pop(_k, None)

HERE = Path(__file__).resolve().parent
WEIGHTS = HERE / "weights.json"
MAX_CHARS = 2000
VOICE_RE = re.compile(r"^[a-z]{2}_[a-z]{2,16}$")
# en-us script text only: no [[ ]] phoneme input, no SSML, no control or foreign-script characters
TEXT_OK = re.compile(r"[A-Za-z0-9À-ÿ \n.,!?;:'\"()%$&/+=@#*\-‘’“”–—…]+")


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

    rt.disable_telemetry_events()
    from kokoro_onnx import Kokoro

    so = rt.SessionOptions()
    so.enable_cpu_mem_arena = False   # this box runs near its RAM ceiling; trade a little speed for a flat footprint
    threads = max(0, min(int(req.get("threads") or 0), os.cpu_count() or 4))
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


def check_text(text: str) -> str:
    # Normalize whitespace a script can legitimately carry (CRLF, tab, NBSP, narrow NBSP) before the allowlist.
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\t", " ").replace(" ", " ").replace(" ", " ").strip()
    if not text:
        raise ValueError("empty text")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text is {len(text)} chars, max {MAX_CHARS}")
    if not TEXT_OK.fullmatch(text):
        bad = sorted({c for c in text if not TEXT_OK.fullmatch(c)})[:8]
        raise ValueError(f"text has characters outside the en-us allowlist: {bad!r}")
    return text


def check_out(raw: str) -> Path:
    s = str(raw or "")
    if s.startswith(("\\\\", "//")):
        raise ValueError("out must be a local path (UNC refused)")
    out = Path(s)
    if os.name == "nt" and not re.fullmatch(r"[A-Za-z]:", out.drive):
        raise ValueError(f"out must be on a local drive letter, got drive {out.drive!r} (UNC refused)")
    if not out.is_absolute() or out.suffix.lower() != ".wav":
        raise ValueError("out must be an absolute .wav path")
    return out


def run(req: dict) -> dict:
    text = check_text(str(req.get("text") or ""))
    voice = str(req.get("voice") or "")
    if not VOICE_RE.match(voice):
        raise ValueError(f"bad voice id {voice!r}")
    out = check_out(req.get("out"))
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


def selftest_offline() -> int:
    import ctypes
    import socket
    import _socket
    import urllib.request

    def bind_listen():
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        s.listen(1)

    probes = {
        "socket.create_connection": lambda: socket.create_connection(("127.0.0.1", 9), timeout=2),
        "_socket.socket().connect": lambda: _socket.socket().connect(("127.0.0.1", 9)),
        "_socket.getaddrinfo": lambda: _socket.getaddrinfo("localhost", 80),
        "socket.bind+listen": bind_listen,
        "ctypes ws2_32": lambda: ctypes.WinDLL("ws2_32") if os.name == "nt" else ctypes.CDLL("libws2_32"),
        "urllib": lambda: urllib.request.urlopen("http://127.0.0.1:9/", timeout=2),
    }
    refusals = {"UNC out": lambda: check_out("\\\\127.0.0.1\\share\\x.wav"),
                "UNC out, mixed slashes": lambda: check_out("\\/127.0.0.1/share/x.wav"),
                "UNC out, mixed slashes 2": lambda: check_out("/\\127.0.0.1\\share\\x.wav"),
                "phoneme input [[ ]]": lambda: check_text("say [[h@'loU]] now"),
                "SSML <": lambda: check_text("<speak>hi</speak>")}
    held = 0
    expected = len(probes) + len(refusals) + 1  # + the curly-quote/whitespace acceptance check
    for name, fn in probes.items():
        try:
            fn()
            print(f"LEAK {name} succeeded")
        except Exception as e:  # urllib wraps the OSError in URLError
            ok = "network is disabled" in str(e)
            held += ok
            print(f"{'held' if ok else 'LEAK?'} {name}: {str(e)[:120]}")
    for name, fn in refusals.items():
        try:
            fn()
            print(f"LEAK {name} accepted")
        except ValueError as e:
            held += 1
            print(f"held {name}: {e}")
    try:
        assert check_text("It’s easy —\r\none\tformula … “watch”.") == "It’s easy —\none formula … “watch”."
        held += 1
        print("held curly quotes / em dash / CRLF / tab / NBSP accepted and normalized")
    except (ValueError, AssertionError) as e:
        print(f"FAIL curly quotes / whitespace: {e!r}")
    ok = held == expected
    print("OK offline guard holds" if ok else f"FAIL offline guard ({held}/{expected})")
    return 0 if ok else 1


def main() -> int:
    if "--selftest-offline" in sys.argv:
        return selftest_offline()
    if "--voices" in sys.argv:
        k, _ = load({})
        print(json.dumps(sorted(k.get_voices())))
        return 0
    try:
        req = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
        print(json.dumps(run(req)))
        return 0
    except Exception as e:
        print(json.dumps({"ok": False, "error": f"{type(e).__name__}: {str(e)[:300]}"}))
        return 1


if __name__ == "__main__":
    sys.exit(main())
