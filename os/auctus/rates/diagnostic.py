"""The Rate Exposure Diagnostic -- one JSON, one deliverable.

Class C compute. Class A data.

    python diagnostic.py --demo            human-readable, synthetic book
    python diagnostic.py --demo --json     what the /rates dashboard reads
    python diagnostic.py --client <id>     a real book from clients/<id>/book.json

Ties three things together and refuses to blur them:
  1. EXPOSURE      a fact about the client. True whoever is right about the Fed.
  2. SCENARIOS     cost across the engine's whole distribution, never a point.
  3. THE GATE      whether we are allowed to quote a differential at all.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import differential as D          # noqa: E402
from exposure import Book, Facility, assumptions, scenarios  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CLIENTS = os.path.join(HERE, "clients")

# Names that are never a real client. A book under one of these is banner-ed
# whatever its contents say, so a rehearsal cannot be promoted to a deliverable
# by deleting one JSON key.
REHEARSAL_IDS = {"rehearsal", "demo", "test", "sample", "example"}

SYNTHETIC_BANNER = (
    "SYNTHETIC -- this book describes nobody. Generated for rehearsal. "
    "No figure below is a real client's debt and none may be shown as one."
)


def demo_book() -> Book:
    """A rehearsal book carrying the four traps a real export carries: a fixed
    facility that must not be counted as exposed, a partially-capped facility,
    a mid-year repricing, and a row we deliberately cannot parse."""
    return Book(
        as_of="2026-09-17",
        facilities=[
            Facility("RC-1", 2_400_000, "SOFR", spread_bp=275,
                     exposure_share=1.0, lender="[synthetic] regional bank"),
            Facility("TL-2", 1_100_000, "SOFR", spread_bp=325,
                     exposure_share=0.25, cap_bp=25,
                     lender="[synthetic] regional bank"),
            Facility("EQ-3", 480_000, "PRIME", spread_bp=100,
                     exposure_share=0.5, lender="[synthetic] equipment lessor"),
            Facility("MTG-4", 3_200_000, "FIXED", spread_bp=0,
                     lender="[synthetic] life co"),
        ],
        unparsed=[{"row": 7, "raw": "see attached schedule B",
                   "why": "no balance column could be read"}],
    )


def load_book(client: str) -> tuple[Book, bool]:
    """Returns (book, synthetic).

    THE BANNER TRAVELS WITH THE BOOK, not with the command. `--demo` used to be
    the only thing that set it, so a synthetic book written into clients/ by an
    intake rehearsal produced an unbannered report -- which is precisely the
    rule this repo inherited from Tempo ("no synthetic artefact leaves without
    its banner") being broken by the person who wrote it down.
    A book is synthetic if it says so, or if its id is a known rehearsal name.
    """
    path = os.path.join(CLIENTS, client, "book.json")
    if not os.path.isfile(path):
        sys.exit("no book at %s" % path)
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    synthetic = bool(raw.get("synthetic")) or client in REHEARSAL_IDS
    return Book(
        as_of=raw["as_of"],
        facilities=[Facility(**x) for x in raw.get("facilities", [])],
        unparsed=raw.get("unparsed", []),
    ), synthetic


def engine_probs() -> tuple[dict | None, str | None]:
    """The engine's distribution for the next meeting, or None with a reason.

    Never fabricates a distribution. A diagnostic with no probabilities still
    ships -- the exposure ladder does not need them.
    """
    fomc = D.FOMC
    if not os.path.isdir(fomc):
        return None, "FOMC engine not found at %s" % fomc
    sys.path.insert(0, fomc)
    try:
        import predict  # noqa: E402
        f = predict.forecast()
        return f.get("probs"), None
    except Exception as e:  # noqa: BLE001 -- a broken engine must not take the
        return None, "engine did not produce a forecast: %s" % e  # deliverable down


def build(book: Book, synthetic: bool) -> dict:
    probs, prob_err = engine_probs()
    gate = D.evaluate()
    sc = scenarios(book, probs)
    return {
        "banner": SYNTHETIC_BANNER if synthetic else None,
        "synthetic": synthetic,
        "exposure": sc,
        # EVERY SURFACE GETS THESE, not just the markdown deliverable.
        # report.py disclosed them and the /rates page did not, so the page
        # showed "repricing inside 12mo" in gold as a measured fact when it is
        # exposure_share defaulting to 1.0. Same display-vs-compute split the
        # seam check exists to catch, introduced in the surface that was meant
        # to demonstrate the discipline.
        "assumptions": assumptions(book),
        "probabilities": probs,
        "probabilities_unavailable": prob_err,
        "gate": gate.as_dict(),
        # Said in the deliverable, not just in the repo. The offer is diagnosis;
        # telling a client what to do with their debt is investment advice.
        "scope_note": ("This diagnoses exposure and prices scenarios. It does "
                       "not recommend a hedge, a refinance or a swap."),
    }


def render(d: dict) -> str:
    e = d["exposure"]
    g = d["gate"]
    L = []
    if d["banner"]:
        L += ["", "  " + "=" * 68, "  " + d["banner"], "  " + "=" * 68]
    L += ["", "  RATE EXPOSURE DIAGNOSTIC          as of %s" % e["as_of"], ""]
    L += ["    total debt            $%13s" % f"{e['total_debt']:,.0f}",
          "    floating              $%13s   (%.0f%% of the book)"
          % (f"{e['floating_debt']:,.0f}", 100 * e["floating_share"]),
          "    repricing inside 12mo $%13s   <- what is actually exposed"
          % f"{e['exposed_12m']:,.0f}", ""]
    L += ["    %-9s %8s  %14s  %s" % ("outcome", "move", "annual cost", "prob")]
    for r in e["rows"]:
        p = "   --" if r["probability"] is None else "%5.1f%%" % (100 * r["probability"])
        L.append("    %-9s %+7.0fbp  %14s  %s"
                 % (r["outcome"], r["move_bp"], f"${r['annual_cost']:,.0f}", p))
    L.append("")
    if e["expected_annual_cost"] is not None:
        L.append("    probability-weighted  $%13s"
                 % f"{e['expected_annual_cost']:,.0f}")
    L += ["    range you are exposed to  $%s across the ladder"
          % f"{e['spread']:,.0f}", ""]
    if e["uncapped_floating"]:
        L.append("    %d floating facility(ies) carry NO cap."
                 % e["uncapped_floating"])
    if e["unparsed_count"]:
        L.append("    %d row(s) could not be parsed and are EXCLUDED from every"
                 " figure above -- they are not zero, they are unknown."
                 % e["unparsed_count"])
    L += ["", "    -- what we do not claim --",
          "    differential gate: %s" % ("OPEN" if g["open"] else "CLOSED")]
    import textwrap
    L += ["    " + ln for ln in textwrap.wrap(g["reason"], 70)]
    L += ["", "    " + "\n    ".join(textwrap.wrap(d["scope_note"], 70)), ""]
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description="Rate Exposure Diagnostic (Class C)")
    ap.add_argument("--client")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    if not a.demo and not a.client:
        ap.error("pass --demo or --client <id>")
    if a.demo:
        book, synthetic = demo_book(), True
    else:
        book, synthetic = load_book(a.client)
    d = build(book, synthetic=synthetic)
    print(json.dumps(d, indent=1) if a.json else render(d))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
