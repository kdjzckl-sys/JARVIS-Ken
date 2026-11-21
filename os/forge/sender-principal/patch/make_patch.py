#!/usr/bin/env python3
"""Build the st-autosend code/data split (the M fix) as patched COPIES, never in place.

    python make_patch.py --base <dir holding the 5 st-autosend files> --out <empty dir>

Reads policy.py, run.py, writethrough.py, transport.py and ledger.py from --base, applies the
anchored edits below, and writes the five patched files plus sender_layout.py into --out.
Every anchor must match EXACTLY ONCE; a moved anchor stops the build and names the edit,
so a rebase after regate 7 is a matter of fixing one anchor, not of guessing.

The shipped st-autosend-code-data-split.patch is `git diff` of --base against --out, taken
on the base whose sha256 values are recorded in that patch's header. To rebuild it on a new
base (os/forge/sender-principal/README.md, "Landing the patch"):

    python make_patch.py --base os/forge/st-autosend --out <scratch>/split
    git diff --no-index os/forge/st-autosend <scratch>/split   (then fix the a/ b/ paths)

This script never writes under the repo unless --out points there. Don't point it there:
os/forge/st-autosend is ANVIL's and is pinned.
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = ("policy.py", "run.py", "writethrough.py", "transport.py", "ledger.py")

POLICY = [
    ("policy: DATA root beside the CODE root",
     'HERE = Path(__file__).resolve().parent\n'
     'REPO = HERE.parents[2]\n'
     'CONTACTS = REPO / "areas" / "network" / "contacts"\n'
     'OUTBOX = REPO / "areas" / "network" / "outbox"\n'
     'SUPPLY = OUTBOX / "send-day" / "supply.json"\n'
     'OUTCOMES = REPO / "areas" / "network" / "learning" / "outcomes.jsonl"\n',
     'HERE = Path(__file__).resolve().parent\n'
     '\n'
     '\n'
     'def _load_layout():\n'
     '    """sender_layout.py by exact path (ultron RG6-P1-2: a pinned name is never searched for)."""\n'
     '    want = HERE / "sender_layout.py"\n'
     '    have = sys.modules.get("sender_layout")\n'
     '    if have is not None and Path(getattr(have, "__file__", "") or ".").resolve() == want.resolve():\n'
     '        return have\n'
     '    spec = importlib.util.spec_from_file_location("sender_layout", str(want))\n'
     '    mod = importlib.util.module_from_spec(spec)\n'
     '    sys.modules["sender_layout"] = mod\n'
     '    try:\n'
     '        spec.loader.exec_module(mod)\n'
     '    except BaseException:\n'
     '        sys.modules.pop("sender_layout", None)\n'
     '        raise\n'
     '    return mod\n'
     '\n'
     '\n'
     '# M fix (os/forge/sender-principal): code and data can live in different places. REPO stays the\n'
     '# CODE root (the repo, or <send root>\\code): every gate, the claims allowlist and the manifest\n'
     '# hang off it. DATA is the repo the outbox queue, contacts and outcomes live in. sender_layout\n'
     '# decides both once, from this file\'s location; JARVIS_DATA_ROOT is read only in send-root mode.\n'
     'SL = _load_layout()\n'
     'REPO = HERE.parents[2]\n'
     'DATA = SL.LAYOUT.data\n'
     'CONTACTS = DATA / "areas" / "network" / "contacts"\n'
     'OUTBOX = DATA / "areas" / "network" / "outbox"\n'
     'SUPPLY = OUTBOX / "send-day" / "supply.json"\n'
     'OUTCOMES = DATA / "areas" / "network" / "learning" / "outcomes.jsonl"\n'),
    ("policy: gate data globals follow the data root",
     '        mod, family = _scoped(dirpath, name, warm, GATE_DEPS.get(key, ()))\n'
     '        _MODS[key] = mod\n',
     '        mod, family = _scoped(dirpath, name, warm, GATE_DEPS.get(key, ()))\n'
     '        SL.rebind_data([mod, *family.values()])   # M fix: a gate\'s data paths follow the data root\n'
     '        _MODS[key] = mod\n'),
]

RUN = [
    ("run: sender_layout handle",
     'import policy as P  # noqa: E402\n',
     'import policy as P  # noqa: E402\n'
     'import sender_layout as SL  # noqa: E402  (policy loaded it by exact path; this reads it back)\n'),
    ("run: pin sender_layout.py",
     '    HERE / "venv-pin.json",\n]\n',
     '    HERE / "venv-pin.json", HERE / "sender_layout.py",\n]\n'),
    ("run: relative queue resolves under DATA",
     '    p = (P.REPO / p) if not p.is_absolute() else p\n',
     '    p = (P.DATA / p) if not p.is_absolute() else p     # M fix: a relative queue is under the data root\n'),
    ("run: send-root pin comes only from <root>\\pin",
     '    line = re.compile(r"^st-autosend-pin:\\s*" + cur["digest"] + r"\\s+SHIP\\s*$", re.M)\n',
     '    if SL.LAYOUT.mode == "send-root":\n'
     '        # M fix: the pin is read ONLY from <send root>\\pin, which only an administrator can write.\n'
     '        # An audit file in the data repo is agent-writable and counts for nothing here.\n'
     '        got, why = SL.read_pin()\n'
     '        if got is None:\n'
     '            return False, why\n'
     '        if got != cur["digest"]:\n'
     '            return False, f"pin file names {got[:16]}..., the code is {cur[\'digest\'][:16]}...: promote again"\n'
     '        return True, why\n'
     '    line = re.compile(r"^st-autosend-pin:\\s*" + cur["digest"] + r"\\s+SHIP\\s*$", re.M)\n'),
    ("run: data fence beside the pinned-import fence",
     '    sys.meta_path.insert(0, fence)\n'
     '    return fence\n',
     '    sys.meta_path.insert(0, fence)\n'
     '    SL.install_data_fence()      # M fix: in send-root mode nothing in the data repo may run\n'
     '    return fence\n'),
    ("run: sender interpreter check in code_problems",
     '    return P.preload_gates() + origin_problems() + venv_problems()\n',
     '    return P.preload_gates() + origin_problems() + venv_problems() + SL.sender_python_problems()\n'),
    ("run: data access check in preflight",
     '    b += [f"code origin: {x}" for x in code_problems()]      # ultron RG6-P1-2\n',
     '    b += [f"code origin: {x}" for x in code_problems()]      # ultron RG6-P1-2\n'
     '    b += [f"data access: {x}" for x in SL.data_access_problems()]   # M fix (send-root mode)\n'),
    ("run: check prints the queue relative to DATA",
     '    print(f"queue {q.relative_to(P.REPO)}: {len(ok)}/{len(res)} eligible to auto-send")\n',
     '    print(f"queue {q.relative_to(P.DATA)}: {len(ok)}/{len(res)} eligible to auto-send")\n'),
    ("run: status degrades when the ledger is not readable",
     'def cmd_status(a) -> int:\n'
     '    now = now_utc()\n'
     '    L = Ledger()\n',
     'def _ledger_readable() -> bool:\n'
     '    """send-root mode as lionelke: the state dir is jarvis-sender\'s, so the ledger can\'t be read."""\n'
     '    try:\n'
     '        os.listdir(SL.LAYOUT.state)\n'
     '        return True\n'
     '    except OSError:\n'
     '        return False\n'
     '\n'
     '\n'
     'def cmd_status(a) -> int:\n'
     '    now = now_utc()\n'
     '    print(f"layout    : {SL.LAYOUT.mode}, code {SL.LAYOUT.code}, data {SL.LAYOUT.data}")\n'
     '    if SL.LAYOUT.mode == "send-root" and not _ledger_readable():\n'
     '        ok, why = pin_state()\n'
     '        print(f"audit pin : {\'OK, \' if ok else \'NOT LIVE, \'}{why}")\n'
     '        print(f"ledger    : not readable as this user; the sender writes {SL.LAYOUT.receipts}\\\\last-run.json")\n'
     '        return 0\n'
     '    L = Ledger()\n'),
    ("run: no manifest --write in the send root",
     '    m = manifest()\n'
     '    if a.write:\n',
     '    m = manifest()\n'
     '    if a.write and SL.LAYOUT.mode == "send-root":\n'
     '        print("refused: the send root\'s code is promoted (promote.ps1), never rewritten in place")\n'
     '        return 3\n'
     '    if a.write:\n'),
    ("run: send-next refuses a wrong interpreter, leaves a last-run receipt",
     '    try:\n'
     '        L = Ledger()\n'
     '        L.lock()\n'
     '    except LedgerError as exc:\n'
     '        print(f"refused: {exc}")\n'
     '        return 3\n'
     '    try:\n'
     '        return asyncio.run(_send_next(a, L, now))\n'
     '    finally:\n'
     '        L.unlock()\n',
     '    bad = SL.sender_python_problems()    # M fix: in send-root mode the wrong interpreter never starts\n'
     '    if bad:\n'
     '        print("refused: " + "; ".join(bad[:3]))\n'
     '        return 3\n'
     '    try:\n'
     '        L = Ledger()\n'
     '        L.lock()\n'
     '    except LedgerError as exc:\n'
     '        print(f"refused: {exc}")\n'
     '        return 3\n'
     '    rc = 1\n'
     '    try:\n'
     '        rc = asyncio.run(_send_next(a, L, now))\n'
     '        return rc\n'
     '    finally:\n'
     '        L.unlock()\n'
     '        last_run_receipt(L, now, rc)\n'
     '\n'
     '\n'
     'def last_run_receipt(L: Ledger, now: dt.datetime, rc: int) -> None:\n'
     '    """M fix: lionelke can\'t read the ledger in send-root mode, so every send-next leaves a\n'
     '    summary in receipts/last-run.json under the send root (no recipients, no text). No-op in\n'
     '    repo mode."""\n'
     '    if SL.LAYOUT.mode != "send-root":\n'
     '        return\n'
     '    day = P.et_day(now)\n'
     '    try:\n'
     '        ok, why = pin_state()\n'
     '        snap = {"at": now.isoformat(), "rc": rc, "day": day, "sent_today": L.sends_on(day),\n'
     '                "cap": P.DAILY_CAP, "killswitch": L.killswitch.exists(), "chain_ok": not L.verify(),\n'
     '                "pin_ok": ok, "pin": why[:160]}\n'
     '    except Exception as exc:  # noqa: BLE001\n'
     '        snap = {"at": now.isoformat(), "rc": rc, "day": day, "error": repr(exc)[:200]}\n'
     '    err = SL.write_receipt("last-run.json", json.dumps(snap, sort_keys=True) + "\\n")\n'
     '    if err:\n'
     '        print(f"WARNING: {err}", file=sys.stderr)\n'),
    ("run: digest receipt after a send",
     '        (L.root / f"digest-{P.et_day(now)}.md").write_text(L.digest(P.et_day(now)), encoding="utf-8")\n',
     '        (L.root / f"digest-{P.et_day(now)}.md").write_text(L.digest(P.et_day(now)), encoding="utf-8")\n'
     '        err = SL.write_receipt(f"digest-{P.et_day(now)}.md", L.digest(P.et_day(now)))  # M fix: the brief reads it\n'
     '        if err:\n'
     '            print(f"WARNING: {err}", file=sys.stderr)\n'),
]

