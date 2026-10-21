"""Install the command channel's bus `escalate` hook into jarvis-voice. Dry-run by default.

Derived from os/forge/teams-front-door/apply.py (same checks, same refusals).

    python apply.py              # dry-run: verify hashes, match every hunk, print the diff
    python apply.py --apply      # do it (backups + atomic replace per file)
    python apply.py --freeze     # (builder only) rewrite MANIFEST.sha256 from the staged files

What it does, in order, and it stops at the first refusal:

  1. Verifies MANIFEST.sha256 against every pinned file (all of src/, the ping
     policy, patches/*). Any drift, any missing entry, or a missing manifest:
     refuse. Ultron's audit pins the manifest's own sha256, so "the hashes
     match" means "this is the build that was audited".
  2. src/command_channel/ping.py is copied byte-for-byte to
     jarvis_voice/cc_ping.py, so the installed sha256 equals the audited one.
     If the file is already there: identical -> skipped, different -> refuse.
  3. Each patch target is read as BYTES first: BOM and line-ending style are
     detected and kept. Mixed line endings: refuse (no safe way to preserve).
     Every hunk's FIND text must occur exactly once (0 or 2+ -> refuse) and its
     REPLACE text zero times. If every hunk of a file is already present the
     file is reported as already applied and skipped; a partial state refuses.
  4. Patched Python is compiled (syntax check) before anything is written.
  5. --apply only: originals are copied to <name>.pre-command-channel.bak,
     then each file is written to a temp file in the same folder and swapped in
     with os.replace.

It never touches config.yaml, .env, or anything outside its two targets
(jarvis_voice/cc_ping.py new, jarvis_voice/agent_bus.py patched). The running
JarvisVoice process only picks the hook up after a restart.
Exit codes: 0 ok, 1 refused, 2 usage error.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import os
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]                      # command-channel -> forge -> os -> JARVIS
DEFAULT_TARGET = REPO / "jarvis-voice"
MANIFEST = HERE / "MANIFEST.sha256"
BACKUP_SUFFIX = ".pre-command-channel.bak"

NEW_FILES: Dict[str, str] = {
    "src/command_channel/ping.py": "jarvis_voice/cc_ping.py",
}
PATCHES: Dict[str, str] = {
    "patches/agent_bus.py.hunks": "jarvis_voice/agent_bus.py",
}
# Pinned but not installed: the rest of the build ultron audits, so a drift in
# any of it also refuses an install.
PINNED_ONLY = [
    "cc.py",
    "config/ping_policy.json",
    "src/command_channel/__init__.py",
    "src/command_channel/common.py",
    "src/command_channel/approvals.py",
    "src/command_channel/ledger.py",
    "src/command_channel/importers.py",
    "src/command_channel/lanes.py",
    "src/command_channel/brief.py",
    "src/command_channel/cli.py",
    "src/command_channel/stepup.py",
    "src/command_channel/autoreply_context.py",
    "install_brief_task.py",
]
STAGED = list(NEW_FILES) + list(PATCHES) + PINNED_ONLY

_BOM = b"\xef\xbb\xbf"


class Refuse(Exception):
    pass


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# ---------------------------------------------------------------------------
# Manifest
# ---------------------------------------------------------------------------


def freeze() -> None:
    lines = [f"{sha256(HERE / rel)}  {rel}\n" for rel in STAGED]
    tmp = MANIFEST.with_suffix(".tmp")
    tmp.write_bytes("".join(lines).encode("ascii"))
    os.replace(tmp, MANIFEST)
    print(f"wrote {MANIFEST.name} ({len(lines)} entries)")
    for line in lines:
        print("  " + line.rstrip())
    print(f"MANIFEST.sha256 itself: {sha256(MANIFEST)}  <- the hash the audit pins")


def verify_manifest() -> None:
    if not MANIFEST.is_file():
        raise Refuse("MANIFEST.sha256 is missing; nothing to verify against")
    pinned: Dict[str, str] = {}
    for n, raw in enumerate(MANIFEST.read_text(encoding="ascii").splitlines(), 1):
        if not raw.strip():
            continue
        parts = raw.split("  ", 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            raise Refuse(f"MANIFEST.sha256 line {n} is malformed")
        pinned[parts[1].strip()] = parts[0].lower()
    for rel in STAGED:
        if rel not in pinned:
            raise Refuse(f"{rel} is not in MANIFEST.sha256")
        actual = sha256(HERE / rel)
        if actual != pinned[rel]:
            raise Refuse(f"{rel} has drifted from the audited build "
                         f"(manifest {pinned[rel][:12]}, file {actual[:12]})")
    print(f"manifest ok: {len(STAGED)} staged files match "
          f"(MANIFEST.sha256 = {sha256(MANIFEST)})")


# ---------------------------------------------------------------------------
# Hunks
# ---------------------------------------------------------------------------


@dataclass
class Hunk:
    find: str
    replace: str
    line: int


def parse_hunks(path: Path) -> List[Hunk]:
    """@@@ FIND / @@@ REPLACE / @@@ END blocks. Text outside blocks is ignored."""
    text = path.read_bytes().decode("utf-8").replace("\r\n", "\n")
    hunks: List[Hunk] = []
    state, find, rep, start = "out", [], [], 0
    for n, line in enumerate(text.split("\n"), 1):
        if line == "@@@ FIND":
            if state != "out":
                raise Refuse(f"{path.name}:{n}: FIND inside a hunk")
            state, find, rep, start = "find", [], [], n
        elif line == "@@@ REPLACE":
            if state != "find":
                raise Refuse(f"{path.name}:{n}: REPLACE without FIND")
            state = "replace"
        elif line == "@@@ END":
            if state != "replace":
                raise Refuse(f"{path.name}:{n}: END without REPLACE")
            if not find:
                raise Refuse(f"{path.name}:{start}: empty FIND")
            hunks.append(Hunk("".join(x + "\n" for x in find),
                              "".join(x + "\n" for x in rep), start))
            state = "out"
        elif state == "find":
            find.append(line)
        elif state == "replace":
            rep.append(line)
    if state != "out":
        raise Refuse(f"{path.name}: unterminated hunk starting line {start}")
    if not hunks:
        raise Refuse(f"{path.name}: no hunks")
    return hunks


@dataclass
class Plan:
    target: Path
    old_bytes: Optional[bytes]
    new_bytes: bytes
    note: str


def read_target(path: Path) -> Tuple[bool, str, str]:
    """-> (has_bom, eol, text with the target's own line endings)."""
    raw = path.read_bytes()
    bom = raw.startswith(_BOM)
    body = raw[len(_BOM):] if bom else raw
    try:
        text = body.decode("utf-8")
    except UnicodeDecodeError as e:
        raise Refuse(f"{path} is not UTF-8 ({e})") from None
    crlf = text.count("\r\n")
    lf = text.count("\n") - crlf
    if crlf and lf:
        raise Refuse(f"{path} has mixed line endings ({crlf} CRLF, {lf} LF); refusing to guess")
    return bom, ("\r\n" if crlf else "\n"), text


def plan_patch(staged_rel: str, target: Path) -> Optional[Plan]:
    if not target.is_file():
        raise Refuse(f"patch target missing: {target}")
    bom, eol, text = read_target(target)
    hunks = parse_hunks(HERE / staged_rel)
    conv = [(h.find.replace("\n", eol), h.replace.replace("\n", eol), h.line) for h in hunks]

    present = [text.count(rep) for _, rep, _ in conv]
    if all(p == 1 for p in present):
        print(f"  {target.name}: already applied ({len(conv)} hunks present), skipping")
        return None
    if any(present):
        bad = [f"hunk@{ln}" for (_, _, ln), p in zip(conv, present) if p]
        raise Refuse(f"{target.name}: partially applied ({', '.join(bad)} already present); "
                     f"restore from {target.name}{BACKUP_SUFFIX} or fix by hand")

    new = text
    for find, rep, ln in conv:
        n = new.count(find)
        if n != 1:
            raise Refuse(f"{target.name}: hunk at {staged_rel}:{ln} FIND matched {n} times "
                         f"(need exactly 1); the target has changed since the patch was cut")
        new = new.replace(find, rep, 1)
        print(f"  {target.name}: hunk@{ln} matched once")

    if target.suffix == ".py":
        try:
            compile(new, str(target), "exec")
        except SyntaxError as e:
            raise Refuse(f"{target.name}: patched file does not compile: {e}") from None

    new_bytes = (_BOM if bom else b"") + new.encode("utf-8")
    old_bytes = target.read_bytes()
    note = f"{'BOM' if bom else 'no BOM'}, {'CRLF' if eol == chr(13) + chr(10) else 'LF'} kept"
    return Plan(target, old_bytes, new_bytes, note)


def plan_new_file(staged_rel: str, target: Path) -> Optional[Plan]:
    src = (HERE / staged_rel).read_bytes()
    if not target.parent.is_dir():
        raise Refuse(f"target folder missing: {target.parent}")
    if target.exists():
        # EOL-insensitive: jarvis-voice/ has no .gitattributes and autocrlf=true,
        # so a checkout turns an installed LF file into CRLF without changing it.
        if target.read_bytes().replace(b"\r\n", b"\n") == src.replace(b"\r\n", b"\n"):
            print(f"  {target.name}: already installed, identical, skipping")
            return None
        raise Refuse(f"{target} exists and differs from the staged build; "
                     f"move it aside if you mean to replace it")
    try:
        compile(src.decode("utf-8"), str(target), "exec")
    except SyntaxError as e:
        raise Refuse(f"{staged_rel} does not compile: {e}") from None
    return Plan(target, None, src, f"new file, sha256 {hashlib.sha256(src).hexdigest()[:12]}")


# ---------------------------------------------------------------------------
# Write
# ---------------------------------------------------------------------------


def atomic_write(path: Path, data: bytes) -> None:
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def show_diff(plan: Plan) -> None:
    old = (plan.old_bytes or b"").decode("utf-8-sig").replace("\r\n", "\n").splitlines(True)
    new = plan.new_bytes.decode("utf-8-sig").replace("\r\n", "\n").splitlines(True)
    if plan.old_bytes is None:
        print(f"--- (new) {plan.target}  [{len(new)} lines]")
        return
    sys.stdout.writelines(difflib.unified_diff(old, new, str(plan.target), str(plan.target) + " (patched)", n=2))


def main(argv: Optional[List[str]] = None) -> int:
    # The diff carries the targets' non-ASCII (box-drawing comments in
    # config.example.yaml). A PS 5.1 / cmd console is cp1252, and printing it
    # there raised UnicodeEncodeError mid dry-run (found by ANVIL 2026-10-21).
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="write the changes (default: dry-run)")
    mode.add_argument("--freeze", action="store_true", help="rewrite MANIFEST.sha256 (builder only)")
    ap.add_argument("--target-root", default=str(DEFAULT_TARGET),
                    help="the jarvis-voice folder (default: %(default)s)")
    ap.add_argument("--quiet-diff", action="store_true", help="do not print the unified diff")
    args = ap.parse_args(argv)

    if args.freeze:
        freeze()
        return 0

    root = Path(args.target_root).resolve()
    print(f"{'APPLY' if args.apply else 'DRY-RUN'}: target {root}")
    # apply.py cannot vouch for itself; compare this to the hash in the audit brief.
    print(f"apply.py sha256 = {sha256(Path(__file__).resolve())}")
    try:
        verify_manifest()
        plans: List[Plan] = []
        for rel, dest in NEW_FILES.items():
            p = plan_new_file(rel, root / dest)
            if p:
                plans.append(p)
        for rel, dest in PATCHES.items():
            p = plan_patch(rel, root / dest)
            if p:
                plans.append(p)
    except Refuse as e:
        print(f"REFUSED: {e}")
        return 1

    if not plans:
        print("nothing to do: already installed.")
        return 0
    for p in plans:
        print(f"  plan: {p.target}  ({p.note})")
        if not args.quiet_diff:
            show_diff(p)

    if not args.apply:
        print("dry-run only. Re-run with --apply to write (after ultron's gate on this patch).")
        return 0

    for p in plans:
        bak = p.target.with_name(p.target.name + BACKUP_SUFFIX)
        if p.old_bytes is not None and bak.exists():
            print(f"REFUSED: backup {bak} already exists; move it aside first. Nothing written.")
            return 1

    done: List[Path] = []
    try:
        for p in plans:
            if p.old_bytes is not None:
                bak = p.target.with_name(p.target.name + BACKUP_SUFFIX)
                bak.write_bytes(p.old_bytes)
            atomic_write(p.target, p.new_bytes)
            done.append(p.target)
            print(f"  wrote {p.target}")
    except (Refuse, OSError) as e:
        print(f"STOPPED after {len(done)} of {len(plans)} files: {e}")
        print("already written: " + ", ".join(str(d) for d in done) if done else "nothing written.")
        return 1
    print(f"applied: {len(done)} files. Backups: *{BACKUP_SUFFIX}. "
          f"Next: restart JarvisVoice so the bus watcher loads the hook.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
