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
"""
import argparse
import os
import random
import sys
from datetime import timedelta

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


def main():
    ap = argparse.ArgumentParser(description="Tempo -- generate the synthetic demo brokerage")
    ap.add_argument("--client", default="demo-brokerage")
    ap.add_argument("--n", type=int, default=420)
    ap.add_argument("--seed", type=int, default=20260916)
    args = ap.parse_args()
    generate(args.client, args.n, args.seed)


if __name__ == "__main__":
    main()