WRITETHROUGH = [
    ("writethrough: layout by exact path",
     'NETWORK = REPO / "bin" / "network"\n',
     'NETWORK = REPO / "bin" / "network"\n'
     '\n'
     '\n'
     'def _load_layout():\n'
     '    """sender_layout.py by exact path. A bad send-root layout exits here (SystemExit), before\n'
     '    anything is written."""\n'
     '    import importlib.util  # noqa: PLC0415\n'
     '    spec = importlib.util.spec_from_file_location("sender_layout", str(HERE / "sender_layout.py"))\n'
     '    mod = importlib.util.module_from_spec(spec)\n'
     '    sys.modules["sender_layout"] = mod\n'
     '    spec.loader.exec_module(mod)\n'
     '    return mod\n'
     '\n'
     '\n'
     'SL = _load_layout()   # M fix (os/forge/sender-principal)\n'),
    ("writethrough: fence + rebind around mark_sent",
     'def load_mark_sent():\n'
     '    sys.path.insert(0, str(NETWORK))\n'
     '    import mark_sent  # noqa: PLC0415\n'
     '    return mark_sent\n',
     'def load_mark_sent():\n'
     '    SL.install_data_fence()       # M fix: nothing in the data repo may run in this child\n'
     '    sys.path.insert(0, str(NETWORK))\n'
     '    import mark_sent  # noqa: PLC0415\n'
     '    SL.rebind_data([mark_sent])   # M fix: CONTACTS / LEARNING / OUTCOMES follow the data root\n'
     '    return mark_sent\n'),
    ("writethrough: contacts under DATA",
     '        rc, msg = apply(argv[0], argv[1], body, REPO / "areas" / "network" / "contacts")\n',
     '        rc, msg = apply(argv[0], argv[1], body, SL.LAYOUT.data / "areas" / "network" / "contacts")\n'),
]

