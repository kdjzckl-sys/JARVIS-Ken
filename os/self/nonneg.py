"""The non-negotiables instrument -- Self OS's north star, made readable.

Class C: deterministic, no model calls, no keys, no network, no spend.

WHY THIS EXISTS. os/self/os.json declares the north star "non-negotiables held
per week" and decisions/2026-09-17-chairman-acting-cos-career-self.md carries the
kill check: "2026-11-17 -- if non-negotiables held per week is still not a number
anyone can read, this OS needs a loop, not a reader." Nothing in the repo has
ever written that series. os/AFFERENT.md ranks this third by human dependency and
names it the only signal in the fleet that cannot be reconstructed later: a call
log can be mined out of old notes, a night's sleep cannot.

PROVENANCE. Every row is `outcome_source: checkin`, already declared in
os/afferent.py's EXTERNAL set as "operator self-report of a real-world day".
Self-report is external because the event happened outside this repo and no agent
in it produced the answer. It is not a proxy -- and it is not measurement either,
so nothing here ever upgrades it to one.

A DAY WITH NO ROW IS UNKNOWN, NOT A MISS. Absence of evidence is reported as
coverage and never folded into the held/missed split. Scoring silence as failure
makes the series look worse than the week and teaches the operator to stop
recording. Scoring silence as success is the bug os/AFFERENT.md names: "a dud
leaves silence, so silence has to be collected on purpose or the dataset teaches
that everything works."

  python os/self/nonneg.py status
  python os/self/nonneg.py verify              # spec still matches the compass
  python os/self/nonneg.py checkin             # today, all six, interactive
  python os/self/nonneg.py record --id sleep --held yes [--day YYYY-MM-DD]
  python os/self/nonneg.py week [--week YYYY-Www]
"""
import argparse
import datetime
import json
import os
import sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SPEC = os.path.join(HERE, "spec.json")
STORE = os.path.join(HERE, "data", "checkins.jsonl")
COMPASS = os.path.join(ROOT, "compass.md")

# The repo's day boundary is Eastern, not UTC. Getting this wrong misattributes a
# late-night check-in to the following day, which for `sleep` is precisely the
# field it would corrupt. Same class of bug as the one lib/day.mjs fixed in JS.
ET = ZoneInfo("America/New_York")


def today():
    return datetime.datetime.now(ET).date()


def load_spec():
    with open(SPEC, encoding="utf-8") as f:
        return json.load(f)["non_negotiables"]


def verify(spec):
    """Every compass_line must still be in compass.md, verbatim.

    The compass is sacred and this file only reads it. But a quoted line is a
    silent dependency: if the compass is refreshed and a non-negotiable is
    reworded or dropped, this instrument would go on scoring a commitment that no
    longer exists. So the quote is checked, and a mismatch is an error.
    """
    with open(COMPASS, encoding="utf-8") as f:
        text = f.read()
    return [n["id"] for n in spec if n["compass_line"] not in text]


