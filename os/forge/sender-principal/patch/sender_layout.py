#!/usr/bin/env python3
"""Where the S&T send lane's code, data, pin, ledger and Chrome profile live.

The M fix (os/forge/sender-principal/README.md): the SEND lane runs as a separate
standard Windows user (jarvis-sender) from a send root that agents cannot write:

    <root>\\code\\      the promoted copy of PINNED (promote.ps1). Administrators own it.
    <root>\\pin\\       st-autosend-pin.txt: the one pin line Kenneth promoted.
    <root>\\state\\     the ledger. jarvis-sender only.
    <root>\\chrome\\    the sender's Chrome profiles. jarvis-sender only; cookies DPAPI-bound to it.
    <root>\\receipts\\  digest + last-run, written by the sender, readable by lionelke.
    <root>\\python\\    the sender's own interpreter. Administrators own it.

Two layouts, chosen ONCE at import from where this file sits. An environment variable never
chooses the layout (ultron 10-22 P2-1: an env override let the command channel skip its anchor):

  repo       this file is in the JARVIS repo. code root == data root == the repo. The pin
             comes from os/forge/audits, the ledger from %LOCALAPPDATA%, the Chrome profiles
             from browser-use-agent. Exactly the behaviour before the M fix.
  send-root  this file is <root>\\code\\os\\forge\\st-autosend\\sender_layout.py and
             <root>\\pin exists. Code loads from <root>\\code. DATA (outbox queue, contacts,
             outcomes) is read and written in the repo named by JARVIS_DATA_ROOT. That
             variable is required, read once, and refused if it overlaps the send root.

The repo copy can never enter send-root mode: its code root is named JARVIS, not `code`.
A copy an agent makes elsewhere under a folder named `code` is the agent's own code, which
it could already edit; it gains no session, because the only signed-in sender profile is in
<root>\\chrome, which lionelke cannot read.

Pure apart from the module-level LAYOUT and a few read-only file checks. resolve() is the
whole decision and is unit-tested with temp dirs (os/forge/sender-principal/test_sender_principal.py).
"""
from __future__ import annotations

import importlib.machinery  # before any fence exists: an import INSIDE find_spec would re-enter it
import json
import os
import re
import sys
from pathlib import Path, PurePath
from typing import Mapping, NamedTuple

DATA_ENV = "JARVIS_DATA_ROOT"
PIN_NAME = "st-autosend-pin.txt"
REPO_PROFILES = Path(r"C:\Users\lionelke\browser-use-agent\profiles")
PIN_RE = re.compile(r"\Ast-autosend-pin: ([0-9a-f]{64}) SHIP\r?\n?\Z")

# Module globals in PINNED files that hold the repo root and are used ONLY for data paths.
# rebind_data() re-points them at the data root. Keyed by the file's path under the code root.
# os/career/outreach/score.py: REPO builds OUTBOX, CONTACTS and, at call time,
# os/career/small-firm-2027/research/firms-ranked.json (_small_firm_ids). Nothing else.
# test_sender_principal.ScoreRepoIsDataOnly fails if score.py starts using REPO for code.
REPO_IS_DATA = {"os/career/outreach/score.py": ("REPO",)}


class LayoutError(Exception):
    """The layout is unsafe or incomplete. Callers refuse to run."""


class Layout(NamedTuple):
    """Immutable. A NamedTuple, not a dataclass: it loads by exact path without first being
    registered in sys.modules (a dataclass with string annotations needs that lookup)."""
    mode: str                 # "repo" or "send-root"
    code: Path                # where the pinned code lives (the repo, or <root>\code)
    data: Path                # where the outbox, contacts and outcomes live (the repo)
    root: Path | None         # the send root, send-root mode only
    pin_file: Path | None     # <root>\pin\st-autosend-pin.txt, send-root mode only
    audits: Path | None       # os/forge/audits, repo mode only
    state: Path               # the ledger directory
    profiles: Path            # the Chrome profiles directory
    receipts: Path | None     # <root>\receipts, send-root mode only


def _nc(p) -> str:
    return os.path.normcase(os.path.abspath(str(p)))


def _inside(child: str, parent: str) -> bool:
    return child.startswith(parent.rstrip("\\/") + os.sep)


def repo_state(env: Mapping[str, str]) -> Path:
    """The repo-mode ledger directory: ledger.py's LIVE_DIR before the M fix, unchanged."""
    return Path(env.get("LOCALAPPDATA") or (Path.home() / "AppData" / "Local")) / "jarvis" / "st-autosend"


