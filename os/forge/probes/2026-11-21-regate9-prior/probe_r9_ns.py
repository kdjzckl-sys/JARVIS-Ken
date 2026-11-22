"""ultron regate 9: a PEP 420 namespace dir in a DESCRIBED base root (temp dirs only). Does venv_problems refuse
it, and does a by-name `from org.python.core import X` (copy.py:60) execute a plant in such a dir?
    <python> -I -B probe_r9_ns.py <repo>"""
import hashlib, os, shutil, subprocess, sys, tempfile
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(repo / "os" / "forge" / "st-autosend"))
import run as R  # noqa: E402

t = Path(tempfile.mkdtemp(prefix="rg9ns-"))
pre, base = t / "venv", t / "base"
sp = pre / "Lib" / "site-packages"
for p, s in ((pre / "pyvenv.cfg", f"home = {base}\n"), (sp / "_virtualenv.pth", "import _virtualenv\n"),
             (sp / "_virtualenv.py", "\n"), (sp / "websockets" / "__init__.py", "\n"),
             (sp / "win32" / "lib" / "pywin32_bootstrap.py", "\n"),
             (base / "org" / "python" / "core.py", "import sys; sys.stderr.write('NAMESPACE PLANT EXECUTED\\n'); PyStringMap = dict\n"),
             (base / "python_socks" / "async_" / "asyncio.py", "x = 1\n")):
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding="utf-8")
(pre / "Scripts").mkdir(); (base / "Lib").mkdir(); (base / "DLLs").mkdir()
h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
rels = ("pyvenv.cfg", "Lib/site-packages/_virtualenv.py", "Lib/site-packages/websockets/__init__.py",
        "Lib/site-packages/win32/lib/pywin32_bootstrap.py")
pin = {"prefix": os.path.normcase(os.path.realpath(pre)), "pth": {"_virtualenv.pth": h(sp / "_virtualenv.pth")},
       "packages": ["Lib/site-packages/websockets"], "files": {r: h(pre / r) for r in rels}}
print("venv_problems with base/org/python/core.py and base/python_socks/ (no __init__.py):",
      R.venv_problems(pin=pin, prefix=str(pre), site_dirs=[str(sp)], base_prefix=str(base)))
p = subprocess.run([sys.executable, "-I", "-B", "-c",
                    f"import sys; sys.path.append({str(base)!r}); from org.python.core import PyStringMap; print('imported', PyStringMap)"],
                   capture_output=True, text=True)
print("by-name import from a namespace dir:", p.stdout.strip(), "|", p.stderr.strip())
shutil.rmtree(t, True)
