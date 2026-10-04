"""Student founder residency at Seton Hall: the learning layer.

Class C. Offline, deterministic, no model, no keys.

    python os/self/eir/eir.py status            economics, deadlines, chain, next move
    python os/self/eir/eir.py learn             what the precedent corpus and the ledger say
    python os/self/eir/eir.py score <draft.md>  gate a pitch draft against the evidence
    python os/self/eir/eir.py log <seat> <event> [note]
                                                record an outcome (asked|met|yes|no|referred|silent|deferred)

Rules this file holds:
  - The ledger is append-only. A logged outcome is never rewritten.
  - learn() refuses to print a rate the ledger does not contain.
  - Nothing here sends anything. Kenneth sends every message himself.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "corpus"
LEDGER = HERE / "ledger.jsonl"

EVENTS = {"asked", "met", "yes", "no", "referred", "silent", "deferred"}

# Order of the ask. Sponsor first: a housing office never originates an academic program.
CHAIN = ["scherreik", "strawser", "calechman", "burnette", "van-norman"]
SEAT_LABEL = {
    "scherreik": "Susan Scherreik, CIE Director (sponsor)",
    "strawser": "Joyce Strawser, Stillman Dean",
    "calechman": "James Calechman, Director of Residence Life",
    "burnette": "Monica Burnette, VP Student Services",
    "van-norman": "Karen Van Norman, Dean of Students",
}

# Dated gates. INFERRED dates are marked; confirm before relying on them.
GATES = [
    ("2026-12-08", "RA applications for 2027-28 due (INFERRED from the 2025 cycle; info session attendance is REQUIRED)"),
    ("2027-02-15", "Pilot needs a yes from Residence Life before RA offers go out in early March (INFERRED)"),
    ("2027-04-26", "2027-28 housing application deadline (INFERRED from the 2026 cycle)"),
]


def _load(name: str) -> dict | list:
    p = CORPUS / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def _ledger() -> list[dict]:
    if not LEDGER.exists():
        return []
    return [json.loads(l) for l in LEDGER.read_text(encoding="utf-8").splitlines() if l.strip()]


def _today() -> dt.date:
    return dt.date.today()


# ---------------------------------------------------------------- economics
def economics() -> dict:
    shu = _load("seton-hall.json")
    r = shu["housing_rates_per_semester"]
    room, meal = r["double_core_halls"], r["meal_plan_U"]
    return {
        "room_year": 2 * room,
        "meal_year": 2 * meal,
        "sticker_year": 2 * (room + meal),
        "ra_benchmark_year": shu["ra_role"]["annual_value_2026_27_double"],
        # Marginal cost to SHU depends on whether the bed would otherwise be empty.
        # The occupancy rate is NOT FOUND, so both bounds are printed, never one.
        "marginal_if_bed_vacant": "meal plan food cost only (food cost share NOT FOUND - ask)",
        "marginal_if_bed_full": 2 * (room + meal),
    }


# ---------------------------------------------------------------- status
def status() -> None:
    e = economics()
    print("STUDENT FOUNDER RESIDENCY - Seton Hall - status", _today().isoformat())
    print()
    print(f"  The ask, sticker:  ${e['sticker_year']:,}/yr  (double ${e['room_year']:,} + Plan U ${e['meal_year']:,}, 2026-27 rates)")
    print(f"  RA benchmark:      ${e['ra_benchmark_year']:,}/yr  - the only housing-for-service deal SHU has on record")
    print(f"  Cost to SHU:       ${e['marginal_if_bed_full']:,} if the bed would have sold; near food cost if it would sit empty.")
    print("                     Occupancy is NOT FOUND. Ask Calechman for it before claiming the bed is free.")
    print()
    print("  Gates:")
    for d, what in GATES:
        days = (dt.date.fromisoformat(d) - _today()).days
        flag = "PASSED" if days < 0 else f"{days:>3}d"
        print(f"    {d}  {flag:>6}  {what}")
    print()
    led = _ledger()
    last = {}
    for row in led:
        last[row["seat"]] = row
    print("  Chain (sponsor first):")
    for s in CHAIN:
        row = last.get(s)
        state = f"{row['event']} {row['date']}" if row else "untouched"
        print(f"    {SEAT_LABEL[s]:<48} {state}")
    print()
    print("  Next move:", next_move(last))


def next_move(last: dict) -> str:
    for s in CHAIN:
        row = last.get(s)
        if row is None:
            return f"open {SEAT_LABEL[s]} - draft lives in pitch/; run `score` on it first."
        if row["event"] in {"no"}:
            return f"{s} said no. Read the reason in the ledger before going around them - skipping a sponsor's no kills the program, not just the ask."
        if row["event"] in {"asked", "silent", "deferred"}:
            return f"waiting on {s} ({row['event']} {row['date']}). Follow up once at +7 days, and keep the RA application alive in parallel."
    return "chain complete. Get the arrangement in writing (who funds, which hall, renewal check) before April housing selection."


# ---------------------------------------------------------------- learn
def learn() -> None:
    prec = _load("precedents.json")
    progs = prec.get("programs", []) if isinstance(prec, dict) else []
    print(f"PRECEDENT CORPUS  n={len(progs)} programs")
    if progs:
        for field in ("type", "funder", "leader_comp"):
            c = Counter(p.get(field, "NOT FOUND") for p in progs)
            print(f"  {field}:")
            for k, v in c.most_common():
                print(f"    {v:>3}  {k}")
        ver = sum(1 for p in progs if p.get("status") == "VERIFIED")
        print(f"  verified on the program's own page: {ver}/{len(progs)}")
        student_housing = [p for p in progs if p.get("student_gets_housing") is True]
        print(f"  programs where a STUDENT gets housing covered: {len(student_housing)}")
        for p in student_housing:
            print(f"    - {p['university']}: {p['name']} ({p.get('leader_comp')})")
    print()
    led = _ledger()
    print(f"OUTCOME LEDGER  n={len(led)} events")
    if not led:
        print("  No asks logged. There is no yes-rate to report, and this file will not invent one.")
        return
    by_event = Counter(r["event"] for r in led)
    for k, v in by_event.most_common():
        print(f"  {v:>3}  {k}")
    asks = [r for r in led if r["event"] == "asked"]
    answered = [r for r in led if r["event"] in {"yes", "no", "referred", "met"}]
    if asks:
        print(f"  response: {len(answered)}/{len(asks)} asks drew an answer (n too small to call a rate below 10)")


# ---------------------------------------------------------------- score
HARD = [
    (r"\bfeliciano\b", "Names the Feliciano Center - that is Montclair State. SHU's unit is the Center of Innovation and Entrepreneurship."),
    (r"\b(stipend|salary|paid position|hourly|compensat\w+ of \$)", "Asks for cash. SHU froze salaries for FY2027; a new paid line is the easiest no in the building."),
    (r"\b(i deserve|i've earned|you owe)\b", "Entitlement framing. The program has to read as institutional, not a personal favor."),
]
WARN = [
    (r"\bentrepreneur[- ]in[- ]residence\b|\bEIR\b", "Uses 'Entrepreneur in Residence' for a student. Everywhere else the title means an experienced founder - say 'student founder residency' or 'founding peer lead'."),
    (r"\bfree (housing|dorm|room)\b", "Says 'free'. Say 'housing grant equivalent to the RA grant' - it names a mechanism SHU already runs."),
]
PLUS = [
    (r"\b(pilot|one[- ]year|renew\w*|review at)\b", "pilot with a renewal check"),
    (r"\bpirates? (pitch|launchpad)\b|\bcenter of innovation and entrepreneurship\b|\bCIE\b", "names a real CIE program"),
    (r"\bresident assistant\b|\bRA grant\b|\broom and meal plan u\b", "anchors to the RA grant mechanism"),
    (r"\b(innovation hub|walsh library)\b", "uses existing space instead of asking for new space"),
    (r"\b(retention|occupancy|empty bed|vacant)\b", "addresses SHU's cost / housing-revenue problem"),
    (r"\bgebhardt\b|\bendow\w*\b|\bdonor\b", "names a non-operating funding source"),
]


def score(path: str) -> int:
    text = Path(path).read_text(encoding="utf-8")
    low = text.lower()
    shu = _load("seton-hall.json")
    plan_hits = [l for l in shu["strategic_plan_2025_30"]["usable_lines"] if l.lower() in low]
    words = len(re.findall(r"\b\w+\b", text))
    digits = len(re.findall(r"\b\d+\b", text))

    fails = [m for p, m in HARD if re.search(p, low, re.I)]
    warns = [m for p, m in WARN if re.search(p, text, re.I)]
    plus = [m for p, m in PLUS if re.search(p, low, re.I)]

    print(f"SCORE  {path}")
    print(f"  words {words}  numbers {digits}  plan-language anchors {len(plan_hits)}")
    for m in fails:
        print(f"  FAIL  {m}")
    for m in warns:
        print(f"  WARN  {m}")
    for m in plus:
        print(f"  +     {m}")
    if not plan_hits:
        print("  WARN  Quotes none of the 2025-30 plan's own lines. The plan never says 'entrepreneurship' - borrow its words (TiLE, experiential, faith and innovation).")
    if digits < 3:
        print("  WARN  Fewer than 3 numbers. Commit to deliverables an admin can check: workshops/semester, teams supported, students reached.")
    if words > 350 and "email" in path.lower():
        print("  WARN  First-touch email over 350 words. Ask for the meeting; the one-pager carries the detail.")
    verdict = "HOLD" if fails else ("REWRITE" if len(warns) + (not plan_hits) + (digits < 3) >= 2 else "SEND")
    print(f"  VERDICT {verdict}")
    return 1 if fails else 0


# ---------------------------------------------------------------- log
def log(seat: str, event: str, note: str = "") -> None:
    if seat not in SEAT_LABEL:
        sys.exit(f"unknown seat {seat!r}; one of {', '.join(CHAIN)}")
    if event not in EVENTS:
        sys.exit(f"unknown event {event!r}; one of {', '.join(sorted(EVENTS))}")
    row = {"date": _today().isoformat(), "seat": seat, "event": event, "note": note}
    with LEDGER.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")
    print("logged", row)


def main(argv: list[str]) -> int:
    if not argv or argv[0] == "status":
        status()
    elif argv[0] == "learn":
        learn()
    elif argv[0] == "score" and len(argv) > 1:
        return score(argv[1])
    elif argv[0] == "log" and len(argv) >= 3:
        log(argv[1], argv[2], " ".join(argv[3:]))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
