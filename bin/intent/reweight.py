"""The learning loop. Resolves intent scores against what the lead actually did,
then proposes new signal weights from the measured lift.

This is the part that makes it a LEARNING layer instead of a scoring script. The
weights in signals.json started as Kenneth's priors. Priors are a starting point,
not an answer -- the question "does an open ops req actually predict a reply?" is
empirical, and this answers it from the pipeline's own history.

TWO STAGES, deliberately separate:

  resolve   Every performance.jsonl row records the intent score at decision time
            and the lead's stage then. This walks forward: did the lead advance?
            Rows younger than the maturity window stay pending -- scoring a bet
            before it has had time to pay is how a learning layer teaches itself
            that nothing works.

  propose   For each signal type, lift = P(advance | present) / P(advance | absent).
            New weight = old * clamp(lift). Written to signals.proposed.json.

IT NEVER APPLIES ITSELF. Same contract as routing/apply.ps1: the loop stages, and
Kenneth ratifies. --apply refuses while signals.json has ratified_by_kenneth:false.

THE SAMPLE GATE IS THE WHOLE SAFETY STORY. Below MIN_RESOLVED resolved rows or
MIN_POSITIVE advances per arm, a type reports INSUFFICIENT and its weight is not
touched. A lift computed on four leads is noise wearing a decimal point, and
acting on it would bake one lucky week into the scoring engine permanently.

Usage:
  python bin/intent/reweight.py                  # resolve + report, write nothing
  python bin/intent/reweight.py --resolve        # write resolved outcomes back
  python bin/intent/reweight.py --propose        # write signals.proposed.json
  python bin/intent/reweight.py --apply          # promote proposal (needs ratify)
"""
import argparse
import os
import shutil
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (PERF, PROPOSED, TAXONOMY, TODAY, days_since, load_deals,  # noqa: E402
                  load_taxonomy, read_jsonl, write_json_atomic, write_jsonl_atomic)

# Pipeline order. Advancing past the stage held at scoring time is the outcome.
STAGE_RANK = {"sourced": 0, "contacted": 1, "replied": 2, "meeting": 3,
              "appointment": 3, "followup": 2, "proposal": 4, "won": 5, "lost": -1}

MATURITY_DAYS = 21   # a lead needs time to move before a zero means anything
MIN_RESOLVED = 40    # resolved rows in an arm before its rate is worth reading
MIN_POSITIVE = 5     # advances in an arm before its rate is worth reading
LIFT_FLOOR, LIFT_CEIL = 0.5, 2.0


def resolve(rows, deals_by_id):
    """Walk each pending decision forward. Returns (rows, counts)."""
    counts = defaultdict(int)
    for r in rows:
        if r.get("status") == "measured":
            counts["already"] += 1
            continue
        d = deals_by_id.get(r["id"])
        if not d:
            r.update(status="measured", outcome_value=0, outcome_at=TODAY,
                     outcome_note="lead no longer in the pipeline",
                     outcome_source="stage-advance")
            counts["dropped"] += 1
            continue
        then = STAGE_RANK.get(r.get("stage_at_score", ""), 0)
        now = STAGE_RANK.get(d.get("stage", ""), 0)
        if now > then:
            r.update(status="measured", outcome_value=1, outcome_at=TODAY,
                     outcome_note="advanced %s -> %s" % (r.get("stage_at_score"), d.get("stage")),
                     outcome_source="stage-advance")
            counts["advanced"] += 1
        elif now < 0:
            r.update(status="measured", outcome_value=0, outcome_at=TODAY,
                     outcome_note="marked lost", outcome_source="stage-advance")
            counts["lost"] += 1
        elif days_since(r.get("decided")) >= MATURITY_DAYS:
            r.update(status="measured", outcome_value=0, outcome_at=TODAY,
                     outcome_note="no movement in %d days" % MATURITY_DAYS,
                     outcome_source="stage-advance")
            counts["stalled"] += 1
        else:
            counts["immature"] += 1
    return rows, counts


