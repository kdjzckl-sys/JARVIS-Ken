#!/usr/bin/env python3
"""Tempo planner. Class C.

Takes the entitlement analysis and the learned effects and answers the only
question the client asked: can you actually halve it, and with what.

THE THREE RULES THAT MAKE THE NUMBER SURVIVE SCRUTINY

  1. No intervention may remove more time than the stage has REMOVABLE. The
     removable figure came from the client's own best quartile against a
     physical floor, so the ceiling on every claim is something they already did.

  2. Interventions on the same stage share one budget. Their shares are scaled
     to sum to at most 1.0. Ten tools each claiming 20% of the same stage is the
     single most common lie in an ops proposal and this is the line of code that
     refuses it.

  3. Days on an EXTERNAL stage -- lender, title, market absorption -- are
     reported but never committed. The SLA is written against internal days
     only. A brokerage that has been sold an appraisal turnaround before will
     test you on exactly this.

Usage
  python plan.py --client auctus-re --model auctus-re --target 0.5
"""
import argparse
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (CLIENTS, HERE, fmt_days, read_json, today_et, write_json)

CATALOGS = read_json(HERE / "interventions.json")["catalogs"]


def build_plan(client, model_id, target=0.50):
    cdir = CLIENTS / client
    analysis = read_json(cdir / "analysis.json")
    effects = read_json(cdir / "effects.json")
    if not analysis:
        sys.exit("no analysis.json -- run analyze.py first")
    if not effects:
        sys.exit("no effects.json -- run learn.py first")

    catalog = {iv["id"]: iv for iv in CATALOGS.get(model_id, [])}
    eff = {e["intervention"]: e for e in effects["effects"]}
    stages = {s["stage"]: s for s in analysis["stages"]}
    window_stages = {s["stage"] for s in analysis["stages"] if s["in_headline_window"]}

    # Rule 2 -- one shared budget per stage.
    by_stage = defaultdict(list)
    for ivid, iv in catalog.items():
        by_stage[iv["attacks"]].append(ivid)

    candidates, blocked = [], []
    for sid, ivids in by_stage.items():
        st = stages.get(sid)
        if not st:
            continue
        # Rule 1 has a precondition: a stage with no entitlement has no
        # removable figure, and an intervention cannot be sized against an
        # unknown. It is excluded from the plan and reported as excluded, not
        # sized off a prior against a made-up denominator.
        if st["removable_days"] is None:
            for i in ivids:
                blocked.append({"intervention": i, "name": catalog[i]["name"],
                                "stage": sid, "reason": st["status"]})
            continue
        raw = {i: (eff.get(i, {}).get("share_in_use")
                   or catalog[i]["prior_share_of_removable"]) for i in ivids}
        total = sum(raw.values())
        scale = 1.0 / total if total > 1.0 else 1.0
        for i in ivids:
            share = raw[i] * scale
            days = round(share * st["removable_days"], 2)   # Rule 1
            e = eff.get(i, {})
            candidates.append({
                "intervention": i,
                "name": catalog[i]["name"],
                "stage": sid,
                "external": st["external"],              # Rule 3
                "in_window": sid in window_stages,
                "share_applied": round(share, 3),
                "share_scaled_down": scale < 1.0,
                "days_removed": days,
                "basis": e.get("share_basis", catalog[i]["basis"]),
                "tier": e.get("tier", "no-data"),
                "build_days": catalog[i]["build_days"],
                "run_cost_mo": catalog[i]["run_cost_mo"],
                "deliverable": catalog[i]["deliverable"],
                "disproof": catalog[i]["disproof"],
            })

    baseline = analysis["window"]["central_days"] or 0.0
    baseline_usable = analysis["window"].get("usable_for_claims", True)
    # Efficiency order: days bought per build-day. A zero-build item is free
    # time and sorts first.
    candidates.sort(key=lambda c: (-(c["days_removed"] / max(c["build_days"], 0.25))))

    selected, removed_internal, removed_external = [], 0.0, 0.0
    for c in candidates:
        if not c["in_window"]:
            continue
        if removed_internal >= target * baseline and c["external"]:
            continue
        selected.append(c)
        if c["external"]:
            removed_external += c["days_removed"]
        else:
            removed_internal += c["days_removed"]
        if removed_internal >= target * baseline:
            break

    committed = removed_internal                      # Rule 3: internal only
    projected = max(0.0, baseline - committed)
    reduction = (committed / baseline) if baseline else 0.0

    measured_days = sum(c["days_removed"] for c in selected if c["tier"] == "measured")
    prior_days = committed + removed_external - measured_days

    if baseline <= 0:
        verdict, verdict_why = "NO BASELINE", "The window has no measurable cycle time yet."
    elif not baseline_usable:
        verdict = "NO BASELINE"
        verdict_why = (
            "There is no cycle time to halve yet. %s Until the curve descends, any "
            "percentage quoted against it is a percentage of the observation horizon, "
            "not of a cycle. The first deliverable is follow-up, not software."
            % analysis["window"].get("why_not", ""))
        blocked.extend({"intervention": c["intervention"], "name": c["name"],
                        "stage": c["stage"], "reason": "no usable baseline to size against"}
                       for c in candidates)
        selected, committed, projected, reduction = [], 0.0, baseline, 0.0
        removed_external = measured_days = prior_days = 0.0
    elif reduction >= target:
        verdict = "REACHABLE"
        verdict_why = ("The firm's own best quartile demonstrates %s of removable internal "
                       "days against a %s cycle." % (fmt_days(committed), fmt_days(baseline)))
    else:
        verdict = "PARTIAL"
        verdict_why = ("A %.0f%% cut is not demonstrable from this data. The entitlement "
                       "analysis supports %.0f%%. Selling the difference means selling days "
                       "the operation has never once hit."
                       % (100 * target, 100 * reduction))

    plan = {
        "client": client,
        "model": model_id,
        "built_at": today_et().isoformat(),
        "target_reduction": target,
        "baseline_days": round(baseline, 1),
        "committed_days_removed": round(committed, 1),
        "uncommitted_external_days": round(removed_external, 1),
        "projected_days": round(projected, 1),
        "reduction_achieved": round(reduction, 3),
        "verdict": verdict,
        "verdict_why": verdict_why,
        "evidence_split": {
            "days_from_measured_effects": round(measured_days, 1),
            "days_from_structural_priors": round(prior_days, 1),
            "note": ("Only the measured days are a result. The prior days are a hypothesis "
                     "with a build attached. Never merge these two figures in a proposal."),
        },
        "build_days_total": sum(c["build_days"] for c in selected),
        "run_cost_mo_total": sum(c["run_cost_mo"] for c in selected),
        "baseline_usable": baseline_usable,
        "selected": selected,
        "not_selected": [c for c in candidates if c not in selected],
        "blocked_no_entitlement": blocked,
    }
    write_json(cdir / "plan.json", plan)
    return plan


