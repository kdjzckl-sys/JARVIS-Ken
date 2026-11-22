"""ultron regate 9: the RG8-P2-2 Python fixes, on SCRATCH objects only (throwaway venv tv8, temp layouts).
Run with tv8's python:  <tv8>/Scripts/python.exe -I -B probe_r9_py.py <repo> <scratch> <mode>
  wsroot   : rg8's plant (websockets.py in the venv ROOT). Do the checks now see it, and does the exact-path
             load still load the pinned package (shadow NOT executed)?
  vvroot   : rg8's plant (_virtualenv.py in the venv ROOT, imported at startup by the pinned .pth). Seen now?
  baseroot : a DESCRIBED layout (temp dirs, never the real uv base): which base-root plants does the check
             refuse? .py/.pyc/.pyd/.pth/.zip/.egg (listed), .pyw (a SOURCE suffix on Windows), python311._pth.
  imports  : every top-level name imported by `import run` + `import writethrough` + the exact-path
             websockets load, and where each resolved (a name found outside Lib/DLLs, or not found at all,
             is one a base-root plant could answer).
Read-only on the repo: run.py / transport.py / writethrough.py are imported as modules (no CLI).
"""
import importlib.util, os, sys
from pathlib import Path

repo, scratch, mode = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
HERE = repo / "os" / "forge" / "st-autosend"

if mode == "imports":
    seen = []

    class Log:
        def find_spec(self, name, path=None, target=None):
            if "." not in name and name not in sys.modules:
                seen.append(name)
            return None
    sys.meta_path.insert(0, Log())

sys.path.insert(0, str(HERE))
import run as R  # noqa: E402
import transport as T  # noqa: E402

root = Path(sys.prefix)
if mode == "wsroot":
    pin = R.venv_pin_build()
    print("clean venv_problems:", R.venv_problems(pin=pin))
    plant = root / "websockets.py"
    plant.write_text("import sys; sys.stderr.write('ROOT WEBSOCKETS SHADOW EXECUTED\\n')\nSHADOW = 1\n", encoding="utf-8")
    try:
        R._RP_CACHE.clear()
        print("with root websockets.py -> venv_problems:", R.venv_problems(pin=pin))
        init = T._pinned_websockets_init(pin=pin)
        ws = T._load_websockets_from(init)
        print("exact-path load:", ws.__file__, "| shadow attr present:", hasattr(ws, "SHADOW"))
        print("default _pinned_websockets_init() on tv8 (real venv-pin.json):", end=" ")
        try:
            T._pinned_websockets_init()
            print("returned (UNEXPECTED)")
        except T.Refused as exc:
            print("Refused:", str(exc)[:90])
    finally:
        plant.unlink()

elif mode == "vvroot":
    print("startup marker R8_VV_ROOT:", os.environ.get("R8_VV_ROOT", "<not set>"))
    print("_virtualenv loaded from:", getattr(sys.modules.get("_virtualenv"), "__file__", "<not loaded>"))
    pin = R.venv_pin_build()
    print("venv_problems(pin from this venv):", R.venv_problems(pin=pin))

elif mode == "baseroot":
    import hashlib, shutil, tempfile

    def w(p, t):
        p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t, encoding="utf-8"); return p

    def layout():
        t = Path(tempfile.mkdtemp(prefix="rg9-"))
        pre, base = t / "venv", t / "base"
        sp = pre / "Lib" / "site-packages"
        w(pre / "pyvenv.cfg", f"home = {base}\n"); (pre / "Scripts").mkdir(parents=True)
        w(sp / "_virtualenv.pth", "import _virtualenv\n"); w(sp / "_virtualenv.py", "\n")
        w(sp / "websockets" / "__init__.py", "\n"); w(sp / "win32" / "lib" / "pywin32_bootstrap.py", "\n")
        for d in ("DLLs", "Lib"):
            (base / d).mkdir(parents=True)
        rels = ("pyvenv.cfg", "Lib/site-packages/_virtualenv.py", "Lib/site-packages/websockets/__init__.py",
                "Lib/site-packages/win32/lib/pywin32_bootstrap.py")
        h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        pin = {"prefix": os.path.normcase(os.path.realpath(pre)), "pth": {"_virtualenv.pth": h(sp / "_virtualenv.pth")},
               "packages": ["Lib/site-packages/websockets"], "files": {r: h(pre / r) for r in rels}}
        return t, pre, sp, base, pin

    for name in ("evil.py", "evil.pyc", "evil.pyd", "x.pth", "python311.zip", "x.egg", "evil.pyw",
                 "websockets.pyw", "python311._pth", "evil.cp311-win_amd64.pyd"):
        t, pre, sp, base, pin = layout()
        w(base / name, "x")
        r = R.venv_problems(pin=pin, prefix=str(pre), site_dirs=[str(sp)], base_prefix=str(base))
        print(f"base root plant {name:28s} -> {'REFUSED' if r else 'passes'}  {r[:1]}")
        shutil.rmtree(t, True)

elif mode == "imports":
    import writethrough  # noqa: F401
    pin = R.venv_pin_build()
    T._load_websockets_from(T._pinned_websockets_init(pin=pin))
    import websockets.asyncio.client  # noqa: F401  (the session's connect path)
    lib = {os.path.normcase(os.path.realpath(os.path.join(sys.base_prefix, d))) for d in ("Lib", "DLLs")}
    out = {}
    for n in dict.fromkeys(seen):
        m = sys.modules.get(n)
        f = getattr(m, "__file__", None) if m else None
        if m is None:
            out[n] = "NOT LOADED (attempted, not found)"
        elif not f:
            out[n] = "builtin/frozen"
        else:
            rf = os.path.normcase(os.path.realpath(f))
            out[n] = "stdlib" if any(rf.startswith(x + os.sep) for x in lib) else rf
    odd = {k: v for k, v in out.items() if v not in ("stdlib", "builtin/frozen")}
    print(f"{len(out)} top-level names imported; outside Lib/DLLs or not found:")
    for k, v in sorted(odd.items()):
        print(f"  {k:24s} {v}")