def lift_table(rows, all_types):
    """P(advance | type present) vs P(advance | type absent), per type."""
    measured = [r for r in rows if r.get("status") == "measured"]
    out = {}
    for t in sorted(all_types):
        present = [r for r in measured if t in (r.get("types") or [])]
        absent = [r for r in measured if t not in (r.get("types") or [])]
        pw = sum(1 for r in present if r.get("outcome_value"))
        aw = sum(1 for r in absent if r.get("outcome_value"))
        rec = {"n_present": len(present), "n_absent": len(absent),
               "adv_present": pw, "adv_absent": aw,
               "rate_present": (pw / len(present)) if present else None,
               "rate_absent": (aw / len(absent)) if absent else None}
        enough = (len(present) >= MIN_RESOLVED and len(absent) >= MIN_RESOLVED
                  and pw >= MIN_POSITIVE and aw >= MIN_POSITIVE)
        rec["verdict"] = "OK" if enough else "INSUFFICIENT"
        rec["lift"] = (rec["rate_present"] / rec["rate_absent"]
                       if enough and rec["rate_absent"] else None)
        out[t] = rec
    return out, len(measured)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--resolve", action="store_true", help="write resolved outcomes back")
    ap.add_argument("--propose", action="store_true", help="write signals.proposed.json")
    ap.add_argument("--apply", action="store_true", help="promote the proposal (needs ratify)")
    args = ap.parse_args()

    tax = load_taxonomy()
    rows = read_jsonl(PERF)
    if not rows:
        sys.exit("reweight: %s is empty -- run score.py first" % os.path.relpath(PERF))
    deals_by_id = {d["id"]: d for d in load_deals()["deals"] if d.get("id")}

    rows, counts = resolve(rows, deals_by_id)
    print("resolve: %d rows | advanced %d | stalled %d | lost %d | dropped %d | "
          "still immature %d | previously measured %d"
          % (len(rows), counts["advanced"], counts["stalled"], counts["lost"],
             counts["dropped"], counts["immature"], counts["already"]))

    if args.resolve or args.propose or args.apply:
        if os.path.exists(PERF):
            shutil.copyfile(PERF, PERF + ".bak")
        write_jsonl_atomic(PERF, rows)
        print("  wrote resolved ledger (backup at %s.bak)" % os.path.basename(PERF))

    table, n_measured = lift_table(rows, tax["signals"].keys())
    print("\nlift table (%d measured rows; gate = %d per arm, %d advances per arm)"
          % (n_measured, MIN_RESOLVED, MIN_POSITIVE))
    print("%-20s %8s %8s %8s %8s %7s  %s"
          % ("type", "n(with)", "adv", "n(w/o)", "adv", "lift", "verdict"))
    for t, r in sorted(table.items(), key=lambda kv: -(kv[1]["lift"] or 0)):
        print("%-20s %8d %8d %8d %8d %7s  %s"
              % (t, r["n_present"], r["adv_present"], r["n_absent"], r["adv_absent"],
                 ("%.2f" % r["lift"]) if r["lift"] else "-", r["verdict"]))

    usable = [t for t, r in table.items() if r["verdict"] == "OK"]
    if not usable:
        print("\nNo type clears the sample gate yet. Nothing is proposed, and that is the")
        print("correct output -- a lift computed on a handful of leads is noise. Keep")
        print("scoring and working the pipeline; re-run this after outcomes accumulate.")
        if args.propose or args.apply:
            print("(--propose/--apply had nothing to write.)")
        return

    new = {k: dict(v) for k, v in tax["signals"].items()}
    changes = []
    for t in usable:
        lift = max(LIFT_FLOOR, min(LIFT_CEIL, table[t]["lift"]))
        old = new[t]["weight"]
        adj = round(old * lift, 1)
        if abs(adj - old) >= 0.5:
            new[t]["weight"] = adj
            changes.append((t, old, adj, table[t]["lift"]))
    print("\nproposed weight changes (%d types cleared the gate):" % len(usable))
    for t, old, adj, lift in changes:
        print("  %-20s %5.1f -> %5.1f   (measured lift %.2f)" % (t, old, adj, lift))
    if not changes:
        print("  none -- measured lift is within noise of the current weights")

    if args.propose or args.apply:
        prop = dict(tax)
        prop["signals"] = new
        prop["version"] = tax["version"] + 1
        prop["ratified_by_kenneth"] = False
        prop["_proposed"] = {
            "on": TODAY, "from_version": tax["version"], "measured_rows": n_measured,
            "evidence": {t: table[t] for t in usable},
            "note": "Staged by reweight.py. Review, then promote with --apply after "
                    "setting ratified_by_kenneth:true in signals.json.",
        }
        write_json_atomic(PROPOSED, prop)
        print("\nstaged -> %s" % os.path.relpath(PROPOSED))

    if args.apply:
        if not tax.get("ratified_by_kenneth"):
            print("\nREFUSED to apply: signals.json has ratified_by_kenneth:false.")
            print("The loop stages, Kenneth ratifies. Set it true, then re-run --apply.")
            sys.exit(2)
        shutil.copyfile(TAXONOMY, TAXONOMY + ".v%d.bak" % tax["version"])
        prop["ratified_by_kenneth"] = True
        write_json_atomic(TAXONOMY, prop)
        print("applied -> taxonomy now v%d (previous kept as .v%d.bak)"
              % (prop["version"], tax["version"]))


if __name__ == "__main__":
    main()