def read_rows():
    if not os.path.exists(STORE):
        return []
    rows = []
    with open(STORE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def latest_by_day(rows):
    """Append-only store, last write wins. History is kept; the read collapses."""
    out = {}
    for r in rows:
        out[(r["day"], r["id"])] = r
    return out


def record(nid, held, day=None, note=None):
    spec = load_spec()
    ids = {n["id"] for n in spec}
    if nid not in ids:
        sys.exit("unknown non-negotiable %r -- one of: %s" % (nid, ", ".join(sorted(ids))))
    d = day or today().isoformat()
    datetime.date.fromisoformat(d)
    row = {
        "day": d,
        "id": nid,
        "held": bool(held),
        "outcome_source": "checkin",
        "recorded_at": datetime.datetime.now(ET).isoformat(timespec="seconds"),
    }
    if note:
        row["note"] = note
    os.makedirs(os.path.dirname(STORE), exist_ok=True)
    with open(STORE, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return row


def week_bounds(week_id=None):
    if week_id:
        y, w = week_id.split("-W")
        monday = datetime.date.fromisocalendar(int(y), int(w), 1)
    else:
        t = today()
        monday = t - datetime.timedelta(days=t.weekday())
    return monday, monday + datetime.timedelta(days=6)


def score_week(week_id=None):
    spec = load_spec()
    seen = latest_by_day(read_rows())
    monday, sunday = week_bounds(week_id)
    t = today()
    days = [monday + datetime.timedelta(days=i) for i in range(7)]
    elapsed = [d for d in days if d <= t]
    remaining = len(days) - len(elapsed)

    results = []
    for n in spec:
        held = missed = unknown = 0
        for d in elapsed:
            r = seen.get((d.isoformat(), n["id"]))
            if r is None:
                unknown += 1
            elif r["held"]:
                held += 1
            else:
                missed += 1
        cad = n["cadence"]
        if cad["kind"] == "daily":
            need = "every day"
            if missed:
                state = "MISSED"
            elif unknown:
                state = "UNKNOWN"
            else:
                state = "HELD" if remaining == 0 else "ON TRACK"
        else:
            req = cad["n"]
            need = "%d+/week" % req
            if held >= req:
                state = "HELD"
            elif held + unknown + remaining < req:
                state = "MISSED"
            elif unknown:
                state = "UNKNOWN"
            else:
                state = "ON TRACK"
        # Per-day grid for the cockpit tile. "held" / "missed" / null, one cell
        # per day of the week -- a future day is null exactly like an unrecorded
        # past one, because neither is evidence of anything.
        grid = []
        for d in days:
            r = seen.get((d.isoformat(), n["id"]))
            grid.append(None if r is None else ("held" if r["held"] else "missed"))
        results.append({
            "id": n["id"], "need": need, "state": state,
            "held": held, "missed": missed, "unknown": unknown,
            "assumed": n["cadence_source"].startswith(("ASSUMED", "DERIVED")),
            "prompt": n["prompt"], "grid": grid,
            "cadence": cad, "cadence_source": n["cadence_source"],
            "compass_line": n["compass_line"],
        })

    # Two numbers, because os/self/os.json's target reads "7/7" and there are six
    # non-negotiables -- so 7/7 cannot mean "six items held". Both are reported
    # rather than picking one and quietly calling it the north star.
    daily_ids = [n["id"] for n in spec if n["cadence"]["kind"] == "daily"]
    clean = 0
    for d in elapsed:
        rs = [seen.get((d.isoformat(), i)) for i in daily_ids]
        if rs and all(r is not None and r["held"] for r in rs):
            clean += 1

    held_count = sum(1 for r in results if r["state"] in ("HELD", "ON TRACK"))
    total_slots = len(spec) * len(elapsed)
    known_slots = total_slots - sum(r["unknown"] for r in results)
    coverage = (known_slots / total_slots * 100) if total_slots else 0.0

    iso = monday.isocalendar()
    return {
        "week": "%d-W%02d" % (iso[0], iso[1]),
        "monday": monday.isoformat(), "sunday": sunday.isoformat(),
        "days": [d.isoformat() for d in days],
        "today": t.isoformat(),
        "elapsed": len(elapsed), "results": results,
        "days_clean": clean, "nonneg_held": held_count, "n_nonneg": len(spec),
        "coverage": coverage, "known_slots": known_slots, "total_slots": total_slots,
        # The cockpit must be able to show that the compass moved. A tile that
        # renders a confident number over a drifted spec is worse than a blank one.
        "compass_drift": verify(spec),
    }


def cmd_status():
    spec = load_spec()
    rows = read_rows()
    bad = verify(spec)
    print()
    print("  SELF -- NON-NEGOTIABLES")
    print()
    if bad:
        print("  [ERROR] compass drift -- no longer matching compass.md: %s" % ", ".join(bad))
        print("          Fix os/self/spec.json against the compass before trusting a score.")
        print()
    if not rows:
        print("  Store is EMPTY. 0 rows in os/self/data/checkins.jsonl.")
        print()
        print("  That is the honest state, not a failure of the instrument: the")
        print("  series has never been recorded. Nothing is backfilled here,")
        print("  because a night's sleep cannot be recovered from a daily note.")
        print()
        print("  Start it:  python os/self/nonneg.py checkin")
        print()
        return 0
    days = sorted({r["day"] for r in rows})
    print("  %d row(s)  %d day(s) recorded  %s -> %s" % (len(rows), len(days), days[0], days[-1]))
    print()
    return 0


def cmd_week(week_id):
    s = score_week(week_id)
    print()
    print("  WEEK %s   (%s -> %s, %d day(s) elapsed)"
          % (s["week"], s["monday"], s["sunday"], s["elapsed"]))
    print()
    for r in s["results"]:
        flag = " *" if r["assumed"] else ""
        detail = "held %d / missed %d / unknown %d" % (r["held"], r["missed"], r["unknown"])
        print("    %-14s %-10s %-9s  %s%s" % (r["id"], r["need"], r["state"], detail, flag))
    print()
    print("    non-negotiables meeting cadence : %d/6" % s["nonneg_held"])
    print("    days every daily one held       : %d/%d elapsed" % (s["days_clean"], s["elapsed"]))
    print("    coverage                        : %.0f%% (%d/%d slots recorded)"
          % (s["coverage"], s["known_slots"], s["total_slots"]))
    if any(r["assumed"] for r in s["results"]):
        print()
        print("    * cadence not stated in the compass -- see cadence_source in spec.json")
    print()
    return 0


def cmd_checkin(day):
    spec = load_spec()
    d = day or today().isoformat()
    seen = latest_by_day(read_rows())
    print()
    print("  CHECK-IN  %s" % d)
    print("  y / n / enter to skip (a skip stays UNKNOWN, which is not a miss)")
    print()
    n_rec = 0
    for n in spec:
        prev = seen.get((d, n["id"]))
        mark = ("  [recorded: %s]" % ("held" if prev["held"] else "missed")) if prev else ""
        try:
            ans = input("    %s%s " % (n["prompt"], mark)).strip().lower()
        except EOFError:
            print()
            print("  no tty -- use: record --id <id> --held yes|no")
            return 1
        if ans in ("y", "yes"):
            record(n["id"], True, d)
            n_rec += 1
        elif ans in ("n", "no"):
            record(n["id"], False, d)
            n_rec += 1
    print()
    print("  %d recorded." % n_rec)
    return cmd_week(None)


def main():
    p = argparse.ArgumentParser(description="Self OS non-negotiables (Class C)")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("status")
    sub.add_parser("verify")
    c = sub.add_parser("checkin")
    c.add_argument("--day")
    r = sub.add_parser("record")
    r.add_argument("--id", required=True)
    r.add_argument("--held", required=True, choices=["yes", "no", "true", "false"])
    r.add_argument("--day")
    r.add_argument("--note")
    w = sub.add_parser("week")
    w.add_argument("--week")
    w.add_argument("--json", action="store_true")
    a = p.parse_args()

    if a.cmd == "verify":
        bad = verify(load_spec())
        if bad:
            print("  DRIFT: %s no longer match compass.md verbatim." % ", ".join(bad))
            return 1
        print("  OK -- all 6 compass lines still match compass.md verbatim.")
        return 0
    if a.cmd == "record":
        row = record(a.id, a.held in ("yes", "true"), a.day, a.note)
        print(json.dumps(row) if getattr(a, "json", False)
              else "  recorded %s %s = %s"
              % (row["day"], row["id"], "held" if row["held"] else "missed"))
        return 0
    if a.cmd == "week":
        if a.json:
            print(json.dumps(score_week(a.week), ensure_ascii=False))
            return 0
        return cmd_week(a.week)
    if a.cmd == "checkin":
        return cmd_checkin(a.day)
    return cmd_status()


if __name__ == "__main__":
    sys.exit(main())
