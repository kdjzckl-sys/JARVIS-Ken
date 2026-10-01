#!/usr/bin/env python3
"""Thread learning -- where the Primerica conversations actually died.

Class C. Stdlib only, no model, no keys, no network. Class A data in, counts out.

WHY THIS EXISTS
---------------
The lane has 0 held conversations against 41 replies, so there is no outcome to
fit a weight against. What IS on the tape is how far every thread got before it
stopped, and whose turn it was when it did. That is the learnable thing at zero
outcomes: not "what gets a yes" but "where do the yeses we already got leak out".

Every thread is scored on the furthest stage it reached:

    sent -> replied -> engaged -> time_offered -> commitment -> held

`commitment` means the person did something only an interested person does: gave
a phone or an address, or accepted a named time. A commitment that never became
`held` is a handoff the setter dropped, and that list is the whole point.

Each thread also gets a death reason: declined, held, or whose court the ball was
in at the end (`mine` = they spoke last and got no answer).

THE RULES
---------
* The decline / handoff / accept regexes are imported from bin/sop/setter_queue.py.
  One definition, so the queue and this report can never disagree about a thread.
* "As of" is the newest message in the export, never the wall clock -- the same
  export must always produce the same report.
* Rates print as x/n. Below N_FLOOR a percentage is not printed; a percentage of 4
  people is a story, not a rate.
* A zero is reported with its rule-of-three upper bound (3/n at ~95%), because
  "0 of 41" and "0 of 4" are different findings.

USAGE
  python os/auctus/roi/threads.py --messages <export>/messages.csv
  python os/auctus/roi/threads.py --messages <m.csv> --json
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "bin" / "sop"))
from setter_queue import (  # noqa: E402  -- one definition of each signal
    ACCEPT_RE, DECLINE_RE, EMAIL_RE, OFF_PLATFORM_RE, TIME_RE,
    load_jsonl, name_key, parse_dt,
)

ENC = "utf-8-sig"
PRIMERICA = REPO / "areas" / "primerica"
COHORT = PRIMERICA / "cohort-all.csv"
LEDGER = PRIMERICA / "conversations.jsonl"
ME = "Kenneth Lionel"
N_FLOOR = 20

STAGES = ("sent", "replied", "engaged", "time_offered", "commitment", "held")
HELD_OUTCOMES = {"held", "handed_to_licensed"}
csv.field_size_limit(10 ** 7)


def upper_bound(k: int, n: int) -> str:
    """Rule of three: a 0/n rate is below 3/n at ~95% confidence."""
    if n == 0:
        return "no data"
    if k == 0:
        return f"0/{n}  (true rate < {min(1.0, 3 / n):.0%} at ~95%)"
    if n < N_FLOOR:
        return f"{k}/{n}  (n<{N_FLOOR}, no rate)"
    return f"{k}/{n}  = {k / n:.0%}"


def arm_signature(text: str) -> str:
    """The template a first touch came from: drop the greeting line, keep the next
    8 words. Names and salutations vary per person; the body is the arm."""
    words = re.sub(r"[^a-z\s]", " ", (text or "").lower()).split()
    if words and words[0] in {"hi", "hey", "hello", "good"}:
        words = words[2:] if len(words) > 2 else []
    return " ".join(words[:8]) or "(empty)"


def load_cohort(path: Path) -> set[str]:
    if not path.exists():
        return set()
    with path.open(encoding=ENC, newline="") as f:
        return {name_key(r.get("Name")) for r in csv.DictReader(f) if r.get("Name")}


def load_threads(messages: Path) -> dict[str, list[dict]]:
    with messages.open(encoding=ENC, errors="replace", newline="") as f:
        rows = [r for r in csv.DictReader(f) if parse_dt(r.get("DATE"))]
    threads: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        threads[(r.get("CONVERSATION ID") or "").strip()].append(r)
    for ms in threads.values():
        ms.sort(key=lambda m: parse_dt(m.get("DATE")))
    return threads


def other_party(ms: list[dict], me: str) -> str:
    for m in ms:
        if name_key(m.get("FROM")) != me:
            return (m.get("FROM") or "").strip()
    for m in ms:
        to = (m.get("TO") or "").strip()
        if to and name_key(to) != me:
            return to
    return ""


def score_thread(ms: list[dict], me: str, outcome: str | None) -> dict | None:
    """One thread -> its furthest stage, its death, and the setter's latencies.
    Returns None for a thread Kenneth did not open (a thread they opened is inbound,
    not a first touch, and would inflate the reply rate)."""
    if not ms or name_key(ms[0].get("FROM")) != me:
        return None
    first_at = parse_dt(ms[0].get("DATE"))
    theirs = [m for m in ms if name_key(m.get("FROM")) != me]
    mine = [m for m in ms if name_key(m.get("FROM")) == me]
    their_text = [m.get("CONTENT") or "" for m in theirs]
    their_last = their_text[-1] if their_text else ""

    rec = {
        "who": other_party(ms, me),
        "first_touch_at": first_at.isoformat() if first_at else None,
        "arm": arm_signature(ms[0].get("CONTENT")),
        "msgs": len(ms),
        "their_msgs": len(theirs),
        "outcome": outcome,
        "stage": "sent",
        "death": None,
        "setter_latency_h": None,
        "last_at": parse_dt(ms[-1].get("DATE")),
    }
    if not theirs:
        rec["death"] = "theirs"          # never answered the first touch
        return rec

    rec["stage"] = "replied"
    first_reply = parse_dt(theirs[0].get("DATE"))
    answer = next((m for m in mine if parse_dt(m.get("DATE")) > first_reply), None)
    if answer:
        rec["setter_latency_h"] = round(
            (parse_dt(answer.get("DATE")) - first_reply).total_seconds() / 3600, 1)
    if len(theirs) >= 2:
        rec["stage"] = "engaged"
    after_reply = " ".join(m.get("CONTENT") or "" for m in mine
                           if parse_dt(m.get("DATE")) > first_reply)
    if TIME_RE.search(after_reply):
        rec["stage"] = "time_offered"
    committed = any(OFF_PLATFORM_RE.search(t) or EMAIL_RE.search(t)
                    or (TIME_RE.search(t) and ACCEPT_RE.search(t)) for t in their_text)
    if committed:
        rec["stage"] = "commitment"
    if outcome in HELD_OUTCOMES:
        rec["stage"] = "held"

    if outcome in HELD_OUTCOMES:
        rec["death"] = "held"
    elif any(DECLINE_RE.search(t) for t in their_text):
        # A decline anywhere ends the thread, even if pleasantries followed it.
        rec["death"] = "declined"
    elif name_key(ms[-1].get("FROM")) != me:
        rec["death"] = "mine"            # they spoke last; he never answered
    else:
        rec["death"] = "theirs"
    return rec


def analyse(messages: Path, cohort: Path = COHORT, ledger: Path = LEDGER,
            me_name: str = ME) -> dict:
    me = name_key(me_name)
    scope = load_cohort(cohort)
    outcomes: dict[str, str] = {}
    for row in load_jsonl(ledger):           # append-only: the last row wins
        outcomes[name_key(row.get("person"))] = row.get("outcome")

    threads = load_threads(messages)
    as_of = max((m["_dt"] for ms in threads.values() for m in
                 ({"_dt": parse_dt(x.get("DATE"))} for x in ms)), default=None)

    recs = []
    for ms in threads.values():
        who = other_party(ms, me)
        if scope and name_key(who) not in scope:
            continue
        r = score_thread(ms, me, outcomes.get(name_key(who)))
        if r:
            r["days_quiet"] = (as_of - r.pop("last_at")).days if as_of else None
            recs.append(r)
    return summarise(recs, as_of, scoped=bool(scope))


def summarise(recs: list[dict], as_of, scoped: bool) -> dict:
    rank = {s: i for i, s in enumerate(STAGES)}
    reached = {s: sum(1 for r in recs if rank[r["stage"]] >= rank[s]) for s in STAGES}

    replied = [r for r in recs if rank[r["stage"]] >= rank["replied"]]
    death = Counter((r["stage"], r["death"]) for r in replied)

    buckets = {"<1h": [], "1-24h": [], ">24h": [], "never": []}
    for r in replied:
        h = r["setter_latency_h"]
        key = ("never" if h is None else "<1h" if h < 1 else "1-24h" if h <= 24 else ">24h")
        buckets[key].append(rank[r["stage"]] >= rank["commitment"])

    arms = defaultdict(lambda: [0, 0])
    for r in recs:
        arms[r["arm"]][0] += 1
        arms[r["arm"]][1] += rank[r["stage"]] >= rank["replied"]

    dropped = sorted((r for r in recs if r["stage"] == "commitment"),
                     key=lambda r: r["days_quiet"] or 0)
    return {
        "as_of": as_of.isoformat() if as_of else None,
        "scoped_to_cohort": scoped,
        "threads": len(recs),
        "reached": reached,
        "death": {f"{s}|{d}": n for (s, d), n in sorted(death.items())},
        "setter_latency": {k: [sum(v), len(v)] for k, v in buckets.items()},
        "arms": {k: v for k, v in sorted(arms.items(), key=lambda kv: -kv[1][0])},
        "dropped_commitments": [
            {"who": r["who"], "days_quiet": r["days_quiet"], "death": r["death"],
             "outcome": r["outcome"]} for r in dropped],
    }


def render(s: dict) -> str:
    out = [f"THREAD LEARNING   Primerica   as of {s['as_of']}   "
           f"{s['threads']} first-touch threads"
           + ("" if s["scoped_to_cohort"] else "   [UNSCOPED -- no cohort file]"), ""]
    out.append("FUNNEL  (furthest stage reached; each line is x/n of the line above)")
    prev = None
    for st in STAGES:
        k = s["reached"][st]
        out.append(f"  {st:<13} {k:>4}   " + (upper_bound(k, prev) if prev is not None else ""))
        prev = k
    out += ["", "WHERE REPLIED THREADS DIED  (mine = they spoke last and got no answer)"]
    for key, n in sorted(s["death"].items(), key=lambda kv: -kv[1]):
        st, d = key.split("|")
        out.append(f"  {n:>3}  at {st:<13} ball in {d}")
    out += ["", "SETTER LATENCY  (your first answer after their reply -> reached commitment)"]
    for k, (hit, n) in s["setter_latency"].items():
        out.append(f"  {k:<6} {upper_bound(hit, n)}")
    out += ["", "FIRST-TOUCH ARMS  (reply rate by template body; n<%d prints no rate)" % N_FLOOR]
    for arm, (n, rep) in list(s["arms"].items())[:8]:
        out.append(f"  {upper_bound(rep, n):<36} {arm[:60]}")
    out += ["", f"COMMITMENTS THAT NEVER BECAME A CONVERSATION  ({len(s['dropped_commitments'])})"]
    for d in s["dropped_commitments"]:
        out.append(f"  {d['who']:<28} {d['days_quiet']:>4}d quiet   ball in {d['death']:<8} "
                   f"ledger: {d['outcome'] or '-'}")
    out += ["", "Counts from the export, not rates to project. Nothing here sends."]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Where the Primerica threads died. Class C.")
    ap.add_argument("--messages", required=True, help="LinkedIn export messages.csv")
    ap.add_argument("--cohort", default=str(COHORT))
    ap.add_argument("--me", default=ME)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    src = Path(a.messages)
    if not src.exists():
        print(f"not found: {src}", file=sys.stderr)
        return 1
    s = analyse(src, Path(a.cohort), LEDGER, a.me)
    print(json.dumps(s, indent=2) if a.json else render(s))
    return 0


if __name__ == "__main__":
    sys.exit(main())
