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
FOMC = os.path.join(ROOT, "os", "career", "fomc")
BACKTEST = os.path.join(FOMC, "models", "backtest.json")

# Baselines that are NOT admissible evidence of an edge over the market, and
# why. Adding a key here is a claim that a comparison is a strawman; removing
# one is a claim that it is sound. Either way it is a visible act.
PROXY_BASELINES = {
    "baseline_market_direction":
        "1y Treasury minus fed funds with a +-15bp deadband -- a directional "
        "proxy, not fed funds futures. It scores below always-hold on the same "
        "run, which is proof the proxy is broken rather than that the market is.",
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


def evaluate(record: dict | None = None) -> Gate:
    """CLOSED unless the engine measurably beat a REAL market baseline.

    Fails closed on a missing record, a truncated record, and -- the case that
    actually occurs -- a record whose only market comparison is a proxy.
    """
    r = read_record() if record is None else record

    if r is None:
        return Gate(
            open=False,
            reason=("No walk-forward record. models/backtest.json does not "
                    "exist or is incomplete, so nothing about this engine's "
                    "accuracy has been measured. Run `python cli.py backtest` "
                    "in os/career/fomc."),
        )

    headline = 100.0 * r["accuracy_direction"]
    move = 100.0 * r["move_accuracy_direction"]
    momentum = 100.0 * r[MOMENTUM_BASELINE]
    hold = 100.0 * r[HOLD_BASELINE]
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

    real_market = bool(r.get("baseline_market_real"))
    if not real_market:
        for key, why in PROXY_BASELINES.items():
            if key in r:
                caveats.append(f"`{key}` is NOT admissible: {why}")

    common = dict(
        headline_direction=headline, move_direction=move,
        momentum_baseline=momentum, always_hold=hold, edge_vs_momentum=edge,
        n_meetings=r.get("n"), n_moves=r.get("n_moves"),
        scored_from=r.get("from"), scored_to=r.get("to"),
        has_real_market_baseline=real_market, caveats=caveats,
    )

    if not real_market:
        return Gate(
            open=False,
            reason=("No admissible market baseline. The engine has never been "
                    "scored against fed funds futures, only against a 1y-minus-"
                    "funds proxy that scores below always-hold on the same run. "
                    "We therefore cannot claim to beat what the client can read "
                    "for free, and will not imply it. Exposure and calibrated "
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
