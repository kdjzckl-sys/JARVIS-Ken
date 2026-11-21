#!/usr/bin/env python3
"""Write an auto-send through to OUTCRY's records (contact file + outcomes.jsonl).

    python os/forge/st-autosend/writethrough.py <slug> <YYYY-MM-DD>   < body on stdin

Run by run.record_send as a SUBPROCESS with ST_AUTOSEND_ALLOW stripped from its
environment (ultron re-gate R-P2-1). mark_sent.register_outcome imports
snapshot / connect / bridges, which are OUTCRY's, unpinned, and editable by
loops. Run in-process they would execute inside the armed send process that
holds a signed-in Gmail session, on the reconcile path even BEFORE a click.
Here they run with no arm variable and no browser, after the decision to send
has already been made and recorded.

Exit 0 = written (or already written by this lane for this day), 1 = refused
(a manual first_touch exists, no frontmatter), 2 = error.
"""
from __future__ import annotations

import importlib.util
import os
import re
import sys
import tempfile
import threading
import uuid
from importlib.machinery import PathFinder as _PathFinder  # RG7-P3-4: bound before the fence exists
from pathlib import Path

# ANVIL 2026-11-20 (found in the RG5 batch, for ultron's regate 6): MANIFEST pins SOURCE hashes,
# but `import` runs a valid __pycache__/*.pyc in place of the source, and a .pyc stamped with the
# source's mtime and size is valid. This child imports mark_sent (pinned), so it never reads or
# writes cached bytecode: the prefix is a fresh path nobody can have planted anything under.
sys.dont_write_bytecode = True
sys.pycache_prefix = os.path.join(tempfile.gettempdir(), "st-autosend-nopyc-" + uuid.uuid4().hex)

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
NETWORK = REPO / "bin" / "network"
SLUG = re.compile(r"[a-z0-9][a-z0-9-]{0,80}")
DAY = re.compile(r"\d{4}-\d{2}-\d{2}")
TOUCH_FROM = "**First touch SENT** by Kenneth (email). Logged via `bin/network/mark_sent.py`."
TOUCH_TO = "**First touch SENT** automatically as Kenneth (email, Gmail). Logged by `os/forge/st-autosend`."


def load_mark_sent():
    """ultron RG7-P2-1: mark_sent is loaded from its EXACT pinned file, not by name, and
    bin/network never goes on sys.path. A bin/network/mark_sent/ package, a .pyd beside it, or a
    stdlib-named module planted there (argparse.py) can no longer beat the pinned file or the
    stdlib inside this process."""
    if "mark_sent" in sys.modules:
        return sys.modules["mark_sent"]
    spec = importlib.util.spec_from_file_location("mark_sent", NETWORK / "mark_sent.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["mark_sent"] = mod
    try:
        spec.loader.exec_module(mod)
    except BaseException:
        sys.modules.pop("mark_sent", None)
        raise
    return mod


class _ChildFence:
    """meta_path finder for this child (RG7-P2-1), the twin of run._PinnedImportFence with an EMPTY
    allowed set: mark_sent is loaded by exact path, so NO by-name import may land in the repo. Its
    lazy `import snapshot` / `import connect` (OUTCRY's unpinned modules, after it inserts their
    folders into sys.path) are refused before they execute. mark_sent catches both, prints a note
    and goes on, so the contact file and outcomes are still written, without those two
    enrichments (Track B's send root does the same). A literal path OR a realpath in the repo
    counts (junctions, RG7-P3-1). find_spec imports nothing, and a thread-local guard stops
    re-entry (RG7-P3-4)."""

    _tls = threading.local()

    def __init__(self, root):
        self.root_real = os.path.normcase(os.path.realpath(str(root)))
        self.root_lit = os.path.normcase(os.path.abspath(str(root)))

    def find_spec(self, fullname, path=None, target=None):
        tls = _ChildFence._tls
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
            r = os.path.normcase(os.path.realpath(loc))
            li = os.path.normcase(os.path.abspath(loc))
            for p, root in ((r, self.root_real), (li, self.root_lit)):
                if p.startswith(root.rstrip("\\/") + os.sep):
                    raise ImportError(f"st-autosend write-through: refused to import {fullname!r} from {loc} "
                                      "(no by-name repo import in this child)")
        return None


def install_child_fence(root=None) -> _ChildFence:
    for f in sys.meta_path:
        if isinstance(f, _ChildFence):
            return f
    fence = _ChildFence(REPO if root is None else root)
    sys.meta_path.insert(0, fence)
    return fence


def apply(slug: str, day: str, body: str, contacts: Path, mk=None) -> tuple[int, str]:
    if not SLUG.fullmatch(slug or "") or not DAY.fullmatch(day or ""):
        return 2, f"bad slug/day {slug!r} {day!r}"
    if os.environ.get("ST_AUTOSEND_ALLOW"):
        return 2, "refused: write-through must not run with the arm variable set"
    mk = mk or load_mark_sent()
    path = contacts / f"{slug}.md"
    if not path.is_file():
        return 1, f"{slug}: no contact file"
    text, bom = mk.read(path)
    have = mk.get_field(text, "first_touch")
    if have:
        if have == day and mk.get_field(text, "first_touch_by") == "st-autosend":
            return 0, f"{slug}: already written through"
        return 1, f"{slug}: first_touch already set ({have}); not overwritten"
    for k, v in (("first_touch", day), ("last_touch", day), ("first_touch_mailbox", "gmail"),
                 ("first_touch_by", "st-autosend")):
        text, ok = mk.set_field(text, k, v)
        if not ok:
            return 1, f"{slug}: contact file has no frontmatter"
    text = mk.add_touchpoint(text, day).replace(TOUCH_FROM, TOUCH_TO, 1)
    mk.write(path, text, bom)
    mk.register_outcome(slug, path, text, day, body=body or None,
                        extra={"mailbox": "gmail", "source": "st-autosend"})
    return 0, f"{slug}: written through"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.split("\n")[2].strip())
        return 2
    try:
        # ultron RG5-P3-1: under -I stdout is cp1252, so a non-ASCII byte in a message would break
        # the parent's UTF-8 reader. Reconfigure before the first print.
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001  a closed or replaced stdout must not stop the write-through
        pass
    try:
        # ultron RG4-P3-2: under -I, sys.stdin decodes as cp1252 (utf8_mode 0, PYTHONIOENCODING
        # ignored) while the parent writes UTF-8, so curly quotes and dashes arrived as mojibake.
        # RG5-P3-1: the parent's text-mode pipe writes \n as \r\n on Windows, and the bytes read
        # here kept it, so body_sha disagreed with an LF read-back of the same mail. Normalize.
        body = sys.stdin.buffer.read().decode("utf-8").replace("\r\n", "\n")
        rc, msg = apply(argv[0], argv[1], body, REPO / "areas" / "network" / "contacts")
    except Exception as exc:  # noqa: BLE001
        rc, msg = 2, f"write-through error: {exc!r}"
    print(msg)
    return rc


if __name__ == "__main__":
    install_child_fence()      # RG7-P2-1: before mark_sent loads; this file's own imports are stdlib
    raise SystemExit(main(sys.argv[1:]))
