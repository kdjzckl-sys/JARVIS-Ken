#!/usr/bin/env python3
"""The sales-trainer learning layer. Class C -- no LLM, no key, no cost.

WHAT MAKES THIS A LEARNING LAYER AND NOT A GRADEBOOK
----------------------------------------------------
A gradebook says "you scored 0.62 on objection handling." That is a fact about a
simulator. The only question worth answering is whether a rep scored in a
simulator predicts anything on a real phone call, and that is empirical.

So this file does three separate things, in ascending order of how much evidence
they need:

  1. POSTERIORS   per-dimension performance, Bayesian-blended against priors
                  taken from Kenneth's own recovered tape. Needs only reps.
  2. DRILL QUEUE  what to practise next. Needs only the mined tape -- which is
                  why this system is useful on day one, before a single rep.
  3. THE JOIN     does drilling dimension X move real call outcomes? Needs reps
                  AND real calls AND time between them. Reports INSUFFICIENT
                  until it has all three, and INSUFFICIENT is the expected
                  answer for weeks. That is not a failure state.

THE HONESTY MECHANIC
--------------------
Every rate is published as a Bayesian blend with its own n and its own label:

    posterior = (observed_successes + prior * K) / (observed_trials + K)

With no data the answer IS the prior and is labeled `prior`. As reps accumulate
the observed rate takes over: `blended`, then `observed`. Nothing here ever
prints a guess with the typography of a measurement -- the label travels with
the number, exactly as bin/dial/learn.py does it.

THE PRIORS COME FROM HIS OWN TAPE, NOT A CURRICULUM
---------------------------------------------------
gatekeeper_pass and next_step are seeded from the 99 call outcomes mine.py
recovered: 29 gatekeeper contacts produced 0 recorded passes, and 53 connects
produced 0 booked meetings. A published B2B benchmark would have seeded both far
higher and quietly told him he was doing fine.

USAGE
  python bin/trainer/learn.py                 # read the state, write nothing
  python bin/trainer/learn.py --write         # write posteriors.json
  python bin/trainer/learn.py --propose       # + stage plan.proposed.json
  python bin/trainer/learn.py --json          # machine-readable (the cockpit)
"""
import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import (CONNECTED, GT_CALLS, OBJECTIONS, PLAN_PROPOSED,  # noqa: E402
                  POSTERIORS, REPS_DIR, RUBRIC, TODAY, days_since,
                  read_json, read_jsonl, write_json_atomic)

# --- gates --------------------------------------------------------------------
K_PSEUDO = 8          # pseudo-counts in the blend. ~8 reps to overtake the prior.
MIN_REPS_DIM = 5      # reps before a dimension's own mean is worth reading
MIN_REPS_TREND = 10   # reps before a first-half/second-half trend means anything
MIN_CALLS_JOIN = 25   # real connected calls before the join is attempted
MIN_REPS_JOIN = 20    # reps before the join is attempted
JOIN_WINDOW_DAYS = 30 # a rep can only plausibly affect calls made after it
LIFT_FLOOR, LIFT_CEIL = 0.6, 1.6   # clamp on any proposed weight multiplier

# --- priors, derived from the recovered tape (see module docstring) -----------
DIMENSION_PRIORS = {
    "gatekeeper_pass":    (0.20, "tape:2026-09-16 29 gatekeeper contacts, 0 recorded passes"),
    "next_step":          (0.10, "tape:2026-09-16 53 connects, 0 booked meetings"),
    "objection_handling": (0.35, "tape:2026-09-16 top objection 'send-me-an-email' accepted in every recorded instance"),
    "discovery":          (0.40, "prior:published-b2b"),
    "opener":             (0.50, "prior:published-b2b"),
    "brevity":            (0.50, "prior:published-b2b"),
}


def label_for(n: int) -> str:
    """The label IS the finding when n is small. Never drop it."""
    if n == 0:
        return "prior"
    if n < MIN_REPS_DIM:
        return "blended-thin"
    if n < K_PSEUDO * 2:
        return "blended"
    return "observed"


def blend(successes: float, trials: int, prior: float) -> float:
    return (successes + prior * K_PSEUDO) / (trials + K_PSEUDO)


