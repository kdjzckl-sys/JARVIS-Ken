#!/usr/bin/env python3
"""Tempo seam check. Class C. It RAISES.

docs/learning-layers-audit.md, section 3.2, is the reason this file exists:

  "The general shape of both failures in this document, and of the ground-truth
   seam that never fired, is a display path and a scoring path reading different
   stores with nothing reconciling them. Every such pair deserves one assertion.
   The rule that makes it work is that IT RAISES. A view nobody queries is the
   same as no check at all."

PropSignal ran 168 successful nightly jobs against an empty table. The ground
truth store sat at 0 bytes for months. The intent layer's four highest-weighted
signals have never fired once. In every case the surface was green.

So: nine assertions, every one of them on a joint between two stores, and a
non-zero exit when any of them breaks.

Usage
  python seam_check.py --client auctus-re --model auctus-re
"""
import argparse
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import CLIENTS, HERE, read_json, read_jsonl

CATALOGS = read_json(HERE / "interventions.json")["catalogs"]
MODELS = read_json(HERE / "cycle-models.json")["models"]


class Seam:
    def __init__(self):
        self.fails, self.warns, self.oks = [], [], []

    def check(self, name, ok, detail=""):
        (self.oks if ok else self.fails).append((name, detail))

    def warn(self, name, ok, detail=""):
        (self.oks if ok else self.warns).append((name, detail))


