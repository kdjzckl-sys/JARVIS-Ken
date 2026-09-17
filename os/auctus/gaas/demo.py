#!/usr/bin/env python3
"""Generate the synthetic demo brokerage. Class C.

WHY THIS EXISTS AND WHAT IT IS NOT

Auctus has no real estate client yet, so the engine has never run against a
listing-side dataset with completed cycles in it. Without one there is no way to
show a prospect what the deliverable looks like, and no way to prove the planner
does anything except refuse.

So: a synthetic brokerage, generated from a fixed seed, stamped SYNTHETIC in
every artefact it touches. `docs/outreach-sop.md` is explicit that a proof block
may only be cited when it is marked available, and that the honest proof in this
business is the mechanism demo -- *"No client list yet. So here's the machine."*
This is the machine. It is not a case study, it is not a benchmark, and the
numbers in it describe nobody.

The generator writes a `synthetic.json` marker into the client directory and
report.py refuses to produce an unbannered client report when it finds one.

Usage
  python demo.py --client demo-brokerage --n 420
  python demo.py --as-export rehearsal.csv        # a raw, messy CRM export
"""
import argparse
import csv
import io
import os
import random
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import CLIENTS, HERE, read_json, today_et, write_json, write_jsonl

MODEL = "re-listing"
STAGES = [s["id"] for s in read_json(HERE / "cycle-models.json")["models"][MODEL]["stages"]]

# Base dwell in days per stage, as (median, spread). Chosen to look like a firm
# with an ordinary problem: the queue time and the launch lag are ugly, the
# appointment itself is fine, and the post-contract half is near its floor.
BASE = {
    "lead":                  (3.0, 1.1),
    "contacted":             (6.0, 0.9),
    "qualified":             (4.0, 1.0),
    "appointment_set":       (5.0, 0.8),
    "appointment_held":      (7.0, 1.0),
    "agreement_signed":      (8.0, 0.9),
    "live":                  (34.0, 0.8),
    "offer_accepted":        (21.0, 0.4),
    "contingencies_cleared": (6.0, 0.5),
}

# Which arm speeds which stage, and by how much, in the synthetic world only.
# The learner does not get told any of this -- it has to find it.
ARM_EFFECT = {
    "speed_to_lead":   ("lead", 0.35),
    "ai_qualifier":    ("contacted", 0.55),
    "direct_booking":  ("qualified", 0.35),
    "launch_kit":      ("agreement_signed", 0.40),
    "tx_coordinator":  ("offer_accepted", 0.85),
}

# The remaining catalog arms are recorded but have NO true effect. They are
# negative controls: a learner that "finds" one of these is producing a false
# positive, and testing eleven interventions at alpha 0.05 expects about half of
# one per run. That is what the FDR control in learn.py is for.
ARMS = sorted({iv["arm_field"] for iv in
               read_json(HERE / "interventions.json")["catalogs"][MODEL]})
NULL_ARMS = sorted(set(ARMS) - set(ARM_EFFECT))

# Probability a deal survives each stage rather than dying there.
SURVIVE = {
    "lead": 0.62, "contacted": 0.72, "qualified": 0.80, "appointment_set": 0.90,
    "appointment_held": 0.66, "agreement_signed": 0.99, "live": 0.88,
    "offer_accepted": 0.93, "contingencies_cleared": 0.97,
}

SOURCES = ["portal", "sign call", "referral", "farm", "open house"]


