"""Install or verify the Kokoro-82M TTS runtime, outside the repo.

    py -3 -I install.py                 install: venv + hash-locked wheels + hash-pinned weights
    py -3 -I install.py --variant int8  also fetch the smaller int8 model
    py -3 -I install.py --check         verify only, no network, exit 0 = OK
    py -3 -I install.py --plan          print what would be fetched and where, touch nothing

Layout (KOKORO_HOME = %LOCALAPPDATA%/jarvis/kokoro, override with env JARVIS_KOKORO_HOME):
    venv/          Python 3.11 venv, only the 13 packages in requirements.lock (+ pip)
    models/        weights from weights.json, each byte re-hashed on download
    install.json   what was installed, read by synth.py

Network happens ONLY here, ONLY to pypi.org / files.pythonhosted.org (pip) and the GitHub release
URLs in weights.json. synth.py never touches the network. Stdlib only; exits non-zero on any mismatch.
Gate: ultron (supply chain). Changing requirements.lock or weights.json = re-gate.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCK = HERE / "requirements.lock"
WEIGHTS = HERE / "weights.json"
PY_WANT = (3, 11)
INDEX = "https://pypi.org/simple"
ALLOWED_URL = re.compile(r"^https://github\.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1\.1/[A-Za-z0-9._-]+$")
EXTRA_OK = {"pip", "setuptools"}  # what ensurepip itself puts in a fresh venv


def home() -> Path:
    h = os.environ.get("JARVIS_KOKORO_HOME")
    if h:
        return Path(h)
    lad = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    return Path(lad) / "jarvis" / "kokoro"


def venv_python(h: Path) -> Path:
    return h / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def lock_pins() -> dict:
    pins = {}
    for raw in LOCK.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#") or s.startswith("--hash=sha256:"):
            continue
        if s.startswith("-"):
            raise SystemExit(f"FAIL lock: option line refused: {s[:60]}")
        m = re.match(r"^([A-Za-z0-9_.-]+)==([^\s\\]+)", s)
        if not m:
            raise SystemExit(f"FAIL lock: unparseable line: {s[:60]}")
        pins[norm(m.group(1))] = m.group(2)
    if len(pins) < 5:
        raise SystemExit(f"FAIL lock parse: only {len(pins)} pins in {LOCK}")
    return pins


def norm(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def load_weights() -> dict:
    w = json.loads(WEIGHTS.read_text(encoding="utf-8"))
    for name, f in w["files"].items():
        if not ALLOWED_URL.match(f["url"]):
            raise SystemExit(f"FAIL weights.json: {name} url is off the pinned release: {f['url']}")
        if not re.fullmatch(r"[0-9a-f]{64}", f["sha256"]):
            raise SystemExit(f"FAIL weights.json: {name} sha256 malformed")
    return w


def wanted_files(w: dict, variants: list) -> list:
    names = [w["voices_file"]] + [w["variants"][v] for v in variants]
    return list(dict.fromkeys(names))


def find_base_python(explicit: str | None) -> str:
    cands = [explicit] if explicit else []
    if not explicit and shutil.which("uv"):
        r = subprocess.run(["uv", "python", "find", "3.11"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            cands.append(r.stdout.strip())
    if not explicit and shutil.which("py"):
        cands.append("py -3.11")
    for c in cands:
        argv = c.split(" ") if c.startswith("py ") else [c]
        r = subprocess.run(argv + ["-I", "-c", "import sys;print(sys.version_info[:2]==(3,11), sys.executable)"],
                           capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.startswith("True"):
            return r.stdout.split(" ", 1)[1].strip()
    raise SystemExit("FAIL no Python 3.11 found (pass --python <path to python 3.11>)")


def venv_packages(py: Path) -> dict:
    code = "import importlib.metadata as m, json; print(json.dumps({d.metadata['Name']: d.version for d in m.distributions()}))"
    r = subprocess.run([str(py), "-I", "-c", code], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"FAIL cannot list venv packages: {r.stderr[-300:]}")
    return {norm(k): v for k, v in json.loads(r.stdout).items()}


def check_packages(py: Path, pins: dict) -> list:
    errs = []
    have = venv_packages(py)
    for n, v in pins.items():
        if have.get(n) != v:
            errs.append(f"package {n}: want {v}, have {have.get(n)}")
    for n in sorted(set(have) - set(pins) - EXTRA_OK):
        errs.append(f"package {n}=={have[n]} is NOT in the lock")
    return errs


def download(url: str, dest: Path, size: int, sha: str) -> None:
    part = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "jarvis-kokoro-install/1"})
    h = hashlib.sha256()
    n = 0
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=60) as r, open(part, "wb") as f:
        final = r.geturl()
        if not final.startswith("https://"):
            raise SystemExit(f"FAIL {dest.name}: redirected off https: {final}")
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            n += len(b)
            if n > size:
                part.unlink(missing_ok=True)
                raise SystemExit(f"FAIL {dest.name}: more bytes than pinned ({size})")
            h.update(b)
            f.write(b)
    got = h.hexdigest()
    if n != size or got != sha:
        part.unlink(missing_ok=True)
        raise SystemExit(f"FAIL {dest.name}: size {n} sha256 {got} != pinned {size} {sha}")
    os.replace(part, dest)
    print(f"  fetched {dest.name} {n / 1e6:.1f} MB in {time.time() - t0:.1f}s, sha256 OK")


def check_weights(h: Path, w: dict, names: list) -> list:
    errs = []
    for name in names:
        f = w["files"][name]
        p = h / "models" / name
        if not p.is_file():
            errs.append(f"weights {name}: missing")
            continue
        if p.stat().st_size != f["size"]:
            errs.append(f"weights {name}: size {p.stat().st_size} != {f['size']}")
            continue
        got = sha256_file(p)
        if got != f["sha256"]:
            errs.append(f"weights {name}: sha256 {got} != pinned {f['sha256']}")
    return errs


def write_manifest(h: Path, w: dict, names: list, variants: list, base: str, pins: dict) -> None:
    files = {}
    for name in names:
        p = h / "models" / name
        st = p.stat()
        files[name] = {"sha256": w["files"][name]["sha256"], "size": st.st_size, "mtime_ns": st.st_mtime_ns}
    man = {
        "version": 1,
        "installed_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "lock_sha256": sha256_file(LOCK),
        "weights_json_sha256": sha256_file(WEIGHTS),
        "base_python": base,
        "packages": pins,
        "variants": variants,
        "files": files,
    }
    tmp = h / "install.json.tmp"
    tmp.write_text(json.dumps(man, indent=2), encoding="utf-8")
    os.replace(tmp, h / "install.json")


def installed_variants(h: Path) -> list:
    try:
        return json.loads((h / "install.json").read_text(encoding="utf-8")).get("variants") or ["fp32"]
    except (OSError, ValueError):
        return ["fp32"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--variant", action="append", choices=["fp32", "int8"])
    ap.add_argument("--python")
    a = ap.parse_args()

    h = home()
    w = load_weights()
    pins = lock_pins()
    variants = a.variant or (installed_variants(h) if a.check else [w["default_variant"]])
    if w["default_variant"] not in variants:
        variants = [w["default_variant"]] + variants
    names = wanted_files(w, variants)

    if a.plan:
        print(f"home      {h}")
        print(f"packages  {len(pins)} from {LOCK.name}: " + ", ".join(f"{k}=={v}" for k, v in pins.items()))
        for n in names:
            print(f"weights   {n} {w['files'][n]['size'] / 1e6:.1f} MB  {w['files'][n]['url']}")
        return 0

    py = venv_python(h)
    if a.check:
        errs = []
        if not py.is_file():
            errs.append(f"venv missing: {py}")
        else:
            errs += check_packages(py, pins)
        errs += check_weights(h, w, names)
        try:
            man = json.loads((h / "install.json").read_text(encoding="utf-8"))
            if man.get("lock_sha256") != sha256_file(LOCK):
                errs.append("install.json was made from a different requirements.lock: reinstall")
            if man.get("weights_json_sha256") != sha256_file(WEIGHTS):
                errs.append("install.json was made from a different weights.json: reinstall")
        except (OSError, ValueError):
            errs.append("install.json missing or unreadable")
        for e in errs:
            print(f"FAIL {e}")
        print("OK kokoro install verified" if not errs else f"{len(errs)} problem(s)")
        return 0 if not errs else 1

    # disk preflight (ultron P1-1): what is still to fetch + venv/pip headroom, leaving a 1 GB floor for the pagefile
    to_fetch = sum(w["files"][n]["size"] for n in names if not (h / "models" / n).is_file())
    need = to_fetch + (0 if py.is_file() else 250_000_000)
    anchor = Path(os.path.abspath(h)).anchor
    free = shutil.disk_usage(anchor).free
    if free < need + 1_000_000_000:
        raise SystemExit(f"FAIL disk: {free / 1e9:.2f} GB free on {anchor}, need {need / 1e9:.2f} GB + 1.00 GB floor")
    print(f"disk      {free / 1e9:.2f} GB free on {anchor}, need {need / 1e9:.2f} GB + 1.00 GB floor: OK")

    (h / "models").mkdir(parents=True, exist_ok=True)
    base = find_base_python(a.python)
    if not py.is_file():
        print(f"venv      {h / 'venv'} from {base}")
        subprocess.run([base, "-I", "-m", "venv", str(h / "venv")], check=True)
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("PIP_")}
    cmd = [str(py), "-I", "-m", "pip", "install", "--isolated", "--require-hashes", "--no-deps",
           "--only-binary=:all:", "--no-cache-dir", "--disable-pip-version-check", "--no-input",
           "--index-url", INDEX, "-r", str(LOCK)]
    print("pip       " + " ".join(cmd[3:]))
    subprocess.run(cmd, check=True, env=env)
    errs = check_packages(py, pins)
    if errs:
        for e in errs:
            print(f"FAIL {e}")
        return 1
    for name in names:
        f = w["files"][name]
        dest = h / "models" / name
        if dest.is_file() and dest.stat().st_size == f["size"] and sha256_file(dest) == f["sha256"]:
            print(f"  have    {name}, sha256 OK")
            continue
        download(f["url"], dest, f["size"], f["sha256"])
    write_manifest(h, w, names, variants, base, pins)
    print(f"OK kokoro installed at {h} ({', '.join(variants)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
