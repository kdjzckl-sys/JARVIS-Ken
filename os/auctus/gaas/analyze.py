#!/usr/bin/env python3
"""Tempo analysis. Class C.

Two questions, in this order:

  1. How long IS the cycle?  Kaplan-Meier over the headline window, so deals
     still in flight count as "at least this long" instead of vanishing.

  2. Where are the removable days?  Per stage, the gap between the median dwell
     and the ENTITLEMENT -- the firm's own best-quartile dwell at that same
     stage, floored at the physical minimum.

The entitlement idea is the whole honesty mechanism. It never claims a day that
the client's own operation has not already demonstrated it can hit. If your
best quartile of listings goes live in 2 days and your median takes 9, seven of
those days are removable, and you proved it yourself. If your best quartile
also takes 9, the stage is not slack -- it is capacity, and no software fixes
it. Most cycle-compression pitches cannot tell those two apart.

Usage
  python analyze.py --client auctus-re --model auctus-re
"""
import argparse
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (CLIENTS, HERE, KM, fmt_days, parse_day, read_json,
                  read_jsonl, today_et, write_json)

MODELS = read_json(HERE / "cycle-models.json")["models"]


def load_model(model_id):
    if model_id not in MODELS:
        sys.exit("unknown model '%s' -- have %s" % (model_id, sorted(MODELS)))
    m = MODELS[model_id]
    order = {s["id"]: i for i, s in enumerate(m["stages"])}
    return m, order


def deal_stage_dates(events):
    """deal_id -> {stage: first entry date}"""
    out = defaultdict(dict)
    for e in events:
        d = parse_day(e.get("at"))
        if not d:
            continue
        cur = out[e["deal_id"]].get(e["stage"])
        if cur is None or d < cur:
            out[e["deal_id"]][e["stage"]] = d
    return out


def stage_observations(model, order, per_deal, asof):
    """stage_id -> [(dwell_days, observed, deal_id)]

    observed=True  the deal moved FORWARD out of this stage; we saw the exit.
    observed=False the deal is still sitting in it, or it died there. Either way
                   all we know is the dwell was at least this long.

    A deal that went `lost` is censored at the loss date rather than counted as
    an exit. Treating a dead deal as a fast exit is how you compress a cycle on
    paper by killing deals -- the exact artefact this engine exists to refuse.
    """
    lost = model.get("lost_stage")
    obs = defaultdict(list)
    for did, dates in per_deal.items():
        lost_at = dates.get(lost) if lost else None
        for s in model["stages"]:
            sid = s["id"]
            start = dates.get(sid)
            if not start or s["next"] is None:
                continue
            forward = [d for st, d in dates.items()
                       if st in order and order[st] > order[sid] and d >= start]
            if forward:
                obs[sid].append(((min(forward) - start).days, True, did))
            elif lost_at and lost_at >= start:
                obs[sid].append(((lost_at - start).days, False, did))
            else:
                obs[sid].append(((asof - start).days, False, did))
    return obs


def window_observations(model, order, per_deal, asof):
    """KM over the whole headline window, entry stage to exit stage.

    A deal that DIED is dropped here, not censored. That is a deliberate
    departure from the stage-level treatment and it needs saying out loud.

    At stage level a dead deal is informative: it sat in that stage for at least
    that long before it died, so it censors. At window level it is a different
    outcome entirely. If dead deals censor here, then any firm converting under
    50% of its leads has a median time-to-signed that is mathematically
    unreachable -- which is true, and useless, and describes every real estate
    firm on earth.

    So the window measures time-to-signed AMONG DEALS THAT SIGN, and the
    conversion rate is returned beside it, because a cycle time without a
    conversion rate next to it is half a fact and the wrong half. Cutting the
    cycle by killing marginal deals will show up in the conversion column.
    """
    entry, exit_ = model["headline_window"]
    lost = model.get("lost_stage")
    out, n_lost, n_signed = [], 0, 0
    for did, dates in per_deal.items():
        start = dates.get(entry)
        if not start:
            continue
        end = dates.get(exit_)
        forward = [d for st, d in dates.items()
                   if st in order and order[st] > order[exit_] and d >= start]
        if end and end >= start:
            out.append(((end - start).days, True))
            n_signed += 1
        elif forward:
            out.append(((min(forward) - start).days, True))
            n_signed += 1
        elif lost and dates.get(lost):
            n_lost += 1                      # dropped, not censored -- see above
        else:
            out.append(((asof - start).days, False))
    return out, {"reached_exit": n_signed, "died_before_exit": n_lost,
                 "still_in_flight": len(out) - n_signed}