def generate(client, n, seed=20260916):
    rng = random.Random(seed)
    asof = today_et()
    start_window = 540          # opportunities spread over ~18 months

    events, deals = [], []
    for i in range(n):
        did = "OPP-%05d" % (i + 1)
        # Arms are assigned per deal and are NOT independent of the cohort on
        # purpose: referral leads are likelier to have the responder on. That
        # gives the confound detector something real to find.
        source = rng.choice(SOURCES)
        p_on = 0.55 if source == "referral" else 0.40
        arms = {a: rng.random() < p_on for a in ARMS}

        t = asof - timedelta(days=rng.randint(1, start_window))
        events.append({"deal_id": did, "at": t.isoformat(), "stage": "lead"})

        for sid in STAGES[:-1]:
            med, spread = BASE[sid]
            for arm, (target, mult) in ARM_EFFECT.items():
                if target == sid and arms[arm]:
                    med *= (1.0 - mult)
            dwell = max(0.0, rng.lognormvariate(0.0, spread) * med)
            t = t + timedelta(days=int(round(dwell)))
            if t > asof:
                break                                    # still in flight -> censored
            if rng.random() > SURVIVE[sid]:
                events.append({"deal_id": did, "at": t.isoformat(), "stage": "lost"})
                break
            nxt = STAGES[STAGES.index(sid) + 1]
            events.append({"deal_id": did, "at": t.isoformat(), "stage": nxt})

        deals.append({"deal_id": did, "title": did, "arms": arms,
                      "cohort": {"source": source}})

    cdir = CLIENTS / client
    events.sort(key=lambda e: (e["deal_id"], e["at"]))
    write_jsonl(cdir / "events.jsonl", events)
    write_jsonl(cdir / "deals.jsonl", deals)

    arm_balance = {}
    for d in deals:
        for a, on in d["arms"].items():
            c = arm_balance.setdefault(a, {"on": 0, "off": 0})
            c["on" if on else "off"] += 1
    from collections import Counter
    per_deal = Counter(e["deal_id"] for e in events)
    write_json(cdir / "arrival.json", {
        "client": client, "adapter": "synthetic", "ingested_at": asof.isoformat(),
        "events_written": len(events), "deals_written": len(deals),
        "deals_with_2plus_stages": sum(1 for v in per_deal.values() if v >= 2),
        "events_per_stage": dict(Counter(e["stage"] for e in events)),
        "arm_balance": arm_balance,
        "adapter_notes": {"synthetic": True, "seed": seed},
    })
    write_json(cdir / "synthetic.json", {
        "synthetic": True,
        "seed": seed,
        "generated": asof.isoformat(),
        "warning": ("Generated data. Describes no real firm. Every artefact produced from "
                    "this directory carries a SYNTHETIC banner and none of it may be cited "
                    "as a result, a benchmark or a case study."),
        "ground_truth_effects": {a: {"stage": s, "true_reduction": m}
                                 for a, (s, m) in ARM_EFFECT.items()},
        "true_null_arms": NULL_ARMS,
        "how_to_read": ("The learner is not shown any of this. Recovering the five real "
                        "effects and tiering the null arms as starved-or-learning is the "
                        "pass condition; promoting a null arm to `measured` is a false "
                        "positive and the run should be read as a warning about the gate."),
    })
    print("synthetic client %s: %d events over %d deals" % (client, len(events), len(deals)))
    print("  ground truth is recorded in synthetic.json -- the learner is not shown it,")
    print("  which makes this a test of whether the learner can recover it.")
    return cdir


# ---------------------------------------------------------------- raw export
# The headers a CRM actually ships, plus the four traps intake.py has to survive.
# Nothing here is cosmetic:
#   "Contacted"        a second, sparser column for a stage that already has one
#                      -- the CONTESTED path, which is the judgement that decides
#                      whether the report measures a first touch or a recency field
#   "Last Communication"  a recency date that must never become a stage
#   "Closing Price"    a money column whose NAME reads as the closing stage
#   "Lost Date"        a dead-deal marker, which belongs to conversion, not cycle
# Date formats are deliberately inconsistent across columns, because they are.
EXPORT_COLUMNS = [
    ("lead",                  "Created",                "us_time"),
    ("contacted",             "First Communication",    "us"),
    ("qualified",             "Qualified On",           "name"),
    ("appointment_set",       "Appt Scheduled",         "us"),
    ("appointment_held",      "Listing Appointment",    "us"),
    ("agreement_signed",      "Listing Agreement Date", "iso"),
    ("live",                  "Date On Market",         "us"),
    ("offer_accepted",        "Under Contract",         "us"),
    ("contingencies_cleared", "Contingencies Cleared",  "us"),
    ("closed",                "Closing Date",           "us"),
]
# Real catalog arm_fields only. An export column for an arm the catalog does not
# score arrives 0/N degenerate and reads as missing data rather than as a naming
# mistake -- which is how the first pass of this file wasted a learner slot.
EXPORT_ARMS = {
    "speed_to_lead":   "Auto Responder",
    "ai_qualifier":    "ISA Assigned",
    "direct_booking":  "Self Scheduled",
    "launch_kit":      "Photos Ordered",
    "tx_coordinator":  "TC Assigned",
    "cadence_enforced": "Action Plan",
}
_MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def _fmt(d, style, rng):
    if d is None:
        return ""
    if style == "iso":
        return d.isoformat()
    if style == "name":
        return "%s %d, %d" % (_MON[d.month - 1], d.day, d.year)
    if style == "us_time":
        return "%d/%d/%d %d:%02d %s" % (d.month, d.day, d.year,
                                        rng.choice([9, 10, 11, 1, 2, 7, 9]),
                                        rng.randint(0, 59), rng.choice(["AM", "PM"]))
    return "%02d/%02d/%d" % (d.month, d.day, d.year)


