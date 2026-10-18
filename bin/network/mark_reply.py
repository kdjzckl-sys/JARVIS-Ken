#!/usr/bin/env python3
"""Record a reply or a booked call against a send already in the outcome ledger.

The other half of `mark_sent.py`. Without it the ledger only ever accumulates
denominators, every reply rate reads 0%, and the learning layer confidently
reports that nothing works.

A reply is the ONLY non-proxy outcome this lane has. LEARNING-SPEC is explicit
that every other measured number in the fleet is a proxy — a heuristic gate, an
artifact trail, a rubric score. A human writing back is the real thing. It is
worth the ten seconds it costs to log one.

Refuses to record a reply for a contact with no send on file: that would be an
outcome without a cause, and it silently inflates the numerator.

Usage:
  python bin/network/mark_reply.py katie-kolchin
  python bin/network/mark_reply.py katie-kolchin --booked
  python bin/network/mark_reply.py katie-kolchin --date 2026-09-20
  python bin/network/mark_reply.py --list          # what is still unanswered
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LEARNING = REPO / "areas" / "network" / "learning"
OUTCOMES = LEARNING / "outcomes.jsonl"


def load() -> list[dict]:
    if not OUTCOMES.exists():
        return []
    rows = []
    for line in OUTCOMES.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return rows


def save(rows: list[dict]) -> None:
    """Full rewrite, but of a file only this tool and mark_sent.py append to.

    Backed up first. The task-observer log has been truncated in this repo by a
    careless full-file rewrite before; a ledger rewrite gets a backup, always.
    """
    LEARNING.mkdir(parents=True, exist_ok=True)
    if OUTCOMES.exists():
        OUTCOMES.with_suffix(".jsonl.bak").write_bytes(OUTCOMES.read_bytes())
    with OUTCOMES.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ids", nargs="*", help="contact file stems")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--booked", action="store_true",
                    help="also record that a call got on the calendar")
    ap.add_argument("--list", action="store_true",
                    help="show sends still awaiting a reply")
    a = ap.parse_args()

    rows = load()
    if not rows:
        print("Outcome ledger is empty — nothing has been sent yet.")
        print(f"  {OUTCOMES}")
        return 0

    if a.list:
        open_rows = [r for r in rows if not r.get("replied_at")]
        print(f"AWAITING REPLY: {len(open_rows)} of {len(rows)} sends\n")
        for r in sorted(open_rows, key=lambda x: x.get("sent_at") or ""):
            days = ""
            try:
                d = (dt.date.today() - dt.date.fromisoformat(r["sent_at"])).days
                days = f"{d}d"
            except (ValueError, TypeError, KeyError):
                pass
            print(f"  {r['id']:<28} {r.get('tier',''):<10} sent {r.get('sent_at','')} {days:>5}")
        return 0

    if not a.ids:
        ap.error("give at least one contact id, or --list")

    by_id = {r["id"]: r for r in rows}
    changed, missing, already = [], [], []
    for cid in a.ids:
        r = by_id.get(cid)
        if not r:
            missing.append(cid)
            continue
        if r.get("replied_at") and not a.booked:
            already.append((cid, r["replied_at"]))
            continue
        r["replied_at"] = r.get("replied_at") or a.date
        if a.booked:
            r["call_booked_at"] = a.date
        changed.append(cid)

    if changed:
        save(rows)
    for cid in changed:
        print(f"RECORDED     {cid}  replied={a.date}"
              + ("  booked=" + a.date if a.booked else ""))
    for cid, when in already:
        print(f"ALREADY      {cid}  (replied {when})")
    for cid in missing:
        print(f"NO SEND      {cid}  — refusing to record a reply with no send on file. Log the send first: "
              f"py -3 bin/network/mark_sent.py {cid} --date <sent> (add --reengage if they were messaged before)",
              file=sys.stderr)

    replied = sum(1 for r in rows if r.get("replied_at"))
    print(f"\nreply rate: {replied}/{len(rows)} = {100*replied/len(rows):.1f}%")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
