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

# Read on their LAST inbound message only -- that is what decides whose turn it is
# and what the next message should say. The August classifier put a hard decline in
# `interested` and the three hottest handoffs in `unclassified`, so its label is a
# hypothesis; the words the person actually typed are the finding.
DECLINE_RE = re.compile(
    # "not something I would be interested in" is the commonest shape and a bare
    # `not interest` misses it, so bound the gap instead of listing every phrasing.
    r"(\bnot\b[^.!?]{0,30}\binterested\b)|"
    r"\b(no thank|not for me|i'?m good|im good|all set|pass on|"
    r"no bandwidth|don'?t (have|think i have) the (bandwidth|time)|too busy|"
    r"best of luck|wish you (the best|well)|respectfully decline|not looking|"
    r"already have|happy where)\b", re.I)
RESCHEDULE_RE = re.compile(
    r"\b(reschedul\w*|another time|rain ?check|move (it|that)|push (it|that)|"
    r"following week|put a pin|next week instead|can'?t make)\b", re.I)
OFF_PLATFORM_RE = re.compile(
    r"(\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b|off (of )?linkedin|text me|call me|my cell)",
    re.I)
ACCEPT_RE = re.compile(
    r"\b(works|work for me|see you then|sounds good|perfect|i'?ll be there|"
    r"that'?s fine|let'?s do)\b", re.I)

