#!/usr/bin/env python3
"""Seam check -- does every input the trainer claims to learn from actually arrive?

THE BUG THIS EXISTS TO CATCH, STATED PLAINLY
--------------------------------------------
This system was built on 2026-09-16 because of a dead seam. `/dial` writes a
structured `call` event on every dispositioned call. The lambo activity log held
1,198 rows and ONE was a `call` event -- while ~99 real call outcomes sat in the
notes as prose. `bin/dial/learn.py` read the structured events, found nothing,
and reported clean, confident, correctly-formatted nothing for weeks.

That is the same failure as PropSignal's lead_signals table at 0 rows, the
ground-truth store at 0 bytes, and the cross-layer join that never fired. The
common shape is never bad math. It is a DECLARED INPUT THAT NEVER ARRIVES, in a
system where "no signal" and "signal absent" are indistinguishable downstream. A
starved scorer returns a green zero, which is exactly why nobody looks.

So this trainer asserts its own seams, and `--strict` exits non-zero. A check
that only prints is the same as no check.

WHAT IT CHECKS
  reps            are reps being logged at all, and recently
  ground truth    do real call outcomes exist, and is the LOGGED share rising
                  (mining prose is a recovery, not a fix -- if the logged share
                  stays at 1 the console is still not being used)
  objections      declared with weight but never once observed
  join readiness  how far from the gates, so INSUFFICIENT has a distance
  scrub           no rep or library row carries an email / phone / URL into
                  anything that can egress

USAGE
  python bin/trainer/seam_check.py              # report
  python bin/trainer/seam_check.py --strict     # exit 1 on any dead seam
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import (CONNECTED, GT_CALLS, OBJECTIONS, PERSONAS, PLAN,  # noqa: E402
                  REPS_DIR, days_since, read_json, read_jsonl, scrub_is_clean)

STALE_REPS_DAYS = 14
MIN_LOGGED_SHARE = 0.25   # below this, the console is not being used


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()

    dead, thin, ok = [], [], []

    # --- reps ---------------------------------------------------------------
    reps = []
    for f in sorted(Path(REPS_DIR).glob("*.jsonl")):
        reps.extend(read_jsonl(f))
    if not reps:
        dead.append(("reps", "0 reps logged. Every posterior is the prior and the "
                             "join can never fire. Run one: /reps"))
    else:
        newest = min((days_since(str(r.get("ts", ""))[:10]) for r in reps), default=9999)
        ok.append(("reps", f"{len(reps)} logged, newest {newest}d ago"))
        if newest > STALE_REPS_DAYS:
            thin.append(("reps", f"newest rep is {newest}d old (>{STALE_REPS_DAYS}d) -- "
                                 "a trend computed across a gap this size is measuring the gap"))
        # A score is produced by WEIGHTS (rubric.json) and by an INSTRUMENT
        # (score.py), and a rep stores both because either can move the number.
        # Reps are scored at write time and never re-scored, so a store spanning
        # two versions holds a trend line that is partly a change in Kenneth and
        # partly a change in the ruler -- with nothing in the series to separate
        # them. Scorer v1 read the send-me-an-email fold as a perfect engage;
        # that is the size of drift a silent mix can hide.
        for field, label in (("scorer_version", "instrument"), ("rubric_version", "weights")):
            seen = sorted({r.get("score", {}).get(field) for r in reps
                           if isinstance(r.get("score"), dict)}, key=lambda v: (v is None, v))
            if len(seen) > 1:
                thin.append(("reps", f"{len(seen)} {label} versions in the store ({seen}) -- "
                                     f"scores are not comparable across a {field} change; read "
                                     "the trend per version or re-score deliberately"))

    # --- ground truth -------------------------------------------------------
    calls = read_jsonl(GT_CALLS)
    if not calls:
        dead.append(("ground-truth", "calls.jsonl empty. Run: python bin/trainer/mine.py --write"))
    else:
        logged = sum(1 for c in calls if c.get("method") == "logged")
        share = logged / len(calls)
        connected = sum(1 for c in calls if c.get("disposition") in CONNECTED)
        ok.append(("ground-truth", f"{len(calls)} outcomes, {connected} connected"))
        if share < MIN_LOGGED_SHARE:
            thin.append(("ground-truth",
                         f"only {logged}/{len(calls)} ({share:.0%}) are console-logged; the rest "
                         "were recovered from prose by regex. Mining is a recovery, not a fix -- "
                         "disposition calls in /dial and this share climbs on its own"))

    # --- objections ---------------------------------------------------------
    lib = (read_json(OBJECTIONS) or {}).get("objections", [])
    if not lib:
        dead.append(("objections", "library empty. Run: python bin/trainer/mine.py --write"))
    else:
        unobserved = [o["id"] for o in lib if o["observed"] == 0]
        ok.append(("objections", f"{len(lib)} declared, {len(lib) - len(unobserved)} observed"))
        if unobserved:
            thin.append(("objections",
                         f"declared but never once heard on the tape: {', '.join(unobserved)}. "
                         "Not a bug -- but never drill these ahead of one with a real count"))

    # --- personas -----------------------------------------------------------
    personas = read_json(PERSONAS)
    if not personas:
        thin.append(("personas", "no persona file -- the trainer will derive them per-run from "
                                 "cohort stats. Fine, but they will not be reproducible run to run"))
    else:
        ok.append(("personas", f"{len(personas.get('personas', []))} defined"))

    # --- the scrub boundary -------------------------------------------------
    leaks = []
    for o in lib:
        for ex in o.get("real_examples", []):
            if not scrub_is_clean(ex):
                leaks.append(f"objections/{o['id']}")
    for r in reps:
        p = r.get("persona") or {}
        if not scrub_is_clean(" ".join(str(v) for v in p.values())):
            leaks.append(f"rep/{r.get('id', '?')}/persona")
    if leaks:
        dead.append(("scrub", f"identifying data survived the scrub in: {', '.join(sorted(set(leaks))[:6])}. "
                              "These strings ride into prompts -- fix before the next rep"))
    else:
        ok.append(("scrub", "no email/phone/url in any egress-bound string"))

    # --- join readiness -----------------------------------------------------
    connected = sum(1 for c in calls if c.get("disposition") in CONNECTED)
    ok.append(("join", f"reps {len(reps)}/20, connected calls {connected}/25 "
                       f"-> {'READY' if len(reps) >= 20 and connected >= 25 else 'INSUFFICIENT'}"))

    # --- plan ---------------------------------------------------------------
    plan = read_json(PLAN)
    ok.append(("plan", f"applied {plan.get('applied')}" if plan else "never applied (staged only)"))

    # --- report -------------------------------------------------------------
    print("\n  SEAM CHECK -- sales trainer\n")
    for name, msg in ok:
        print(f"  [ok]    {name:<14} {msg}")
    for name, msg in thin:
        print(f"  [thin]  {name:<14} {msg}")
    for name, msg in dead:
        print(f"  [DEAD]  {name:<14} {msg}")
    print()

    if dead:
        print(f"  {len(dead)} dead seam(s).\n")
        if a.strict:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
