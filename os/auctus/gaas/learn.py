#!/usr/bin/env python3
"""Tempo learning layer. Class C -- deterministic, no model, no key, no cost.

WHAT IT LEARNS
Per (stage, intervention): does the arm with the intervention switched ON leave
that stage faster than the arm with it off, by how many days, and is the
difference bigger than the noise. Log-rank on the two Kaplan-Meier curves, not a
difference of two averages, because the deals still in flight are exactly the
slow ones and dropping them manufactures the result.

WHY THE GATES ARE WHERE THEY ARE
docs/learning-layers-audit.md, 2026-08-25: two learning layers in this stack,
both correctly built, both starved, and both invisible because a starved learner
returns a clean plausible green. The gates below are copied from the one that
got it right (bin/intent/reweight.py): >= 40 observations AND >= 5 exits in BOTH
arms before anything is called a result.

  starved    an arm is too thin. Report insufficient_data and say what is missing.
  learning   gate cleared, difference not distinguishable from noise yet.
  measured   gate cleared, p < 0.05, and the ON arm is the faster one.

Only `measured` may appear in a client-facing number. report.py enforces that;
this file just labels honestly.

THE CONFOUND, STATED OUT LOUD
Nothing here is randomised. An intervention was switched on for the deals
somebody chose to switch it on for, and those deals are not a random sample. So
every effect carries association_only, and the cohort balance between arms is
measured and printed. A large imbalance means the number is about the cohort,
not the intervention.

Usage
  python learn.py --client auctus-re --model auctus-re
  python learn.py --client auctus-re --model auctus-re --explain phone-verified
"""
import argparse
import math
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (CLIENTS, HERE, KM, fmt_days, logrank, read_json, read_jsonl,
                  today_et, write_json)
from analyze import central, deal_stage_dates, load_model, stage_observations

CATALOGS = read_json(HERE / "interventions.json")["catalogs"]

MIN_N_PER_ARM = 40       # matches bin/intent/reweight.py
MIN_EXITS_PER_ARM = 5    # matches bin/intent/reweight.py
ALPHA = 0.05


def events_needed_for(hr, alpha=0.05, power=0.80):
    """Schoenfeld: total EXITS (not deals) needed to detect a hazard ratio at
    equal allocation. Printed so 'not yet' comes with a distance attached
    instead of an indefinite wait."""
    z_a, z_b = 1.959964, 0.841621
    lnhr = math.log(hr)
    if lnhr == 0:
        return None
    return int(math.ceil(4 * (z_a + z_b) ** 2 / (lnhr ** 2)))


def cohort_imbalance(on_ids, off_ids, deals):
    """Max absolute difference in cohort share between the arms, per cohort key.
    A crude measure on purpose -- it is a flag, not a correction."""
    by_id = {d["deal_id"]: d for d in deals}
    keys = set()
    for d in deals:
        keys.update((d.get("cohort") or {}).keys())
    out = {}
    for k in sorted(keys):
        def dist(ids):
            c = Counter((by_id[i].get("cohort") or {}).get(k, "unknown")
                        for i in ids if i in by_id)
            tot = sum(c.values()) or 1
            return {v: n / tot for v, n in c.items()}
        a, b = dist(on_ids), dist(off_ids)
        vals = set(a) | set(b)
        out[k] = round(max((abs(a.get(v, 0) - b.get(v, 0)) for v in vals), default=0.0), 3)
    return out


