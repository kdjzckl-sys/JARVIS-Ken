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

import os
import re
import sys
import tempfile
import uuid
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
    sys.path.insert(0, str(NETWORK))
    import mark_sent  # noqa: PLC0415
    return mark_sent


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
    raise SystemExit(main(sys.argv[1:]))
