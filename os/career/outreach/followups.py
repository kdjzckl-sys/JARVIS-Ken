#!/usr/bin/env python3
"""When is a follow-up due, and when must it stop. Deterministic, offline, Class C.

    py -3 followups.py            # what is due, what is waiting, what is finished
    py -3 followups.py --all      # include the ones already answered
    py -3 followups.py --json

THE CADENCE, AND WHY IT IS EXACTLY TWO

  The one measured dataset in this layer (n=6,337 student cold emails) reports
  1 email 4.1% -> +1 follow-up 6.6% -> +2 follow-ups 6.9%, then flat. So the
  second follow-up is worth roughly a fifth of what the first one is worth, and
  the third is worth nothing the study could see.

  That makes the STOP the useful half of this file. Anyone can remember to chase
  someone; the discipline is closing the loop at two and letting the third go.
  `followup-t2` is written as a release for that reason -- it is the only message
  in the sequence that asks for nothing.

  Trust the direction, not the level: the vendor sells the tool it measured. See
  levels.json -> measured_priors.follow_up.

BUSINESS DAYS, NOT CALENDAR DAYS

  +5 and +10 BUSINESS days. A markets professional's inbox does not exist on a
  Saturday, and a calendar-day cadence quietly lands the first follow-up on a
  weekend roughly two times in seven.

WHAT THIS WILL NOT DO

  It will not tell you a follow-up worked. Nothing here has seen a reply -- see
  learn.py, which refuses to print a rate the ledger does not contain. This file
  schedules; it does not evaluate.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUTCOMES = REPO / "areas" / "network" / "learning" / "outcomes.jsonl"
CONTACTS = REPO / "areas" / "network" / "contacts"

STEPS = [("followup-t1", 5), ("followup-t2", 10)]
CAP = len(STEPS)


def business_days_after(start, n):
    d, added = start, 0
    while added < n:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            added += 1
    return d


def business_days_between(a, b):
    if b < a:
        return 0
    n, d = 0, a
    while d < b:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n


def read_jsonl(path):
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return rows


def _date(v):
    try:
        return dt.date.fromisoformat(str(v)[:10])
    except (TypeError, ValueError):
        return None


def schedule(today=None):
    """One row per send, with the next action and the date it is due.

    `followups_sent` is read from the outcome ledger if it is there and
    otherwise assumed zero -- the ledger records the first touch, and a
    follow-up is recorded by re-running mark_sent with --followup. A missing
    count reads as zero rather than as unknown, because zero is the state that
    produces an action and unknown produces nothing.
    """
    today = today or dt.date.today()
    out = []
    for r in read_jsonl(OUTCOMES):
        sent = _date(r.get("sent_at"))
        if not sent:
            continue
        replied = _date(r.get("replied_at"))
        n = int(r.get("followups_sent") or 0)
        row = {"id": r.get("id"), "tier": r.get("tier"), "sent_at": sent.isoformat(),
               "replied": bool(replied), "followups_sent": n,
               "address_tier": r.get("address_tier")}
        if replied:
            row.update(state="answered", next_step=None, due=None, days_overdue=0)
        elif n >= CAP:
            row.update(state="closed", next_step=None, due=None, days_overdue=0,
                       note="two follow-ups sent; the third has no measured return")
        else:
            step, offset = STEPS[n]
            due = business_days_after(sent, offset)
            row.update(state="due" if due <= today else "waiting",
                       next_step=step, due=due.isoformat(),
                       days_overdue=business_days_between(due, today) if due <= today else 0)
        out.append(row)
    return out


def render(rows, show_all):
    print("FOLLOW-UP SCHEDULE   +5 then +10 business days, then STOP\n")
    if not rows:
        print("  The outcome ledger holds no sends, so there is nothing to follow up.")
        print("  %s" % OUTCOMES)
        print("\n  This is wired and will schedule the first real batch. It will not")
        print("  invent a cadence for messages that were never sent.")
        return
    due = [r for r in rows if r["state"] == "due"]
    waiting = [r for r in rows if r["state"] == "waiting"]
    closed = [r for r in rows if r["state"] == "closed"]
    answered = [r for r in rows if r["state"] == "answered"]

    def block(title, items, tail=""):
        if not items:
            return
        print("  %s (%d)" % (title, len(items)))
        for r in sorted(items, key=lambda x: x.get("due") or x["sent_at"]):
            over = ("  %dd overdue" % r["days_overdue"]) if r["days_overdue"] else ""
            print("    %-26s%-10s sent %s  %s %s%s"
                  % (r["id"], r["tier"] or "-", r["sent_at"],
                     r["next_step"] or "-", r["due"] or "", over))
        if tail:
            print("    %s" % tail)
        print()

    block("DUE NOW", due)
    block("WAITING", waiting)
    block("CLOSED AT TWO", closed,
          "the third follow-up is spend with no measured return -- let them go")
    if show_all:
        block("ANSWERED", answered)
    elif answered:
        print("  %d answered (--all to list)\n" % len(answered))

    guessed = [r for r in due if r.get("address_tier") == "pattern"]
    if guessed:
        print("  %d of the due follow-ups went to a CONSTRUCTED address. Silence there"
              % len(guessed))
        print("  may be a bounce rather than a no, and a follow-up to a dead address is")
        print("  the same email twice. Verify before chasing.")


def record(ids, when=None):
    """Increment followups_sent on the outcome rows for these contacts.

    The counter needs a writer or it stays at zero forever and every send looks
    like it is owed its first follow-up -- the same shape as the ground-truth
    store that sat at 0 bytes for months because registration was possible
    rather than automatic. One command, run at the moment the follow-up goes
    out, and the cadence advances itself.

    Full rewrite of a file only this layer and mark_sent/mark_reply append to,
    and it is backed up first: a ledger rewrite gets a backup, always.
    """
    when = when or dt.date.today().isoformat()
    rows = read_jsonl(OUTCOMES)
    if not rows:
        print("Outcome ledger is empty -- nothing has been sent, so nothing can be")
        print("followed up. %s" % OUTCOMES)
        return 1
    index = {r.get("id"): r for r in rows}
    touched, missing, capped = [], [], []
    for cid in ids:
        r = index.get(cid)
        if r is None:
            missing.append(cid)
            continue
        n = int(r.get("followups_sent") or 0)
        if n >= CAP:
            capped.append(cid)
            continue
        r["followups_sent"] = n + 1
        hist = r.setdefault("followup_dates", [])
        hist.append(when)
        touched.append((cid, n + 1))
    if touched:
        OUTCOMES.with_suffix(".jsonl.bak").write_bytes(OUTCOMES.read_bytes())
        with OUTCOMES.open("w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    for cid, n in touched:
        print("  recorded follow-up %d/%d for %s (%s)" % (n, CAP, cid, when))
    for cid in capped:
        print("  SKIPPED %s -- already at the two-follow-up cap. The third has no "
              "measured return; send the release instead if you have not." % cid)
    for cid in missing:
        print("  SKIPPED %s -- no send on record. Run mark_sent.py first: a "
              "follow-up to an unrecorded send has no denominator." % cid)
    return 0 if touched or not ids else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--sent", nargs="+", metavar="ID",
                    help="record that a follow-up went out to these contacts")
    ap.add_argument("--date", default=None)
    a = ap.parse_args()
    if a.sent:
        return record(a.sent, a.date)
    rows = schedule()
    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return 0
    render(rows, a.all)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