def run(client, model_id):
    cdir = CLIENTS / client
    s = Seam()

    events = read_jsonl(cdir / "events.jsonl")
    deals = read_jsonl(cdir / "deals.jsonl")
    arrival = read_json(cdir / "arrival.json", default={}) or {}
    analysis = read_json(cdir / "analysis.json", default={}) or {}
    effects = read_json(cdir / "effects.json", default={}) or {}
    plan = read_json(cdir / "plan.json", default={}) or {}
    catalog = CATALOGS.get(model_id, [])

    # 1 -- the store is not empty. The cheapest and most-missed check in the stack.
    s.check("events arrived", len(events) > 0, "%d events" % len(events))

    # 2 -- ingest's own count reconciles against the file it claims to have
    # written. This is the display-path / scoring-path assertion.
    s.check("arrival.json agrees with events.jsonl",
            arrival.get("events_written") == len(events),
            "arrival says %s, file has %d" % (arrival.get("events_written"), len(events)))

    # 3 -- a dwell needs two timestamps. One stage entry per deal is a store
    # that can never produce a single day of cycle time.
    two_plus = arrival.get("deals_with_2plus_stages", 0)
    s.check("some deal has 2+ stage entries", two_plus > 0,
            "%d deals have a measurable dwell" % two_plus)

    # 4 -- every arm the catalog scores must actually be recorded on deals.
    # This is exactly the PropSignal failure: the scorer read a column nothing
    # ever wrote, and returned zero in silence.
    #
    # On a CLIENT export the set splits in two and the difference is the whole
    # point of the check. An arm that mapping.json CLAIMED and that never
    # reached deals.jsonl is the PropSignal bug and still fails. An arm the
    # client's CRM simply does not have was never claimed by anything -- that is
    # a fact about the firm, not a broken joint, and it has one consequence
    # worth stating out loud: that intervention can never be `measured` here, so
    # every plan line resting on it stays a structural prior for the life of the
    # engagement. Failing on it would train us to ignore a red seam check, which
    # is worse than the thing the check was built to catch.
    recorded = set()
    for d in deals:
        recorded.update((d.get("arms") or {}).keys())
    declared = {iv["arm_field"] for iv in catalog}
    missing = sorted(declared - recorded)

    mapping = read_json(cdir / "mapping.json", default={}) or {}
    claimed = set((mapping.get("arm_columns") or {}).values())
    is_client_export = arrival.get("adapter") == "csv" and bool(claimed)

    if is_client_export:
        broken = sorted(a for a in missing if a in claimed)
        absent = sorted(a for a in missing if a not in claimed)
        s.check("every arm mapping.json claimed reached deals.jsonl", not broken,
                "claimed but never written: %s" % broken if broken
                else "all %d claimed arms present" % len(claimed))
        s.warn("catalog arms this client's CRM does not carry", not absent,
               "priors only, never measurable here: %s" % absent if absent
               else "client carries the full catalog")
    else:
        s.check("every declared arm is recorded on deals", not missing,
                "never written: %s" % missing if missing else "all %d present" % len(declared))

    # 5 -- an arm that is always on, or always off, is a column with no
    # information. Warn per arm; fail only if the learner has nothing at all.
    bal = arrival.get("arm_balance", {})
    degenerate = [a for a, c in bal.items() if min(c.get("on", 0), c.get("off", 0)) == 0]
    s.warn("no degenerate arms", not degenerate, "degenerate: %s" % degenerate)
    s.check("at least one arm can split the data",
            bool(bal) and len(degenerate) < len(bal),
            "%d of %d arms have both sides" % (len(bal) - len(degenerate), len(bal)))

    # 6 -- the learner scored everything it was handed. A learner that silently
    # skips a catalog entry looks identical to one that found nothing.
    s.check("learner scored every catalog entry",
            len(effects.get("effects", [])) == len(catalog),
            "%d scored / %d in catalog" % (len(effects.get("effects", [])), len(catalog)))

    # 7 -- THE APPLY CHECK. `project_deals_stage_reconciler_lost_absorbing`: a
    # correction logged is not a correction applied. Every day the plan claims
    # must trace back to removable time that analysis.json actually found.
    removable = {st["stage"]: st["removable_days"] for st in analysis.get("stages", [])}
    overclaims = []
    per_stage = {}
    for c in plan.get("selected", []):
        per_stage[c["stage"]] = per_stage.get(c["stage"], 0.0) + c["days_removed"]
    for sid, claimed in per_stage.items():
        avail = removable.get(sid)
        # A stage with removable=None has no entitlement, so ANY claim on it is
        # an overclaim. That is deliberately stricter than treating None as zero.
        if avail is None or claimed > avail + 1e-6:
            overclaims.append("%s claims %.1fd of %s available"
                              % (sid, claimed, "none" if avail is None else "%.1fd" % avail))
    s.check("plan claims no day the analysis did not find", not overclaims,
            "; ".join(overclaims) if overclaims else "%d stages reconcile" % len(per_stage))

    # 8 -- the client-facing split is honest. Anything labelled measured in the
    # plan must carry a measured tier in the effects store.
    measured_ids = {e["intervention"] for e in effects.get("effects", [])
                    if e.get("tier") == "measured"}
    liars = [c["intervention"] for c in plan.get("selected", [])
             if c.get("tier") == "measured" and c["intervention"] not in measured_ids]
    s.check("no plan line claims 'measured' without a measured effect", not liars,
            "claiming measured with no evidence: %s" % liars)

    # 9 -- the model exists and the analysis was run against the one the plan
    # thinks it was. A mid-flight model swap invalidates every arm split, which
    # is the warning docs/learning-layers-audit.md gives about the taxonomy.
    consistent = (model_id in MODELS
                  and analysis.get("model") in (None, model_id)
                  and effects.get("model") in (None, model_id)
                  and plan.get("model") in (None, model_id))
    s.check("one model across ingest, analysis, learner and plan", consistent,
            "analysis=%s effects=%s plan=%s"
            % (analysis.get("model"), effects.get("model"), plan.get("model")))

    return s


def main():
    ap = argparse.ArgumentParser(description="Tempo -- prove the data actually flows")
    ap.add_argument("--client", required=True)
    ap.add_argument("--model", required=True)
    args = ap.parse_args()
    s = run(args.client, args.model)

    print("seam check -- %s / %s" % (args.client, args.model))
    for n, d in s.oks:
        print("  ok    %-48s %s" % (n, d))
    for n, d in s.warns:
        print("  WARN  %-48s %s" % (n, d))
    for n, d in s.fails:
        print("  FAIL  %-48s %s" % (n, d))
    print("  %d ok / %d warn / %d fail" % (len(s.oks), len(s.warns), len(s.fails)))
    if s.fails:
        sys.exit(1)


if __name__ == "__main__":
    main()
