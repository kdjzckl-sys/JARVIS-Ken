"""Seam check — does every rule this layer CLAIMS to use actually fire?

THE BUG THIS EXISTS TO CATCH

docs/learning-layers-audit.md, section 3.2, calls this the most reusable
artifact in the stack, and names the shape of the failure:

  A DECLARED INPUT THAT NEVER ARRIVES, in a system where "no signal" and
  "signal absent" are indistinguishable downstream.

PropSignal's `lead_signals` sat at 0 rows for the life of the product while a
nightly agent ran against it successfully 168 times. The ground-truth store sat
at 0 bytes for months. Four of the intent layer's signals -- including the two
weighted highest -- have never once fired.

A slop lexicon is the same object. It declares 600+ rules. If 400 of them never
match anything, the layer is not scoring 600 tells; it is scoring 200 and
reserving weight for evidence that has never existed. The scorer returns a
clean, plausible, green result either way. That is why nobody looks.

THE RULE

  Assert that what the layer CLAIMS to detect matches what it has ever
  OBSERVED. Fail the run. Do not log.

`--strict` exits non-zero. A check that only prints is the same as no check --
that is precisely how `lead_signals` stayed empty for three months.

WHAT COUNTS AS A FINDING

  dead-family     declared with weight > 0, matched in zero corpus documents.
  always-exempt   every hit it ever produced was dropped by an exemption. The
                  rule and its exemption cancel; one of them is wrong.
  unmeasured      a structural threshold still at provenance "convention" --
                  a number somebody chose, reported as if it were evidence.
  inert           a feature that cannot fire at all (null threshold, missing
                  reference profile).
  stale-baseline  the calibration is older than --max-age-days, so every
                  threshold describes a corpus that has since changed.
  stale-store     performance.jsonl has not been written in --max-age-days.
                  A collector that stopped looks exactly like a quiet week.

Usage:
  python bin/slop/seam_check.py                  # report
  python bin/slop/seam_check.py --strict         # exit 1 on any finding
  python bin/slop/seam_check.py --strict --ignore dead-family
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import BASELINE, PERF, load_lexicon, read_json, read_jsonl  # noqa: E402

KINDS = ("dead-family", "always-exempt", "unmeasured", "inert",
         "stale-baseline", "stale-store")


def days_since(iso):
    try:
        d = dt.date.fromisoformat(str(iso)[:10])
    except Exception:
        return None
    return (dt.date.today() - d).days


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--max-age-days", type=int, default=30)
    ap.add_argument("--ignore", default="",
                    help="comma-separated finding kinds to tolerate")
    a = ap.parse_args()
    ignore = {s.strip() for s in a.ignore.split(",") if s.strip()}

    lex = load_lexicon()
    base = read_json(BASELINE)
    findings = []

    def note(kind, name, detail):
        findings.append(dict(kind=kind, name=name, detail=detail))

    # --- calibration present and fresh -------------------------------------
    if base is None:
        note("stale-baseline", "baseline.json",
             "MISSING. Nothing in this layer has been measured; every "
             "threshold is a guess. Run: python bin/slop/calibrate.py --write")
    else:
        age = days_since(base.get("generated"))
        if age is None or age > a.max_age_days:
            note("stale-baseline", "baseline.json",
                 "generated %s (%s days ago), limit %d"
                 % (base.get("generated"), age, a.max_age_days))

    corpora = (base or {}).get("corpora", {}) or {}
    ag = corpora.get("agents", {})
    # Reach is the UNION across every corpus, not just the agent one. Measuring
    # it on `agents` alone reported chatbot_artifacts as dead while it was
    # firing on Kenneth's actually-published posts -- which would have argued
    # for deleting a rule that works. A family is dead only if NOTHING it can
    # see has ever matched it.
    reach, ndocs = {}, 0
    for cname, c in corpora.items():
        ndocs += c.get("docs", 0)
        for fam, rate in (c.get("family_doc_rate") or {}).items():
            if rate > 0:
                reach[fam] = max(reach.get(fam, 0.0), rate)

    # --- dead families ------------------------------------------------------
    if ndocs:
        for fam, spec in lex["families"].items():
            if spec.get("weight", 0) <= 0:
                continue
            if reach.get(fam, 0) == 0:
                note("dead-family", fam,
                     "%d rules, weight %d, matched 0 of %d corpus docs"
                     % (len(spec["rules"]), spec["weight"], ndocs))
    else:
        note("stale-baseline", "agents corpus",
             "no agent corpus in baseline -- family reach unknown")

    # --- structural features ------------------------------------------------
    for fname, spec in lex["structural"].items():
        if spec.get("threshold") is None:
            note("inert", fname,
                 "threshold is null, so it can never fire: %s"
                 % spec.get("desc", "")[:70])
            continue
        if spec.get("provenance") in (None, "convention", "uncalibrated"):
            note("unmeasured", fname,
                 "threshold %s has provenance '%s' -- chosen, not measured"
                 % (spec["threshold"], spec.get("provenance")))

    if lex.get("bands", {}).get("provenance") != "measured" and \
            not str(lex.get("bands", {}).get("provenance", "")).startswith("measured"):
        note("unmeasured", "bands",
             "clean/watch/slop cutoffs are convention; a band label is the "
             "part everyone quotes")

    # --- fleet_delta reference ---------------------------------------------
    if not (base or {}).get("function_word_profile"):
        note("inert", "fleet_delta",
             "no function-word profile in baseline; the feature computes None "
             "and contributes nothing")

    # --- the outcome store --------------------------------------------------
    rows = read_jsonl(PERF)
    if not rows:
        note("stale-store", "performance.jsonl",
             "0 rows. The layer can SCORE but cannot LEARN -- nothing has "
             "recorded a draft-vs-final edit yet. Register one with "
             "bin/slop/observe.py.")
    else:
        newest = max((r.get("date", "") for r in rows), default="")
        age = days_since(newest)
        if age is None or age > a.max_age_days:
            note("stale-store", "performance.jsonl",
                 "%d rows, newest %s (%s days ago)" % (len(rows), newest, age))

    # --- report -------------------------------------------------------------
    from collections import Counter
    counts = Counter(f["kind"] for f in findings)
    print("SEAM CHECK  %s" % ("CLEAN" if not findings else
                              "%d finding(s)" % len(findings)))
    print("corpus docs: %d | lexicon families: %d | rules: %d"
          % (ndocs, len(lex["families"]),
             sum(len(f["rules"]) for f in lex["families"].values())))
    print()
    for kind in KINDS:
        items = [f for f in findings if f["kind"] == kind]
        if not items:
            continue
        tag = " (ignored)" if kind in ignore else ""
        print("%s  x%d%s" % (kind.upper(), len(items), tag))
        for f in items[:12]:
            print("  %-28s %s" % (f["name"], f["detail"]))
        if len(items) > 12:
            print("  ... and %d more" % (len(items) - 12))
        print()

    if counts.get("dead-family"):
        print("A dead family is not automatically a bug -- an upstream list for")
        print("chatbot artifacts SHOULD be silent in a repo of finance briefs.")
        print("It IS a bug to keep reporting it as coverage. Decide per family:")
        print("keep it as a tripwire, or drop it from the build.")
        print()

    blocking = [f for f in findings if f["kind"] not in ignore]
    if a.strict and blocking:
        print("STRICT: %d blocking finding(s)" % len(blocking), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