def load_reps() -> list:
    """Every rep ever run, oldest first. One JSONL per month, appended."""
    rows = []
    for f in sorted(Path(REPS_DIR).glob("*.jsonl")):
        rows.extend(read_jsonl(f))
    rows.sort(key=lambda r: str(r.get("ts", "")))
    return rows


# =============================================================================
# 1. POSTERIORS
# =============================================================================
def posteriors(reps, rubric):
    out = {}
    for d in rubric["dimensions"]:
        did = d["id"]
        prior, prior_src = DIMENSION_PRIORS.get(did, (0.5, "prior:neutral"))
        # A dimension the scenario never exercised contributes nothing. Scoring
        # `None` as 0 would teach that avoiding objections raises the average.
        vals = [r["score"]["dimensions"][did]["score"] for r in reps
                if r.get("score", {}).get("dimensions", {}).get(did, {}).get("score") is not None]
        n = len(vals)
        post = blend(sum(vals), n, prior)

        trend = None
        if n >= MIN_REPS_TREND:
            half = n // 2
            first, second = vals[:half], vals[half:]
            trend = round(sum(second) / len(second) - sum(first) / len(first), 3)

        out[did] = {
            "label": d["label"], "weight": d["weight"],
            "posterior": round(post, 3), "n": n,
            "observed_mean": round(sum(vals) / n, 3) if n else None,
            "prior": prior, "prior_source": prior_src,
            "confidence": label_for(n),
            "trend": trend,
            "trend_note": None if trend is not None else
                          f"needs {MIN_REPS_TREND} reps on this dimension (has {n})",
        }
    return out


# =============================================================================
# 2. THE DRILL QUEUE
# =============================================================================
def drill_queue(reps, objections):
    """Rank what to practise next.

    Day one this is frequency-only: the mined tape already knows which objection
    Kenneth actually hits, and that alone beats any curriculum's ordering. Once
    reps exist it becomes frequency x weakness, so an objection he hits often AND
    handles badly outranks one he hits often and handles well.

    An objection with `observed: 0` on the real tape is never promoted above one
    with a real count, however badly he handles it in practice. Drilling a price
    objection he has never once received is how a trainer feels productive and
    changes nothing.
    """
    total_obs = sum(o["observed"] for o in objections) or 1

    # How he actually handles each objection when it comes up in a rep.
    per_obj = defaultdict(list)
    for r in reps:
        ev = r.get("score", {}).get("dimensions", {}).get("objection_handling", {}).get("evidence", {})
        for e in ev.get("events", []):
            per_obj[e["objection"]].append(1.0 if e.get("engaged") else 0.0)

    mode = "frequency-only" if not reps else "frequency-x-weakness"
    rows = []
    for o in objections:
        freq = o["observed"] / total_obs
        vals = per_obj.get(o["id"], [])
        n = len(vals)
        handled = blend(sum(vals), n, 0.35)     # same prior as the dimension
        weakness = 1.0 - handled
        # Unobserved objections keep a floor so they stay visible in the queue
        # without ever outranking something he actually hears.
        priority = freq * weakness if o["observed"] else 0.01 * weakness
        rows.append({
            "objection": o["id"],
            "priority": round(priority, 4),
            "real_frequency": round(freq, 3),
            "real_count": o["observed"],
            "handled_posterior": round(handled, 3),
            "reps_seen": n,
            "confidence": label_for(n),
            "what_it_is": o["what_it_is"],
            "source": o["source"],
        })
    rows.sort(key=lambda r: -r["priority"])
    return mode, rows


# =============================================================================
# 3. THE JOIN -- the only question that actually matters
# =============================================================================
def _good_outcome(c) -> bool:
    """A real call that ADVANCED rather than ended.

    Deliberately not "meeting booked" alone: at 0 meetings on 53 connects that
    arm is empty and every lift divides by zero. Advancing is the nearest honest
    proxy available today, and it is labeled as a proxy everywhere it surfaces.
    """
    return c.get("disposition") in {"meeting", "conversation"} or (
        c.get("disposition") == "gatekeeper"
        and c.get("gk_outcome") in {"passed", "callback-promised"})


def _rep_segment(r) -> str:
    return (r.get("persona") or {}).get("segment", "")


