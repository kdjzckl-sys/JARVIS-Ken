"""Checks for followup.py. py -3 -I os/auctus/outreach/test_followup.py

SEQUENCE=<path> checks a proposed sequence (e.g. sequence.proposed.json from the sales school) against the same
rules before anyone promotes it; the default is the live sequence.json."""
import datetime as dt
import os
import re
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("followup", HERE / "followup.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)
SEQ = json.loads(Path(os.environ.get("SEQUENCE") or HERE / "sequence.json").read_text(encoding="utf-8"))

bad = 0


def check(name, got, want):
    global bad
    if got != want:
        bad += 1
        print(f"FAIL {name}: got {got!r}, want {want!r}")


mon = dt.date(2026, 11, 23)
row = {"id": "x-co", "company": "X Co", "dm": "Jo Smith", "state": "NJ",
       "thread": {"greeting": "Hi Jo,", "last_sent": "2026-11-17", "entry_id": "E"}}

# every step x every sector renders, passes the voice check, never names a price, stays short
for step in range(2, 8):
    for sec in [k for k, v in SEQ["sectors"].items() if isinstance(v, dict)]:
        bodies = F.candidates(step, row, sec, SEQ, mon)
        check(f"fu{step} {sec} renders", bool(bodies), True)
        body, share, why = F.choose(bodies, [], [])
        check(f"fu{step} {sec} voice", (body is not None, why if body is None else []), (True, []))
        if body:
            check(f"fu{step} {sec} no braces left", "{" in body or "}" in body, False)
            check(f"fu{step} {sec} no price", "$" in body, False)
            check(f"fu{step} {sec} short", len(F.HV.words(body)) <= 90, True)
            # Kenneth 2026-11-21: a person having a conversation, not a sales sequence
            check(f"fu{step} {sec} no link", "http" in body, False)
            pitch = re.search(r"(?i)\b(we fix|we build|diagnostic|fixed fee|credited|calendar link|book a|reply \"|first thing we)\b", body)
            check(f"fu{step} {sec} no pitch words", pitch.group(0) if pitch else None, None)
            if step != 6:
                check(f"fu{step} {sec} no meeting ask outside email 6", bool(re.search(r"(?i)\bfree (?:mon|tue|wed|thu|fri)|\bwork for a call\b", body)), False)

# the greeting is the first email's own line; a generic inbox gets "Hi,"
check("greeting from thread", F.greeting(row), "Hi Jo,")
check("greeting fallback", F.greeting({"dm": "Dr. Dovid Friedman"}), "Hi Dovid,")
check("greeting owner", F.greeting({"dm": "Owner"}), "Hi,")
check("nickname", F.first_name('Reynold P. "Ren" Cicalese, CPA'), "Ren")

# when: same week names the day, the week before is "last week"
check("when same week", F.when_phrase("2026-11-24", dt.date(2026, 11, 26)), "Tuesday")
check("when last week", F.when_phrase("2026-11-17", mon), "last week")
check("when earlier this month", F.when_phrase("2026-11-05", mon), "earlier this month")

# ask days skip the weekend, Thanksgiving and the Friday after it
check("ask days Monday", F.ask_days(mon, set(SEQ["ask_skip_days"])), ("Tuesday", "Wednesday"))
check("ask days over Thanksgiving", F.ask_days(dt.date(2026, 11, 25), set(SEQ["ask_skip_days"])), ("Monday", "Tuesday"))

# the one soft invite (email 6) names two days; it never carries a link
b6, _, _ = F.choose(F.candidates(6, row, "title-escrow", SEQ, mon), [], [])
check("fu6 is the soft invite", bool(re.search(r"(?i)call|conversation|notes", b6)), True)
check("fu6 no link", "http" in b6, False)

# two same-sector leads on the same day don't get the same email
r2 = {**row, "id": "y-co", "thread": {**row["thread"], "greeting": "Hi Al,"}}
a, _, _ = F.choose(F.candidates(2, row, "real-estate", SEQ, mon), [], [])
b, share, _ = F.choose(F.candidates(2, r2, "real-estate", SEQ, mon), [a], [])
check("batch sameness under the cap", share <= F.MAX_SHARE, True)

print("followup tests: " + ("ok" if not bad else f"{bad} FAILED"))
sys.exit(1 if bad else 0)
