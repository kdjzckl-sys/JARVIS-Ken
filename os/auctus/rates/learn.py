"""The learning layer -- can anything here beat the free signal?

Class C: deterministic, no model calls, no keys, no network.

    python learn.py              the leaderboard
    python learn.py --json
    python learn.py --confusion  where each strategy actually fails

THE HYPOTHESIS THIS EXISTS TO TEST. The 2026-09-17 walk-forward record says the
engine and the curve fail in OPPOSITE places:

    engine   8.7% false alarms on holds     65.3% direction on moves
    curve    false-alarms constantly        91.7% direction on moves

If that decomposition is real then neither should be used alone. The engine
knows WHETHER the Fed moves; the curve knows WHICH WAY. A hybrid that lets each
one answer the question it is good at should beat both, and a rate-exposure
client only ever needed the combination.

This module tests that against every alternative on the same rows, and reports
the answer whichever way it comes out.

-----------------------------------------------------------------------------
THE RULES THAT KEEP THIS HONEST
-----------------------------------------------------------------------------
1. SAME ROWS, ALWAYS. Every strategy is scored on the identical meeting list,
   and every subset figure (holds, moves) is computed per strategy on that same
   split. Comparing a move-subset number to an all-meeting number is how the
   engine's 83.3% headline came to look like skill when ~69% of it is holds.

2. THE ENGINE'S ROWS ARE ALREADY WALK-FORWARD. `preds` comes from a backtest
   that refit at every meeting on prior data only. The curve and momentum rules
   need no fitting at all. So combining them with a FIXED rule introduces no
   leakage.

3. A TUNED THRESHOLD IS NOT FREE. Any strategy with a parameter chosen by
   looking at outcomes is marked IN-SAMPLE and reported separately, and the same
   strategy is re-run with the threshold chosen walk-forward (expanding window,
   decided only on meetings strictly before the one being predicted). When those
   two disagree, the walk-forward number is the real one.

4. A STRATEGY THAT WINS BY PREDICTING HOLDS HAS WON NOTHING. ~69% of meetings
   are holds. Every table prints the move subset next to the headline.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
# The FOMC engine is a separate repository since 2026-09-18 -- see
# decisions/2026-09-18-fomc-extracted-standalone.md. Read-only, as before.
FOMC = os.environ.get("FOMC_ENGINE_ROOT") or os.path.join(
    os.path.dirname(ROOT), "fomc-engine")
BACKTEST = os.path.join(FOMC, "engine", "models", "backtest.json")

DEADBAND = 0.15          # the curve rule's own deadband, from backtest._mkt_call
P_MOVE_FIXED = 0.50      # a priori, not tuned
WARMUP = 60              # meetings before a walk-forward threshold is allowed


def sign(x) -> int:
    return (x > 0) - (x < 0)


def p_move(r) -> float:
    """P(the Fed does anything at all) = 1 - P(hold)."""
    return 1.0 - r["probs"][2]


def curve_call(r, deadband: float = DEADBAND) -> int:
    m = r.get("mkt_1y")
    if m is None:
        return 0
    return 1 if m > deadband else (-1 if m < -deadband else 0)


# ---------------------------------------------------------------------------
# Strategies. Each maps a meeting row -> predicted direction in {-1, 0, +1}.
# ---------------------------------------------------------------------------
def s_engine(r):
    return sign(r["pred"])


def s_curve(r):
    return curve_call(r)


def s_momentum(r):
    return sign(r.get("prev_label", 0))


def s_always_hold(r):
    return 0


def make_hybrid(threshold: float):
    """THE HYPOTHESIS. Engine decides whether; curve decides which way.

    If the engine says a move is likelier than `threshold`, take the curve's
    direction. Otherwise hold. If the engine wants a move and the curve is
    inside its deadband (no opinion), fall back to the engine's own direction --
    abstaining would silently turn the hybrid into always-hold on those rows.
    """
    def f(r):
        if p_move(r) <= threshold:
            return 0
        c = curve_call(r)
        return c if c != 0 else sign(r["pred"])
    return f


def make_consensus(threshold: float):
    """Move only when engine and curve agree on direction. Strictly more
    conservative than the hybrid -- fewer false alarms, more missed moves."""
    def f(r):
        if p_move(r) <= threshold:
            return 0
        c, e = curve_call(r), sign(r["pred"])
        return e if (c == e and e != 0) else 0
    return f


def evaluate(rows, fn) -> dict:
    moves = [r for r in rows if r["actual"] != 0]
    holds = [r for r in rows if r["actual"] == 0]
    correct = sum(1 for r in rows if fn(r) == sign(r["actual"]))
    move_correct = sum(1 for r in moves if fn(r) == sign(r["actual"]))
    false_alarm = sum(1 for r in holds if fn(r) != 0)
    missed = sum(1 for r in moves if fn(r) == 0)
    wrong_way = sum(1 for r in moves if fn(r) != 0 and fn(r) != sign(r["actual"]))
    return {
        "n": len(rows),
        "all": 100.0 * correct / len(rows) if rows else 0.0,
        "moves": 100.0 * move_correct / len(moves) if moves else 0.0,
        "n_moves": len(moves),
        "false_alarm": 100.0 * false_alarm / len(holds) if holds else 0.0,
        "missed_moves": 100.0 * missed / len(moves) if moves else 0.0,
        # The one that costs a client real money: we told them which way and we
        # were pointing the wrong way. Distinct from missing a move entirely.
        "wrong_way": 100.0 * wrong_way / len(moves) if moves else 0.0,
    }


def walk_forward_threshold(rows, factory, grid) -> tuple[list[int], list[float]]:
    """Pick the threshold on prior meetings only, then apply it to this one.

    This is the only version of a tuned strategy that means anything. The
    in-sample twin is reported beside it so the gap is visible rather than
    argued about.
    """
    preds, chosen = [], []
    for i, r in enumerate(rows):
        if i < WARMUP:
            t = P_MOVE_FIXED
        else:
            hist = rows[:i]
            best, best_acc = P_MOVE_FIXED, -1.0
            for g in grid:
                f = factory(g)
                acc = sum(1 for h in hist if f(h) == sign(h["actual"]))
                if acc > best_acc:
                    best, best_acc = g, acc
            t = best
        chosen.append(t)
        preds.append(factory(t)(r))
    return preds, chosen


def evaluate_precomputed(rows, preds) -> dict:
    lookup = {id(r): p for r, p in zip(rows, preds)}
    return evaluate(rows, lambda r: lookup[id(r)])


def run(path: str = BACKTEST) -> dict:
    if not os.path.isfile(path):
        sys.exit("no backtest artifact at %s -- run `python cli.py backtest` "
                 "in the fomc-engine repo first" % path)
    with open(path, encoding="utf-8") as f:
        rec = json.load(f)
    rows = rec["preds"]
    grid = [round(0.20 + 0.05 * i, 2) for i in range(13)]  # 0.20 .. 0.80

    out = {"n": len(rows), "from": rec.get("from"), "to": rec.get("to"),
           "strategies": [], "threshold_grid": [grid[0], grid[-1]]}

    def add(name, fn, note="", tuning="none"):
        e = evaluate(rows, fn)
        e.update(name=name, note=note, tuning=tuning)
        out["strategies"].append(e)

    add("always-hold", s_always_hold, "predicts nothing; the floor")
    add("momentum", s_momentum, "repeat the last action")
    add("curve (1y-FF)", s_curve, "free, one subtraction, public")
    add("engine", s_engine, "the FOMC reaction function alone")
    add(f"HYBRID @{P_MOVE_FIXED}", make_hybrid(P_MOVE_FIXED),
        "engine decides IF, curve decides WHICH WAY", tuning="a-priori")
    add(f"consensus @{P_MOVE_FIXED}", make_consensus(P_MOVE_FIXED),
        "move only when engine and curve agree", tuning="a-priori")

    # Tuned, both ways, so the optimism is measurable.
    for label, factory in (("HYBRID", make_hybrid), ("consensus", make_consensus)):
        best_t, best_acc = None, -1.0
        for g in grid:
            f = factory(g)
            acc = sum(1 for r in rows if f(r) == sign(r["actual"]))
            if acc > best_acc:
                best_t, best_acc = g, acc
        add(f"{label} @{best_t} IN-SAMPLE", factory(best_t),
            "threshold chosen by looking at the answers -- NOT a real score",
            tuning="in-sample")
        preds, chosen = walk_forward_threshold(rows, factory, grid)
        e = evaluate_precomputed(rows, preds)
        e.update(name=f"{label} walk-forward t",
                 note="threshold refit each meeting on prior data only",
                 tuning="walk-forward",
                 final_threshold=chosen[-1])
        out["strategies"].append(e)

    return out


# ---------------------------------------------------------------------------
# THE PART THAT CHANGES THE ANSWER: errors are not equally expensive.
#
# Every figure above ranks by ACCURACY, which weights all three mistakes the
# same. For this product they are nothing alike:
#
#   MISSED MOVE   the client went into a repricing with no idea it was coming.
#                 This is the failure the Diagnostic is sold to prevent.
#   WRONG WAY     we named a direction and it was the other one. Worse than
#                 missing it, because they acted on it.
#   FALSE ALARM   we priced a hike that did not happen. In a DIAGNOSTIC this is
#                 nearly free -- the client read one extra row of a table and
#                 took no position. It only becomes expensive if they hedge on
#                 it, which is the Build rung and their decision, not ours.
#
# Weights are stated here rather than fitted, because there is no dataset that
# can tell you what a surprise costs a specific owner. Change them and the
# ranking changes -- that is the point of writing them down.
# ---------------------------------------------------------------------------
COST = {"missed": 1.0, "wrong_way": 1.5, "false_alarm": 0.05}


def cost_score(e: dict) -> float:
    """Expected regret per meeting, in 'units of a surprise'. Lower is better."""
    n, nm = e["n"], e["n_moves"]
    nh = n - nm
    missed = (e["missed_moves"] / 100.0) * nm
    wrong = (e["wrong_way"] / 100.0) * nm
    false = (e["false_alarm"] / 100.0) * nh
    return (COST["missed"] * missed + COST["wrong_way"] * wrong
            + COST["false_alarm"] * false) / n


def render_cost(out: dict) -> str:
    rows = sorted(out["strategies"], key=cost_score)
    L = ["", "  RANKED BY CLIENT REGRET, not accuracy", "",
         "    a missed move costs %.2f, a wrong-way call %.2f, a false alarm %.2f"
         % (COST["missed"], COST["wrong_way"], COST["false_alarm"]),
         "    (stated, not fitted -- no dataset knows what a surprise costs an owner)",
         ""]
    L += ["  %-26s %9s %8s %9s" % ("strategy", "regret", "ON MOVES", "tuning")]
    L += ["  " + "-" * 60]
    for s in rows:
        L.append("  %-26s %9.4f %7.1f%% %9s"
                 % (s["name"], cost_score(s), s["moves"], s["tuning"]))
    L += [""]
    return "\n".join(L)


def render(out: dict, confusion: bool = False) -> str:
    L = ["", "  STRATEGY LEADERBOARD -- %d meetings, %s to %s"
         % (out["n"], out["from"], out["to"]), ""]
    L += ["  %-26s %7s %8s %9s %8s %9s" %
          ("strategy", "all", "ON MOVES", "false al.", "missed", "wrong way")]
    L += ["  " + "-" * 74]
    for s in out["strategies"]:
        mark = ""
        if s["tuning"] == "in-sample":
            mark = "  <- optimistic"
        elif s["tuning"] == "walk-forward":
            mark = "  <- honest"
        L.append("  %-26s %6.1f%% %7.1f%% %8.1f%% %7.1f%% %8.1f%%%s"
                 % (s["name"], s["all"], s["moves"], s["false_alarm"],
                    s["missed_moves"], s["wrong_way"], mark))
    L += ["", "  ON MOVES is the column that matters for a rate-exposure client.",
          "  'all' is ~69%% holds and rewards predicting nothing.", ""]
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description="Rate strategy lab (Class C)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--confusion", action="store_true")
    a = ap.parse_args()
    out = run()
    if a.json:
        print(json.dumps(out, indent=1))
    else:
        print(render(out, a.confusion))
        print(render_cost(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
