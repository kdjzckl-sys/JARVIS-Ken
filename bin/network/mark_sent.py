#!/usr/bin/env python3
"""Stamp first_touch on contacts Kenneth actually sent.

The whole point. 149 of 149 contact files read `first_touch: ""`, which is why
twenty-two consecutive extro passes recorded 0 sends -- the send, when it
happens, happens in Gmail where nothing writes back to disk. This closes that
loop by hand, in one command, from the ids ticked on the outbox page.

Idempotent: a contact that already has a first_touch is reported and skipped,
never overwritten. Preserves each file's BOM state, because these are read by
PowerShell tooling that is picky about it.

Usage:
  python bin/network/mark_sent.py anthony-russo jim-kirkos       # stamp today
  python bin/network/mark_sent.py --date 2026-08-30 anthony-russo
  python bin/network/mark_sent.py --dry-run anthony-russo
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CONTACTS = REPO / "areas" / "network" / "contacts"

BOM = "﻿"


def read(path: Path) -> tuple[str, bool]:
    raw = path.read_text(encoding="utf-8-sig", errors="strict")
    had_bom = path.read_bytes().startswith(b"\xef\xbb\xbf")
    return raw, had_bom


def write(path: Path, text: str, had_bom: bool) -> None:
    path.write_text((BOM if had_bom else "") + text, encoding="utf-8", newline="\n")


def set_field(text: str, key: str, value: str) -> tuple[str, bool]:
    """Set a frontmatter field. Returns (text, changed)."""
    end = text.find("\n---", 3)
    if not text.startswith("---") or end == -1:
        return text, False
    head, tail = text[: end + 1], text[end + 1 :]
    pat = re.compile(r"^" + re.escape(key) + r":.*$", re.M)
    if pat.search(head):
        head = pat.sub(key + ": " + value, head, count=1)
    else:
        head = head.rstrip("\n") + "\n" + key + ": " + value + "\n"
    return head + tail, True


def get_field(text: str, key: str) -> str:
    end = text.find("\n---", 3)
    if not text.startswith("---") or end == -1:
        return ""
    m = re.search(r"^" + re.escape(key) + r":\s*(.*)$", text[: end + 1], re.M)
    return m.group(1).strip().strip('"').strip("'") if m else ""


def add_touchpoint(text: str, date: str) -> str:
    line = "- " + date + " - **First touch SENT** by Kenneth (email). Logged via `bin/network/mark_sent.py`."
    m = re.search(r"^## Touchpoints\s*$", text, re.M)
    if not m:
        return text.rstrip("\n") + "\n\n## Touchpoints\n\n" + line + "\n"
    insert = m.end()
    rest = text[insert:]
    blank = re.match(r"\n\s*\n", rest)
    off = blank.end() if blank else 1
    return text[: insert + off] + line + "\n" + text[insert + off :]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+", help="contact file stems, e.g. anthony-russo")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    try:
        dt.date.fromisoformat(args.date)
    except ValueError:
        print("error: --date must be YYYY-MM-DD", file=sys.stderr)
        return 2

    stamped, skipped, missing = [], [], []

    for cid in args.ids:
        path = CONTACTS / (cid + ".md")
        if not path.exists():
            missing.append(cid)
            continue
        text, had_bom = read(path)

        existing = get_field(text, "first_touch")
        if existing:
            skipped.append((cid, existing))
            continue

        text, ok = set_field(text, "first_touch", args.date)
        if not ok:
            missing.append(cid + " (no frontmatter)")
            continue
        text, _ = set_field(text, "last_touch", args.date)
        text = add_touchpoint(text, args.date)

        if not args.dry_run:
            write(path, text, had_bom)
        stamped.append(cid)

    for cid in stamped:
        print(("WOULD STAMP  " if args.dry_run else "STAMPED      ") + cid + "  first_touch=" + args.date)
    for cid, when in skipped:
        print("SKIPPED      " + cid + "  (already sent " + when + ")")
    for cid in missing:
        print("NOT FOUND    " + cid)

    total = len(list(CONTACTS.glob("*.md")))
    with_touch = sum(
        1
        for p in CONTACTS.glob("*.md")
        if p.name != "README.md" and get_field(p.read_text(encoding="utf-8-sig", errors="replace"), "first_touch")
    )
    print("")
    print("sends on record: " + str(with_touch) + " of " + str(total - 1) + " contacts")
    if args.dry_run:
        print("(dry run - nothing written)")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