def check_data_root(raw: str, root: Path) -> Path:
    """JARVIS_DATA_ROOT in send-root mode: absolute, local, an existing JARVIS repo, and
    disjoint from the send root (neither inside the other)."""
    if not raw:
        raise LayoutError(f"send-root mode needs {DATA_ENV} (the JARVIS repo whose outbox, contacts "
                          "and outcomes the lane reads and writes)")
    if raw.startswith(("\\\\", "//")):
        raise LayoutError(f"{DATA_ENV}={raw!r}: UNC and device paths are refused")
    p = Path(raw)
    if not p.is_absolute() or not p.drive:
        raise LayoutError(f"{DATA_ENV}={raw!r} must be an absolute path with a drive letter")
    try:
        d = p.resolve(strict=True)
    except OSError as exc:
        raise LayoutError(f"{DATA_ENV}={raw!r} does not resolve: {exc!r}") from exc
    nd, nr = _nc(d), _nc(root.resolve())
    if nd == nr or _inside(nd, nr):
        raise LayoutError(f"{DATA_ENV}={raw!r} points inside the send root {root}: data must live in the repo")
    if _inside(nr, nd):
        raise LayoutError(f"the send root {root} is inside {DATA_ENV}={raw!r}: the roots must be disjoint")
    if not (d / "areas" / "network" / "outbox").is_dir():
        raise LayoutError(f"{DATA_ENV}={raw!r} has no areas\\network\\outbox: not a JARVIS repo")
    return d


def resolve(here: Path, env: Mapping[str, str]) -> Layout:
    """The layout for code whose st-autosend directory is `here` (already resolved)."""
    here = Path(here)
    code = here.parents[2]
    raw = (env.get(DATA_ENV) or "").strip()
    is_send_root = code.name.lower() == "code" and (code.parent / "pin").is_dir()
    if not is_send_root:
        if raw:
            try:
                same = _nc(Path(raw).resolve()) == _nc(code)
            except OSError:
                same = False
            if not same:
                raise LayoutError(f"{DATA_ENV} is set ({raw!r}) but this copy runs from the repo "
                                  f"({code}); unset it, or run the promoted copy in the send root")
        return Layout("repo", code, code, None, None, code / "os" / "forge" / "audits",
                      repo_state(env), REPO_PROFILES, None)
    root = code.parent
    if not (root / "state").is_dir():
        raise LayoutError(f"send root {root} has no state\\ directory (setup-sender.ps1 -Step Root)")
    data = check_data_root(raw, root)
    return Layout("send-root", code, data, root, root / "pin" / PIN_NAME, None,
                  root / "state", root / "chrome", root / "receipts")


try:
    LAYOUT = resolve(Path(__file__).resolve().parent, os.environ)
except LayoutError as _exc:
    raise SystemExit(f"st-autosend layout refused: {_exc}") from None


# ---------------------------------------------------------------- the pin (send-root mode)

def read_pin(layout: Layout = LAYOUT) -> tuple[str | None, str]:
    """(digest, why). The pin file must hold EXACTLY `st-autosend-pin: <64 hex> SHIP` and at
    most one trailing newline. A word in prose never counts (ANVIL memory 10-27)."""
    if layout.pin_file is None:
        return None, "no pin file in repo mode"
    try:
        text = layout.pin_file.read_bytes().decode("ascii")
    except FileNotFoundError:
        return None, f"no pin file at {layout.pin_file} (promote.ps1 writes it)"
    except Exception as exc:  # noqa: BLE001
        return None, f"pin file unreadable ({layout.pin_file}): {exc!r}"
    m = PIN_RE.match(text)
    if not m:
        return None, f"pin file {layout.pin_file} is not exactly one `st-autosend-pin: <digest> SHIP` line"
    return m.group(1), f"pinned by {layout.pin_file}"


# ---------------------------------------------------------------- data paths in pinned gates

def _under_areas(val, code_areas: str) -> str | None:
    """The path below <code>\\areas that `val` names, or None."""
    if isinstance(val, PurePath):
        s = str(val)
    elif isinstance(val, str) and re.match(r"\A[A-Za-z]:[\\/]", val):
        s = val
    else:
        return None
    n = _nc(s)
    if n == code_areas:
        return ""
    if _inside(n, code_areas):
        return os.path.abspath(s)[len(code_areas.rstrip("\\/")) + 1:]
    return None


