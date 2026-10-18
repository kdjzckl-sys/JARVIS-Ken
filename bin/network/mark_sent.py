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
import json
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
    if not m:
        return ""
    v = m.group(1).strip()
    # A trailing YAML comment is not part of the value: `first_touch: ""   # note` is EMPTY.
    # (2026-10-15: adeel-quraish read as "already sent" because of exactly that.)
    q = re.match(r"""^(["'])(.*?)\1\s*(#.*)?$""", v)
    if q:
        return q.group(2).strip()
    return re.sub(r"\s+#.*$", "", v).strip()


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


LEARNING = REPO / "areas" / "network" / "learning"
OUTCOMES = LEARNING / "outcomes.jsonl"


def register_outcome(cid: str, path: Path, text: str, date: str,
                     body: str | None = None, extra: dict | None = None,
                     reengage: bool = False) -> None:
    """Append this send to the outcome ledger. AUTOMATIC, never a separate step.

    This is the whole lesson of `memory/project_ground_truth_seam_never_fired.md`
    and LEARNING-SPEC 0: the last outcome ledger sat at 0 bytes for months, not
    because Kenneth lacked discipline, but because the fix made registration
    POSSIBLE (`log-post.ps1 register`) instead of AUTOMATIC. A learning layer
    that depends on someone remembering a second command does not learn.

    So it hangs off the one command that already runs at the only moment the
    information exists: the moment a send is recorded. No new habit to acquire.

    Records the FEATURES of the attempt (tier, headline, template, address
    tier) so a reply can later be attributed to something actionable. Without
    the features, a reply rate is a number you cannot act on.
    """
    LEARNING.mkdir(parents=True, exist_ok=True)
    row = {
        "id": cid,
        "sent_at": date,
        "replied_at": None,
        "call_booked_at": None,
        "tier": get_field(text, "tier"),
        "firm": get_field(text, "firm"),
        "headline": get_field(text, "headline"),
        "template": get_field(text, "template"),
        "address_tier": "verified" if get_field(text, "email") else (
            "pattern" if get_field(text, "email_pattern") else "none"),
        "logged_at": dt.datetime.now().isoformat(timespec="seconds"),
    }
    row.update(extra or {})
    # Idempotent: a re-stamp must not double-count a send in the denominator.
    # A re-engage is a NEW send to someone already on file (2026-10-15): one row per
    # (id, sent_at), so the same re-engage logged twice still counts once.
    # mark_reply.py attaches a reply to the newest row for the id.
    if OUTCOMES.exists():
        for line in OUTCOMES.read_text(encoding="utf-8").splitlines():
            try:
                old = json.loads(line)
                if old.get("id") == cid and (not reengage or old.get("sent_at") == date):
                    return
            except (json.JSONDecodeError, AttributeError):
                continue
    with OUTCOMES.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

    # Freeze the FEATURES of the message alongside the outcome. `template` above
    # is a label; this is the measurement. Without it a reply rate can only say
    # how many replied, never what kind of message did it -- and the body gets
    # edited after the send, so it cannot be recovered later.
    # os/career/outreach/snapshot.py never raises: a scoring failure must not
    # stop a send from being recorded.
    try:
        sys.path.insert(0, str(REPO / "os" / "career" / "outreach"))
        import snapshot  # noqa: PLC0415
        # A body read back from the mailbox (mail_sync.py) is what was actually
        # sent; the queue may already hold a rewrite for the same contact.
        if body:
            snapshot.ensure_body(cid, get_field(text, "tier") or "unknown", body)
        else:
            snapshot.ensure(cid)
    except Exception as exc:  # noqa: BLE001
        print(f"  [outreach-lab] no frozen score for {cid}: {exc}")

    # And the PATH it went down (known / intro / connected / institution / ...).
    # The copy score says what kind of message; the rung says what kind of
    # relationship. os/career/connect/learn joins outcomes on this. Never raises.
    try:
        sys.path.insert(0, str(REPO / "os" / "career" / "connect"))
        import connect  # noqa: PLC0415
        connect.freeze([cid], date)
    except Exception as exc:  # noqa: BLE001
        print(f"  [connect] no frozen rung for {cid}: {exc}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+", help="contact file stems, e.g. anthony-russo")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--mailbox", choices=["gmail", "outlook"], default="gmail",
                    help="which address it went out of (outlook = SHU). One ledger either way.")
    ap.add_argument("--reengage", action="store_true",
                    help="a NEW message to someone already sent before (warm re-engage, follow-up). Keeps "
                         "first_touch, moves last_touch, and adds a ledger row so a reply to it can be logged.")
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
        if existing and args.reengage:
            text, ok = set_field(text, "last_touch", args.date)
            if not ok:
                missing.append(cid + " (no frontmatter)")
                continue
            text = add_touchpoint(text, args.date)
            if not args.dry_run:
                write(path, text, had_bom)
                register_outcome(cid, path, text, args.date, reengage=True,
                                 extra={"mailbox": args.mailbox, "kind": "reengage", "first_touch": existing})
            stamped.append(cid + " (re-engage; first_touch " + existing + " kept)")
            continue
        if existing:
            skipped.append((cid, existing))
            continue

        text, ok = set_field(text, "first_touch", args.date)
        if not ok:
            missing.append(cid + " (no frontmatter)")
            continue
        text, _ = set_field(text, "last_touch", args.date)
        text, _ = set_field(text, "first_touch_mailbox", args.mailbox)
        text = add_touchpoint(text, args.date)

        if not args.dry_run:
            write(path, text, had_bom)
            register_outcome(cid, path, text, args.date, extra={"mailbox": args.mailbox})
        stamped.append(cid)

    for cid in stamped:
        print(("WOULD STAMP  " if args.dry_run else "STAMPED      ") + cid
              + ("  sent=" if "(re-engage" in cid else "  first_touch=") + args.date)
    for cid, when in skipped:
        print("SKIPPED      " + cid + "  (already sent " + when + "; a new message to them = add --reengage)")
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
