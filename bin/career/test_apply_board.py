#!/usr/bin/env python3
"""Tests for apply_board.py (the middle-path apply board, Kenneth 2026-10-28).

  py bin/career/test_apply_board.py      # exit 1 on any failure. Class C, no network.
"""
import datetime
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import apply_board as b  # noqa: E402

FAILS = []


def check(name, got, want):
    if got != want:
        FAILS.append("%s: got %r, want %r" % (name, got, want))


b.qq.TODAY = datetime.date(2026, 10, 28)


def role(**kw):
    d = {"_slug": "x", "role": "Summer Analyst", "status": "open", "_score": 80, "seat": "nyc",
         "location": "New York", "pay": "paid", "packet": "drafted", "applied": "", "eligible": "yes",
         "closes": "2026-11-06", "_closes": datetime.date(2026, 11, 6)}
    d.update(kw)
    return d


# Qualify filter: packet, applied, eligibility, then the queue's own scope rules.
check("ready passes", b.ready(role()), None)
check("no packet", b.ready(role(packet="")), "packet=(empty)")
check("already applied", b.ready(role(applied="2026-10-20")), "applied=2026-10-20")
check("ineligible", b.ready(role(eligible="no")), "eligible=no")
check("watch blocked", bool(b.ready(role(status="watch"))), True)
check("past close", bool(b.ready(role(_closes=datetime.date(2026, 10, 1)))), True)
check("undated kept", b.ready(role(closes="", _closes=None)), None)
check("away + self housing", b.ready(role(seat="away", track_class="st", housing="self", location="Boston")), None)
check("away + none housing", bool(b.ready(role(seat="away", track_class="st", housing="none", location="Boston"))), True)

# Packet parser: both heading generations, Q/A split, checklist, CV path join.
PK = """# T

## Packet

### Header
**X** **Time to submit: ~15 min.** Workday.

### Availability line
Paste: *"Full time in summer."*

#### Cover letter - paste
Dear Team,

I **built** a model.

#### Short-answer bank
**Why us? (<=100 words)** Because rates.

**Expected graduation:** May 2029. **GPA:** 3.9.

#### What's missing - you must supply
1. **The account.** Hunter never
   creates accounts.
- The transcript.

**CV to attach:** `Lionel, Kenneth Resume - S&T.pdf`

## Log
- not packet
"""
blocks, meta = b.parse_packet(PK)
kinds = [(x["title"].split(" ")[0], x["kind"]) for x in blocks]
check("block order", kinds, [("Header", "info"), ("Availability", "copy"), ("Cover", "copy"),
                             ("Short-answer", "answers"), ("What's", "missing")])
check("time to submit", meta["time_to_submit"], "~15 min")
check("cv joined", meta["cv_path"], str(b.RESUME_DIR / "Lionel, Kenneth Resume - S&T.pdf"))
check("availability text", blocks[1]["items"][0]["text"], "Full time in summer.")
check("letter verbatim minus markers", blocks[2]["items"][0]["text"], "Dear Team,\n\nI built a model.")
qa = blocks[3]["items"]
check("qa label", qa[0]["label"], "Why us? (<=100 words)")
check("qa answer", qa[0]["text"], "Because rates.")
check("facts line one unit", qa[1], {"label": "", "text": "Expected graduation: May 2029. GPA: 3.9."})
check("checklist wrapped", blocks[4]["items"][0], {"label": "", "text": "The account. Hunter never creates accounts."})
check("log excluded", any("not packet" in i["text"] for x in blocks for i in x["items"]), False)

if FAILS:
    print("FAIL (%d):" % len(FAILS))
    for f in FAILS:
        print("  - " + f)
    sys.exit(1)
print("PASS: apply_board tests")