def learn(client, model_id):
    cdir = CLIENTS / client
    model, order = load_model(model_id)
    catalog = CATALOGS.get(model_id, [])
    events = read_jsonl(cdir / "events.jsonl")
    deals = read_jsonl(cdir / "deals.jsonl")
    if not events:
        sys.exit("no events -- run ingest.py first")
    if not deals:
        sys.exit("no deals.jsonl -- the learner has features but no arms to split on")

    asof = today_et()
    per_deal = deal_stage_dates(events)
    obs = stage_observations(model, order, per_deal, asof)
    arms_by_deal = {d["deal_id"]: (d.get("arms") or {}) for d in deals}
    analysis = read_json(cdir / "analysis.json", default={}) or {}
    removable_by_stage = {s["stage"]: s["removable_days"] for s in analysis.get("stages", [])}

    prev = read_json(cdir / "effects.json", default={}) or {}
    prev_effects = {e["intervention"]: e for e in prev.get("effects", [])}

    results = []
    for iv in catalog:
        sid, field = iv["attacks"], iv["arm_field"]
        rows = obs.get(sid, [])
        on, off, on_ids, off_ids = [], [], [], []
        unknown = 0
        for d, e, did in rows:
            a = arms_by_deal.get(did)
            if a is None or field not in a:
                unknown += 1
                continue
            (on if a[field] else off).append((d, e))
            (on_ids if a[field] else off_ids).append(did)

        n_on, n_off = len(on), len(off)
        x_on = sum(1 for _, e in on if e)
        x_off = sum(1 for _, e in off if e)
        km_on, km_off = KM(on), KM(off)
        s_on, s_off = km_on.summary(), km_off.summary()
        c_on, b_on = central(s_on) if n_on else (None, "none")
        c_off, b_off = central(s_off) if n_off else (None, "none")
        lr = logrank(on, off)

        delta = None
        if c_on is not None and c_off is not None:
            delta = round(c_off - c_on, 1)   # positive = ON arm is faster

        gate_ok = (n_on >= MIN_N_PER_ARM and n_off >= MIN_N_PER_ARM
                   and x_on >= MIN_EXITS_PER_ARM and x_off >= MIN_EXITS_PER_ARM)
        if not gate_ok:
            tier, why = "starved", (
                "need >=%d obs and >=%d exits per arm; have on %d/%d, off %d/%d"
                % (MIN_N_PER_ARM, MIN_EXITS_PER_ARM, n_on, x_on, n_off, x_off))
        elif not lr["usable"]:
            tier, why = "starved", lr["why"]
        elif lr["p"] is not None and lr["p"] < ALPHA and (delta or 0) > 0:
            tier, why = "measured", ""
        elif lr["p"] is not None and lr["p"] < ALPHA and (delta or 0) <= 0:
            tier, why = "measured", "SIGNIFICANT IN THE WRONG DIRECTION -- the ON arm is slower"
        else:
            tier, why = "learning", "gate cleared, p=%s is not below %s" % (lr["p"], ALPHA)

        imb = cohort_imbalance(on_ids, off_ids, deals) if (on_ids and off_ids) else {}
        collinear = sorted(k for k, v in imb.items() if v >= 0.99)
        if tier == "measured" and collinear:
            # The arm and a cohort variable are the same column wearing two
            # names. On the first real run `intent_hot` was derived from
            # qual.band and the cohort key `band` was the same field, so the
            # learner "measured" a 101-day effect of a variable on itself and
            # tiered it quotable. docs/outreach-sop.md calls this shape a
            # tautology wearing a score. It is not a downgrade to `learning`,
            # because more data will never fix it.
            tier = "confounded"
            why = ("perfectly collinear with cohort %s -- the arm and that cohort are the "
                   "same variable, so this measures nothing. Split the arm from the cohort "
                   "definition or drop one of them." % ", ".join(collinear))

        removable = removable_by_stage.get(sid)
        share = None
        if tier == "measured" and delta and removable:
            share = round(min(1.0, max(0.0, delta / removable)), 3)

        prior = iv["prior_share_of_removable"]
        rec = {
            "intervention": iv["id"],
            "name": iv["name"],
            "stage": sid,
            "arm_field": field,
            "observational": bool(iv.get("observational")),
            "association_only": True,
            "tier": tier,
            "why": why,
            "n_on": n_on, "exits_on": x_on,
            "n_off": n_off, "exits_off": x_off,
            "deals_without_arm_recorded": unknown,
            "central_on_days": c_on, "central_on_basis": b_on,
            "central_off_days": c_off, "central_off_basis": b_off,
            "days_removed": delta,
            "logrank": lr,
            "stage_removable_days": removable,
            "measured_share_of_removable": share,
            "prior_share_of_removable": prior,
            "share_in_use": share if share is not None else prior,
            "share_basis": "measured" if share is not None else iv["basis"],
            "exits_needed_total_for_2x": events_needed_for(2.0),
            "exits_have_total": x_on + x_off,
            "cohort_imbalance": imb,
            "collinear_with": collinear,
            "disproof": iv["disproof"],
            "updated": asof.isoformat(),
        }

        # A measured effect is never silently replaced by a prior. If the store
        # already held a measured number and this run cannot clear the gate, the
        # measured one survives and the regression is recorded. `project_deals_
        # stage_reconciler_lost_absorbing`: a correction logged is not applied,
        # and a result quietly un-applied is the same failure pointed backwards.
        old = prev_effects.get(iv["id"])
        if old and old.get("tier") == "measured" and tier != "measured":
            rec["superseded_note"] = (
                "a measured effect from %s is being retained; this run returned %s (%s)"
                % (old.get("updated"), tier, why))
            rec["retained_measured"] = {
                "days_removed": old.get("days_removed"),
                "measured_share_of_removable": old.get("measured_share_of_removable"),
                "updated": old.get("updated"),
            }
            rec["share_in_use"] = old.get("measured_share_of_removable") or rec["share_in_use"]
            rec["share_basis"] = "measured (retained from %s)" % old.get("updated")
        results.append(rec)

    # ---- multiple comparisons -------------------------------------------
    # Eleven interventions tested at alpha 0.05 in one run expects about half a
    # false positive per run, and a false positive here becomes a number on a
    # client proposal. Benjamini-Hochberg at q = alpha over the tests that
    # actually cleared the sample gate. A `measured` tier now requires BOTH a
    # raw p below alpha and survival of the FDR step.
    tested = [r for r in results if r["logrank"]["p"] is not None
              and r["tier"] in ("measured", "learning")]
    tested.sort(key=lambda r: r["logrank"]["p"])
    m = len(tested)
    cutoff = 0.0
    for i, r in enumerate(tested, start=1):
        if r["logrank"]["p"] <= (i / m) * ALPHA:
            cutoff = r["logrank"]["p"]
    for r in tested:
        r["bh_threshold"] = round(cutoff, 6)
        r["bh_tests_in_family"] = m
        r["survives_fdr"] = r["logrank"]["p"] <= cutoff
        if r["tier"] == "measured" and not r["survives_fdr"]:
            r["tier"] = "learning"
            r["why"] = ("raw p=%s clears alpha but does not survive Benjamini-Hochberg "
                        "across the %d tests in this run (threshold %.5f). One significant "
                        "result out of %d is what chance produces."
                        % (r["logrank"]["p"], m, cutoff, m))

    tiers = Counter(r["tier"] for r in results)
    out = {
        "client": client,
        "model": model_id,
        "ran_at": asof.isoformat(),
        "gates": {"min_n_per_arm": MIN_N_PER_ARM,
                  "min_exits_per_arm": MIN_EXITS_PER_ARM, "alpha": ALPHA},
        "tier_counts": dict(tiers),
        "quotable_to_client": [r["intervention"] for r in results if r["tier"] == "measured"],
        "effects": results,
        "history": (prev.get("history") or []) + [{
            "ran_at": asof.isoformat(), "tier_counts": dict(tiers),
            "measured": [r["intervention"] for r in results if r["tier"] == "measured"]}],
    }
    write_json(cdir / "effects.json", out)
    return out


