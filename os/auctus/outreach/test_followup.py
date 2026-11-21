"""Checks for followup.py. py -3 -I os/auctus/outreach/test_followup.py"""
import datetime as dt
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("followup", HERE / "followup.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)
SEQ = json.loads((HERE / "sequence.json").read_text(encoding="utf-8"))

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
for step in (2, 3, 4, 5):
    for sec in [k for k, v in SEQ["sectors"].items() if isinstance(v, dict)]:
        bodies = F.candidates(step, row, sec, SEQ, mon)
        check(f"fu{step} {sec} renders", bool(bodies), True)
        body, share, why = F.choose(bodies, [], [])
        check(f"fu{step} {sec} voice", (body is not None, why if body is None else []), (True, []))
        if body:
            check(f"fu{step} {sec} no braces left", "{" in body or "}" in body, False)
            check(f"fu{step} {sec} no price", "$" in body, False)
            check(f"fu{step} {sec} short", len(F.HV.words(body)) <= 90, True)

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

# Pacific leads get a Pacific time; step 4 carries the booking link
ca = {**row, "state": "CA"}
b4, _, _ = F.choose(F.candidates(4, ca, "title-escrow", SEQ, mon), [], [])
check("PT time", "Pacific" in b4, True)
check("fu4 link", "utm_content=fu4" in b4, True)

# two same-sector leads on the same day don't get the same email
r2 = {**row, "id": "y-co", "thread": {**row["thread"], "greeting": "Hi Al,"}}
a, _, _ = F.choose(F.candidates(2, row, "real-estate", SEQ, mon), [], [])
b, share, _ = F.choose(F.candidates(2, r2, "real-estate", SEQ, mon), [a], [])
check("batch sameness under the cap", share <= F.MAX_SHARE, True)

print("followup tests: " + ("ok" if not bad else f"{bad} FAILED"))
sys.exit(1 if bad else 0)