def to_export(path, client="demo-brokerage", n=420, seed=20260916):
    """Re-render the synthetic brokerage as a raw CRM export.

    This is the rehearsal surface for intake.py, and it is the only honest way
    to practise the handoff: the engine has never once seen a file it did not
    write itself, and the file a client sends is the single place the whole
    engagement can quietly go wrong. It carries the SYNTHETIC marker in its own
    column so a stray copy cannot be mistaken for a client export.
    """
    rng = random.Random(seed + 7)
    cdir = generate(client, n, seed)

    per_deal = {}
    for e in read_jsonl_rows(cdir / "events.jsonl"):
        per_deal.setdefault(e["deal_id"], {})[e["stage"]] = e["at"]
    arms_by_deal, cohort_by_deal = {}, {}
    for d in read_jsonl_rows(cdir / "deals.jsonl"):
        arms_by_deal[d["deal_id"]] = d.get("arms", {})
        cohort_by_deal[d["deal_id"]] = d.get("cohort", {})

    agents = ["A. Rivera", "M. Chen", "T. Okafor", "D. Walsh", "S. Petrova", "J. Kim"]
    offices = ["Main", "North", "Waterfront"]
    headers = (["Opportunity ID"] + [h for _, h, _ in EXPORT_COLUMNS]
               + ["Contacted", "Last Communication", "Lost Date", "Closing Price",
                  "Lead Source", "Assigned Agent", "Office"]
               + sorted(EXPORT_ARMS.values()) + ["_SYNTHETIC"])

    rows = []
    for did in sorted(per_deal):
        stages = per_deal[did]
        arms = arms_by_deal.get(did, {})
        row = {"Opportunity ID": did, "_SYNTHETIC": "GENERATED DATA -- NOT A REAL FIRM"}
        last = None
        for stage, header, style in EXPORT_COLUMNS:
            at = stages.get(stage)
            d = date(*[int(x) for x in at.split("-")]) if at else None
            row[header] = _fmt(d, style, rng)
            if d:
                last = d
        # The sparse duplicate: same event, logged a third of the time. Lower
        # coverage is exactly what has to beat an equal name match.
        c = stages.get("contacted")
        row["Contacted"] = (_fmt(date(*[int(x) for x in c.split("-")]), "us", rng)
                            if c and rng.random() < 0.33 else "")
        row["Last Communication"] = _fmt(
            last + timedelta(days=rng.randint(0, 30)) if last else None, "us", rng)
        lost = stages.get("lost")
        row["Lost Date"] = (_fmt(date(*[int(x) for x in lost.split("-")]), "us", rng)
                            if lost else "")
        row["Closing Price"] = ("$%s" % format(rng.randrange(310, 1450) * 1000, ",d")
                                if stages.get("closed") else "")
        row["Lead Source"] = cohort_by_deal.get(did, {}).get("source", "unknown")
        row["Assigned Agent"] = rng.choice(agents)
        row["Office"] = rng.choice(offices)
        for arm, header in EXPORT_ARMS.items():
            row[header] = "Yes" if arms.get(arm) else "No"
        rows.append(row)

    with io.open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=headers)
        w.writeheader()
        for r in rows:
            w.writerow({h: r.get(h, "") for h in headers})
    print("raw export -> %s  (%d rows x %d columns, SYNTHETIC)"
          % (path, len(rows), len(headers)))
    return path


def read_jsonl_rows(path):
    import json
    out = []
    with io.open(path, "r", encoding="utf-8-sig") as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def main():
    ap = argparse.ArgumentParser(description="Tempo -- generate the synthetic demo brokerage")
    ap.add_argument("--client", default="demo-brokerage")
    ap.add_argument("--n", type=int, default=420)
    ap.add_argument("--seed", type=int, default=20260916)
    ap.add_argument("--as-export", dest="as_export",
                    help="also write a raw, messy CRM export to this path (for intake.py)")
    args = ap.parse_args()
    if args.as_export:
        to_export(args.as_export, args.client, args.n, args.seed)
    else:
        generate(args.client, args.n, args.seed)


if __name__ == "__main__":
    main()