def render(res, explain=None):
    L = []
    L.append("learning layer -- %s / model %s / %s"
             % (res["client"], res["model"], res["ran_at"]))
    g = res["gates"]
    L.append("  gate: >=%d obs and >=%d exits in BOTH arms, alpha %s"
             % (g["min_n_per_arm"], g["min_exits_per_arm"], g["alpha"]))
    L.append("")
    L.append("  %-22s %-9s %11s %11s %9s %8s" %
             ("intervention", "tier", "on n/exits", "off n/exits", "days-rm", "p"))
    for r in res["effects"]:
        L.append("  %-22s %-9s %11s %11s %9s %8s" % (
            r["intervention"], r["tier"],
            "%d/%d" % (r["n_on"], r["exits_on"]),
            "%d/%d" % (r["n_off"], r["exits_off"]),
            "--" if r["days_removed"] is None else "%+.1f" % r["days_removed"],
            "--" if r["logrank"]["p"] is None else r["logrank"]["p"]))
    L.append("")
    for r in res["effects"]:
        if r["tier"] == "starved":
            L.append("  ! %-20s insufficient_data -- %s" % (r["intervention"], r["why"]))
        elif r["tier"] == "confounded":
            L.append("  X %-20s CONFOUNDED -- %s" % (r["intervention"], r["why"]))
        elif r["tier"] == "learning":
            need = r["exits_needed_total_for_2x"]
            L.append("  ~ %-20s %s (have %d exits, ~%d needed to resolve a 2x effect)"
                     % (r["intervention"], r["why"], r["exits_have_total"], need))
        else:
            warn = ""
            imb = r["cohort_imbalance"]
            worst = max(imb.values()) if imb else 0
            if worst >= 0.20:
                warn = "  [COHORT IMBALANCE %.0f%% -- read as cohort, not cause]" % (100 * worst)
            L.append("  * %-20s %s days removed, p=%s%s%s"
                     % (r["intervention"], "%+.1f" % (r["days_removed"] or 0),
                        r["logrank"]["p"], warn,
                        ("  << " + r["why"]) if r["why"] else ""))
    if not res["quotable_to_client"]:
        L.append("")
        L.append("  NOTHING IS QUOTABLE TO A CLIENT YET. Zero measured effects.")
        L.append("  That is the correct output for this volume, not a failure. A number")
        L.append("  here before the gate clears would be the failure.")
    if explain:
        r = next((x for x in res["effects"] if x["intervention"] == explain), None)
        if not r:
            L.append("\n  no such intervention: %s" % explain)
        else:
            L.append("")
            L.append("  --- %s ---" % r["name"])
            L.append("  stage         %s" % r["stage"])
            L.append("  arm field     %s%s" % (r["arm_field"],
                     "  (OBSERVATIONAL -- nobody randomised this)" if r["observational"] else ""))
            L.append("  on  arm       n=%d exits=%d central=%s [%s]"
                     % (r["n_on"], r["exits_on"], fmt_days(r["central_on_days"]), r["central_on_basis"]))
            L.append("  off arm       n=%d exits=%d central=%s [%s]"
                     % (r["n_off"], r["exits_off"], fmt_days(r["central_off_days"]), r["central_off_basis"]))
            L.append("  log-rank      O-E=%s var=%s z=%s p=%s"
                     % (r["logrank"]["o_minus_e"], r["logrank"]["var"],
                        r["logrank"]["z"], r["logrank"]["p"]))
            L.append("  share in use  %.2f  (%s)" % (r["share_in_use"], r["share_basis"]))
            L.append("  cohort imbal  %s" % (r["cohort_imbalance"] or "n/a"))
            L.append("  arms missing  %d deals had no value recorded for this arm"
                     % r["deals_without_arm_recorded"])
            L.append("  disproof      %s" % r["disproof"])
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Tempo -- the data learning layer")
    ap.add_argument("--client", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--explain", help="one intervention id, in full")
    args = ap.parse_args()
    res = learn(args.client, args.model)
    print(render(res, args.explain))
    print("  -> %s" % (CLIENTS / args.client / "effects.json"))


if __name__ == "__main__":
    main()
