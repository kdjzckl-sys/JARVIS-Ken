#!/usr/bin/env python3
"""S&T Gmail auto-send: the one entry point.

    python os/forge/st-autosend/run.py check   [--queue Q] [--summary]   # who is eligible, and why not
    python os/forge/st-autosend/run.py hooks   [--queue Q]               # the reused-hook check alone
    python os/forge/st-autosend/run.py status                            # ledger, killswitch, cap, slot, pin
    python os/forge/st-autosend/run.py digest  [--day YYYY-MM-DD]        # what went out as Kenneth
    python os/forge/st-autosend/run.py killcheck                         # the decision's kill condition
    python os/forge/st-autosend/run.py manifest [--write]                # hash every file the gate depends on
    <browser-use venv python> os/forge/st-autosend/run.py send-next --live [--headed]

`send-next` sends AT MOST ONE email per invocation. Pacing (>= 20 min apart,
irregular minutes, weekdays 09:00-16:00 ET, 10/day) is enforced from the
ledger, so a scheduler that fires every 10 minutes cannot make a burst.

LIVE REQUIRES ALL OF (any one missing = dry run, nothing transmitted):
  --live, ST_AUTOSEND_ALLOW=1, no KILLSWITCH, an intact ledger chain, the
  `websockets` module, the send window, cap left, the slot open, AND an audit
  pin: MANIFEST.json must match the files on disk, and an ultron audit file
  named os/forge/audits/*-st-autosend*.md must carry the line
  `st-autosend-pin: <manifest digest> SHIP`. An edit to ANY gate this path
  imports (human_voice, the outreach gate and scorer, the slop lexicon, the
  claim detector) changes the digest and stops live sends until ultron re-pins.

  None of those keys is a boundary on its own: a loop could turn each one
  (ultron 10-26 P1-1). bin/loops/guard.ps1 denies loops the live run, the
  arm variable, a manifest rewrite, the ledger dir, and writes to this
  directory and to st-autosend audit files. Kenneth's permission allow-rule
  naming this one script, plus the .claude/settings.json deny lines staged in
  os/forge/proposals/2026-10-26-st-autosend-settings-deny.md, are the rest.
"""
from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import uuid
from importlib.machinery import PathFinder as _PathFinder  # RG7-P3-4: bound before any fence exists
from pathlib import Path

# ANVIL 2026-11-20 (found in the RG5 batch, for ultron's regate 6): MANIFEST pins SOURCE hashes,
# but `import` runs a valid __pycache__/*.pyc in place of the source, and a .pyc stamped with the
# source's mtime and size is valid (reproduced in a temp dir: the planted body ran). So before the
# first pinned import, this process stops reading and writing cached bytecode: every module it
# loads (policy, transport, ledger, and the gates policy imports) compiles from the source the pin
# hashed. The prefix is a fresh path nobody can have planted anything under.
sys.dont_write_bytecode = True
sys.pycache_prefix = os.path.join(tempfile.gettempdir(), "st-autosend-nopyc-" + uuid.uuid4().hex)

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
VENV_PIN = HERE / "venv-pin.json"
# Every file whose behaviour decides what auto-sends. Written out from REPO (not from policy's
# constants) because the import fence needs it BEFORE policy is imported (RG7-P1-2 (c));
# layout_problems() checks that policy still agrees, after the import.
PINNED = [
    HERE / "policy.py", HERE / "ledger.py", HERE / "transport.py", HERE / "run.py", HERE / "writethrough.py",
    REPO / "bin" / "outbound" / "human_voice.py",
    REPO / "os" / "career" / "outreach" / "gate.py", REPO / "os" / "career" / "outreach" / "score.py",
    REPO / "os" / "career" / "outreach" / "mass.json", REPO / "os" / "career" / "outreach" / "levels.json",
    REPO / "bin" / "slop" / "_lib.py", REPO / "bin" / "slop" / "score.py", REPO / "bin" / "slop" / "lexicon.json",
    REPO / "bin" / "career" / "send_day.py", REPO / "os" / "career" / "outreach" / "confirmed-claims.json",
    REPO / "bin" / "network" / "mark_sent.py",
    REPO / "bin" / "loops" / "guard.ps1", REPO / "bin" / "loops" / "agent-loop.ps1",
    VENV_PIN,
]


# ---------------------------------------------------------------- what code is actually running
# ultron RG6-P1-2 + RG7 (2026-11-20). The pin hashes source files, but the process runs whatever
# the interpreter and the import system resolve. Everything in this block is STDLIB-ONLY and sits
# ABOVE the first repo import, so a CLI run can fence imports and check the interpreter before any
# repo module or websockets executes (see the __main__ preamble below):
#   venv_problems       the running interpreter is the pinned send venv, unchanged: prefix, base
#                       interpreter (version, realpath, python3*.dll hashes), pyvenv.cfg, every .pth
#                       in EVERY site dir (site-packages by pinned name; the venv root and any other
#                       site dir must hold none), _virtualenv.py, pywin32_bootstrap.py, every
#                       websockets file, and no extra file in websockets/.
#   customize_problems  no sitecustomize / usercustomize on sys.path, and none was imported.
#   import fence        a meta_path finder: a by-name import whose literal path OR realpath lies in
#                       the repo must resolve to a pinned file, so a shadow never executes.
#   origin_problems     (below, after the imports) DETECTIVE ONLY: every loaded module's origin is
#                       accounted for. It is blind to code that ran before it, and to code built to
#                       hide from it. The fence and the pre-import checks are the preventive part.
# VENV PIN IN A SIDECAR, not in MANIFEST.json: venv-pin.json is itself in PINNED, so the one
# digest Kenneth writes still covers it. Rebuild with `run.py venv-pin --write` on the send venv;
# writing it moves the digest, so ultron re-pins.
# RESIDUE (stated, not closed): a .pth or a changed stdlib file runs BEFORE this file does and
# could disable these checks; the interpreter and its stdlib are per-user installs lionelke can
# write. That closes only with the separate sender principal (the M fix, Track B).
_RP_CACHE: dict[str, str] = {}


def _rp(p) -> str:
    """normcase(realpath): where the bytes really are (follows junctions and symlinks)."""
    s = str(p)
    if s not in _RP_CACHE:
        _RP_CACHE[s] = os.path.normcase(os.path.realpath(s))
    return _RP_CACHE[s]


def _lit(p) -> str:
    """normcase(abspath): the path as written, junctions NOT followed (RG7-P3-1)."""
    return os.path.normcase(os.path.abspath(str(p)))


def _under(path: str, root: str) -> bool:
    return path.startswith(root.rstrip("\\/") + os.sep)


def _site_dirs() -> list[str]:
    """EVERY site dir of the running interpreter, realpath, de-duplicated. On Windows
    site.getsitepackages() lists the prefix ROOT as well as Lib/site-packages, and site.py runs the
    .pth files in BOTH at startup, -I or not (ultron RG7-P1-2 (d), measured): the root counts."""
    import site
    out = []
    for d in list(site.getsitepackages()) + [os.path.join(sys.prefix, "Lib", "site-packages"), sys.prefix]:
        r = _rp(d)
        if r not in out:
            out.append(r)
    return out