def rebind_data(mods, layout: Layout = LAYOUT) -> list[str]:
    """Point every module-level data path of the loaded gate modules at the data root.

    In send-root mode a gate loaded from <root>\\code derives its repo root from its own file,
    so `REPO / "areas" / ...` would name a folder that does not exist. Two rules:
      1. any top-level str/Path global under <code>\\areas moves to <data>\\areas (same tail);
      2. the globals in REPO_IS_DATA that equal the code root move to the data root.
    Never touches anything else: REPO in mark_sent and ROOT in send_day still name the code
    root, so their lazy imports and CLAIMS_OK stay inside the admin-owned copy.
    Returns the "module.NAME" list it changed. A no-op in repo mode."""
    if _nc(layout.code) == _nc(layout.data):
        return []
    code_n = _nc(layout.code)
    code_areas = _nc(layout.code / "areas")
    changed, seen = [], set()
    for mod in mods:
        if mod is None or id(mod) in seen:
            continue
        seen.add(id(mod))
        f = getattr(mod, "__file__", None)
        if not f or not _inside(_nc(f), code_n):
            continue
        rel = os.path.relpath(os.path.abspath(f), str(layout.code)).replace("\\", "/").lower()
        name = getattr(mod, "__name__", "?")
        for g in REPO_IS_DATA.get(rel, ()):
            v = getattr(mod, g, None)
            if isinstance(v, (str, PurePath)) and _nc(v) == code_n:
                setattr(mod, g, str(layout.data) if isinstance(v, str) else Path(layout.data))
                changed.append(f"{name}.{g}")
        for g, v in list(vars(mod).items()):
            if g.startswith("__"):
                continue
            tail = _under_areas(v, code_areas)
            if tail is None:
                continue
            new = layout.data / "areas" / tail if tail else layout.data / "areas"
            setattr(mod, g, str(new) if isinstance(v, str) else Path(new))
            changed.append(f"{name}.{g}")
    return changed


class DataImportFence:
    """meta_path finder: a by-name import that would resolve into the DATA root (the
    agent-writable repo) is refused before it executes. In send-root mode nothing in the repo
    is code this process may run; the gates load from <root>\\code."""

    def __init__(self, root):
        self.root = _nc(root)
        self._busy = False

    def find_spec(self, fullname, path=None, target=None):
        # importlib.machinery is imported at module top. An import statement here would go
        # back through sys.meta_path into this method (measured: RecursionError in the
        # write-through child, where nothing else had loaded importlib.machinery yet).
        # A re-entry is refused, not waved through.
        if self._busy:
            raise ImportError(f"st-autosend: re-entrant import of {fullname!r} during the data-fence check")
        self._busy = True
        try:
            spec = importlib.machinery.PathFinder.find_spec(fullname, path)
        finally:
            self._busy = False
        if spec is None:
            return None
        locs = []
        if spec.origin and spec.origin not in ("built-in", "frozen"):
            locs.append(spec.origin)
        locs += list(spec.submodule_search_locations or [])
        for loc in locs:
            if _nc(loc) == self.root or _inside(_nc(loc), self.root):
                raise ImportError(f"st-autosend: refused to import {fullname!r} from the data repo ({loc})")
        return None


def install_data_fence(layout: Layout = LAYOUT) -> DataImportFence | None:
    """Insert the data fence once (send-root mode only)."""
    if _nc(layout.code) == _nc(layout.data):
        return None
    for f in sys.meta_path:
        if isinstance(f, DataImportFence):
            return f
    fence = DataImportFence(layout.data)
    sys.meta_path.insert(0, fence)
    return fence


# ---------------------------------------------------------------- the sender's interpreter

def pth_problems(site_dirs, allow=()) -> list[str]:
    """A .pth in a site dir runs code at interpreter start (under -I too, ultron RG6 Task 4).
    Anything not on the allowlist is a refusal."""
    ok = {a.lower() for a in allow}
    out = []
    for d in site_dirs:
        p = Path(d)
        if not p.is_dir():
            continue
        for f in sorted(p.glob("*.pth")):
            if f.name.lower() not in ok:
                out.append(f".pth outside the allowlist in {p}: {f.name}")
    return out