def render(p):
    L = []
    L.append("plan -- %s / model %s / target %.0f%%"
             % (p["client"], p["model"], 100 * p["target_reduction"]))
    L.append("  baseline %s -> projected %s   (%.0f%% cut, committed)"
             % (fmt_days(p["baseline_days"]), fmt_days(p["projected_days"]),
                100 * p["reduction_achieved"]))
    L.append("  VERDICT: %s" % p["verdict"])
    L.append("           %s" % p["verdict_why"])
    L.append("")
    L.append("  %-24s %-18s %8s %7s %-10s" %
             ("intervention", "stage", "days", "build", "evidence"))
    for c in p["selected"]:
        L.append("  %-24s %-18s %8s %6dd %-10s%s%s" % (
            c["intervention"], c["stage"], "-%.1f" % c["days_removed"],
            c["build_days"], c["tier"],
            "  [external, not committed]" if c["external"] else "",
            "  [share scaled down]" if c["share_scaled_down"] else ""))
    for b in p["blocked_no_entitlement"]:
        L.append("  blocked  %-22s %-18s %s" % (b["intervention"], b["stage"], b["reason"]))
    es = p["evidence_split"]
    L.append("")
    L.append("  evidence: %s from measured effects, %s from structural priors"
             % (fmt_days(es["days_from_measured_effects"]),
                fmt_days(es["days_from_structural_priors"])))
    L.append("  build %d days | run $%d/mo"
             % (p["build_days_total"], p["run_cost_mo_total"]))
    if es["days_from_measured_effects"] == 0:
        L.append("")
        L.append("  EVERY DAY IN THIS PLAN IS A PRIOR. It is a hypothesis with a build")
        L.append("  attached, and the proposal must say so in those words.")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Tempo -- what to build, and whether half is real")
    ap.add_argument("--client", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--target", type=float, default=0.50)
    args = ap.parse_args()
    p = build_plan(args.client, args.model, args.target)
    print(render(p))
    print("  -> %s" % (CLIENTS / args.client / "plan.json"))


if __name__ == "__main__":
    main()
