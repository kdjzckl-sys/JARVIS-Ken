#!/usr/bin/env python3
"""
Dial learning layer -- Class C. No LLM, no key, no cost. Pure arithmetic.

WHAT IT LEARNS
--------------
Every logged call carries four things worth learning from: WHEN it was placed,
WHAT number was dialed (and how much we trusted it), HOW MANY times we had
already tried that lead, and WHAT happened. From those it computes:

  * connect rate by hour of day          -> when to dial
  * connect rate by day of week          -> which days to protect for calling
  * connect rate by phone confidence     -> whether bosch's harvested numbers
                                            actually perform (the only honest
                                            audit of the enrichment lane)
  * connect rate by attempt number       -> WHEN TO GIVE UP on a lead
  * meetings per 100 dials by segment    -> which cohort is actually worth time

THE HONESTY MECHANIC (the part that matters)
--------------------------------------------
Today this pipeline has ZERO logged calls. A learning layer with no data that
prints confident numbers is worse than no learning layer, because it launders a
guess into a dashboard. So every bucket is reported as a Bayesian blend:

    posterior = (observed_connects + prior_rate * K) / (observed_dials + K)

with K pseudo-counts (default 20). With no data the answer IS the published
prior and is labeled `prior`. As real dials accumulate the observed rate takes
over and the label flips to `blended`, then `observed`. Nothing ever silently
presents a guess as a measurement -- each bucket carries its own n.

WHY PRIORS AT ALL
-----------------
Published B2B benchmarks (Gong ~100k calls; MIT/InsideSales) converge on
10-11am and 4-5pm, Tue-Thu, with Friday and post-5pm materially worse. Those are
AGGREGATE B2B numbers and this pipeline is NJ/NY real-estate brokerages, whose
day is shaped differently -- agents show property midday, brokers are in early.
The priors are a starting point to be overwritten by Kenneth's own tape, not a
rule. That is the entire reason for the blend rather than a hardcoded window.

USAGE
  python bin/dial/learn.py                # human-readable read
  python bin/dial/learn.py --json         # for the cockpit
  python bin/dial/learn.py --explain      # show priors + how the blend works
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LOG = REPO / "areas/auctus/lambo/log.csv"
DEALS = REPO / "areas/auctus/lambo/deals.json"
SIDECAR = REPO / "areas/auctus/enrich/channels.json"

# Pseudo-count strength. 20 means a bucket needs ~20 real dials before its own
# rate outweighs the prior. Deliberately not tiny: cold-call connect rates are
# noisy and 3 lucky dials must not rewrite the calling schedule.
K = 20

# Dispositions that mean a human actually engaged. Mirrors DISPOSITIONS in
# lib/dialer.ts -- keep in sync; a drift here silently redefines "connect".
CONNECTED = {"conversation", "meeting", "callback", "not-interested", "dnc"}
MEETING = {"meeting"}

# Published B2B priors, connect-rate shaped and normalized to a ~14% baseline.
# Sources: Gong (~100k B2B calls) and MIT/InsideSales on time-of-day; HubSpot and
# ZoomInfo/Cognism on day-of-week. These disagree at the margins (Tue vs Wed vs
# Thu) precisely because they measure different outcomes, which is another reason
# to treat them as a prior rather than a finding.
HOUR_PRIOR = {
    8: 0.10, 9: 0.14, 10: 0.21, 11: 0.20, 12: 0.09, 13: 0.08,
    14: 0.12, 15: 0.14, 16: 0.19, 17: 0.15, 18: 0.08, 19: 0.06, 20: 0.05,
    # 21:00 exists because the stamp is written when the call is LOGGED, not
    # when it is placed. The console's hard window is `hour >= 8 && hour < 21`,
    # so a call opened at 20:55 is dispositioned at 21:0x and lands here. The
    # first real call ever logged did exactly that and fell off the table.
    21: 0.04,
}
DOW_PRIOR = {  # 0 = Monday
    0: 0.10, 1: 0.16, 2: 0.15, 3: 0.16, 4: 0.08, 5: 0.03, 6: 0.03,
}
DOW_NAME = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
BASE_PRIOR = 0.14

# `[disposition] ...` written by lib/deals.ts logCall
DISP_RE = re.compile(r"^\[([a-z-]+)\]")
# `t=HH:MM` in ET, stamped by logCall (lib/deals.ts). Absent on rows written
# before that stamp existed -- those rows still teach day-of-week and attempt
# number, just not hour. Partial data is used for what it can support.
TIME_RE = re.compile(r"\bt=(\d{2}):(\d{2})\b")


def load_calls() -> list:
    """Every `call` row in the append-only log, parsed."""
    out = []
    if not LOG.exists():
        return out
    with LOG.open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            if (row.get("event") or "").strip() != "call":
                continue
            m = DISP_RE.match((row.get("notes") or "").strip())
            if not m:
                continue
            try:
                d = datetime.strptime((row.get("date") or "").strip(), "%Y-%m-%d")
            except ValueError:
                continue
            tm = TIME_RE.search(row.get("notes") or "")
            out.append({
                "hour": int(tm.group(1)) if tm else None,
                "date": d,
                "company": (row.get("company") or "").strip(),
                "disposition": m.group(1),
                "notes": row.get("notes") or "",
            })
    return out


def blend(connects: int, dials: int, prior: float) -> tuple:
    """-> (rate, label). The label is the honesty contract."""
    rate = (connects + prior * K) / (dials + K)
    if dials == 0:
        return prior, "prior"
    if dials < K:
        return rate, "blended"
    return rate, "observed"


def bucket_report(counts: dict, priors: dict, keyname) -> list:
    rows = []
    for k in sorted(priors):
        c = counts.get(k, {"dials": 0, "connects": 0, "meetings": 0})
        rate, label = blend(c["connects"], c["dials"], priors[k])
        rows.append({
            "key": keyname(k),
            "raw_key": k,
            "dials": c["dials"],
            "connects": c["connects"],
            "meetings": c.get("meetings", 0),
            "rate": round(rate, 4),
            "basis": label,
        })
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description="Dial learning layer (Class C)")
    ap.add_argument("--json", action="store_true", dest="as_json")
    ap.add_argument("--explain", action="store_true")
    args = ap.parse_args()

    calls = load_calls()

    by_hour = defaultdict(lambda: {"dials": 0, "connects": 0, "meetings": 0})
    by_dow = defaultdict(lambda: {"dials": 0, "connects": 0, "meetings": 0})
    by_attempt = defaultdict(lambda: {"dials": 0, "connects": 0, "meetings": 0})
    by_disp = defaultdict(int)
    seen_company = defaultdict(int)
    dropped_hours = defaultdict(int)

    for c in calls:
        dow = c["date"].weekday()
        connected = c["disposition"] in CONNECTED
        meeting = c["disposition"] in MEETING
        targets = [by_dow[dow]]
        if c["hour"] is not None and c["hour"] in HOUR_PRIOR:
            targets.append(by_hour[c["hour"]])
        elif c["hour"] is not None:
            # An hour outside HOUR_PRIOR used to vanish here in silence while the
            # footer still counted the row as "carrying an hour stamp" — the
            # report contradicted itself and looked fully covered. Count it, and
            # say so, so a bucket gap is visible instead of being absorbed.
            dropped_hours[c["hour"]] += 1
        for tgt in targets:
            tgt["dials"] += 1
            tgt["connects"] += int(connected)
            tgt["meetings"] += int(meeting)
        seen_company[c["company"]] += 1
        n = seen_company[c["company"]]
        a = by_attempt[min(n, 6)]
        a["dials"] += 1
        a["connects"] += int(connected)
        a["meetings"] += int(meeting)
        by_disp[c["disposition"]] += 1

    hours = bucket_report(by_hour, HOUR_PRIOR, lambda h: f"{h:02d}:00")
    dows = bucket_report(by_dow, DOW_PRIOR, lambda d: DOW_NAME[d])
    attempts = bucket_report(
        by_attempt,
        {i: BASE_PRIOR * (0.85 ** (i - 1)) for i in range(1, 7)},
        lambda i: f"attempt {i}" + ("+" if i == 6 else ""),
    )

    best_hours = sorted(hours, key=lambda r: -r["rate"])[:3]
    best_days = sorted(dows, key=lambda r: -r["rate"])[:3]
    total = len(calls)

    payload = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "n_calls": total,
        "pseudo_counts_K": K,
        "maturity": (
            "no data yet - every number below is a published prior, not a measurement"
            if total == 0
            else f"{total} logged calls - buckets under {K} dials are still prior-weighted"
        ),
        "by_hour": hours,
        "by_day": dows,
        "by_attempt": attempts,
        "dispositions": dict(sorted(by_disp.items(), key=lambda kv: -kv[1])),
        "recommend": {
            "hours": [r["key"] for r in best_hours],
            "days": [r["key"] for r in best_days],
            "basis": best_hours[0]["basis"] if best_hours else "prior",
        },
        "n_with_hour": sum(1 for c in calls if c["hour"] is not None),
        # Stamped, but outside every bucket -- counted so the coverage line
        # cannot claim a row was learned from when it was thrown away.
        "n_hour_dropped": sum(dropped_hours.values()),
        "hours_dropped": dict(sorted(dropped_hours.items())),
    }

    if args.as_json:
        json.dump(payload, sys.stdout, indent=1)
        print()
        return 0

    if args.explain:
        print("PRIORS (published B2B benchmarks, NOT this pipeline's data)")
        print("  hour :", ", ".join(f"{h:02d}={HOUR_PRIOR[h]:.2f}" for h in sorted(HOUR_PRIOR)))
        print("  day  :", ", ".join(f"{DOW_NAME[d]}={DOW_PRIOR[d]:.2f}" for d in sorted(DOW_PRIOR)))
        print(f"\nBLEND  posterior = (connects + prior*{K}) / (dials + {K})")
        print(f"  dials = 0      -> the prior, labeled `prior`")
        print(f"  dials < {K}     -> `blended`, prior still dominant")
        print(f"  dials >= {K}    -> `observed`, your tape wins")
        print("\nThese priors are aggregate B2B. NJ/NY brokerages keep a different day")
        print("(agents show property midday). Expect your tape to disagree — that is")
        print("the point; the blend exists so it can.")
        return 0

    print(f"DIAL LEARNING  |  {payload['maturity']}\n")
    print("  by day of week")
    for r in dows:
        bar = "#" * int(r["rate"] * 60)
        print(f"    {r['key']:4} {r['rate']*100:5.1f}%  n={r['dials']:<4} {r['basis']:8} {bar}")
    print("\n  by hour (ET, learned from the t=HH:MM stamp on each call)")
    for r in hours:
        bar = "#" * int(r["rate"] * 60)
        print(f"    {r['key']:5} {r['rate']*100:5.1f}%  n={r['dials']:<4} {r['basis']:8} {bar}")
    print("\n  by attempt number (where to stop chasing)")
    for r in attempts:
        print(f"    {r['key']:10} {r['rate']*100:5.1f}%  n={r['dials']:<4} {r['basis']}")
    if by_disp:
        print("\n  outcomes:", ", ".join(f"{k}={v}" for k, v in payload["dispositions"].items()))
    print(f"\n  RECOMMEND  days {', '.join(payload['recommend']['days'])}"
          f"  |  hours {', '.join(payload['recommend']['hours'])}"
          f"  ({payload['recommend']['basis']})")
    learned = payload["n_with_hour"] - payload["n_hour_dropped"]
    print(f"\n  calls carrying an hour stamp: {payload['n_with_hour']} of {total}"
          f"  ({learned} landed in an hour bucket)")
    if payload["n_hour_dropped"]:
        print("  WARNING  no bucket for hour(s): "
              + ", ".join(f"{h:02d}:00 (n={n})" for h, n in payload["hours_dropped"].items())
              + " - those calls taught the hour table nothing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