def _rep_objections(r) -> set:
    """Which objections this rep actually exercised (raised, not just listed)."""
    ev = r.get("score", {}).get("dimensions", {}).get("objection_handling", {}).get("evidence", {})
    return {e["objection"] for e in ev.get("events", []) if e.get("objection")}


def join_reps_to_calls(reps, calls):
    """Does practice move the tape?

    THE JOIN KEY IS THE WHOLE ARGUMENT.

    The naive version splits every connected call by whether ANY rep in the
    preceding window scored high. That answers "were his good weeks also his good
    calling weeks", which is confounded by everything -- mood, list quality, how
    rested he was. It is a correlation with his calendar, not with his practice.

    So the join runs MATCHED first: a rep only counts toward a real call when it
    drilled the same segment, or exercised an objection that call actually hit.
    Practising a title-agency gatekeeper on Tuesday should predict Thursday's
    title-agency gatekeeper calls and nothing else. That is a claim worth making.

    When the matched arms are too thin it falls back to the temporal split and
    SAYS SO in `join_key`, because a lift computed the loose way is a weaker
    claim and must never be read as the strong one.

    Both are gated. A lift measured on four calls is noise wearing a decimal
    point, and acting on it would bake one lucky week into the trainer
    permanently -- the same reason bin/intent/reweight.py reports INSUFFICIENT
    rather than a plausible number.
    """
    connected = [c for c in calls if c.get("disposition") in CONNECTED]
    gate = {
        "reps": len(reps), "reps_required": MIN_REPS_JOIN,
        "connected_calls": len(connected), "calls_required": MIN_CALLS_JOIN,
        "window_days": JOIN_WINDOW_DAYS,
    }
    if len(reps) < MIN_REPS_JOIN or len(connected) < MIN_CALLS_JOIN:
        return {
            "status": "INSUFFICIENT",
            "gate": gate,
            "why": ("The join needs reps, real calls, and calendar time between them. "
                    "Until then no causal claim is made -- and none should be."),
            "dimensions": {},
        }

    def arms_for(did, matched: bool):
        """Split connected calls by the scores of the reps that PRECEDED them."""
        scored = [(r, r["score"]["dimensions"].get(did, {}).get("score")) for r in reps]
        scored = [(r, s) for r, s in scored if s is not None]
        if len(scored) < MIN_REPS_JOIN:
            return None, None, len(scored)
        med = sorted(s for _, s in scored)[len(scored) // 2]
        hi, lo = [], []
        for c in connected:
            cd = days_since(c.get("date", ""))
            window = []
            for r, s in scored:
                rd = days_since(str(r.get("ts", ""))[:10])
                # The rep must come BEFORE the call and inside the window.
                if not (0 <= rd - cd <= JOIN_WINDOW_DAYS):
                    continue
                if matched:
                    same_seg = _rep_segment(r) and _rep_segment(r) == c.get("segment")
                    shared_obj = _rep_objections(r) & set(c.get("objections") or [])
                    if not (same_seg or shared_obj):
                        continue
                window.append(s)
            if not window:
                continue
            (hi if (sum(window) / len(window)) >= med else lo).append(
                1.0 if _good_outcome(c) else 0.0)
        return hi, lo, len(scored)

    out = {}
    for did in DIMENSION_PRIORS:
        result = None
        for matched in (True, False):
            hi, lo, n_scored = arms_for(did, matched)
            if hi is None:
                result = {"status": "INSUFFICIENT", "reps_on_dimension": n_scored,
                          "why": f"needs {MIN_REPS_JOIN} reps scoring this dimension"}
                break
            if len(hi) >= 8 and len(lo) >= 8:
                rh, rl = sum(hi) / len(hi), sum(lo) / len(lo)
                result = {
                    "status": "MEASURED",
                    "join_key": "segment-or-objection-matched" if matched else "temporal-only",
                    "claim_strength": "strong" if matched else "weak",
                    "n_high": len(hi), "n_low": len(lo),
                    "rate_high": round(rh, 3), "rate_low": round(rl, 3),
                    "lift": round(rh / rl, 3) if rl > 0 else None,
                }
                break
            result = {"status": "INSUFFICIENT",
                      "n_high": len(hi), "n_low": len(lo),
                      "join_key": "segment-or-objection-matched" if matched else "temporal-only",
                      "why": "each arm needs >= 8 connected calls"}
        out[did] = result

    return {"status": "MEASURED", "gate": gate, "dimensions": out,
            "outcome_definition": ("PROXY: advanced = meeting | conversation | "
                                   "gatekeeper passed-or-callback-promised. Not a booked "
                                   "meeting -- there are none yet to measure against.")}


def propose_weights(rubric, join):
    """Re-weight the rubric from measured lift. Staged, never applied here."""
    if join.get("status") != "MEASURED":
        return {"status": "INSUFFICIENT",
                "why": "weights only move on a measured join, never on rep scores alone. "
                       "A dimension can be practised to 1.0 and still predict nothing."}
    props = {}
    for d in rubric["dimensions"]:
        did = d["id"]
        m = join["dimensions"].get(did, {})
        if m.get("status") != "MEASURED" or not m.get("lift"):
            props[did] = {"weight": d["weight"], "changed": False, "why": "no measured lift"}
            continue
        # ONLY A MATCHED JOIN MAY MOVE A WEIGHT. A temporal-only lift says his
        # good practice weeks were also his good calling weeks, which is a
        # correlation with his calendar. Re-weighting the rubric on it would
        # encode "he was well rested in October" as a permanent fact about what
        # makes a good call.
        if m.get("claim_strength") != "strong":
            props[did] = {"weight": d["weight"], "changed": False,
                          "why": f"lift {m['lift']} is {m.get('join_key')} -- too weak to re-weight on"}
            continue
        mult = max(LIFT_FLOOR, min(LIFT_CEIL, m["lift"]))
        props[did] = {"weight": round(d["weight"] * mult, 4), "changed": True,
                      "from": d["weight"], "lift": m["lift"], "multiplier": round(mult, 3)}
    total = sum(p["weight"] for p in props.values()) or 1.0
    for p in props.values():
        p["weight"] = round(p["weight"] / total, 4)   # renormalize to sum 1
    return {"status": "PROPOSED", "weights": props}


# =============================================================================
def build(write=False, propose=False, refresh=True):
    rubric = read_json(RUBRIC)
    if not rubric:
        raise SystemExit("rubric.json missing -- run from the repo root")

    # RE-MINE FIRST, EVERY TIME. A call dispositioned in /dial five minutes ago
    # is already in the activity log; without this it would not reach the trainer
    # until somebody remembered to run the miner, and "somebody remembers" is how
    # the console-logged share sat at 1 row for three months. The mine is Class C
    # over ~1,200 rows -- cheap enough that there is no reason to defer it.
    refreshed = None
    if refresh:
        try:
            from mine import refresh_ground_truth
            total, added = refresh_ground_truth()
            refreshed = {"total": total, "added": added}
        except Exception as e:  # a broken refresh must not take the read down
            refreshed = {"error": str(e)[:200]}

    objections = (read_json(OBJECTIONS) or {}).get("objections", [])
    if not objections:
        raise SystemExit("objection library empty -- run: python bin/trainer/mine.py --write")

    reps = load_reps()
    calls = read_jsonl(GT_CALLS)

    post = posteriors(reps, rubric)
    mode, queue = drill_queue(reps, objections)
    join = join_reps_to_calls(reps, calls)
    weights = propose_weights(rubric, join)

    # The focus dimension: lowest posterior x highest weight. With no reps this
    # is entirely prior-driven and says so.
    focus = min(post.items(), key=lambda kv: kv[1]["posterior"] / max(kv[1]["weight"], 1e-6))

    state = {
        "generated": TODAY,
        "refreshed": refreshed,
        "inputs": {
            "reps": len(reps),
            "real_calls": len(calls),
            "connected_calls": sum(1 for c in calls if c.get("disposition") in CONNECTED),
            "logged_calls": sum(1 for c in calls if c.get("method") == "logged"),
            "mined_calls": sum(1 for c in calls if c.get("method") == "mined-prose"),
            "teardown_calls": sum(1 for c in calls if c.get("method") == "logged-teardown"),
        },
        "posteriors": post,
        "focus_dimension": {"id": focus[0], "label": focus[1]["label"],
                            "posterior": focus[1]["posterior"],
                            "confidence": focus[1]["confidence"]},
        "drill_queue_mode": mode,
        "drill_queue": queue,
        "join": join,
        "weight_proposal": weights,
    }

    if write:
        write_json_atomic(POSTERIORS, state)
    if propose:
        plan = {
            "generated": TODAY,
            "ratified_by_kenneth": False,
            "_contract": ("Staged by bin/trainer/learn.py --propose. bin/trainer/apply.py "
                          "refuses to promote this to plan.json while ratified_by_kenneth "
                          "is false. The loop stages; Kenneth ratifies."),
            "focus_dimension": state["focus_dimension"],
            "drill_queue_mode": mode,
            "drill_queue": [q for q in queue[:6]],
            "weight_proposal": weights,
            "evidence": {"reps": len(reps), "connected_calls": state["inputs"]["connected_calls"]},
        }
        write_json_atomic(PLAN_PROPOSED, plan)
    return state


def report(s):
    i = s["inputs"]
    print(f"\n  SALES TRAINER -- learning layer   ({s['generated']})")
    r = s.get("refreshed") or {}
    delta = ""
    if r.get("error"):
        delta = f"   [refresh FAILED: {r['error']}]"
    elif r.get("added"):
        delta = f"   [{r['added']:+d} new since last read]"
    print(f"  reps {i['reps']}   real calls {i['real_calls']} "
          f"({i['logged_calls']} via /dial / {i['mined_calls']} mined / "
          f"{i.get('teardown_calls', 0)} teardown)   "
          f"connected {i['connected_calls']}{delta}\n")

    print("  DIMENSION                        post    n   confidence     trend")
    print("  " + "-" * 68)
    for _did, d in sorted(s["posteriors"].items(), key=lambda kv: -kv[1]["weight"]):
        tr = f"{d['trend']:+.2f}" if d["trend"] is not None else "  --"
        print(f"  {d['label']:<32} {d['posterior']:.2f}  {d['n']:>3}   "
              f"{d['confidence']:<14} {tr}")

    f = s["focus_dimension"]
    print(f"\n  FOCUS -> {f['label']}  (posterior {f['posterior']:.2f}, {f['confidence']})")

    print(f"\n  DRILL QUEUE   [{s['drill_queue_mode']}]")
    print("  " + "-" * 68)
    print(f"  {'objection':<24} {'prio':>6} {'real n':>7} {'handled':>8}  conf")
    for q in s["drill_queue"][:7]:
        print(f"  {q['objection']:<24} {q['priority']:>6.3f} {q['real_count']:>7} "
              f"{q['handled_posterior']:>8.2f}  {q['confidence']}")

    j = s["join"]
    print(f"\n  JOIN (does practice move the tape?)  -> {j['status']}")
    if j["status"] == "INSUFFICIENT":
        g = j["gate"]
        print(f"     reps {g['reps']}/{g['reps_required']}   "
              f"connected calls {g['connected_calls']}/{g['calls_required']}")
        print(f"     {j['why']}")
    else:
        for did, m in j["dimensions"].items():
            if m.get("status") == "MEASURED":
                print(f"     {did:<22} lift {m['lift']:.2f}  "
                      f"(high {m['rate_high']:.0%} n={m['n_high']} / "
                      f"low {m['rate_low']:.0%} n={m['n_low']})  "
                      f"[{m.get('join_key')} / {m.get('claim_strength')}]")
            else:
                print(f"     {did:<22} INSUFFICIENT")

    w = s["weight_proposal"]
    print(f"\n  RUBRIC WEIGHTS -> {w['status']}")
    if w["status"] == "INSUFFICIENT":
        print(f"     {w['why']}")
    print()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--propose", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-refresh", action="store_true",
                    help="skip the re-mine; read the ground truth exactly as stored")
    a = ap.parse_args()
    s = build(write=a.write or a.propose, propose=a.propose, refresh=not a.no_refresh)
    if a.json:
        print(json.dumps(s, indent=2, ensure_ascii=False))
    else:
        report(s)
        if a.propose:
            print(f"  staged {PLAN_PROPOSED.name} -- ratify it, then: python bin/trainer/apply.py\n")


if __name__ == "__main__":
    main()
