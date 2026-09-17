"""What a rate move costs a specific balance sheet.

Class C: deterministic, no model calls, no keys, no network.
Class A DATA: client balances and lender names never leave Anthropic.

THIS IS THE HALF THAT IS WORTH THE FEE. The differential gate
(`differential.py`) is currently CLOSED and will probably stay closed -- on the
2026-09-17 record the free 1y-minus-funds spread calls move direction 91.7%
against the engine's 65.3%. We have no Fed call to sell.

What we do have is that most owners cannot answer four questions about debt they
already carry: how much of it floats, against which index, when each piece
reprices, and what a cap is actually worth. That is arithmetic on documents in
their filing cabinet, and it is the deliverable.

SCENARIOS, NOT A FORECAST. Cost is computed for EVERY outcome in the engine's
distribution and reported as a spread with a probability-weighted expectation.
The engine's genuine strength is calibration -- on the 2026-09-17 backtest, when
it said 0-20% a move happened 8% of the time, when it said 80-100% it happened
89% -- so the probabilities are worth quoting even though the point call is not.
A single number labelled "our forecast" would throw away the one property that
survived scrutiny.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict

# Outcome ladder, matching the engine's five classes. bp applied to the index.
OUTCOMES = [("cut50+", -50.0), ("cut25", -25.0), ("hold", 0.0),
            ("hike25", 25.0), ("hike50+", 50.0)]

# THE CANONICAL DEFINITION OF "FLOATING". One place, imported by intake.py.
#
# It was briefly two: intake emitted TERM_SOFR and WSJ_PRIME, this set held only
# SOFR and PRIME, and the same book read as 3 floating facilities at intake and
# 1 here. $1.58M of genuinely floating debt would have been reported as fixed --
# silently, with no error, in the direction that understates a client's risk.
# `test_rates.py` asserts every index intake can emit is understood here.
FLOATING_ROOTS = ("SOFR", "PRIME", "FED_FUNDS", "FEDFUNDS", "BSBY", "LIBOR",
                  "AMERIBOR")
FIXED_MARKERS = ("FIXED", "SWAP")


def is_floating(index: str) -> bool:
    """A facility floats if it names a floating root and is not marked fixed.

    Substring matching on purpose: TERM_SOFR, WSJ_PRIME and SOFR_1M all float,
    and a lender will invent a fourth spelling next week. The FIXED check runs
    first and wins, so 'swapped to fixed (was SOFR)' does not read as floating.
    """
    s = (index or "").upper().replace("-", "_").replace(" ", "_")
    if any(m in s for m in FIXED_MARKERS):
        return False
    return any(root in s for root in FLOATING_ROOTS)


@dataclass
class Facility:
    """One credit facility, as the client's own schedule describes it."""
    id: str
    balance: float
    index: str                    # "SOFR", "PRIME", ... or "FIXED"
    spread_bp: float = 0.0
    # Share of a year the repriced rate is actually in effect over the next 12
    # months. A facility that reprices monthly is fully exposed (1.0); one that
    # reprices in 9 months carries the new rate for 3 (0.25).
    exposure_share: float = 1.0
    cap_bp: float | None = None   # rate ceiling, in bp over today's all-in
    floor_bp: float | None = None
    lender: str = ""

    @property
    def floating(self) -> bool:
        return is_floating(self.index)


@dataclass
class Book:
    as_of: str
    facilities: list[Facility] = field(default_factory=list)
    # Anything in the client's export we could not parse. COUNTED, never
    # dropped: a column we cannot read must not look like a client with less
    # debt than they have.
    unparsed: list[dict] = field(default_factory=list)

    @property
    def total(self) -> float:
        return sum(f.balance for f in self.facilities)

    @property
    def floating_total(self) -> float:
        return sum(f.balance for f in self.facilities if f.floating)

    @property
    def exposed_12m(self) -> float:
        """Floating balance weighted by how much of the next year it reprices for."""
        return sum(f.balance * f.exposure_share
                   for f in self.facilities if f.floating)


