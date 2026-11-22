"""ultron regate 9 resume: does pre-seeding sys.modules[name] = None (before run.py's `import subprocess`)
stop a plant that answers a not-found name (fcntl.pyw, an org/ namespace dir) and keep the sender's
imports working? Scratch dirs only; run with the tv9 python: python -I -B probe_r9_stub.py <scratch dir>"""
import shutil, subprocess, sys
from pathlib import Path

t = Path(sys.argv[1]).resolve() / "stubtest"
case = t.name
assert "scratchpad" in str(t) and case == "stubtest", t
shutil.rmtree(t, True)
(t / "org" / "python").mkdir(parents=True)
(t / "org" / "python" / "core.py").write_text("import sys; sys.stderr.write('NAMESPACE PLANT EXECUTED\\n'); PyStringMap = dict\n")
(t / "fcntl.pyw").write_text("import sys; sys.stderr.write('FCNTL PYW PLANT EXECUTED\\n')\n")
(t / "python_socks").mkdir()
(t / "python_socks" / "async_").mkdir()
(t / "python_socks" / "async_" / "asyncio.py").write_text("import sys; sys.stderr.write('PYTHON_SOCKS PLANT EXECUTED\\n')\nclass Proxy: pass\n")

body = ("import sys; sys.path.append(%r); import subprocess, copy, websockets.asyncio.client; "
        "print('imported ok: subprocess, copy, websockets.asyncio.client')") % str(t)
stub = "import sys; [sys.modules.__setitem__(n, None) for n in ('fcntl', 'org', 'python_socks')]; "
for label, code in (("control, plant dir on sys.path, no stub", body), ("stubs set before the imports", stub + body)):
    p = subprocess.run([sys.executable, "-I", "-B", "-c", code], capture_output=True, text=True)
    ran = [l for l in p.stderr.splitlines() if "EXECUTED" in l]
    err = [l for l in p.stderr.splitlines() if l.strip() and "EXECUTED" not in l][-1:]
    print(f"{label}: rc={p.returncode} | {p.stdout.strip()} | plants ran: {ran or 'none'} | last err: {err or '-'}")
shutil.rmtree(t, True)