def load_venv_pin() -> dict | None:
    try:
        return json.loads(VENV_PIN.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def _sha(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# RG8-P2-2 (ultron regate 8): names that must RESOLVE to their pinned file on this sys.path (the
# venv root and the base root sit ahead of site-packages, so a same-named file there wins), and
# the only entries the two roots may hold. Measured on the send venv 2026-11-21: the venv root
# holds exactly .gitignore .lock CACHEDIR.TAG Lib Scripts pyvenv.cfg (Include allowed, absent);
# the base root holds no .py/.pyc/.pyd/.pth/.zip and no package dir. `.zip` is ANVIL's addition:
# python311.zip in the base root is the FIRST sys.path entry (absent today), so a planted one
# would shadow the whole stdlib.
_RESOLVE = {"websockets": "Lib/site-packages/websockets/__init__.py",
            "_virtualenv": "Lib/site-packages/_virtualenv.py",
            "pywin32_bootstrap": "Lib/site-packages/win32/lib/pywin32_bootstrap.py"}
_VENV_ROOT_OK = {"lib", "scripts", "include", "pyvenv.cfg", ".gitignore", ".lock", "cachedir.tag"}
_BASE_ROOT_BAD = {".py", ".pyc", ".pyd", ".pth", ".zip", ".egg"}


def venv_problems(pin=None, prefix=None, site_dirs=None, base_prefix=None, version=None, search_path=None) -> list[str]:
    """The running interpreter is the pinned send venv, unchanged, and the pinned names resolve
    to the pinned files on `search_path` (default sys.path). Never raises."""
    try:
        pin = load_venv_pin() if pin is None else pin
        if not pin:
            return ["venv pin missing or unreadable (os/forge/st-autosend/venv-pin.json)"]
        # The RUNNING interpreter is checked on its own sys.path; a DESCRIBED layout (prefix and/or
        # base passed in, as the tests do) is checked on that layout's own path order instead.
        running = prefix is None
        base_given = base_prefix is not None
        prefix = sys.prefix if prefix is None else prefix
        if _rp(prefix) != os.path.normcase(pin.get("prefix", "")):
            return [f"this interpreter ({prefix}) is not the pinned send venv"]
        out = []
        # RG7-P3-2: the base interpreter under pyvenv.cfg's `home` junction. A `uv python upgrade`
        # or a junction swap changes it under an unchanged, hash-matching pyvenv.cfg.
        base = sys.base_prefix if base_prefix is None else base_prefix
        if "version" in pin and (sys.version if version is None else version) != pin["version"]:
            out.append(f"interpreter version changed since the venv pin: {(sys.version if version is None else version)!r}")
        if "base_real" in pin and _rp(base) != os.path.normcase(pin["base_real"]):
            out.append(f"base interpreter moved since the venv pin: {_rp(base)} (pinned {pin['base_real']})")
        for name, h in (pin.get("base_dlls") or {}).items():
            p = Path(base) / name
            if not p.is_file():
                out.append(f"base interpreter file missing: {name}")
            elif _sha(p) != h:
                out.append(f"base interpreter file changed since the venv pin: {name}")
        # .pth files in EVERY site dir (RG7-P1-2 (d)): site-packages by pinned name, and none at
        # all in the venv root or any other site dir.
        sites = _site_dirs() if site_dirs is None else [_rp(d) for d in site_dirs]
        root = _rp(prefix)
        if root not in sites:
            sites = sites + [root]
        want_pth = {k.lower(): v for k, v in (pin.get("pth") or {}).items()}
        for d in sites:
            if not os.path.isdir(d):
                continue
            for p in sorted(Path(d).glob("*.pth")):
                if not d.endswith(os.sep + "site-packages"):
                    out.append(f"a .pth outside site-packages runs at startup: {p}")
                    continue
                h = want_pth.get(p.name.lower())
                if h is None:
                    out.append(f"unpinned .pth in site-packages: {p}")
                elif _sha(p) != h:
                    out.append(f".pth changed since the venv pin: {p}")
        files = pin.get("files") or {}
        for rel, h in files.items():
            p = Path(prefix) / rel
            if not p.is_file():
                out.append(f"venv file missing: {rel}")
            elif _sha(p) != h:
                out.append(f"venv file changed since the venv pin: {rel}")
        for pkg in pin.get("packages") or []:
            proot = Path(prefix) / pkg
            have = {str(x.relative_to(prefix)).replace("\\", "/").lower() for x in proot.rglob("*")
                    if x.is_file() and "__pycache__" not in x.parts}
            want = {k.replace("\\", "/").lower() for k in files if k.replace("\\", "/").lower().startswith(pkg.lower() + "/")}
            for extra in sorted(have - want):
                out.append(f"file in pinned package not in the venv pin: {extra}")
        # RG8-P2-2 (2): where the pinned names RESOLVE, not only what the pinned bytes are.
        _PathFinder.invalidate_caches()
        if search_path is None and not running:
            sp_dir = Path(prefix) / "Lib" / "site-packages"
            search_path = ([str(base)] if base_given else []) + [str(prefix), str(sp_dir), str(sp_dir / "win32" / "lib")]
        pinned_rels = {k.replace("\\", "/").lower() for k in files}
        for name, rel in _RESOLVE.items():
            if rel.lower() not in pinned_rels:
                continue
            spec = _PathFinder.find_spec(name, search_path)      # None = sys.path; never imports
            origin = getattr(spec, "origin", None) if spec is not None else None
            if not origin or _rp(origin) != _rp(Path(prefix) / rel):
                out.append(f"{name} resolves to {origin} on this sys.path, not the pinned {rel}")
        # RG8-P2-2 (3): both roots are on sys.path ahead of site-packages.
        if os.path.isdir(prefix):
            for e in sorted(os.listdir(prefix)):
                if e.lower() not in _VENV_ROOT_OK:
                    out.append(f"unexpected entry in the venv root (on sys.path ahead of site-packages): {e}")
        broot = _rp(base)
        if (running or base_given) and os.path.isdir(broot):
            for e in sorted(os.listdir(broot)):
                p = os.path.join(broot, e)
                if os.path.isfile(p) and os.path.splitext(e)[1].lower() in _BASE_ROOT_BAD:
                    out.append(f"code file in the base interpreter root (on sys.path): {e}")
                elif os.path.isdir(p) and os.path.isfile(os.path.join(p, "__init__.py")):
                    out.append(f"package dir in the base interpreter root (on sys.path): {e}")
        cfg = Path(prefix) / "pyvenv.cfg"
        if cfg.is_file() and re.search(r"(?im)^\s*include-system-site-packages\s*=\s*true", cfg.read_text(errors="replace")):
            out.append("pyvenv.cfg includes system site-packages")
        return out
    except Exception as exc:  # noqa: BLE001
        return [f"venv check error: {exc!r}"]


_CUSTOMIZE = ("sitecustomize", "usercustomize")


def customize_problems(paths=None, modules=None) -> list[str]:
    """RG7-P1-2 (d): site.py imports sitecustomize (and, outside -I, usercustomize) from sys.path
    at startup. Neither belongs in the send interpreter: none on sys.path, none imported. Never raises."""
    try:
        out = []
        mods = sys.modules if modules is None else modules
        for name in _CUSTOMIZE:
            if name in mods:
                out.append(f"{name} was imported at startup ({getattr(mods[name], '__file__', '?')})")
        for d in (sys.path if paths is None else paths):
            if not d or not os.path.isdir(d):
                continue
            for entry in os.listdir(d):
                stem = entry.lower().split(".")[0]
                if stem in _CUSTOMIZE:
                    out.append(f"{entry} on sys.path runs at startup: {os.path.join(d, entry)}")
        return out
    except Exception as exc:  # noqa: BLE001
        return [f"customize check error: {exc!r}"]


def venv_pin_build() -> dict:
    """The venv pin for the RUNNING interpreter (run it on the send venv). Pins pyvenv.cfg (its
    `home` picks the stdlib), every .pth, the modules those .pth import, every file of the packages
    the transport imports, and (RG7-P3-2) the base interpreter: version, realpath, python3*.dll."""
    prefix = Path(sys.prefix)
    sp = prefix / "Lib" / "site-packages"
    files, pth = {}, {}
    for p in sorted(sp.glob("*.pth")):
        pth[p.name] = _sha(p)
    packages = ["Lib/site-packages/websockets"]
    want = [prefix / "pyvenv.cfg", sp / "_virtualenv.py", sp / "win32" / "lib" / "pywin32_bootstrap.py"]
    for pkg in packages:
        want += [x for x in sorted((prefix / pkg).rglob("*")) if x.is_file() and "__pycache__" not in x.parts]
    for p in want:
        if p.is_file():
            files[str(p.relative_to(prefix)).replace("\\", "/")] = _sha(p)
    home = ""
    cfg = prefix / "pyvenv.cfg"
    if cfg.is_file():
        m = re.search(r"(?im)^\s*home\s*=\s*(.+?)\s*$", cfg.read_text(errors="replace"))
        home = m.group(1) if m else ""
    base = Path(sys.base_prefix)
    dlls = {p.name: _sha(p) for p in sorted(base.glob("python3*.dll"))}
    return {"_what": "st-autosend send-interpreter pin (ultron RG6-P1-2, RG7-P3-2). In PINNED, so the MANIFEST digest "
                     "covers it. Rebuild with `run.py venv-pin --write` on the send venv; any change needs ultron's re-pin.",
            "prefix": _rp(prefix), "python": sys.version.split()[0], "version": sys.version,
            "base_home": {"pyvenv_cfg_home": home, "real": _rp(home) if home else ""},
            "base_real": _rp(base), "base_dlls": dlls,
            "pth": pth, "packages": packages, "files": files}


class _PinnedImportFence:
    """meta_path finder: a by-name import whose LITERAL path or REALPATH lies in `root` must
    resolve to a pinned file (by realpath), or it is refused BEFORE it executes: a package dir, a
    .pyd shadow, a stdlib-named file, or a junction out of the repo (RG7-P3-1).
    RG7-P3-4: find_spec never imports anything. PathFinder is bound at module top, and a
    thread-local guard returns None if a lookup ever comes back through meta_path while one is in
    flight, so installing the fence in a process that hasn't loaded importlib.machinery can't recurse."""

    _tls = threading.local()

    def __init__(self, root, allowed):
        self.root_real = _rp(root)
        self.root_lit = _lit(root)
        # A pinned file reached through a junction out of the repo is NOT allowed: its realpath
        # has to stay inside the repo too.
        self.allowed = {r for r in (_rp(a) for a in allowed) if _under(r, self.root_real)}

    def find_spec(self, fullname, path=None, target=None):
        tls = _PinnedImportFence._tls
        if getattr(tls, "busy", False):
            return None
        tls.busy = True
        try:
            spec = _PathFinder.find_spec(fullname, path)
        finally:
            tls.busy = False
        if spec is None:
            return None
        locs = []
        if spec.origin and spec.origin not in ("built-in", "frozen"):
            locs.append(spec.origin)
        locs += list(spec.submodule_search_locations or [])
        for loc in locs:
            r, li = _rp(loc), _lit(loc)
            if (_under(r, self.root_real) or _under(li, self.root_lit)) and r not in self.allowed:
                raise ImportError(f"st-autosend: refused to import {fullname!r} from {loc} (not a pinned file)")
        return None


def install_import_fence(root=None, allowed=None) -> _PinnedImportFence:
    for f in sys.meta_path:
        if isinstance(f, _PinnedImportFence):
            return f
    fence = _PinnedImportFence(REPO if root is None else root, PINNED if allowed is None else allowed)
    sys.meta_path.insert(0, fence)
    return fence


def _argv_live_send(argv: list[str]) -> bool:
    return "send-next" in argv and "--live" in argv


# CLI runs only (the suite imports this file and calls main() in-process). BEFORE sys.path gains
# this folder and BEFORE policy / transport / ledger are imported (ultron RG7-P1-2 (c), ruling 4):
# fence every by-name import that lands in the repo, then check the interpreter with stdlib code
# only. A live send refuses here, before any repo module or websockets has executed; dry runs and
# status go on and report the same problems through preflight and `status`.
if __name__ == "__main__":
    install_import_fence()
    _EARLY = venv_problems() + customize_problems()
    if _EARLY and _argv_live_send(sys.argv[1:]):
        print("refused before any repo import (send interpreter check):", file=sys.stderr)
        for _x in _EARLY:
            print(f"  {_x}", file=sys.stderr)
        raise SystemExit(2)

sys.path.insert(0, str(HERE))
import policy as P  # noqa: E402
import transport as T  # noqa: E402
from ledger import Ledger, LedgerError  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:  # noqa: BLE001
        pass

ST_QUEUE = P.OUTBOX / "st-emails.json"
AUDITS = P.REPO / "os" / "forge" / "audits"
MANIFEST = HERE / "MANIFEST.json"
PIN_FILES = "*-st-autosend*.md"   # ultron P1-1: a pin counts only from an st-autosend audit file
GLOBAL_SENT_CEILING = 30          # ultron P3-3: all Gmail sending in 24h, manual included


# ---------------------------------------------------------------- inputs

def now_utc() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def queue_path(arg: str | None, now: dt.datetime) -> Path:
    if not arg:
        return P.OUTBOX / "send-day" / f"{P.et_day(now)}.json"
    p = Path(arg)
    p = (P.REPO / p) if not p.is_absolute() else p
    p = p.resolve()
    if P.OUTBOX.resolve() not in p.parents:
        raise SystemExit(f"refused: queue must live under {P.OUTBOX}")
    return p


ECLUB_PACK = re.compile(r"[\\/]\d{4}-\d{2}-\d{2}-gmail-eclub-format[\\/]drafts\.json$")
LIVE_DAYS = 21


def load_queue(path: Path) -> list[dict]:
    """A send-day queue, st-emails.json, or an OUTCRY E-Club-format pack. The pack
    (drafts.json: id/to/subject/body only) is first touches by construction, so
    `kind` defaults to 'first'; that is the STRICTER kind (any recorded touch on
    the contact then denies it as a double first touch)."""
    d = json.loads(path.read_text(encoding="utf-8-sig"))
    items = d if isinstance(d, list) else d.get("emails", [])
    items = [x for x in items if isinstance(x, dict)]
    if ECLUB_PACK.search(str(path)):
        for x in items:
            x.setdefault("kind", "first")
    return items


def other_live() -> list[dict]:
    """Every live draft in every outbox source OUTCRY's send_day merges (OUTCRY
    spec: the reuse check spans all of them): st-emails.json, send-day queues and
    every */drafts.json touched in the last 21 days."""
    out: list[dict] = []
    cutoff = dt.datetime.now().timestamp() - LIVE_DAYS * 86400
    srcs = [ST_QUEUE, *P.OUTBOX.glob("send-day/*.json"), *P.OUTBOX.glob("*/drafts.json")]
    for f in srcs:
        try:
            if f.name in ("supply.json", "rewrite-queue.json") or f.stat().st_mtime < cutoff:
                continue
            out += [x for x in load_queue(f) if x.get("body")]
        except Exception:  # noqa: BLE001
            continue
    return out


OWNER_SKIP_NAMES = ("supply.json", "rewrite-queue.json")


def other_owner_index(qpath: Path, now_ts: float | None = None) -> list[tuple[str, str]]:
    """ultron RG4-P2-2: one owner per person, checked at send time from the transport's OWN
    enumeration of the outbox, not other_live()'s */drafts.json glob (that glob never saw
    */*.md, and the renamed autopilot queue dropped out of it). Returns (source, lowercased
    text) for every **/*.json and */*.md under the outbox touched in the last 21 days, minus
    held/, supply.json, rewrite-queue.json and the queue's own folder (or only the queue file
    itself when it sits at the outbox root). A source that exists but cannot be read raises
    GateUnavailable: deny all."""
    root = P.OUTBOX.resolve()
    q = qpath.resolve()
    own = None if q.parent == root else q.parent
    cutoff = (dt.datetime.now().timestamp() if now_ts is None else now_ts) - LIVE_DAYS * 86400
    out: list[tuple[str, str]] = []
    for f in sorted({*root.glob("**/*.json"), *root.glob("*/*.md")}):
        rel = f.relative_to(root)
        if rel.parts[0].lower() == "held" or f.name.lower() in OWNER_SKIP_NAMES:
            continue
        if f == q or (own is not None and own in f.parents):
            continue
        try:
            if f.stat().st_mtime < cutoff:
                continue
            text = f.read_text(encoding="utf-8-sig", errors="replace").lower()
        except FileNotFoundError:
            continue                    # deleted between the glob and the read: not a live draft
        except OSError as exc:
            raise P.GateUnavailable(f"cannot read outbox source {rel.as_posix()}: {exc!r}") from exc
        out.append((rel.as_posix(), text))
    return out


def owner_conflicts(m: dict, index: list[tuple[str, str]]) -> list[str]:
    """Hold an item whose contact id or address appears in any other pack (RG4-P2-2):
    SHU cards, LinkedIn notes, another Gmail pack. Two owners = a possible double first touch."""
    sid = str(m.get("id") or "").strip().lower()
    to = str(m.get("to") or "").strip().lower()
    pats = []
    if P.SLUG.fullmatch(sid):
        pats.append(re.compile(r"(?<![a-z0-9-])" + re.escape(sid) + r"(?![a-z0-9-])"))
    if to:
        pats.append(re.compile(r"(?<![a-z0-9._%+'-])" + re.escape(to) + r"(?![a-z0-9-]|\.[a-z0-9])"))
    srcs = [src for src, text in index if any(p.search(text) for p in pats)]
    if not srcs:
        return []
    more = f" (+{len(srcs) - 2} more)" if len(srcs) > 2 else ""
    return [f"contact also drafted in {', '.join(srcs[:2])}{more}: one owner per person"]


def live_queue_refusal(a, now: dt.datetime) -> str | None:
    """ultron RG4-P2-2(e): a live run names its queue. The default send-day/<ET date>.json is
    the queue SEND.html cards for SHU (run-autopilot.ps1 regenerates it daily), so it is never
    a live Gmail queue, named or not."""
    if not getattr(a, "live", False):
        return None
    if not a.queue:
        return ("send-next --live needs an explicit --queue; the default send-day/<date>.json is "
                "the SHU card queue")
    q = str(queue_path(a.queue, now)).replace("\\", "/").lower()
    sd = str((P.OUTBOX / "send-day").resolve()).replace("\\", "/").lower().rstrip("/") + "/"
    if q.startswith(sd):
        return "send-day/*.json is carded on SEND.html for SHU; it is never a live Gmail queue"
    return None


PERMANENT_HOLD = "this address has written to Kenneth"
SENT_HOLD = "Kenneth's Gmail already sent to this address"


def ledger_holds(L: Ledger, day: str) -> dict[str, str]:
    """ultron P2-2: a held or failed item must not sit at the head of the queue
    and be re-probed every tick. A reply (or a prior send) holds it for good;
    any other HELD/FAILED holds it until tomorrow."""
    out: dict[str, str] = {}
    for r in L.rows():
        c = r.get("contact")
        if r.get("ev") not in ("HELD", "FAILED") or not c:
            continue
        why = str(r.get("why") or "")
        if why.startswith((PERMANENT_HOLD, SENT_HOLD)):
            out[c] = f"held at send time ({why[:60]}); stays manual"
        elif r.get("day") == day:
            out.setdefault(c, f"held/failed earlier today ({why[:60]}); retry tomorrow")
    return out


def evaluate(queue: list[dict], L: Ledger, today: dt.date, qpath: Path) -> list[tuple[dict, list[str]]]:
    """Run the full policy over the queue (read from `qpath`). Gate-load failures deny everything."""
    live = queue + [x for x in other_live() if x.get("id") not in {q.get("id") for q in queue}]
    tx = L.tx_rows()
    sent_hooks = {f"auto-sent {r.get('contact')} {r.get('day')} para {i + 1}": h
                  for r in tx for i, h in enumerate(P.hooks_of_all(r.get("body", "")))}
    sent_bodies = [r.get("body", "") for r in tx]
    try:
        held = P.held_claim_ids(today.isoformat())
        rows = P.gate_scores(queue)
        owners = other_owner_index(qpath)
    except P.GateUnavailable as exc:
        return [(m, [f"DENY ALL: {exc}"]) for m in queue]
    outcomes = P.outcome_rows()
    touched = L.touched()
    holds = ledger_holds(L, today.isoformat())
    # RG4-P2-1: gate_scores is keyed by id, so two items under one id share ONE verdict (the
    # last one scored) while eligible[0] sends the first body. Every copy of a duplicated id denies.
    ids = [str(q.get("id") or "") for q in queue]
    out = []
    for m in queue:
        r = P.check_message(m, live, held=held, sent_hooks=sent_hooks, sent_bodies=sent_bodies,
                            ledger_touched=touched, outcomes=outcomes, gate_rows=rows, today=today)
        if ids.count(str(m.get("id") or "")) > 1:
            r.append("duplicate id in the queue: one item per contact")
        r.extend(owner_conflicts(m, owners))
        if m.get("id") in holds:
            r.append(holds[m["id"]])
        out.append((m, r))
    return out


def record_send(slug: str, day: str, body: str) -> str | None:
    """ultron P1-2.2: write the send through to where every OTHER consumer looks
    (the contact file's first_touch, outcomes.jsonl), using OUTCRY's own writer,
    so tomorrow's send_day pack, the SHU lane and SEND.html see it at once.
    Returns an error string, or None. Never raises: the ledger already holds
    the send, and a write-through failure must be loud, not fatal."""
    # ultron re-gate R-P2-1: OUTCRY's unpinned modules (snapshot/connect/bridges)
    # run in a CHILD process with the arm variable stripped, never in this one.
    env = {k: v for k, v in os.environ.items() if k != "ST_AUTOSEND_ALLOW"}
    try:
        # ultron RG5-P3-1: errors="replace", so a non-UTF-8 byte from the child can't kill the
        # reader thread and leave stdout as None (which made the line below raise TypeError and
        # skip the WRITETHROUGH_FAILED row inside _send_next's finally).
        p = subprocess.run([sys.executable, "-I", str(HERE / "writethrough.py"), slug, day],
                           input=body, text=True, encoding="utf-8", errors="replace", capture_output=True,
                           env=env, cwd=str(P.REPO), timeout=120)
    except Exception as exc:  # noqa: BLE001
        return f"{slug}: write-through could not run: {exc!r}"
    if p.returncode != 0:
        return f"{slug}: write-through rc={p.returncode}: {((p.stdout or '') + (p.stderr or '')).strip()[:200]}"
    return None


# ---------------------------------------------------------------- manifest / audit pin

def manifest() -> dict:
    files = {}
    for f in PINNED:
        rel = f.relative_to(P.REPO).as_posix()
        files[rel] = hashlib.sha256(f.read_bytes()).hexdigest() if f.exists() else "MISSING"
    digest = hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()
    return {"digest": digest, "files": files}


def pin_state() -> tuple[bool, str]:
    cur = manifest()
    if not MANIFEST.exists():
        return False, "no MANIFEST.json"
    try:
        saved = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return False, "MANIFEST.json unreadable"
    if saved.get("digest") != cur["digest"]:
        changed = [k for k in cur["files"] if cur["files"][k] != saved.get("files", {}).get(k)]
        return False, "files changed since MANIFEST: " + ", ".join(changed)
    line = re.compile(r"^st-autosend-pin:\s*" + cur["digest"] + r"\s+SHIP\s*$", re.M)
    for a in sorted(AUDITS.glob(PIN_FILES)) if AUDITS.exists() else []:
        if line.search(a.read_text(encoding="utf-8", errors="replace")):
            return True, f"pinned by {a.name}"
    return False, f"no audit in os/forge/audits carries `st-autosend-pin: {cur['digest'][:16]}... SHIP`"


# ---------------------------------------------------------------- after the imports
# The stdlib-only checks and the import fence live above the first repo import (see the block
# under `what code is actually running`). These two need policy, so they come after it.

def _venv_allowed(pin: dict | None) -> set[str]:
    if not pin or _rp(sys.prefix) != os.path.normcase(pin.get("prefix", "")):
        return set()
    return {_rp(os.path.join(sys.prefix, rel)) for rel in (pin.get("files") or {})}


def _loaded_modules() -> list:
    mods = list(sys.modules.values())
    for k, v in list(P._MODS.items()):
        if k.endswith(".family") and isinstance(v, dict):
            mods.extend(v.values())
        else:
            mods.append(v)
    return mods


def origin_problems(mods=None, pinned=None, repo=None, base_prefix=None, allowed=None) -> list[str]:
    """DETECTIVE: every loaded module's origin is accounted for. It runs after the imports, so it is
    blind to code that ran before it (a .pth, a changed stdlib file, a module that already patched
    this function) and can only catch code that does not hide; the import fence and the pre-import
    interpreter checks are the preventive part. RG7-P3-1: a module's own `__file__` is not trusted
    alone; it must agree with `__spec__.origin`, which the import system sets. Code that also
    rewrites or drops its own spec is code built to hide, which this audit cannot see (stated
    residue). Never raises: an error is a problem."""
    try:
        mods = _loaded_modules() if mods is None else list(mods)
        pin = {_rp(p) for p in (PINNED if pinned is None else pinned)}
        repo = _rp(P.REPO if repo is None else repo)
        base = _rp(sys.base_prefix if base_prefix is None else base_prefix)
        base_site = os.path.join(base, "lib", "site-packages")
        base_dlls = os.path.join(base, "dlls")
        ok = _venv_allowed(load_venv_pin()) if allowed is None else {_rp(a) for a in allowed}
        out, seen = [], set()
        for m in mods:
            f = getattr(m, "__file__", None)
            name = getattr(m, "__name__", "?")
            if not f:
                for d in list(getattr(m, "__path__", None) or []):
                    if _under(_rp(d), repo):
                        out.append(f"{name}: a namespace package from the repo ({d})")
                continue
            rf = _rp(f)
            spec = getattr(m, "__spec__", None)
            origin = getattr(spec, "origin", None) if spec is not None else None
            if origin and os.path.isabs(origin) and _rp(origin) != rf:
                out.append(f"{name}: __file__ {f} disagrees with its spec origin {origin}")
            if rf in seen:
                continue
            seen.add(rf)
            if _under(rf, repo):
                if os.path.basename(rf) == "__init__.py":
                    out.append(f"{name}: a package __init__.py from the repo ({f}) shadows a pinned module")
                elif rf not in pin:
                    out.append(f"{name}: repo module {f} is not pinned")
                continue
            if rf in ok:
                continue
            if rf.endswith(".pyd"):
                if not _under(rf, base_dlls):
                    out.append(f"{name}: extension module {f} is outside the interpreter's DLLs and the venv pin")
                continue
            if _under(rf, base) and not _under(rf, base_site):
                continue
            out.append(f"{name}: {f} is outside the interpreter's stdlib and the venv pin")
        return out
    except Exception as exc:  # noqa: BLE001
        return [f"origin audit error: {exc!r}"]


def layout_problems() -> list[str]:
    """PINNED is written out from REPO above the imports; policy must still agree on every folder
    the gates load from, or the pin and the code would be looking at different files."""
    want = {"REPO": REPO, "OUTBOUND": REPO / "bin" / "outbound", "OUTREACH": REPO / "os" / "career" / "outreach",
            "SLOP": REPO / "bin" / "slop", "SEND_DAY": REPO / "bin" / "career",
            "CLAIMS_OK": REPO / "os" / "career" / "outreach" / "confirmed-claims.json"}
    out = []
    for k, v in want.items():
        have = getattr(P, k, None)
        if have is None or _rp(have) != _rp(v):
            out.append(f"policy.{k} is {have}, not {v}: the pin and the gates would read different files")
    return out


def code_problems() -> list[str]:
    """Gates loaded, then the origin audit and the venv check. For preflight and status."""
    return (layout_problems() + P.preload_gates() + origin_problems() + venv_problems()
            + customize_problems())


def click_audit() -> list[str]:
    """Immediately before the CLICKING row. Armed runs only: an unarmed run never reaches a
    click (preflight refuses without ST_AUTOSEND_ALLOW=1), and the suite's fake-session tests
    click unarmed. Re-checks what was imported after preflight."""
    if os.environ.get("ST_AUTOSEND_ALLOW") != "1":
        return []
    return origin_problems() + venv_problems() + customize_problems()


# ---------------------------------------------------------------- preflight

def preflight(L: Ledger, live: bool, now: dt.datetime) -> list[str]:
    b = []
    if not live:
        b.append("--live not passed")
    if os.environ.get("ST_AUTOSEND_ALLOW") != "1":
        b.append("ST_AUTOSEND_ALLOW != 1")
    # RG3-P3-1: without -I, a usercustomize.py in the (loop-writable) user site runs inside the
    # live sender with the arm variable set.
    if live and not sys.flags.isolated:
        b.append("live send must run under python -I")
    if L.killswitch.exists():
        b.append(f"KILLSWITCH present ({L.killswitch})")
    broken = L.verify()
    if broken:
        b.append("ledger chain broken: " + "; ".join(broken[:3]))
    ok, why = pin_state()
    if not ok:
        b.append("audit pin: " + why)
    if not T.websockets_available():           # RG7-P1-2 (c): found, not imported
        b.append("websockets missing (run under browser-use-agent\\.venv python)")
    b += [f"code origin: {x}" for x in code_problems()]      # ultron RG6-P1-2
    free = disk_free_gb()
    if free < MIN_FREE_GB:
        b.append(f"C: has {free:.2f} GB free (< {MIN_FREE_GB} GB): no Chrome on the kenneth-lionel73 profile "
                 "(login-corruption risk, OUTCRY spec)")
    b += pacing_blockers(L, now)
    return b


MIN_FREE_GB = 1.0


def disk_free_gb() -> float:
    try:
        return shutil.disk_usage(str(T.PROFILES.anchor or "C:\\")).free / 1e9
    except OSError:
        return 0.0


def kill_now(L: Ledger) -> list[str]:
    """ultron P1-3: the kill condition is checked on EVERY send path run, not
    only when someone remembers `killcheck`. Any reason writes the KILLSWITCH."""
    reasons = P.kill_reasons(L.sent_ids(), P.outcome_rows(), False, L.bounced())
    if reasons and not L.killswitch.exists():
        L.kill(reasons)
    return reasons


def pacing_blockers(L: Ledger, now: dt.datetime) -> list[str]:
    b = []
    if not P.in_window(now):
        b.append("outside the send window (weekdays 09:00-16:00 ET)")
    if P.cap_left(L.sends_on(P.et_day(now))) <= 0:
        b.append(f"daily cap of {P.DAILY_CAP} reached")
    last = L.last_click()
    if last and now < last + dt.timedelta(minutes=P.MIN_GAP_MIN):
        b.append(f"last send {last.isoformat()} is under {P.MIN_GAP_MIN} min ago")
    slot = L.next_slot()
    if slot and now < slot:
        b.append(f"next slot opens {P.to_eastern(slot).strftime('%H:%M')} ET")
    pause = L.paused_until()
    if pause and now < pause[0]:
        b.append(f"lane paused until {P.to_eastern(pause[0]).strftime('%m-%d %H:%M')} ET: {pause[1][:80]}")
    return b


def next_morning(now: dt.datetime) -> dt.datetime:
    """09:00 ET on the next weekday, as UTC. A mailbox-level problem (a bounce
    notice, the 24h sending ceiling) waits a full window, not one tick."""
    et = P.to_eastern(now)
    d = et.date() + dt.timedelta(days=1)
    while d.weekday() >= 5:
        d += dt.timedelta(days=1)
    return dt.datetime.combine(d, P.WINDOW[0], et.tzinfo).astimezone(dt.timezone.utc)


# ---------------------------------------------------------------- commands

def cmd_check(a) -> int:
    now = now_utc()
    q = queue_path(a.queue, now)
    if not q.exists():
        print(f"no queue at {q}")
        return 0
    L = Ledger()
    cp = code_problems()
    print(f"code origin: {'OK' if not cp else str(len(cp)) + ' problem(s): ' + '; '.join(cp[:3])}")
    res = evaluate(load_queue(q), L, P.to_eastern(now).date(), q)
    ok = [m for m, r in res if not r]
    print(f"queue {q.relative_to(P.REPO)}: {len(ok)}/{len(res)} eligible to auto-send")
    if a.summary:
        from collections import Counter
        c = Counter(re.sub(r"[:(].*", "", x).strip()[:70] for _, r in res for x in r)
        for k, n in c.most_common():
            print(f"  {n:3d}  {k}")
        return 0
    for m, r in res:
        print(f"{'ELIGIBLE' if not r else 'manual  '}  {m.get('id')}  ({m.get('kind')})")
        for x in r:
            print(f"            - {x}")
    return 0


def cmd_hooks(a) -> int:
    now = now_utc()
    q = queue_path(a.queue, now)
    res = evaluate(load_queue(q), Ledger(), P.to_eastern(now).date(), q)
    keys =("hook", "shared with", "names nothing specific", "recipient-specific anchor", "personal paragraph")
    bad = 0
    for m, r in res:
        r = [x for x in r if any(k in x for k in keys)]
        bad += bool(r)
        print(f"{'GENERIC' if r else 'personal'}  {m.get('id')}")
        for x in r[:3]:
            print(f"        - {x}")
    print(f"\n{len(res) - bad}/{len(res)} personal paragraphs unique and anchored")
    return 0


def cmd_status(a) -> int:
    now = now_utc()
    L = Ledger()
    day = P.et_day(now)
    print(f"state dir : {L.root}")
    print(f"killswitch: {'PRESENT' if L.killswitch.exists() else 'none'}")
    broken = L.verify()
    print(f"ledger    : {len(L.rows())} rows, chain {'BROKEN: ' + '; '.join(broken[:2]) if broken else 'intact'}")
    print(f"today ET  : {day}, {L.sends_on(day)}/{P.DAILY_CAP} sent")
    print(f"unresolved: {len(L.unresolved_clicking())} CLICKING, "
          f"{len(deferred_writethroughs(L))} deferred write-through(s)")
    ok, why = pin_state()
    print(f"audit pin : {'OK, ' if ok else 'NOT LIVE, '}{why}")
    cp = code_problems()
    print(f"code      : {'OK (gates, module origins, send venv)' if not cp else str(len(cp)) + ' problem(s): ' + '; '.join(cp[:3])}")
    print(f"disk C:   : {disk_free_gb():.2f} GB free (Chrome needs >= {MIN_FREE_GB} GB)")
    pb = pacing_blockers(L, now)
    print(f"pacing    : {'open' if not pb else '; '.join(pb)}")
    return 0


def cmd_digest(a) -> int:
    L = Ledger()
    day = a.day or P.et_day(now_utc())
    text = L.digest(day)
    print(text)
    return 0


def cmd_killcheck(a) -> int:
    L = Ledger()
    reasons = P.kill_reasons(L.sent_ids(), P.outcome_rows(), False, L.bounced())
    if not reasons:
        print(f"kill condition: clear ({len(L.sent_ids())} auto-sends so far)")
        return 0
    if L.killswitch.exists():
        print("kill condition met; KILLSWITCH already present")
    else:
        L.kill(reasons)
        print("KILLED: " + "; ".join(reasons))
    return 2


def cmd_manifest(a) -> int:
    m = manifest()
    if a.write:
        MANIFEST.write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {MANIFEST.relative_to(P.REPO)}")
    print(f"digest {m['digest']}")
    for k, v in m["files"].items():
        print(f"  {v[:16]}  {k}")
    return 0


def cmd_send_next(a) -> int:
    now = now_utc()
    why = live_queue_refusal(a, now)     # RG4-P2-2(e): before the ledger, before anything else
    if why:
        print(f"refused: {why}")
        return 3
    try:
        L = Ledger()
        L.lock()
    except LedgerError as exc:
        print(f"refused: {exc}")
        return 3
    try:
        return asyncio.run(_send_next(a, L, now))
    finally:
        L.unlock()


def sent_control_addresses(L: Ledger) -> list[str]:
    """Addresses Gmail has certainly sent to, for the `in:sent to:` positive
    control: this lane's own SENT rows first, then manual Gmail sends on file."""
    out = [r.get("to", "") for r in L.tx_rows() if r.get("ev") == "SENT" and r.get("to")]
    for o in P.outcome_rows():
        if o.get("mailbox") == "gmail":
            em = (P.contact(str(o.get("id") or "")).get("email") or "").strip()
            if em:
                out.append(em)
    seen, uniq = set(), []
    for a in out:
        if a.lower() not in seen:
            seen.add(a.lower())
            uniq.append(a)
    return uniq[:5]


def deferred_writethroughs(L: Ledger) -> list[dict]:
    """WRITETHROUGH_DEFERRED rows no WRITETHROUGH_DRAINED / _FAILED row has closed (by wt_id)."""
    rows = L.rows()
    done = {r.get("wt_id") for r in rows
            if r.get("ev") in ("WRITETHROUGH_DRAINED", "WRITETHROUGH_FAILED") and r.get("wt_id")}
    return [r for r in rows if r.get("ev") == "WRITETHROUGH_DEFERRED" and r.get("wt_id") and r["wt_id"] not in done]


def drain_deferred(L: Ledger) -> list[str]:
    """RG4-P3-3: run the write-throughs an earlier run deferred because its Chrome would not
    die. Called FIRST on every send-next, before this run starts any Chrome, and only for a
    deferral whose Chrome pid is gone (an unreadable pid counts as alive and keeps waiting).
    Each deferral is closed exactly once, as DRAINED or as a loud FAILED."""
    notes = []
    for r in deferred_writethroughs(L):
        pid = r.get("pid")
        if pid is None or T.pid_alive(int(pid)):
            notes.append(f"{r.get('contact')}: write-through still deferred (Chrome pid {pid} may be alive)")
            continue
        err = record_send(str(r.get("contact") or ""), str(r.get("day") or ""), str(r.get("body") or ""))
        if err:
            L.append("WRITETHROUGH_FAILED", wt_id=r["wt_id"], contact=r.get("contact"), why=err)
            notes.append(f"WARNING: deferred {err}")
        else:
            L.append("WRITETHROUGH_DRAINED", wt_id=r["wt_id"], contact=r.get("contact"))
            notes.append(f"{r.get('contact')}: deferred write-through done")
    return notes


async def _send_next(a, L: Ledger, now: dt.datetime) -> int:
    today = P.to_eastern(now).date()
    day = today.isoformat()
    for note in drain_deferred(L):
        print(note, file=sys.stderr)
    killed = kill_now(L)
    if killed:
        print("KILLED by the decision's kill condition: " + "; ".join(killed))
        return 2
    blockers = preflight(L, a.live, now)
    q = queue_path(a.queue, now)
    if not q.exists():
        print(f"no queue at {q}; nothing to send")
        return 0
    res = evaluate(load_queue(q), L, today, q)
    eligible = [m for m, r in res if not r]
    print(f"queue {q.name}: {len(eligible)}/{len(res)} eligible")
    if not eligible:
        return 0                       # no Chrome is launched without an eligible item (P2-1)
    m = eligible[0]
    if blockers:
        print(f"DRY RUN. would send -> {m['id']} ({m.get('kind')}): {m.get('subject')}")
        for b in blockers:
            print(f"  because: {b}")
        return 0

    def hold(why: str) -> int:
        L.append("HELD", contact=m["id"], day=day, why=why)
        print(f"HELD {m['id']}: {why}")
        return 1

    def pause(why: str, until: dt.datetime) -> int:
        """A mailbox-level problem pauses the LANE, not the contact at the head."""
        L.append("PAUSE", day=day, why=why, until=until.isoformat())
        print(f"PAUSED until {P.to_eastern(until).strftime('%m-%d %H:%M')} ET: {why}")
        return 1

    s = T.Session(headed=a.headed)
    send_id = uuid.uuid4().hex
    # ultron RG2-P2-2: the write-through runs unpinned OUTCRY code, and signed-in
    # Chrome publishes its debug port in DevToolsActivePort. So no write-through
    # runs while the session is alive: queue them here, run them after s.stop().
    pending: list[tuple[str, str, str]] = []
    try:
        s.start()
        who = await s.signed_in_as()
        if who != T.SENDER:
            raise T.Refused(f"profile is signed in as {who or 'nobody'!r}, not {T.SENDER}")
        lim, ndr = await s.limit_state()
        if lim is None or ndr is None:
            return pause("limit/NDR search unreadable", now_utc() + dt.timedelta(minutes=60))
        if lim > 0:
            L.kill([f"{lim} Google sending-limit notice(s) in the last 24h"])
            print("KILLED: Google sending limit seen")
            return 2
        if ndr > 0:
            # ultron P1-3: attribute the bounce to an address this lane sent to,
            # write it as the lane's own fact, then re-run the kill condition.
            for r in L.tx_rows():
                addr = r.get("to") or ""
                if addr and r.get("contact") not in L.bounced():
                    n = await s.count(f'from:mailer-daemon newer_than:1d "{addr.strip().lower()}"')
                    if n:
                        L.append("BOUNCE", contact=r.get("contact"), day=day, to=addr)
            killed = kill_now(L)
            if killed:
                print("KILLED: " + "; ".join(killed))
                return 2
            return pause(f"{ndr} mailer-daemon notice(s) in the last 24h; Kenneth looks first", next_morning(now))
        total = await s.count("in:sent newer_than:1d")
        if total is None:
            return pause("24h Sent count unreadable", now_utc() + dt.timedelta(minutes=60))
        if total >= GLOBAL_SENT_CEILING:
            return pause(f"all Gmail sending in 24h is {total} (ceiling {GLOBAL_SENT_CEILING}, manual included)",
                         next_morning(now))
        await s.positive_control()
        if L.unresolved_clicking():
            subj = {T.norm(x) for x in await s.sent_subjects()}
            if not subj:
                print("cannot read Sent to reconcile an earlier CLICKING row; holding")
                return 1
            for r in L.unresolved_clicking():
                ev = "SENT" if T.norm(r.get("subject", "")) in subj else "UNCONFIRMED"
                L.append(ev, send_id=r["send_id"])
                pending.append((r.get("contact", ""), r.get("day", day), r.get("body", "")))
        heard = await s.ever_heard_from(m["to"])
        if heard is not False:
            return hold(f"{PERMANENT_HOLD}: his conversation" if heard else "reply search inconclusive")
        # ultron P1-2.1: ask the channel, at the effect point, whether Kenneth
        # already wrote to this address (a manual SEND.html send not yet synced).
        await s.sent_positive_control(sent_control_addresses(L))
        already = await s.ever_sent_to(m["to"])
        if already is not False:
            return hold(f"{SENT_HOLD}: no double first touch" if already else "Sent search inconclusive")

        def before_click() -> None:
            t = now_utc()
            if L.killswitch.exists():
                raise T.Refused("KILLSWITCH appeared before the click")
            pb = pacing_blockers(L, t)
            if pb:
                raise T.Refused("pacing closed before the click: " + "; ".join(pb))
            ca = click_audit()                 # ultron RG6-P1-2: again, right before CLICKING
            if ca:
                raise T.Refused("code origin before the click: " + "; ".join(ca[:3]))
            L.append("CLICKING", send_id=send_id, contact=m["id"], to=m["to"], subject=m["subject"],
                     body=m["body"], kind=m.get("kind"), day=P.et_day(t), clicked_at=t.isoformat(),
                     next_slot=P.next_slot(t).isoformat(), sender=T.SENDER)

        try:
            out = await s.send(m["to"], m["subject"], m["body"], before_click)
        except T.Refused as exc:
            L.append("FAILED", contact=m["id"], day=day, why=str(exc))
            print(f"NOT SENT {m['id']}: {exc}")
            return 1
        except Exception as exc:  # noqa: BLE001
            clicked = any(r.get("send_id") == send_id for r in L.tx_rows())
            out = {"status": "clicked" if clicked else "error", "why": repr(exc)}
        if out["status"] != "clicked":
            L.append("FAILED", contact=m["id"], day=day, why=f"{out['status']}: {out.get('why', '')}")
            print(f"NOT SENT {m['id']}: {out.get('why')}")
            return 1
        # A click is a send for every other consumer whether or not Sent can be
        # read back (no double first touch): queue the write-through now, and it
        # runs in `finally`, after Chrome is gone, on every exit path.
        pending.append((m["id"], day, m["body"]))
        await asyncio.sleep(5)
        subj = {T.norm(x) for x in await s.sent_subjects()}
        if not subj:
            print("clicked; Sent unreadable, row stays CLICKING (counts as sent)")
            return 1
        ev = "SENT" if T.norm(m["subject"]) in subj else "UNCONFIRMED"
        L.append(ev, send_id=send_id)
        print(f"{ev}: {m['id']} <{m['to']}>")
        (L.root / f"digest-{P.et_day(now)}.md").write_text(L.digest(P.et_day(now)), encoding="utf-8")
        return 0
    except T.Refused as exc:
        print(f"refused: {exc}")
        return 3
    finally:
        # RG4-P3-3: a write-through never runs beside a Chrome that would not die. Defer it to
        # the next run, which drains it first (drain_deferred), once that process is gone.
        gone = s.stop() is True
        pid = getattr(getattr(s, "proc", None), "pid", None)
        for contact, d, body in pending:
            if not gone:
                L.append("WRITETHROUGH_DEFERRED", wt_id=uuid.uuid4().hex, contact=contact, day=d, body=body,
                         pid=pid, why="Chrome did not exit after taskkill + kill; write-through deferred")
                print(f"WARNING: {contact}: Chrome did not exit; write-through deferred to the next run",
                      file=sys.stderr)
                continue
            err = record_send(contact, d, body)
            if err:
                L.append("WRITETHROUGH_FAILED", contact=contact, why=err)
                print(f"WARNING: {err}", file=sys.stderr)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="S&T Gmail auto-send", allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", allow_abbrev=False)
    c.add_argument("--queue")
    c.add_argument("--summary", action="store_true")
    h = sub.add_parser("hooks", allow_abbrev=False)
    h.add_argument("--queue")
    sub.add_parser("status", allow_abbrev=False)
    d = sub.add_parser("digest", allow_abbrev=False)
    d.add_argument("--day")
    sub.add_parser("killcheck", allow_abbrev=False)
    mf = sub.add_parser("manifest", allow_abbrev=False)
    mf.add_argument("--write", action="store_true")
    s = sub.add_parser("send-next", allow_abbrev=False)
    s.add_argument("--queue")
    s.add_argument("--live", action="store_true")
    s.add_argument("--headed", action="store_true")
    vp = sub.add_parser("venv-pin", allow_abbrev=False)
    vp.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)
    return {"check": cmd_check, "hooks": cmd_hooks, "status": cmd_status, "digest": cmd_digest,
            "killcheck": cmd_killcheck, "manifest": cmd_manifest, "send-next": cmd_send_next,
            "venv-pin": cmd_venv_pin}[a.cmd](a)


def cmd_venv_pin(a) -> int:
    """Print the venv pin for the running interpreter. --write replaces venv-pin.json (run it on
    the send venv only): that moves the MANIFEST digest, so ultron re-pins before any live send."""
    pin = venv_pin_build()
    text = json.dumps(pin, indent=1, sort_keys=True)
    if not getattr(a, "write", False):
        print(text)
        return 0
    tmp = VENV_PIN.with_suffix(".json.tmp")
    tmp.write_text(text + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, VENV_PIN)
    print(f"wrote {VENV_PIN} for {pin['prefix']} (python {pin['python']}); the MANIFEST digest moved")
    return 0


if __name__ == "__main__":
    # The fence went in at the top of this file, before the first repo import (RG7-P1-2 (c)).
    # Real CLI runs only: the suite calls main() in-process and imports unpinned repo modules of
    # its own (spawn -> fleet), so main() never installs it. This call is a no-op re-check.
    install_import_fence()
    raise SystemExit(main(sys.argv[1:]))