def facility_cost(f: Facility, move_bp: float) -> float:
    """Incremental annual interest cost for one facility, in dollars.

    A cap or floor truncates the move rather than the cost, because that is what
    the document does -- clipping the dollars afterwards would silently mis-state
    a partially-capped facility.
    """
    if not f.floating or move_bp == 0.0:
        return 0.0
    effective = move_bp
    if f.cap_bp is not None and effective > f.cap_bp:
        effective = f.cap_bp
    if f.floor_bp is not None and effective < f.floor_bp:
        effective = f.floor_bp
    return f.balance * (effective / 10_000.0) * f.exposure_share


def book_cost(book: Book, move_bp: float) -> float:
    return sum(facility_cost(f, move_bp) for f in book.facilities)


def scenarios(book: Book, probs: dict[str, float] | None = None) -> dict:
    """Cost across the whole outcome ladder, plus a weighted expectation.

    `probs` comes from the engine (`predict.forecast()["probs"]`). When it is
    absent the ladder is still returned with `probability: None` -- the exposure
    is a fact about the client and does not depend on anyone's forecast.
    """
    rows = []
    for name, bp in OUTCOMES:
        p = None if probs is None else probs.get(name)
        rows.append({
            "outcome": name,
            "move_bp": bp,
            "annual_cost": book_cost(book, bp),
            "probability": p,
        })

    expected = None
    if probs is not None and all(r["probability"] is not None for r in rows):
        total_p = sum(r["probability"] for r in rows)
        if total_p > 0:
            expected = sum(r["annual_cost"] * r["probability"] for r in rows) / total_p

    costs = [r["annual_cost"] for r in rows]
    return {
        "as_of": book.as_of,
        "total_debt": book.total,
        "floating_debt": book.floating_total,
        "exposed_12m": book.exposed_12m,
        "floating_share": (book.floating_total / book.total) if book.total else 0.0,
        "rows": rows,
        "expected_annual_cost": expected,
        # The spread is the honest headline: this is the range the client is
        # exposed to, and it is true whoever is right about the Fed.
        "worst_case": max(costs),
        "best_case": min(costs),
        "spread": max(costs) - min(costs),
        "unparsed_count": len(book.unparsed),
        "capped_facilities": sum(1 for f in book.facilities
                                 if f.floating and f.cap_bp is not None),
        "uncapped_floating": sum(1 for f in book.facilities
                                 if f.floating and f.cap_bp is None),
    }


def assumptions(book) -> list[dict]:
    """Everything we supplied that the client's schedule did not.

    Each one is rendered in the client document next to the figure it moves, so
    that a number we invented can never read as a number they gave us.
    """
    out = []
    unconfirmed = [f for f in book.facilities if f.floating and f.exposure_share == 1.0]
    if unconfirmed:
        out.append({
            "field": "repricing frequency",
            "assumed": "fully exposed for the next 12 months (share = 1.0)",
            "affects": "repricing inside 12mo, and every figure in the ladder",
            "n": len(unconfirmed),
            "why": ("A debt schedule almost never carries a reset date. Assuming "
                    "full exposure OVERSTATES the number rather than flattering "
                    "it -- confirm the real reset dates and this falls."),
        })
    uncapped = [f for f in book.facilities if f.floating and f.cap_bp is None]
    if uncapped:
        out.append({
            "field": "caps and floors",
            "assumed": "none, i.e. the hike column is unbounded",
            "affects": "the hike25 and hike50+ rows",
            "n": len(uncapped),
            "why": ("Caps usually live in a rider or an ISDA, not the schedule. "
                    "Absence of a cap column is NOT evidence of no cap -- if any "
                    "of these are capped, the worst case falls."),
        })
    return out


def as_dict(book: Book) -> dict:
    d = asdict(book)
    d["total"] = book.total
    d["floating_total"] = book.floating_total
    d["exposed_12m"] = book.exposed_12m
    return d
