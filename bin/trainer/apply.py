#!/usr/bin/env python3
"""Promote a staged drill plan into the live one. Class C -- no LLM, no key.

THE CONTRACT, IDENTICAL TO routing/apply.ps1 AND bin/intent/reweight.py
-----------------------------------------------------------------------
The loop stages. Kenneth ratifies. No agent commits a change to what the trainer
drills or how it scores.

This file refuses to write while `ratified_by_kenneth` is false, and the refusal
is the feature. A learning layer that applies its own conclusions is a system
that can walk its own rubric somewhere nobody chose -- and because every weight
change alters every future score, the drift is invisible in the numbers
afterwards. The gate is cheap; recovering from an unnoticed re-weight is not.

WHAT IT PROMOTES
  plan.proposed.json  ->  plan.json     the drill queue the trainer runs from
  weight_proposal     ->  rubric.json   dimension weights, version bumped

Every promotion keeps a dated backup of what it replaced, so a bad ratify is one
copy away from undone.

USAGE
  python bin/trainer/apply.py                 # dry run: show the diff, write nothing
  python bin/trainer/apply.py --apply         # promote (requires ratification)
  python bin/trainer/apply.py --status        # what is staged vs live right now
"""
import argparse
import datetime as dt
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import PLAN, PLAN_PROPOSED, RUBRIC, TODAY, read_json, write_json_atomic  # noqa: E402


def backup(path: Path) -> Path | None:
    p = Path(path)
    if not p.exists():
        return None
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = p.with_suffix(p.suffix + f".bak-{stamp}")
    shutil.copy2(p, dest)
    return dest


def show_diff(proposed, live_plan, rubric):
    print(f"\n  STAGED   {PLAN_PROPOSED.name}   (generated {proposed.get('generated','?')})")
    print(f"  LIVE     {PLAN.name}             "
          f"({live_plan.get('generated','never applied') if live_plan else 'never applied'})\n")

    f = proposed.get("focus_dimension", {})
    lf = (live_plan or {}).get("focus_dimension", {})
    arrow = "->" if f.get("id") != lf.get("id") else "=="
    print(f"  focus       {lf.get('id','(none)'):<22} {arrow} {f.get('id','(none)')}")
    print(f"  queue mode  {proposed.get('drill_queue_mode','?')}")

    old_q = [q["objection"] for q in (live_plan or {}).get("drill_queue", [])]
    new_q = [q["objection"] for q in proposed.get("drill_queue", [])]
    print("\n  DRILL QUEUE")
    for i, o in enumerate(new_q):
        was = f"(was #{old_q.index(o) + 1})" if o in old_q else "(new)"
        print(f"    {i + 1}. {o:<26} {was}")
    for o in old_q:
        if o not in new_q:
            print(f"    -  {o:<26} (dropped)")

    wp = proposed.get("weight_proposal", {})
    print(f"\n  RUBRIC WEIGHTS -> {wp.get('status')}")
    if wp.get("status") == "PROPOSED":
        cur = {d["id"]: d["weight"] for d in rubric["dimensions"]}
        for did, p in wp["weights"].items():
            if p.get("changed"):
                print(f"    {did:<22} {cur.get(did, 0):.3f} -> {p['weight']:.3f}  "
                      f"(lift {p.get('lift')})")
            else:
                print(f"    {did:<22} {cur.get(did, 0):.3f}  unchanged ({p.get('why','')})")
    else:
        print(f"    {wp.get('why', 'nothing to apply')}")

    ev = proposed.get("evidence", {})
    print(f"\n  evidence: {ev.get('reps', 0)} reps, {ev.get('connected_calls', 0)} connected calls")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="promote the staged plan")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()

    proposed = read_json(PLAN_PROPOSED)
    if not proposed:
        raise SystemExit(f"nothing staged -- run: python bin/trainer/learn.py --propose")
    rubric = read_json(RUBRIC)
    live_plan = read_json(PLAN)

    if a.status or not a.apply:
        show_diff(proposed, live_plan, rubric)
        ratified = bool(proposed.get("ratified_by_kenneth"))
        print(f"\n  ratified_by_kenneth: {ratified}")
        if not ratified:
            print(f"  -> set it true in {PLAN_PROPOSED.name}, then rerun with --apply\n")
        elif not a.apply:
            print("  -> ratified. rerun with --apply to promote.\n")
        return

    # ---- the gate ----------------------------------------------------------
    if not proposed.get("ratified_by_kenneth"):
        print(f"\n  REFUSED. {PLAN_PROPOSED.name} has ratified_by_kenneth: false.")
        print("  The loop stages; Kenneth ratifies. Nothing was written.\n")
        raise SystemExit(2)

    b1 = backup(PLAN)
    plan = dict(proposed)
    plan["applied"] = TODAY
    plan["_contract"] = ("Applied by bin/trainer/apply.py after Kenneth ratified the "
                         "staged proposal. Supersede by staging a new one -- never "
                         "hand-edit this file, or the next diff lies about what changed.")
    write_json_atomic(PLAN, plan)
    print(f"\n  applied -> {PLAN.name}" + (f"   (backup {b1.name})" if b1 else ""))

    wp = proposed.get("weight_proposal", {})
    if wp.get("status") == "PROPOSED":
        b2 = backup(RUBRIC)
        for d in rubric["dimensions"]:
            p = wp["weights"].get(d["id"])
            if p and p.get("changed"):
                d["weight"] = p["weight"]
                d["prior_source"] = f"measured:{TODAY} lift={p.get('lift')}"
        rubric["version"] = int(rubric.get("version", 1)) + 1
        rubric["generated"] = TODAY
        # A re-weighted rubric is a NEW rubric and needs its own ratification
        # before the next cycle can move it again.
        rubric["ratified_by_kenneth"] = False
        write_json_atomic(RUBRIC, rubric)
        print(f"  applied -> {RUBRIC.name}  (version {rubric['version']})"
              + (f"   (backup {b2.name})" if b2 else ""))
    else:
        print(f"  rubric untouched -- {wp.get('status')}")

    # Consume the proposal so a stale one can never be applied twice.
    write_json_atomic(PLAN_PROPOSED, {**proposed, "consumed": TODAY,
                                      "ratified_by_kenneth": False})
    print("  proposal consumed.\n")


if __name__ == "__main__":
    main()
