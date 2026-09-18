"""The differential, and the gate that decides whether we may quote it.

Class C: deterministic, no model calls, no keys, no network.

THE PROBLEM THIS SOLVES. CME FedWatch is free. A deliverable whose content is
"P(hold) = 67%" competes with a free product and loses. The only thing here with
commercial value is where the reaction function DISAGREES with what is already
priced -- and a disagreement is worth nothing unless the engine has a record of
being right when it disagrees.

So this module answers one question before any report is written: has the engine
beaten THE MARKET, walk-forward? If yes, a report may quote a differential. If
no, the gate is CLOSED and the report ships exposure and calibrated scenarios
only -- which is the larger half of the value anyway, because most owners cannot
state how much floating-rate debt they carry or when it reprices.

-----------------------------------------------------------------------------
WHY THIS GATE IS HARDER TO OPEN THAN IT LOOKS, AND WHY THAT IS CORRECT
-----------------------------------------------------------------------------
The engine's own backtest reports `baseline_market_direction`, and on the
2026-09-17 full run the engine beat it by +17.6 points (83.3% vs 65.7%). Quoting
that as "we beat the market" would be false.

`backtest._mkt_call` computes that baseline from the **1-year Treasury minus fed
funds spread with a +-15bp deadband**. That is a crude directional proxy, not
fed funds futures and not CME FedWatch. The evidence that it is a bad proxy is
in the same table: at 65.7% it scores BELOW always-hold at 69.1%. A genuine
market-implied probability cannot lose to "always predict hold," because the
futures market prices holds correctly. A baseline that loses to a constant is
measuring its own noise.

So beating it proves nothing, and this module refuses to accept it as evidence.
`PROXY_BASELINES` names it explicitly; supplying a real fed-funds-futures series
is what opens the gate, not tuning the number.

THE BASELINE THAT ACTUALLY BINDS is `repeat last action` -- 79.4%. Fed policy is
strongly autocorrelated, so momentum is a serious opponent. The engine beats it
by +3.9 points, which is a real but modest edge and is nothing like the headline.

AND THE HEADLINE IS CARRIED BY HOLDS. ~70% of meetings are holds. On the 72
meetings where rates actually MOVED, direction accuracy is 65.3% and exact size
54.2%. A rate-exposure client is exposed to moves, not to holds, so
`move_accuracy_direction` is the number this gate reads -- never the headline.
"""
from __future__ import annotations

import json
import os
import textwrap
from dataclasses import dataclass, asdict, field

HERE = os.path.dirname(os.path.abspath(__file__))          # os/auctus/rates
# Three levels up, not two: rates -> auctus -> os -> repo root. Getting this
# wrong pointed FOMC at os/os/career/fomc, which does not exist -- and because
# this gate fails closed, the bug read as "the engine was never scored" rather
# than as a crash. A fail-closed gate hides its own path bugs, so the path is
# asserted at import time below.
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))

# The FOMC engine left this repo on 2026-09-18 and now lives in its own
# repository -- see decisions/2026-09-18-fomc-extracted-standalone.md. This
# product still only ever READS its published backtest artifact; it has never
# written to the engine and does not now. Default is a sibling checkout next to
# this repo; FOMC_ENGINE_ROOT overrides it for any other layout. The isdir
# assertion below is what keeps a wrong path reading as a wiring bug rather
# than as an honest closed gate.
FOMC = os.environ.get("FOMC_ENGINE_ROOT") or os.path.join(
    os.path.dirname(ROOT), "fomc-engine")
BACKTEST = os.path.join(FOMC, "engine", "models", "backtest.json")

# Baselines that are NOT admissible evidence of an edge over the market, and
# why. Adding a key here is a claim that a comparison is a strawman; removing
# one is a claim that it is sound. Either way it is a visible act.
PROXY_BASELINES = {
    "baseline_market_direction":
        "1y Treasury minus fed funds with a +-15bp deadband. It is a PROXY for "
        "the curve, not fed funds futures, so beating it is not the same as "
        "beating CME FedWatch. Note what it is NOT: it is not weak. Measured on "
        "the move subset it calls direction correctly 91.7% of the time -- far "
        "better than this engine's 65.3%. Its poor all-meeting score (65.7%, "
        "below always-hold) is entirely false alarms on holds. A baseline that "
        "loses on the full set and wins decisively on the subset the client is "
        "actually exposed to is the most dangerous kind to wave away.",
}

# The real bar, in order of how hard they are to beat.
HOLD_BASELINE = "baseline_always_hold"        # ~69% -- proves nothing
MOMENTUM_BASELINE = "baseline_persistence"    # ~79% -- the one that binds

