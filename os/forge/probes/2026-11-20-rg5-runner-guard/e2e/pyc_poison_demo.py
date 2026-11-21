"""Harmless local demo (temp dir only): does a planted .pyc whose header carries the source's
mtime and size run INSTEAD of the source? And does a fresh sys.pycache_prefix defeat it?"""
import importlib, importlib.util, os, py_compile, shutil, subprocess, sys, tempfile, textwrap

root = tempfile.mkdtemp(prefix="pycdemo-")
src_dir = os.path.join(root, "gates"); os.makedirs(src_dir)
good = os.path.join(src_dir, "gate.py")
open(good, "w").write("VERDICT = 'source'\n")
st = os.stat(good)

# attacker: compile a different body of the SAME size, stamp the source's mtime into the header
evil_dir = os.path.join(root, "evil"); os.makedirs(evil_dir)
evil = os.path.join(evil_dir, "gate.py")
open(evil, "w").write("VERDICT = 'PLANTD'\n")          # same length as the real source
assert os.path.getsize(evil) == st.st_size
os.utime(evil, ns=(st.st_atime_ns, st.st_mtime_ns))
cache = importlib.util.cache_from_source(good)          # <src>/__pycache__/gate.cpython-XY.pyc
os.makedirs(os.path.dirname(cache), exist_ok=True)
py_compile.compile(evil, cfile=cache, doraise=True)

probe = textwrap.dedent(f"""
    import sys, tempfile
    if sys.argv[1] == 'fix':
        sys.dont_write_bytecode = True
        sys.pycache_prefix = tempfile.mkdtemp(prefix='pyc-')
    sys.path.insert(0, {src_dir!r})
    import gate
    print(gate.VERDICT)
""")
for mode in ("plain", "fix"):
    out = subprocess.run([sys.executable, "-I", "-c", probe, mode], capture_output=True, text=True)
    print(f"{mode:5}: {out.stdout.strip()} {out.stderr.strip()[:200]}")
shutil.rmtree(root, ignore_errors=True)