def sender_python_problems(layout: Layout = LAYOUT, flags=None, prefix=None, version=None,
                           allow_pth=()) -> list[str]:
    """Send-root mode: the send process runs the sender's own interpreter (<root>\\python, which
    Administrators own), isolated (-I: no user site, no PYTHON* variables, no script dir), with
    site switched off by python3XX._pth (so no .pth file can run at all), no .pth outside the
    allowlist in its site-packages, no site/user customize module, and no bytecode under its
    prefix (setup copies none; the ACL lets nobody but an administrator write one).
    Never raises: an error is a problem. [] in repo mode."""
    if layout.mode != "send-root":
        return []
    try:
        flags = sys.flags if flags is None else flags
        prefix = Path(sys.prefix if prefix is None else prefix)
        version = sys.version_info if version is None else version
        want = layout.root / "python"
        out = []
        if _nc(os.path.realpath(str(prefix))) != _nc(os.path.realpath(str(want))):
            out.append(f"not the sender's interpreter: sys.prefix is {prefix}, want {want}")
        if not getattr(flags, "isolated", 0):
            out.append("the send process must start with python -I")
        if not getattr(flags, "no_user_site", 0):
            out.append("user site-packages is enabled")
        if not getattr(flags, "ignore_environment", 0):
            out.append("PYTHON* environment variables are honoured (no -I/-E)")
        if not getattr(flags, "no_site", 0):
            out.append("site is imported: python%d%d._pth is missing or holds an import line" % (version[0], version[1]))
        pth = prefix / ("python%d%d._pth" % (version[0], version[1]))
        if not pth.is_file():
            out.append(f"{pth.name} missing under {prefix}")
        else:
            for line in pth.read_text(encoding="ascii", errors="replace").splitlines():
                s = line.strip()
                if not s or s.startswith("#"):
                    continue
                if s.lower().startswith("import"):
                    out.append(f"{pth.name} holds an import line: {s!r}")
                    continue
                tgt = _nc(prefix / s)
                if tgt != _nc(prefix) and not _inside(tgt, _nc(prefix)):
                    out.append(f"{pth.name} puts a path outside the interpreter on sys.path: {s!r}")
        out += pth_problems([prefix / "Lib" / "site-packages"], allow_pth)
        for dirpath, dirnames, filenames in os.walk(str(prefix)):
            if "__pycache__" in dirnames:
                out.append(f"bytecode directory under the sender interpreter: {Path(dirpath) / '__pycache__'}")
                dirnames.remove("__pycache__")
            for fn in filenames:
                if fn.lower() in ("sitecustomize.py", "usercustomize.py"):
                    out.append(f"startup hook file under the sender interpreter: {Path(dirpath) / fn}")
        return out
    except Exception as exc:  # noqa: BLE001
        return [f"sender interpreter check error: {exc!r}"]


# ---------------------------------------------------------------- data access (send-root mode)

def data_access_problems(layout: Layout = LAYOUT) -> list[str]:
    """Send-root mode: jarvis-sender can read the outbox and contacts, read and append to
    outcomes.jsonl, and read the outreach scorer's small-firm list. setup-sender.ps1 -Step
    RepoGrants grants exactly these; a file replaced by rename loses its ACE, and this check
    turns that into a refusal instead of a silent gap. [] in repo mode."""
    if layout.mode != "send-root":
        return []
    d = layout.data / "areas" / "network"
    out = []
    for p in (d / "outbox", d / "contacts"):
        try:
            os.listdir(p)
        except OSError as exc:
            out.append(f"cannot list {p}: {exc!r}")
    oc = d / "learning" / "outcomes.jsonl"
    if oc.exists():
        try:
            with open(oc, "rb") as fh:
                fh.read(1)
            with open(oc, "ab"):
                pass
        except OSError as exc:
            out.append(f"cannot read and append {oc}: {exc!r}")
    fr = layout.data / "os" / "career" / "small-firm-2027" / "research" / "firms-ranked.json"
    if fr.exists():
        try:
            fr.read_bytes()
        except OSError as exc:
            out.append(f"cannot read {fr} (the outreach scorer would silently skip it): {exc!r}")
    return out


# ---------------------------------------------------------------- receipts (send-root mode)

def write_receipt(name: str, text: str, layout: Layout = LAYOUT) -> str | None:
    """Write <root>\\receipts\\<name> (lionelke can read it; the ledger it summarises it can't).
    Best effort: returns an error string, never raises. No-op in repo mode."""
    if layout.receipts is None:
        return None
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,80}", name or ""):
        return f"bad receipt name {name!r}"
    try:
        layout.receipts.mkdir(parents=True, exist_ok=True)
        tmp = layout.receipts / (name + ".tmp")
        tmp.write_text(text, encoding="utf-8")
        os.replace(tmp, layout.receipts / name)
        return None
    except Exception as exc:  # noqa: BLE001
        return f"receipt {name} not written: {exc!r}"


def describe(layout: Layout = LAYOUT) -> str:
    return json.dumps({"mode": layout.mode, "code": str(layout.code), "data": str(layout.data),
                       "root": str(layout.root) if layout.root else None}, sort_keys=True)
