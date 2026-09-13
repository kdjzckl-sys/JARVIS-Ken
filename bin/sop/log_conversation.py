#!/usr/bin/env python3
"""Append-only ledger for what actually happened in a conversation.

Class C. Stdlib only, no model, no keys, no network, no send path.

WHY THIS FILE EXISTS
--------------------
SOP section 7: messages sent measures effort, conversations booked overstates by
the no-show rate, and HELD is the only number that means anything. The manifest
has always pointed the `booked` / `held` / `handed_off` stages at
`conversations.jsonl`. Nothing ever wrote it.

Measured 2026-09-06: the August run sent 99 messages, drew 41 replies, and logged
one result. That is not a discipline problem — there was no place to put the
answer that anything could read back.

THE FOUR OUTCOMES
-----------------
  booked              a time is on the calendar. Not an outcome, a promise.
  held                the conversation happened. THIS is the north star.
  no_show             booked and did not happen. The gap between the two numbers.
  handed_to_licensed  they want a product conversation, so this lane is done.
  dropped             deliberately closed without a conversation. NOT a no_show --
                      no_show means a booking they missed, which is real signal, and
                      collapsing the two would understate the show rate. `dropped` is
                      Kenneth deciding a thread is finished, and it is deliberately
                      excluded from the show-rate denominator.

`handed_to_licensed` is a terminal state, not a footnote. Kenneth is not
licensed; the moment a thread turns product-shaped it belongs to a licensed
upline and this lane stops touching it. If conversations are being held and this
outcome never fires, either nobody is interested or he is having conversations he
is not licensed to have — and SOP section 7 says to watch for exactly that.

APPEND-ONLY
-----------
A correction is a new row that supersedes, never an edit to an old one. Someone
who booked, no-showed, rebooked and then held is four rows and that history is
the useful part; collapsing it to `held` loses the no-show rate, which is the
whole reason booked and held are separate stages.

USAGE
  python bin/sop/log_conversation.py --person "Jane Doe" --outcome held
  python bin/sop/log_conversation.py --person "Jane Doe" --outcome no_show --note "rescheduling"
  python bin/sop/log_conversation.py --list
  python bin/sop/log_conversation.py --funnel
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
ENC = "utf-8-sig"
LEDGER = REPO / "areas" / "primerica" / "conversations.jsonl"
REPLIES = REPO / "areas" / "primerica" / "replies.jsonl"

OUTCOMES = {
    "booked": "a time is on the calendar — a promise, not a result",
    "held": "the conversation happened — the north star",
    "no_show": "booked and did not happen",
    "handed_to_licensed": "product interest — this lane is done, a licensed upline owns it",
    "dropped": "deliberately closed without a conversation — a decision, not a no_show",
}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def name_key(s: str) -> str:
    return re.sub(r"[^a-z]", "", (s or "").lower())


def read_ledger() -> list[dict]:
    if not LEDGER.exists():
        return []
    out = []
    for line in LEDGER.read_text(encoding=ENC).splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except Exception:
            continue
    return out


def read_replies() -> list[dict]:
    if not REPLIES.exists():
        return []
    out = []
    for line in REPLIES.read_text(encoding=ENC).splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except Exception:
            continue
    return out


def cmd_log(a) -> int:
    person = (a.person or "").strip()
    if not person:
        print("--person is required", file=sys.stderr)
        return 1
    if a.outcome not in OUTCOMES:
        print(f"unknown outcome: {a.outcome!r}", file=sys.stderr)
        return 1

    rows = read_ledger()
    prior = [r for r in rows if name_key(r.get("person")) == name_key(person)]

    # A person with no captured reply is not a blocker -- an in-person or phone
    # conversation is real. But say so, because the usual cause is a typo in a
    # name that then never joins to anything.
    known = {name_key(r.get("from")) for r in read_replies()}
    if name_key(person) not in known:
        print(f"note: no captured reply from {person!r}. Logging anyway — but if that")
        print("      is a surprise, check the spelling against replies.jsonl.")

    row = {
        "ts": now_iso(),
        "person": person,
        "outcome": a.outcome,
        "channel": a.channel,
        "note": (a.note or "").strip() or None,
        "supersedes": prior[-1]["ts"] if prior else None,
    }

    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"logged: {person} -> {a.outcome}")
    print(f"        {OUTCOMES[a.outcome]}")
    if prior:
        print(f"        supersedes {prior[-1]['outcome']} on {prior[-1]['ts'][:10]} "
              f"({len(prior)} prior row(s), all kept)")
    if a.outcome == "handed_to_licensed":
        print("        This lane is finished with this thread. Do not keep working it.")
    return 0


def cmd_list(a) -> int:
    rows = read_ledger()
    if not rows:
        print("conversations.jsonl is empty. Nothing has been logged yet —")
        print("which is not the same as nothing having happened.")
        return 0
    for r in rows:
        note = f"  — {r['note']}" if r.get("note") else ""
        sup = "  (supersedes earlier)" if r.get("supersedes") else ""
        print(f"{r['ts'][:10]}  {r['outcome']:<18} {r.get('person','?')}{note}{sup}")
    return 0


def cmd_funnel(a) -> int:
    """Current state per person, plus the reply supply sitting above it."""
    replies = read_replies()
    rows = read_ledger()

    latest: dict[str, dict] = {}
    for r in rows:
        latest[name_key(r.get("person"))] = r

    print(f"replies captured   : {len(replies)}")
    by_class = Counter(r.get("classification") for r in replies)
    for k in ("interested", "question", "unclassified", "not_interested", "opt_out"):
        if by_class.get(k):
            print(f"    {k:<15} {by_class[k]:>4}")

    print(f"\nconversations logged: {len(latest)} people, {len(rows)} rows (append-only)")
    state = Counter(r["outcome"] for r in latest.values())
    for k in ("booked", "held", "no_show", "handed_to_licensed", "dropped"):
        print(f"    {k:<19} {state.get(k, 0):>4}")

    held = state.get("held", 0)
    booked_ever = sum(1 for r in rows if r["outcome"] == "booked")
    print()
    if booked_ever:
        print(f"show rate          : {held}/{booked_ever} of bookings held")
    replied = {name_key(r.get("from")) for r in replies}
    unlogged = replied - set(latest)
    if unlogged:
        print(f"\n!! {len(unlogged)} person(ren) replied and have NO logged outcome.")
        print("   That is the gap this ledger exists to close. A reply with no outcome")
        print("   is indistinguishable from a reply nobody read.")
    if held and not state.get("handed_to_licensed"):
        print("\n!! Conversations held, zero handed to a licensed upline. Either nobody")
        print("   is interested, or conversations are happening that you are not")
        print("   licensed to have. SOP section 7.")
    return 0


def cmd_bulk(a) -> int:
    """Close a cohort in one reviewable call. Prints the roster, writes only on --yes.

    Bulk-writing an outcome is the one path here that can quietly bury people, so it
    shows every name first and refuses to run without an explicit confirmation. Anyone
    who already has an outcome is skipped, never superseded -- a cohort close must not
    overwrite a held conversation.
    """
    if not a.outcome:
        print("--from-file needs --outcome", file=sys.stderr)
        return 1
    src = Path(a.from_file)
    if not src.exists():
        print(f"not found: {src}", file=sys.stderr)
        return 1

    names = [ln.strip() for ln in src.read_text(encoding=ENC).splitlines() if ln.strip()]
    if not names:
        print(f"no names in {src}", file=sys.stderr)
        return 1

    existing = {name_key(r.get("person")): r for r in read_ledger()}
    todo = [n for n in names if name_key(n) not in existing]
    skip = [n for n in names if name_key(n) in existing]

    print(f"BULK  {a.outcome}  <- {src.name}")
    print(f"      {len(todo)} to write, {len(skip)} already have an outcome (skipped)")
    print(f"      {OUTCOMES[a.outcome]}\n")
    for n in todo:
        print(f"   + {n}")
    for n in skip:
        print(f"   . {n}  (already {existing[name_key(n)]['outcome']})")

    if not a.yes:
        print("\nDRY RUN. Nothing written. Re-run with --yes to append these rows.")
        return 0

    rows = []
    for n in todo:
        rows.append({"ts": now_iso(), "person": n, "channel": a.channel,
                     "outcome": a.outcome, "note": a.note or "", "bulk": src.name})
    with LEDGER.open("a", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\nappended {len(rows)} row(s) to {LEDGER.name}. Append-only — a correction "
          f"is a new row.")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Append-only conversation outcome ledger. Never sends.")
    ap.add_argument("--person")
    ap.add_argument("--outcome", choices=sorted(OUTCOMES))
    ap.add_argument("--channel", default="linkedin")
    ap.add_argument("--note")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--funnel", action="store_true")
    ap.add_argument("--from-file", help="one person per line, all logged with --outcome. "
                                        "For closing a cohort; prints the roster and "
                                        "requires --yes to write.")
    ap.add_argument("--yes", action="store_true", help="confirm a --from-file write")
    a = ap.parse_args(argv)

    if a.list:
        return cmd_list(a)
    if a.funnel:
        return cmd_funnel(a)
    if a.from_file:
        return cmd_bulk(a)
    if not a.person or not a.outcome:
        ap.print_help()
        return 1
    return cmd_log(a)


if __name__ == "__main__":
    sys.exit(main())
