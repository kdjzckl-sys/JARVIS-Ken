"""Auctus reel template ledger. Class C: no model, no network, no key.

Implements the eligibility test in decisions/2026-10-26-reels-autopost-after-proven-template.md
for the AUCTUS Instagram account only (PRISM keeps its own for @altdotego; a template proven on
one account never unlocks the other).

A template is ELIGIBLE when all three numeric conditions hold:
  1. >= 3 reels built on it, each hand-posted by Kenneth on the Auctus account
  2. each of those reels beat the account's median 7-day reach over its last 10 posts
     (fewer than 10 prior posts: the median of every prior post the ledger has)
  3. together they carry the highest (saves + shares) per 1,000 reached of any template tried
Condition 4 (Kenneth names it) is his word. This script NEVER prints PROVEN; the best it says is
ELIGIBLE, and the owning seat (TORQUE) proposes the candidate with these numbers.

Interpretation choices (flagged, not hidden):
  - Reach, saves and shares are read at day 7 after posting, the same window the kill condition uses.
  - "Last 10 posts" = the 10 posts with a 7-day read that went up BEFORE the reel, any format
    (carousels and stills count, because the decision says posts, not reels).
  - A row without a 7-day read is pending: it counts toward nothing until read.

Data: ledger.jsonl next to this file, one JSON object per post:
  {"id": "...", "posted": "YYYY-MM-DD", "kind": "reel|carousel|image",
   "template": "<name>|null", "by": "kenneth|auto", "reach_7d": int|null,
   "saves_7d": int|null, "shares_7d": int|null, "read_on": "YYYY-MM-DD"|null, "note": "..."}

Usage:
  python ledger.py add --id ID --posted YYYY-MM-DD --kind reel --template points [--by kenneth]
  python ledger.py read --id ID --reach N --saves N --shares N [--on YYYY-MM-DD]
  python ledger.py report            (default)
"""
import argparse
import datetime as dt
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "ledger.jsonl")
MIN_REELS = 3
READ_AGE_DAYS = 7


def load():
    rows = []
    if os.path.exists(LEDGER):
        with open(LEDGER, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError as e:
                    sys.exit(f"ledger.jsonl line {n}: {e}")
    return rows


def save(rows):
    tmp = LEDGER + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(tmp, LEDGER)


def is_read(r):
    return isinstance(r.get("reach_7d"), int) and r["reach_7d"] >= 0


def baseline(rows, reel):
    """Median 7-day reach of up to 10 read posts before this reel. None if no prior read post."""
    prior = sorted((r for r in rows if is_read(r) and r["id"] != reel["id"] and r["posted"] < reel["posted"]),
                   key=lambda r: r["posted"])[-10:]
    if not prior:
        return None, 0
    return statistics.median(r["reach_7d"] for r in prior), len(prior)


def report(rows):
    reels = [r for r in rows if r.get("kind") == "reel" and r.get("template")]
    templates = sorted({r["template"] for r in reels})
    print(f"Auctus reel template ledger: {len(rows)} posts logged, {len(reels)} reels on {len(templates)} templates")
    if not templates:
        print("No reels logged yet. Nothing is eligible. Kenneth posts by hand until a template proves out.")
        return 0
    stats = {}
    for t in templates:
        mine = [r for r in reels if r["template"] == t]
        hand = [r for r in mine if r.get("by", "kenneth") == "kenneth"]
        read = [r for r in hand if is_read(r) and isinstance(r.get("saves_7d"), int) and isinstance(r.get("shares_7d"), int)]
        beats, detail = 0, []
        for r in sorted(read, key=lambda r: r["posted"]):
            med, n = baseline(rows, r)
            ok = med is not None and r["reach_7d"] > med
            beats += ok
            detail.append(f"    {r['posted']} {r['id']}: reach {r['reach_7d']} vs median {med if med is not None else 'n/a'}"
                          f" (n={n}) {'BEAT' if ok else 'miss'}; saves {r['saves_7d']} shares {r['shares_7d']}")
        reach = sum(r["reach_7d"] for r in read)
        ss = sum(r["saves_7d"] + r["shares_7d"] for r in read)
        rate = (ss / reach * 1000) if reach else None
        stats[t] = dict(posted=len(hand), read=len(read), pending=len(hand) - len(read), beats=beats,
                        all_beat=(len(read) > 0 and beats == len(read)), rate=rate, detail=detail)
    rated = {t: s["rate"] for t, s in stats.items() if s["rate"] is not None}
    best = max(rated.values()) if rated else None
    for t in templates:
        s = stats[t]
        c1 = s["read"] >= MIN_REELS
        c2 = s["all_beat"]
        c3 = s["rate"] is not None and s["rate"] == best
        verdict = "ELIGIBLE (needs Kenneth to name it)" if (c1 and c2 and c3) else "not eligible"
        rate = f"{s['rate']:.1f}" if s["rate"] is not None else "n/a"
        print(f"\n[{t}] hand-posted {s['posted']} (read {s['read']}, pending {s['pending']}); "
              f"beat median {s['beats']}/{s['read']}; saves+shares per 1k reached {rate}")
        print(f"  1 >=3 reels read: {'yes' if c1 else 'no'} | 2 every one beat median: {'yes' if c2 else 'no'} | "
              f"3 best rate of any template: {'yes' if c3 else 'no'} | 4 Kenneth named it: his word -> {verdict}")
        for line in s["detail"]:
            print(line)
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    a = sub.add_parser("add")
    a.add_argument("--id", required=True)
    a.add_argument("--posted", required=True)
    a.add_argument("--kind", required=True, choices=["reel", "carousel", "image"])
    a.add_argument("--template")
    a.add_argument("--by", default="kenneth", choices=["kenneth", "auto"])
    a.add_argument("--note", default="")
    r = sub.add_parser("read")
    r.add_argument("--id", required=True)
    r.add_argument("--reach", type=int, required=True)
    r.add_argument("--saves", type=int, required=True)
    r.add_argument("--shares", type=int, required=True)
    r.add_argument("--on")
    sub.add_parser("report")
    args = ap.parse_args()
    rows = load()
    if args.cmd == "add":
        dt.date.fromisoformat(args.posted)
        if any(x["id"] == args.id for x in rows):
            sys.exit(f"{args.id} already in the ledger; not adding a duplicate")
        if args.kind == "reel" and not args.template:
            sys.exit("a reel needs --template (the whole point of this ledger)")
        rows.append({"id": args.id, "posted": args.posted, "kind": args.kind, "template": args.template,
                     "by": args.by, "reach_7d": None, "saves_7d": None, "shares_7d": None, "read_on": None,
                     "note": args.note})
        save(rows)
        print(f"added {args.id}; read it on or after {dt.date.fromisoformat(args.posted) + dt.timedelta(days=READ_AGE_DAYS)}")
        return 0
    if args.cmd == "read":
        hit = [x for x in rows if x["id"] == args.id]
        if not hit:
            sys.exit(f"{args.id} not in the ledger; add it first")
        on = dt.date.fromisoformat(args.on) if args.on else dt.date.today()
        age = (on - dt.date.fromisoformat(hit[0]["posted"])).days
        if age < READ_AGE_DAYS:
            sys.exit(f"{args.id} is {age} days old; the 7-day read isn't due yet")
        hit[0].update(reach_7d=args.reach, saves_7d=args.saves, shares_7d=args.shares, read_on=on.isoformat())
        save(rows)
        print(f"read {args.id}: reach {args.reach}, saves {args.saves}, shares {args.shares} (day {age})")
        return 0
    return report(rows)


if __name__ == "__main__":
    sys.exit(main())
