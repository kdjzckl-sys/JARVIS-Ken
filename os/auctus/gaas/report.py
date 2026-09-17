#!/usr/bin/env python3
"""Tempo report. Class C.

Writes two documents from the same stores, and the difference between them is
the product's integrity:

  report-internal.md  everything, priors included, confounds named.
  report-client.md    the deliverable. A number may appear here ONLY if the
                      learning layer tiered it `measured`. Everything else is
                      printed as a hypothesis with a build attached and the
                      word "projected" attached to it.

The rule is enforced in code, not in discipline, because discipline is what
fails on the call where the prospect is nodding.

Usage
  python report.py --client auctus-re --model auctus-re
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import CLIENTS, HERE, fmt_days, read_json, today_et, write_text

MODELS = read_json(HERE / "cycle-models.json")["models"]


def _load(client):
    cdir = CLIENTS / client
    a = read_json(cdir / "analysis.json")
    e = read_json(cdir / "effects.json")
    p = read_json(cdir / "plan.json")
    r = read_json(cdir / "arrival.json")
    if not all([a, e, p, r]):
        sys.exit("missing a store -- run the full chain: ingest, analyze, learn, plan")
    return cdir, a, e, p, r


def client_report(client, model_id, a, e, p, arrival, synthetic=None):
    m = MODELS[model_id]
    measured = [x for x in e["effects"] if x["tier"] == "measured"]
    L = []
    L.append("# Cycle Diagnostic — %s" % client)
    L.append("")
    if synthetic:
        # docs/outreach-sop.md: a proof block may be cited only when marked
        # available, and this repo has shipped fabricated figures before. A
        # generated dataset that reaches a prospect unlabelled is a case study
        # about a firm that does not exist.
        L.append("> ## ⚠ SYNTHETIC — MECHANISM DEMO, NOT A CASE STUDY")
        L.append("> Every figure below is generated from seed `%s`. It describes no real "
                 "firm, no real engagement and no real result. It exists to show what the "
                 "diagnostic produces, and it may not be cited as evidence of anything."
                 % synthetic.get("seed"))
        L.append("")
    if p["verdict"] == "NO BASELINE":
        L.append("> **This diagnostic returns no cycle time and therefore no reduction "
                 "figure.** %s" % p["verdict_why"])
        L.append("")
    L.append("*Generated %s from %d stage events across %d opportunities. "
             "Every figure below is computed from your own data; nothing is benchmarked "
             "against an industry average.*" % (p["built_at"], arrival["events_written"],
                                                a["deals_seen"]))
    L.append("")
    L.append("## 1. What your cycle actually is")
    L.append("")
    w = a["window"]
    L.append("**%s → %s: %s**" % (m["headline_window"][0], m["headline_window"][1],
                                  fmt_days(w["central_days"])))
    L.append("")
    f = w["flow"]
    conv = f["conversion_rate_of_decided"]
    L.append("**Conversion of decided opportunities: %s** (%d signed, %d died before signing)."
             % ("not yet measurable" if conv is None else "%.0f%%" % (100 * conv),
                f["reached_exit"], f["died_before_exit"]))
    L.append("")
    L.append("Those two numbers are quoted together and always will be. A sales cycle "
             "shortens beautifully if you stop working the hard deals, so a cycle time "
             "without a conversion rate beside it is half a fact and the wrong half.")
    L.append("")
    L.append("Measured by survival curve over %d opportunities, of which %d are still in "
             "flight. Deals still open are counted as *at least* their current age rather "
             "than dropped — dropping them is the standard way this number gets reported, "
             "and it understates every cycle it touches, because the deals still open are "
             "the slow ones. Opportunities that died before signing are excluded from the "
             "cycle figure entirely and counted in the conversion figure instead."
             % (w["km"]["n"], f["still_in_flight"]))
    L.append("")
    L.append("## 2. Where the days sit")
    L.append("")
    L.append("| Stage | Your median | Your best quartile | Removable | Whose clock |")
    L.append("|---|---:|---:|---:|---|")
    for s in a["stages"]:
        if not s["in_headline_window"]:
            continue
        L.append("| %s | %s | %s | **%s** | %s |" % (
            s["name"], fmt_days(s["central_days"]),
            "not yet observed" if s["entitlement_days"] is None else fmt_days(s["entitlement_days"]),
            "no figure" if s["removable_days"] is None else fmt_days(s["removable_days"]),
            "third party" if s["external"] else "yours"))
    L.append("")
    for s in a["stages"]:
        if s["in_headline_window"] and not s["usable_for_claims"]:
            L.append("- *%s carries no removable figure: %s*" % (s["name"], s["status"]))
    L.append("")
    L.append("**Removable** is the gap between your median and your own best quartile at "
             "that same stage, floored at the physical minimum. It is not an aspiration. "
             "It is time your operation has already demonstrated it can hit, on your own "
             "deals, and then failed to hit on the other three quarters.")
    L.append("")
    L.append("## 3. What we would build")
    L.append("")
    L.append("| Build | Attacks | Projected days removed | Evidence |")
    L.append("|---|---|---:|---|")
    for c in p["selected"]:
        tier = ("**measured**" if c["tier"] == "measured"
                else "projected — structural estimate, not yet measured")
        L.append("| %s | %s | %s | %s |" % (c["name"], c["stage"],
                                            "%.0fd" % c["days_removed"], tier))
    L.append("")
    for c in p["selected"]:
        L.append("- **%s** — %s" % (c["name"], c["deliverable"]))
    L.append("")
    L.append("## 4. The number, and what it is worth")
    L.append("")
    L.append("| | Days |")
    L.append("|---|---:|")
    L.append("| Cycle today | %s |" % fmt_days(p["baseline_days"]))
    L.append("| Committed reduction | %s |" % fmt_days(p["committed_days_removed"]))
    L.append("| Projected cycle | **%s** |" % fmt_days(p["projected_days"]))
    L.append("")
    L.append("**%.0f%% reduction — %s.**" % (100 * p["reduction_achieved"], p["verdict"]))
    L.append("")
    L.append(p["verdict_why"])
    L.append("")
    es = p["evidence_split"]
    if not measured:
        L.append("> **Read this before you read the number above.** None of the projected "
                 "days have been measured on your operation yet. Every one of them is a "
                 "structural estimate — reasoning about where queue time sits, not a result. "
                 "The instrumentation we install is what converts them into measured "
                 "numbers, and until it has run we will not claim otherwise. Any vendor "
                 "quoting you a percentage before they have seen a single one of your "
                 "stage timestamps is quoting you their last client's data or nobody's.")
    else:
        L.append("> Of the %s committed, **%s are measured** on your own data at p < 0.05, "
                 "and %s remain structural projections pending instrumentation."
                 % (fmt_days(p["committed_days_removed"]),
                    fmt_days(es["days_from_measured_effects"]),
                    fmt_days(es["days_from_structural_priors"])))
    L.append("")
    if p["uncommitted_external_days"] > 0:
        L.append("A further **%s** sit on stages driven by lenders, title and market "
                 "absorption. We will work them and we will report them, and they are "
                 "deliberately excluded from the committed figure and from the SLA. Nobody "
                 "can sell you an appraisal turnaround."
                 % fmt_days(p["uncommitted_external_days"]))
        L.append("")
    L.append("## 5. How you will know it worked")
    L.append("")
    L.append("The same survival curve, re-run monthly on the same stage definitions, "
             "against the baseline frozen on %s. Not a dashboard of activity — the one "
             "curve. Three conditions void the result and we will say so unprompted:"
             % p["built_at"])
    L.append("")
    L.append("1. **Cycle falls because volume fell.** Fewer, better leads shorten a cycle "
             "without improving anything. Reported alongside every cycle figure.")
    L.append("2. **Cycle falls because slow deals were culled.** Killing a stalled deal "
             "removes it from the average. Our curve censors rather than drops, which is "
             "what makes it immune to this — and we will show you the censoring rate.")
    L.append("3. **Stage definitions drifted.** If \"contacted\" quietly starts counting "
             "voicemails, the cycle shortens on paper. The definitions in section 2 are "
             "frozen at engagement start.")
    L.append("")
    return "\n".join(L)


def internal_report(client, model_id, a, e, p, arrival):
    L = []
    L.append("# Tempo internal — %s / %s" % (client, model_id))
    L.append("")
    L.append("_%s. Not for the client. Read the confounds._" % p["built_at"])
    L.append("")
    L.append("## Arrival")
    L.append("")
    L.append("- events %d over %d deals, %d with a measurable dwell"
             % (arrival["events_written"], arrival["deals_written"],
                arrival["deals_with_2plus_stages"]))
    for arm, c in sorted((arrival.get("arm_balance") or {}).items()):
        flag = "  DEGENERATE" if min(c["on"], c["off"]) == 0 else ""
        L.append("- arm `%s` on=%d off=%d%s" % (arm, c["on"], c["off"], flag))
    L.append("")
    L.append("## Learning layer")
    L.append("")
    L.append("Gates: n >= %d and exits >= %d in both arms, alpha %s."
             % (e["gates"]["min_n_per_arm"], e["gates"]["min_exits_per_arm"],
                e["gates"]["alpha"]))
    L.append("")
    L.append("| intervention | tier | on n/exits | off n/exits | days removed | p | worst cohort imbalance |")
    L.append("|---|---|---|---|---:|---:|---:|")
    for x in e["effects"]:
        imb = max(x["cohort_imbalance"].values()) if x["cohort_imbalance"] else 0
        L.append("| %s | %s | %d/%d | %d/%d | %s | %s | %.0f%% |" % (
            x["intervention"], x["tier"], x["n_on"], x["exits_on"],
            x["n_off"], x["exits_off"],
            "--" if x["days_removed"] is None else "%+.1f" % x["days_removed"],
            "--" if x["logrank"]["p"] is None else x["logrank"]["p"], 100 * imb))
    L.append("")
    for x in e["effects"]:
        if x["tier"] != "measured":
            L.append("- `%s` — %s" % (x["intervention"], x["why"]))
    L.append("")
    L.append("Quotable to a client today: **%s**"
             % (", ".join(e["quotable_to_client"]) or "nothing"))
    L.append("")
    L.append("## Plan")
    L.append("")
    L.append("- verdict **%s** — %s" % (p["verdict"], p["verdict_why"]))
    L.append("- baseline %s, committed -%s, projected %s (%.0f%%)"
             % (fmt_days(p["baseline_days"]), fmt_days(p["committed_days_removed"]),
                fmt_days(p["projected_days"]), 100 * p["reduction_achieved"]))
    L.append("- build %d days, run $%d/mo"
             % (p["build_days_total"], p["run_cost_mo_total"]))
    L.append("- measured days %s / prior days %s"
             % (fmt_days(p["evidence_split"]["days_from_measured_effects"]),
                fmt_days(p["evidence_split"]["days_from_structural_priors"])))
    L.append("")
    L.append("## Not selected")
    L.append("")
    for c in p["not_selected"]:
        L.append("- `%s` at %s — %.1fd, %dd build%s"
                 % (c["intervention"], c["stage"], c["days_removed"], c["build_days"],
                    "" if c["in_window"] else ", outside the headline window"))
    L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Tempo -- client and internal reports")
    ap.add_argument("--client", required=True)
    ap.add_argument("--model", required=True)
    args = ap.parse_args()
    cdir, a, e, p, arrival = _load(args.client)
    synthetic = read_json(cdir / "synthetic.json")
    write_text(cdir / "report-client.md",
               client_report(args.client, args.model, a, e, p, arrival, synthetic))
    write_text(cdir / "report-internal.md", internal_report(args.client, args.model, a, e, p, arrival))
    print("reports written")
    print("  -> %s" % (cdir / "report-client.md"))
    print("  -> %s" % (cdir / "report-internal.md"))
    if not e["quotable_to_client"]:
        print("  note: zero measured effects, so the client report leads with that in plain words.")


if __name__ == "__main__":
    main()