TRANSPORT = [
    ("transport: Chrome profiles from the layout",
     'PROFILES = Path(r"C:\\Users\\lionelke\\browser-use-agent\\profiles")\n',
     'import sender_layout as SL  # noqa: E402  M fix: policy loads it by exact path first\n'
     'PROFILES = SL.LAYOUT.profiles  # repo: C:\\Users\\lionelke\\browser-use-agent\\profiles; send root: <root>\\chrome\n'),
]

LEDGER = [
    ("ledger: state dir from the layout",
     'LIVE_DIR = Path(os.environ.get("LOCALAPPDATA") or (Path.home() / "AppData" / "Local")) / "jarvis" / "st-autosend"\n',
     'import sender_layout as SL  # noqa: E402  M fix (os/forge/sender-principal)\n'
     '# repo mode: %LOCALAPPDATA%\\jarvis\\st-autosend, unchanged. send-root mode: <root>\\state, which\n'
     '# sender_layout derives from this file\'s LOCATION, so there is still no environment override.\n'
     'LIVE_DIR = SL.LAYOUT.state\n'),
]

EDITS = {"policy.py": POLICY, "run.py": RUN, "writethrough.py": WRITETHROUGH,
         "transport.py": TRANSPORT, "ledger.py": LEDGER}


def apply_edits(name: str, text: str) -> str:
    for label, old, new in EDITS[name]:
        n = text.count(old)
        if n != 1:
            raise SystemExit(f"{name}: anchor for '{label}' found {n} times (want 1); rebase this edit")
        text = text.replace(old, new, 1)
    return text


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", required=True, help="directory holding the five st-autosend files")
    ap.add_argument("--out", required=True, help="empty output directory (created if missing)")
    a = ap.parse_args(argv)
    base, out = Path(a.base).resolve(), Path(a.out).resolve()
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"--out {out} is not empty")
    out.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        raw = (base / name).read_bytes()
        text = raw.decode("utf-8")
        patched = apply_edits(name, text.replace("\r\n", "\n"))
        (out / name).write_bytes(patched.encode("utf-8"))
        print(f"{hashlib.sha256(raw).hexdigest()}  base {name}")
    shutil.copyfile(HERE / "sender_layout.py", out / "sender_layout.py")
    print(f"wrote {len(FILES)} patched files + sender_layout.py to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
