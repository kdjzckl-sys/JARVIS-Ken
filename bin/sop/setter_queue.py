#!/usr/bin/env python3
"""The appointment-setter work queue: who is owed what, and the drafted next message.

Class C. Stdlib only, no model, no keys, no network, NO SEND PATH.

THE DIVISION OF LABOUR
----------------------
Kenneth 2026-09-06: "you book, I do the appointment with the person."

So this owns the setting and he owns the meeting. What that can mean here is
bounded by one hard rule and one missing token:

  * CLAUDE.md section 6: NO headless or scheduled LinkedIn actions, ever. Account
    risk, no exceptions, not negotiable by a flag. So the setter drafts and
    Kenneth pastes. Eight seconds a message. That half cannot be automated by
    anything in this repo and should not be.
  * The calendar account that would receive the invite -- google-business,
    kenneth.lionel73@ -- has never been authorized. 0 of 7 accounts hold a token.
    Until `node get-token.mjs google google-business` runs, nothing here can put
    an event on a calendar.

What IS automatable is everything between those two: knowing whose turn it is,
how long they have been waiting, what state each thread is in, and what the next
message should say. That is most of the job and it is the part that decayed --
31 of 41 August threads ended with Kenneth speaking last, and nothing was
tracking them.

STATES
------
  owed_reply       they spoke last. He has not answered. Highest priority, always.
  slot_unconfirmed he offered times, nothing came back. The re-offer.
  needs_email      a time is agreed but no address was collected. No invite possible.
  gone_quiet       he spoke last, nothing for a while, no time ever named.
  logged           an outcome is already in conversations.jsonl. Out of the queue.

DRAFTS ARE DRAFTS
-----------------
Every line this prints is for Kenneth to read, edit and paste. Nothing is sent.
The templates below are his own phrasing, lifted from the August threads, not
invented -- see docs/appointment-setting-playbook.md section 3.

USAGE
  python bin/sop/setter_queue.py --messages <export>/messages.csv --me "Kenneth Lionel"
  python bin/sop/setter_queue.py --messages <m.csv> --me "<name>" --state owed_reply
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
ENC = "utf-8-sig"
REPLIES = REPO / "areas" / "primerica" / "replies.jsonl"
LEDGER = REPO / "areas" / "primerica" / "conversations.jsonl"
AVAIL = REPO / "areas" / "primerica" / "availability.json"

csv.field_size_limit(10 ** 7)

TIME_RE = re.compile(r"\b(\d{1,2}\s*(:\d{2})?\s*(am|pm)|\d{1,2}:\d{2})\b", re.I)
EMAIL_RE = re.compile(r"[^@\s]+@[^@\s]+\.[a-z]{2,}", re.I)

# Kenneth's own phrasing from the August run. Not invented copy.
DRAFTS = {
    "owed_reply":
        "{first}, {slot_a} or {slot_b}? I just need {mins} mins for the Zoom "
        "with my trainer. What's your best email?",
    "slot_unconfirmed":
        "Hey {first}, no worries if that week got away from you — I can do "
        "{slot_a} or {slot_b} instead. Which is better?",
    "needs_email":
        "{first}, what's your best email? I'll send the invite over.",
    "gone_quiet":
        "Hey {first}, circling back once. I still need {mins} mins of help with "
        "my training — {slot_a} or {slot_b}? Either works for me.",
}

DEFAULT_AVAIL = {
    "_note": "Slots Kenneth actually offered across the 2026-08 run. CONFIRM THESE — "
             "they are reconstructed from his sent messages, not stated by him.",
    "slots": ["Monday 2pm", "Tuesday 3pm", "Wednesday 4pm",
              "Thursday 2pm", "Monday 7:30pm", "Tuesday 8:30pm"],
    "duration_mins": 40,
}


def now() -> datetime:
    return datetime.now(timezone.utc)


def parse_dt(s):
    s = (s or "").strip().replace(" UTC", "").replace("T", " ")
    s = re.sub(r"[+-]\d\d:\d\d$", "", s).strip()
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def name_key(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())


def first_name(full):
    head = re.sub(r"[^\w\s'\-]", " ", str(full or "")).strip().split()
    return head[0] if head and len(head[0].strip(".'-")) >= 2 else ""


def load_jsonl(path):
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding=ENC).splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except Exception:
                continue
    return out


def load_availability():
    if not AVAIL.exists():
        AVAIL.parent.mkdir(parents=True, exist_ok=True)
        AVAIL.write_text(json.dumps(DEFAULT_AVAIL, indent=2), encoding="utf-8")
        return DEFAULT_AVAIL, True
    try:
        return json.loads(AVAIL.read_text(encoding=ENC)), False
    except Exception:
        return DEFAULT_AVAIL, True


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Appointment-setter work queue. Drafts only — never sends.")
    ap.add_argument("--messages", required=True)
    ap.add_argument("--me", required=True)
    ap.add_argument("--state", help="show only one state")
    ap.add_argument("--max", type=int, default=100)
    a = ap.parse_args(argv)

    src = Path(a.messages)
    if not src.exists():
        print(f"not found: {src}", file=sys.stderr)
        return 1

    me = name_key(a.me)
    avail, fresh = load_availability()
    slots = avail.get("slots") or DEFAULT_AVAIL["slots"]
    mins = avail.get("duration_mins", 40)

    rows = list(csv.DictReader(src.read_text(encoding=ENC, errors="replace").splitlines()))
    threads = defaultdict(list)
    for r in rows:
        if parse_dt(r.get("DATE")):
            threads[(r.get("CONVERSATION ID") or "").strip()].append(r)
    for k in threads:
        threads[k].sort(key=lambda m: parse_dt(m.get("DATE")))

    replies = {r["thread_id"]: r for r in load_jsonl(REPLIES)}
    logged = {name_key(r.get("person")) for r in load_jsonl(LEDGER)}

    queue = []
    for tid, rep in replies.items():
        who = rep.get("from") or ""
        if name_key(who) in logged:
            continue
        ms = threads.get(tid, [])
        if not ms:
            continue

        last = ms[-1]
        last_at = parse_dt(last.get("DATE"))
        days = (now() - last_at).days if last_at else None
        mine_last = name_key(last.get("FROM")) == me

        text_all = " ".join(m.get("CONTENT") or "" for m in ms)
        mine_text = " ".join(m.get("CONTENT") or "" for m in ms
                             if name_key(m.get("FROM")) == me)
        their_text = " ".join(m.get("CONTENT") or "" for m in ms
                              if name_key(m.get("FROM")) != me)

        offered = bool(TIME_RE.search(mine_text))
        got_email = bool(EMAIL_RE.search(their_text))
        they_named_time = bool(TIME_RE.search(their_text))

        if not mine_last:
            state, pri = "owed_reply", 0
        elif they_named_time and not got_email:
            state, pri = "needs_email", 1
        elif offered:
            state, pri = "slot_unconfirmed", 2
        else:
            state, pri = "gone_quiet", 3

        first = first_name(who)
        draft = DRAFTS[state].format(
            first=first or "there", mins=mins,
            slot_a=slots[0] if slots else "(set availability)",
            slot_b=slots[1] if len(slots) > 1 else "(set availability)")

        queue.append({"pri": pri, "state": state, "who": who, "days": days,
                      "reply_class": rep.get("classification"),
                      "msgs": len(ms), "email": got_email, "draft": draft})

    queue.sort(key=lambda q: (q["pri"], -(q["days"] or 0)))
    if a.state:
        queue = [q for q in queue if q["state"] == a.state]

    if fresh:
        print(f"!! availability written to {AVAIL} from what you offered in August.")
        print("   CONFIRM IT — these slots are reconstructed, not stated by you.\n")

    counts = defaultdict(int)
    for q in queue:
        counts[q["state"]] += 1
    print("SETTER QUEUE   {} open thread(s)   ({} already logged as an outcome)".format(
        len(queue), len(logged)))
    for s in ("owed_reply", "needs_email", "slot_unconfirmed", "gone_quiet"):
        if counts[s]:
            print("   {:<18} {:>3}".format(s, counts[s]))
    print()

    for q in queue[:a.max]:
        print("-" * 72)
        print("{:<26} {:<18} {} days quiet · {} msgs · reply read as {}".format(
            q["who"][:26], q["state"], q["days"], q["msgs"], q["reply_class"]))
        if q["email"]:
            print("   (they gave an address in-thread — invite is possible once the "
                  "calendar is authorized)")
        print()
        print("   " + q["draft"])
        print()

    print("-" * 72)
    print("DRAFTS ONLY. Nothing here sends — CLAUDE.md section 6 forbids automating")
    print("LinkedIn, so Kenneth pastes. Log the result when it lands:")
    print("   python bin/sop/log_conversation.py --person \"<name>\" --outcome held")
    return 0


if __name__ == "__main__":
    sys.exit(main())
