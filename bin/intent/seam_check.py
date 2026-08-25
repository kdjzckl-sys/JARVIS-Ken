"""Seam check — does every signal the scorer claims to use actually arrive?

THE BUG THIS EXISTS TO CATCH

PropSignal's `lead_signals` table sat at 0 rows for the life of the product. The
scoring function read that table; the UI rendered signal chips off a different,
denormalized column. So every lead scored `distress: 0`, every lead filed Tier D,
and every operator-facing surface looked correct. A nightly agent ran against it
successfully 168 times. It was found in month three, by accident.

Same shape as the ground-truth store that sat at 0 bytes for months. Same shape
as a declared intent signal whose collector never matches anything.

The common failure is not a bug in the math. It is a DECLARED input that never
arrives, in a system where "no signal" and "signal absent" are indistinguishable
downstream. A scorer starved of an input returns a clean, plausible, green
result — which is exactly why nobody looks.

THE RULE

  Assert that what the system CLAIMS to score matches what it has ever
  OBSERVED. Fail the run. Do not log.

`--strict` exits non-zero on any dead seam, which is what makes this different
from the view nobody queries. A check that only prints is the same as no check.

WHAT COUNTS AS DEAD

  dead   declared in signals.json with weight > 0, observed exactly 0 times.
         The scorer reserves points for evidence that has never once existed.
  thin   observed, but below the reweighter's per-arm gate (MIN_RESOLVED=40).
         Not a bug — it will never produce a measured verdict, so do not plan
         on learning anything about it.
  stale  the store itself has not been written in --max-store-age-days.
         A collector that stopped running looks identical to a quiet market.

Usage:
  python bin/intent/seam_check.py                 # report
  python bin/intent/seam_check.py --strict        # exit 1 on any dead seam
  python bin/intent/seam_check.py --ignore inbound_reply,site_visit
"""
import argparse
import datetime as dt
import io
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TAXONOMY = os.path.join(REPO, "bin", "intent", "signals.json")
STORE = os.path.join(REPO, "areas", "auctus", "intent", "signals.jsonl")
PERF = os.path.join(REPO, "areas", "learning", "intent", "performance.jsonl")

# reweight.py's per-arm floor. A type below this cannot produce a measured
# verdict no matter how long you wait, so it is worth saying so up front rather
# than letting someone plan around a number that will never arrive.
MIN_RESOLVED = 40


def _age_days(path):
    if not os.path.exists(path):
        return None
    mtime = dt.date.fromtimestamp(os.path.getmtime(path))
    return (dt.date.today() - mtime).days


def main():
    ap = argparse.ArgumentParser(description="Assert declared signals actually arrive.")
    ap.add_argument("--strict", action="store_true",
                    help="Exit non-zero on any dead seam.")
    ap.add_argument("--ignore", default="",
                    help="Comma-separated types to exempt (known-unwired).")
    ap.add_argument("--max-store-age-days", type=int, default=14,
                    help="Warn if a store has not been written in this long.")
    args = ap.parse_args()
    ignore = {s.strip() for s in args.ignore.split(",") if s.strip()}

    if not os.path.exists(TAXONOMY):
        sys.exit(f"seam-check: no taxonomy at {TAXONOMY}")
    tax = json.load(io.open(TAXONOMY, encoding="utf-8"))
    declared = tax.get("signals") or {}

    observed = Counter()
    if os.path.exists(STORE):
        for line in io.open(STORE, encoding="utf-8"):
            if line.strip():
                try:
                    observed[json.loads(line).get("type")] += 1
                except ValueError:
                    continue

    dead, thin = [], []
    print(f"{'type':<22}{'tier':>5}{'wt':>5}{'seen':>8}   status")
    print("-" * 60)
    for t, cfg in sorted(declared.items(), key=lambda kv: -kv[1].get("weight", 0)):
        n = observed.get(t, 0)
        w = cfg.get("weight", 0)
        if n == 0 and w > 0 and t not in ignore:
            status, _ = "DEAD - declared, never fired", dead.append((t, w, cfg.get("tier")))
        elif n == 0:
            status = "dead (exempt)"
        elif n < MIN_RESOLVED:
            status, _ = "thin - cannot clear the gate", thin.append((t, n))
        else:
            status = "ok"
        print(f"{t:<22}{str(cfg.get('tier','?')):>5}{w:>5}{n:>8}   {status}")

    # A type arriving that the scorer does not know about is the mirror-image
    # failure: evidence collected and then silently discarded at scoring time.
    undeclared = {k: v for k, v in observed.items() if k and k not in declared}
    if undeclared:
        print(f"\nOBSERVED BUT NOT DECLARED (collected, then dropped at scoring): {undeclared}")

    for label, path in (("signal store", STORE), ("performance log", PERF)):
        age = _age_days(path)
        if age is None:
            print(f"\nMISSING {label}: {path}")
        elif age > args.max_store_age_days:
            print(f"\nSTALE {label}: last written {age}d ago. A collector that "
                  f"stopped looks identical to a quiet market.")

    if dead:
        total_w = sum(w for _, w, _ in dead)
        all_w = sum(c.get("weight", 0) for c in declared.values())
        print(f"\n{len(dead)} DEAD SEAM(S). The scorer reserves {total_w} of "
              f"{all_w} declared weight ({100*total_w/all_w:.0f}%) for evidence "
              "that has never once arrived:")
        for t, w, tier in dead:
            print(f"  {t} (tier {tier}, weight {w})")
        print("\nA dead seam is not a low signal - it is an input the scorer is "
              "holding points for and will never receive. Either wire it or drop "
              "its weight to 0, so the score stops pretending to measure it.")

    if thin:
        print(f"\n{len(thin)} thin type(s) — real data, but below the "
              f"{MIN_RESOLVED}/arm gate, so no measured verdict will ever come: "
              + ", ".join(f"{t}({n})" for t, n in thin))

    if not dead and not thin:
        print("\nEvery declared signal has arrived and can clear the gate.")

    if dead and args.strict:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