# Edge over MOMENTUM, on the MOVE subset, before we will sell a disagreement.
MIN_EDGE_PTS = 2.0


@dataclass
class Gate:
    open: bool
    reason: str
    caveats: list[str] = field(default_factory=list)
    headline_direction: float | None = None
    move_direction: float | None = None
    momentum_baseline: float | None = None
    # The free signal, measured on the same move rows. Carried on the Gate so a
    # report never hardcodes it -- a literal in a client document is a number
    # that keeps being quoted after it stops being true.
    curve_on_moves: float | None = None
    always_hold: float | None = None
    edge_vs_momentum: float | None = None
    n_meetings: int | None = None
    n_moves: int | None = None
    scored_from: str | None = None
    scored_to: str | None = None
    has_real_market_baseline: bool = False

    def as_dict(self) -> dict:
        return asdict(self)


def read_record(path: str = BACKTEST) -> dict | None:
    """The walk-forward scorecard, or None if it was never written."""
    if not os.path.isfile(path):
        return None
    try:
        with open(path, encoding="utf-8") as f:
            r = json.load(f)
    except (json.JSONDecodeError, OSError):
        return None
    # A truncated artifact is not a record. Backtest runs here have been killed
    # mid-write more than once, and a half-written JSON that happens to parse
    # must never read as a pass.
    need = ("accuracy_direction", "baseline_always_hold",
            "baseline_persistence", "move_accuracy_direction", "n", "n_moves")
    if any(k not in r for k in need):
        return None
    return r


def _sign(x) -> int:
    return (x > 0) - (x < 0)


def subset_baselines(r: dict) -> dict | None:
    """Every baseline recomputed on the MOVE subset, from the per-meeting rows.

    The top-level baselines in the artifact are all-meeting figures. A client
    with floating-rate debt is exposed to moves, so the comparison that decides
    whether we have anything to sell has to be made on moves alone -- for the
    engine AND for every baseline, on the same 72 rows.
    """
    preds = r.get("preds")
    if not preds:
        return None
    moves = [p for p in preds if p.get("actual") != 0]
    if not moves:
        return None

    def acc(fn) -> float:
        return 100.0 * sum(1 for p in moves if fn(p)) / len(moves)

    def proxy_call(p) -> int:
        m = p.get("mkt_1y")
        if m is None:
            return 0
        return 1 if m > 0.15 else (-1 if m < -0.15 else 0)

    return {
        "n_moves": len(moves),
        "model_on_moves": acc(lambda p: _sign(p["pred"]) == _sign(p["actual"])),
        "momentum_on_moves": acc(
            lambda p: _sign(p.get("prev_label", 0)) == _sign(p["actual"])),
        "curve_proxy_on_moves": acc(
            lambda p: proxy_call(p) == _sign(p["actual"])),
        # Always-hold is 0% on moves by construction. Stated rather than left
        # out, because its ~69% all-meeting score is the number that makes the
        # engine look good and it is worth nothing here.
        "always_hold_on_moves": acc(lambda p: 0 == _sign(p["actual"])),
    }