# Kenneth's own phrasing from the August run. Not invented copy.
DRAFTS = {
    # Assembled from two of his own sent sentences -- "Sounds good, here is my number
    # <n>" and "I'll text you when I'm free". The earlier draft said "texting you now",
    # which is a promise of immediacy that is 15-33 days false on every thread in this
    # state. He has used several different numbers in the export, so the number is an
    # argument and never a guess.
    "gave_phone":
        "{first}, sounds good — here is my number {my_number}. I'll text you.",
    # They handed over an address, so the next move is the invite, in his own words
    # ("what's your best email? I'll send the invite over"). The queue prints the
    # calendar blocker alongside it rather than letting the draft promise something
    # the stack cannot currently do.
    "gave_email":
        "{first}, got it — I'll send the invite over.",
    "time_agreed":
        "{first}, confirmed — I'll send the invite over.",
    "time_passed":
        "{first}, did we end up missing each other? Still happy to do the {mins} "
        "mins — {slot_a} or {slot_b}?",
    "reschedule":
        "{first}, no problem at all — {slot_a} or {slot_b}? Either works for me.",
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

# Empty by design as of 2026-09-12. This file used to ship the six slots reconstructed
# from the August sent messages, and a reconstruction that regenerates itself is not a
# default, it is the tool inventing a commitment on Kenneth's behalf. Starting fresh
# means the times come from him -- --slots for one run, or this file for a standing week.
DEFAULT_AVAIL = {
    "_note": "Slots Kenneth has actually committed to. Nothing here is inferred from a "
             "past run. Empty is a valid state and means no draft may name a time.",
    "slots": [],
    "duration_mins": 40,
}

# A draft that names a time spends a slot. Every draft naming the SAME two times is
# how one Monday 2pm gets promised to thirty people, and the collision lands on the
# only stage that counts -- a held conversation. So offers rotate through the whole
# slot list, and the queue states its own capacity instead of implying it has none.
NEEDS_SLOT = ("owed_reply", "slot_unconfirmed", "gone_quiet", "reschedule",
              "time_passed")

# Priority is "what does this thread cost if I leave it alone another day."
STATES = ("gave_phone", "gave_email", "time_agreed", "time_passed", "reschedule",
          "owed_reply", "needs_email", "slot_unconfirmed", "gone_quiet")

# A time agreed this long ago is a date that has already been and gone. The thread is
# then a held or a no_show that never reached the ledger -- not a booking to confirm.
AGREED_STALE_DAYS = 7

# Past this, a draft that does not mention the silence reads as though no time passed.
# His sent history contains NO gap-acknowledging phrasing for a month-long delay -- the
# playbook's "no worries if that week got away from you" is him excusing THEIR delay,
# and his only "I'm following up" examples are two-day nudges in a stiffer register on
# another topic. So the queue flags the gap and leaves the line to him rather than
# inventing a voice he has never used.
GAP_FLAG_DAYS = 14


def slot_pairs(slots):
    """Non-overlapping two-slot offers, in the order the slots were written."""
    pairs = [(slots[i], slots[i + 1]) for i in range(0, len(slots) - 1, 2)]
    if len(slots) % 2:  # an odd trailing slot still gets offered
        pairs.append((slots[-1], slots[0]))
    return pairs or [("(set availability)", "(set availability)")]


def one_line(s, width=200):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    return s if len(s) <= width else s[:width - 1] + "..."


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


def load_availability(cli_slots=None):
    """Times come from Kenneth: --slots for one run, else the file. Never from a guess.

    A missing file is not an error and does not get scaffolded with invented times --
    it returns empty, and empty means no draft is allowed to name a time.
    """
    if cli_slots:
        return {"slots": cli_slots, "duration_mins": 40, "_source": "--slots"}, False
    if not AVAIL.exists():
        return dict(DEFAULT_AVAIL, _source="unset"), True
    try:
        got = json.loads(AVAIL.read_text(encoding=ENC))
        got["_source"] = str(AVAIL)
        return got, not got.get("slots")
    except Exception:
        return dict(DEFAULT_AVAIL, _source="unreadable"), True


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Appointment-setter work queue. Drafts only — never sends.")
    ap.add_argument("--messages", required=True)
    ap.add_argument("--me", required=True)
    ap.add_argument("--state", help="show only these states, comma separated")
    ap.add_argument("--names", action="store_true",
                    help="print one name per line and nothing else — pipes into "
                         "log_conversation.py --from-file")
    ap.add_argument("--max", type=int, default=100)
    ap.add_argument("--my-number",
                    help="the phone number to hand back on an off_platform thread. "
                         "Several appear in your export; this is never guessed.")
    ap.add_argument("--slots", help="times you can actually honour this week, comma "
                                    "separated, e.g. \"Mon 2pm,Tue 7:30pm,Wed 4pm\". "
                                    "Overrides availability.json for this run only.")
    a = ap.parse_args(argv)

    src = Path(a.messages)
    if not src.exists():
        print(f"not found: {src}", file=sys.stderr)
        return 1

    me = name_key(a.me)
    cli_slots = [s.strip() for s in (a.slots or "").split(",") if s.strip()]
    avail, fresh = load_availability(cli_slots)
    slots = avail.get("slots") or []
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

        theirs = [m for m in ms if name_key(m.get("FROM")) != me]
        their_last = (theirs[-1].get("CONTENT") or "") if theirs else ""

        # A decline and an agreed time outrank whose turn it is. Never re-pitch someone
        # who said no, even if he already replied after; and a time they accepted is a
        # booking that is missing from the ledger, not a thread to re-offer.
        if DECLINE_RE.search(their_last):
            state, pri = "declined", -1
        elif TIME_RE.search(their_last) and ACCEPT_RE.search(their_last):
            if days is not None and days > AGREED_STALE_DAYS:
                state, pri = "time_passed", 1
            else:
                state, pri = "time_agreed", 1
        # The rest only when they spoke last -- if he answered already, the old read holds.
        elif not mine_last and RESCHEDULE_RE.search(their_last):
            state, pri = "reschedule", 2
        # A phone handoff and an address handoff need different next messages. Lumping
        # them sent "here is my number, I'll text you" to someone who typed an email.
        elif not mine_last and OFF_PLATFORM_RE.search(their_last):
            state, pri = "gave_phone", 0
        elif not mine_last and EMAIL_RE.search(their_last):
            state, pri = "gave_email", 0
        elif not mine_last:
            state, pri = "owed_reply", 3
        elif they_named_time and not got_email:
            state, pri = "needs_email", 4
        elif offered:
            state, pri = "slot_unconfirmed", 5
        else:
            state, pri = "gone_quiet", 6

        queue.append({"pri": pri, "state": state, "who": who, "days": days,
                      "reply_class": rep.get("classification"),
                      "msgs": len(ms), "email": got_email,
                      "first": first_name(who), "their_last": their_last})

    queue.sort(key=lambda q: (q["pri"], -(q["days"] or 0)))

    # Assign before any --state filter: pasting one state's drafts must not re-offer
    # the same pair the other states already spent.
    pairs = slot_pairs(slots)
    spent = 0
    for q in queue:
        if q["state"] in NEEDS_SLOT:
            q["offer"] = pairs[spent % len(pairs)]
            spent += 1
        else:
            q["offer"] = None
        slot_a, slot_b = q["offer"] or ("", "")
        tmpl = DRAFTS.get(q["state"])
        q["draft"] = tmpl.format(
            first=q["first"] or "there", mins=mins, slot_a=slot_a, slot_b=slot_b,
            my_number=a.my_number or "(set --my-number)") if tmpl else ""

    # Declines leave the work queue entirely. They are printed once, at the end, so a
    # `no` is visible without ever sitting in a list of people to message again.
    declined = [q for q in queue if q["state"] == "declined"]
    queue = [q for q in queue if q["state"] != "declined"]

    if a.state:
        want = {s.strip() for s in a.state.split(",") if s.strip()}
        bad = want - set(STATES)
        if bad:
            print("unknown state(s): {}\nknown: {}".format(
                ", ".join(sorted(bad)), ", ".join(STATES)), file=sys.stderr)
            return 1
        queue = [q for q in queue if q["state"] in want]

    if a.names:
        for q in queue:
            print(q["who"])
        return 0

    named_now = sum(1 for q in queue if q["state"] in NEEDS_SLOT)
    if fresh and named_now:
        named = named_now
        print("!! NO AVAILABILITY SET. Nothing below names a time, so {} draft(s) are "
              "incomplete.".format(named))
        print("   The tool will not invent a slot -- a time you have not committed to is")
        print("   a no-show you caused. Give it times you can actually honour:")
        print("      --slots \"Mon 2pm,Tue 7:30pm,Wed 4pm,Thu 2pm\"    (this run only)")
        print("      or set \"slots\" in {}   (a standing week)".format(AVAIL))
        print()

    counts = defaultdict(int)
    for q in queue:
        counts[q["state"]] += 1
    print("SETTER QUEUE   {} open thread(s)   ({} already logged as an outcome)".format(
        len(queue), len(logged)))
    for s in STATES:
        if counts[s]:
            print("   {:<18} {:>3}".format(s, counts[s]))

    named = sum(1 for q in queue if q["state"] in NEEDS_SLOT)
    print()
    if slots:  # with nothing committed the banner above already says it, louder
        print("CAPACITY   {} draft(s) name a time · {} slot(s) from {} · {} distinct "
              "offer(s)".format(named, len(slots), avail.get("_source", "?"), len(pairs)))
        if named > len(slots):
            print("   {} named-time drafts against {} slots. Paste only what you can "
                  "honour — two yeses on one slot is a no-show you caused."
                  .format(named, len(slots)))
        print()

    for q in queue[:a.max]:
        print("-" * 72)
        print("{:<26} {:<18} {} days quiet · {} msgs · reply read as {}".format(
            q["who"][:26], q["state"], q["days"], q["msgs"], q["reply_class"]))
        if q["email"]:
            print("   (they gave an address in-thread — invite is possible once the "
                  "calendar is authorized)")
        if q["offer"] and slots:
            print("   offering {} / {}".format(*q["offer"]))
        if q["reply_class"] in ("question", "unclassified") and q["their_last"]:
            print("   READ FIRST, they said: " + one_line(q["their_last"]))
            print("   Answer that{}. Anything product-shaped goes to a licensed upline"
                  .format(" before the slot" if q["offer"] else ""))
            print("   — log handed_to_licensed and drop the thread.")
        if (q["days"] or 0) >= GAP_FLAG_DAYS and q["state"] != "time_passed":
            print("   {} days of silence and the draft does not mention it. There is no"
                  .format(q["days"]))
            print("   gap-acknowledging line in your sent history to draw on, so that")
            print("   sentence is yours to add, or to leave off deliberately.")
        if q["state"] in ("gave_email", "time_agreed"):
            print("   The invite is the next step and it is BLOCKED -- 0 of 7 calendar")
            print("   accounts hold a token. Send it from your own calendar by hand, or")
            print("   authorize an account first.")
        if q["state"] == "time_passed":
            print("   That date has passed. Log it before you re-offer:")
            print("      python bin/sop/log_conversation.py --person \"{}\" "
                  "--outcome held|no_show".format(q["who"]))
        print()
        print("   " + q["draft"])
        print()

    if declined and not a.state:
        print("-" * 72)
        print("DECLINED — {} thread(s). No draft, no slot, not in the queue above."
              .format(len(declined)))
        for q in declined:
            print("   {:<26} was read as '{}' by the classifier".format(
                q["who"][:26], q["reply_class"]))
            print("      they said: " + one_line(q["their_last"], 160))
        print("   Read each one yourself, then add it to bin/outbound/suppression.txt.")
        print("   A no in a warm network is only spent once — re-pitching it spends the")
        print("   relationship too, and this lane cannot buy another warm network.")
        print()

    print("-" * 72)
    print("DRAFTS ONLY. Nothing here sends. CLAUDE.md section 6 bans headless-SCHEDULED")
    print("LinkedIn actions; interactive driving is a routed path, so the manual paste is")
    print("a risk call about burst detection, not the rule. Log the result when it lands:")
    print("   python bin/sop/log_conversation.py --person \"<name>\" --outcome held")
    return 0


if __name__ == "__main__":
    sys.exit(main())