def central(summ):
    """The number to plan against. Median when the curve reaches it, RMST when
    it does not. Never a mean over completed deals -- that is the censoring bug
    this whole module exists to avoid."""
    if summ["median_reached"]:
        return summ["median_days"], "median"
    return summ["rmst_days"], "rmst"


def usable(summ):
    """Is this curve allowed to carry a claim?

    An RMST computed on a curve that never descends is not a cycle time, it is
    the horizon with a decimal point. On the first run of this engine against
    Auctus's own pipeline it returned "364 days" off a 365-day horizon and a
    100% censoring rate, and the planner happily built a 62% reduction on top of
    it. That is the false-green this stack has shipped four times. The fix is
    this function and the fact that everything downstream checks it.
    """
    if summ["median_reached"]:
        return True, ""
    if summ["survival_at_horizon"] > 0.50:
        return False, ("insufficient follow-up: %d of %d never left the stage and the "
                       "survival curve is still at %.2f at the %dd horizon, so the median "
                       "is not merely large, it is unobserved"
                       % (summ["n_still_in_stage"], summ["n"],
                          summ["survival_at_horizon"], summ["rmst_horizon_days"]))
    return True, ""


def analyze(client, model_id):
    cdir = CLIENTS / client
    model, order = load_model(model_id)
    events = read_jsonl(cdir / "events.jsonl")
    if not events:
        sys.exit("no events at %s -- run ingest.py first" % (cdir / "events.jsonl"))
    asof = today_et()
    per_deal = deal_stage_dates(events)
    obs = stage_observations(model, order, per_deal, asof)

    entry, exit_ = model["headline_window"]
    win_obs, win_flow = window_observations(model, order, per_deal, asof)
    win_km = KM(win_obs)
    win = win_km.summary()
    win_central, win_basis = central(win)
    win_usable, win_why = usable(win)
    denom = win_flow["reached_exit"] + win_flow["died_before_exit"]
    win_flow["conversion_rate_of_decided"] = (
        round(win_flow["reached_exit"] / denom, 3) if denom else None)

    stages = []
    in_window = False
    for s in model["stages"]:
        sid = s["id"]
        if sid == entry:
            in_window = True
        rows = obs.get(sid, [])
        if not rows:
            if sid == exit_:
                in_window = False
            continue
        km = KM([(d, e) for d, e, _ in rows])
        summ = km.summary()
        c, basis = central(summ)
        st_usable, st_why = usable(summ)
        floor = s["floor_days"]
        p25 = summ["p25_days"]

        # The entitlement is the client's OWN best quartile. If the curve never
        # reaches the 25th percentile, that quartile has not happened yet and
        # there is no entitlement to compare against. Falling back to the floor
        # here -- which the first version of this file did -- declares the entire
        # dwell removable the moment the data gets thin. That is backwards: thin
        # data should shrink the claim, not maximise it.
        if p25 is None:
            entitlement, removable = None, None
            status = "no_entitlement: the 25th percentile is not reached, so the firm has " \
                     "not yet demonstrated a faster quartile at this stage"
        elif not st_usable:
            entitlement, removable = max(p25, floor), None
            status = st_why
        else:
            entitlement = max(p25, floor)
            removable = max(0.0, (c or 0.0) - entitlement)
            status = "ok"

        stages.append({
            "stage": sid,
            "name": s["name"],
            "next": s["next"],
            "external": s["external"],
            "floor_days": floor,
            "in_headline_window": in_window,
            "central_days": round(c, 1) if c is not None else None,
            "central_basis": basis,
            "usable_for_claims": removable is not None,
            "status": status,
            "entitlement_days": round(entitlement, 1) if entitlement is not None else None,
            "removable_days": round(removable, 1) if removable is not None else None,
            "km": summ,
        })
        if sid == exit_:
            in_window = False

    win_stages = [s for s in stages if s["in_headline_window"]]
    stage_sum = sum(s["central_days"] or 0 for s in win_stages)
    removable_total = sum(s["removable_days"] for s in win_stages
                          if s["removable_days"] is not None)
    removable_internal = sum(s["removable_days"] for s in win_stages
                             if s["removable_days"] is not None and not s["external"])
    unmeasurable = [s["stage"] for s in win_stages if s["removable_days"] is None]

    out = {
        "client": client,
        "model": model_id,
        "asof": asof.isoformat(),
        "deals_seen": len(per_deal),
        "headline_window": [entry, exit_],
        "window": {
            "km": win,
            "central_days": round(win_central, 1) if win_central is not None else None,
            "central_basis": win_basis,
            "usable_for_claims": win_usable,
            "why_not": win_why,
            "flow": win_flow,
        },
        "stages_without_entitlement": unmeasurable,
        "stage_sum_days": round(stage_sum, 1),
        "stage_sum_note": ("Sum of per-stage central estimates. This is NOT the median of the "
                           "total -- the sum of medians is not the median of the sum. It is the "
                           "decomposition that says WHERE the days are; window.central_days is "
                           "the number to quote."),
        "removable_days_total": round(removable_total, 1),
        "removable_days_internal_only": round(removable_internal, 1),
        "headroom_frac": round(removable_total / stage_sum, 3) if stage_sum else None,
        "headroom_frac_internal_only": round(removable_internal / stage_sum, 3) if stage_sum else None,
        "stages": stages,
    }
    write_json(cdir / "analysis.json", out)
    return out