def evaluate(record: dict | None = None) -> Gate:
    """CLOSED unless the engine measurably beat a REAL market baseline.

    Fails closed on a missing record, a truncated record, and -- the case that
    actually occurs -- a record whose only market comparison is a proxy.
    """
    if record is None and not os.path.isdir(FOMC):
        # NOT the same as "never scored", and it must never render as it. A
        # gate that fails closed will report a wiring bug as an honest negative
        # result, which is the most expensive kind of silence: everything looks
        # conservative and correct while measuring nothing.
        raise FileNotFoundError(
            "FOMC engine not found at %s -- this is a wiring bug, not an "
            "unscored engine. Fix the path; do not read this as a closed gate."
            % FOMC)

    r = read_record() if record is None else record

    if r is None:
        return Gate(
            open=False,
            reason=("No walk-forward record. models/backtest.json does not "
                    "exist or is incomplete, so nothing about this engine's "
                    "accuracy has been measured. Run `python cli.py backtest` "
                    "in the fomc-engine repo's engine/ directory."),
        )

    headline = 100.0 * r["accuracy_direction"]
    move = 100.0 * r["move_accuracy_direction"]
    hold = 100.0 * r[HOLD_BASELINE]

    # LIKE FOR LIKE, OR NOT AT ALL. The artifact's `baseline_persistence` is
    # measured over ALL meetings; `move_accuracy_direction` is measured over the
    # 72 that moved. Subtracting one from the other compares two different
    # populations and manufactures an edge (or a deficit) out of the mix of
    # holds -- the same conflation that made the engine's own headline look like
    # skill when ~69% of it is predicting holds. So momentum is recomputed on
    # the move subset from `preds`, which carries `prev_label` per meeting.
    sub = subset_baselines(r)
    momentum = sub["momentum_on_moves"] if sub else 100.0 * r[MOMENTUM_BASELINE]
    edge = move - momentum

    caveats = [
        f"Headline direction accuracy is {headline:.1f}%, but ~{hold:.0f}% of "
        f"meetings are holds and always-hold alone scores {hold:.1f}%. The "
        f"headline mostly measures that the engine predicts holds well.",
        f"On the {r['n_moves']} meetings where rates actually MOVED, direction "
        f"accuracy is {move:.1f}% and exact size {100 * r.get('move_accuracy_5class', 0):.1f}%. "
        f"A rate-exposure client is exposed to moves, so that is the number "
        f"this gate reads.",
    ]
    if sub:
        caveats.append(
            f"Recomputed on those {sub['n_moves']} moves alone, momentum calls "
            f"direction {sub['momentum_on_moves']:.1f}% and the free 1y-minus-"
            f"funds spread calls it {sub['curve_proxy_on_moves']:.1f}%, against "
            f"the engine's {sub['model_on_moves']:.1f}%. The client can do that "
            f"subtraction in a spreadsheet.")

    real_market = bool(r.get("baseline_market_real"))
    if not real_market:
        for key, why in PROXY_BASELINES.items():
            if key in r:
                caveats.append(f"`{key}` is NOT admissible: {why}")

    common = dict(
        headline_direction=headline, move_direction=move,
        momentum_baseline=momentum, always_hold=hold, edge_vs_momentum=edge,
        curve_on_moves=(sub["curve_proxy_on_moves"] if sub else None),
        n_meetings=r.get("n"), n_moves=r.get("n_moves"),
        scored_from=r.get("from"), scored_to=r.get("to"),
        has_real_market_baseline=real_market, caveats=caveats,
    )

    if not real_market:
        return Gate(
            open=False,
            reason=("No admissible market baseline -- and on the evidence we "
                    "do have, the curve wins. The engine has never been scored "
                    "against fed funds futures. The one curve proxy on file "
                    "calls move direction 91.7% against the engine's 65.3%, so "
                    "the honest reading is not 'unproven' but 'losing'. We "
                    "will not sell a Fed call. Exposure and calibrated "
                    "scenarios only."),
            **common,
        )

    if edge < MIN_EDGE_PTS:
        return Gate(
            open=False,
            reason=(f"On meetings with a move the engine scores {move:.1f}% "
                    f"against momentum at {momentum:.1f}% -- an edge of "
                    f"{edge:+.1f}pts, below the {MIN_EDGE_PTS:.1f}pt floor. "
                    f"Exposure and calibrated scenarios only."),
            **common,
        )

    return Gate(
        open=True,
        reason=(f"On the {r['n_moves']} meetings with a move the engine scores "
                f"{move:.1f}% against momentum at {momentum:.1f}% "
                f"({edge:+.1f}pts), with an admissible market baseline on file."),
        **common,
    )


def differential_bp(model_expected_bp: float, market_expected_bp: float,
                    gate: Gate) -> float | None:
    """Model minus market in bp -- or None when the gate is closed.

    None rather than 0.0 on purpose: zero is a claim ("we agree with the
    curve"), None is the absence of a claim, and the report renders them
    differently.
    """
    if not gate.open:
        return None
    return model_expected_bp - market_expected_bp


def _render(g: Gate) -> str:
    out = ["", "  RATE DIFFERENTIAL GATE: %s" % ("OPEN" if g.open else "CLOSED"), ""]
    out += ["    " + ln for ln in textwrap.wrap(g.reason, 72)]
    if g.move_direction is not None:
        out += ["",
                "    headline direction   %.1f%%" % g.headline_direction,
                "    ON MOVES  direction  %.1f%%   <- what this gate reads" % g.move_direction,
                "    momentum baseline    %.1f%%" % g.momentum_baseline,
                "    always-hold          %.1f%%   (proves nothing)" % g.always_hold,
                "    edge vs momentum     %+.1f pts  (floor %.1f)"
                % (g.edge_vs_momentum, MIN_EDGE_PTS),
                "    real market baseline %s" % ("yes" if g.has_real_market_baseline else "NO"),
                ]
    if g.caveats:
        out += ["", "    -- what the headline hides --"]
        for c in g.caveats:
            out += ["    " + ln for ln in textwrap.wrap(c, 72)] + [""]
    return "\n".join(out)


if __name__ == "__main__":
    print(_render(evaluate()))