def render(a):
    L = []
    L.append("cycle analysis -- %s / model %s / asof %s" % (a["client"], a["model"], a["asof"]))
    w = a["window"]
    L.append("  window %s -> %s" % tuple(a["headline_window"]))
    f = w["flow"]
    L.append("    n=%d  reached-exit=%d  in-flight=%d  died-before-exit=%d (dropped)"
             % (w["km"]["n"], f["reached_exit"], f["still_in_flight"], f["died_before_exit"]))
    L.append("    conversion of decided deals %s  (quote this beside the cycle time, always)"
             % ("--" if f["conversion_rate_of_decided"] is None
                else "%.0f%%" % (100 * f["conversion_rate_of_decided"])))
    L.append("    cycle time %s  [%s]" % (fmt_days(w["central_days"]), w["central_basis"]))
    if not w["usable_for_claims"]:
        L.append("    NOT USABLE FOR A CLAIM -- %s" % w["why_not"])
    L.append("")
    L.append("  %-24s %7s %7s %7s %9s %10s %6s" %
             ("stage", "n", "exits", "central", "entitle", "removable", "ext"))
    for s in a["stages"]:
        L.append("  %-24s %7d %7d %7s %9s %10s %6s%s" % (
            s["stage"], s["km"]["n"], s["km"]["n_left_stage"],
            fmt_days(s["central_days"]), fmt_days(s["entitlement_days"]),
            fmt_days(s["removable_days"]), "yes" if s["external"] else "-",
            "" if s["in_headline_window"] else "  (outside window)"))
    L.append("")
    for s in a["stages"]:
        if s["in_headline_window"] and not s["usable_for_claims"]:
            L.append("  ! %-22s no removable figure -- %s" % (s["stage"], s["status"]))
    L.append("  stage-sum %s | removable %s (%s of it inside our control)"
             % (fmt_days(a["stage_sum_days"]), fmt_days(a["removable_days_total"]),
                fmt_days(a["removable_days_internal_only"])))
    hf, hi = a["headroom_frac"], a["headroom_frac_internal_only"]
    L.append("  headroom %s total / %s internal-only"
             % ("--" if hf is None else "%.0f%%" % (100 * hf),
                "--" if hi is None else "%.0f%%" % (100 * hi)))
    if a["stages_without_entitlement"]:
        L.append("  headroom is computed only over the stages that HAVE an entitlement;")
        L.append("  %s contribute nothing because their best quartile is unobserved."
                 % ", ".join(a["stages_without_entitlement"]))
    if a["window"]["usable_for_claims"] and hf is not None and hf < 0.50:
        L.append("  VERDICT: a 50%% cut is NOT demonstrable from this data. The firm's own")
        L.append("           best quartile does not show that many removable days. Say so.")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Tempo -- cycle time and bottleneck entitlement")
    ap.add_argument("--client", required=True)
    ap.add_argument("--model", required=True)
    args = ap.parse_args()
    a = analyze(args.client, args.model)
    print(render(a))
    print("  -> %s" % (CLIENTS / args.client / "analysis.json"))


if __name__ == "__main__":
    main()
