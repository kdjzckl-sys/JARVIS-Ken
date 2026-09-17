#!/usr/bin/env python3
"""Rate Exposure report. Class C.

Writes two documents from the same book, and the difference between them is the
product's integrity:

  report-internal.md   everything. The gate's full arithmetic, every assumption
                       we made on the client's behalf, and the losing comparison
                       against the free curve.
  report-client.md     the deliverable. A figure may appear here as a FACT only
                       if it came off the client's own schedule. Everything we
                       supplied ourselves is labelled ASSUMED, in the same table
                       as the number it affects.

THE RULE, ENFORCED IN CODE. An assumption is never quoted as a measurement, and
a differential is never quoted at all while the gate is closed. Both are
assertions in this file rather than instructions in the README, because a README
is what fails on the call where the prospect is nodding.

Read report-internal.md before report-client.md. Always.

Usage
  python report.py --client rehearsal
  python report.py --client rehearsal --stdout
"""
from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import diagnostic as G          # noqa: E402
import differential as D        # noqa: E402

CLIENTS = G.CLIENTS


def usd(n: float) -> str:
    return ("-$" if n < 0 else "$") + f"{abs(n):,.0f}"


def _assumptions(book) -> list[dict]:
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


def client_report(client: str, d: dict, book, assumptions: list[dict]) -> str:
    e, g = d["exposure"], d["gate"]
    L = []
    if d["banner"]:
        L += ["> **%s**" % d["banner"], ""]
    L += ["# Rate Exposure Diagnostic — %s" % client, "",
          "As of **%s**. Frozen at engagement start: the schedule below is the "
          "one you gave us, and it is not re-stated later." % e["as_of"], "",
          "---", "", "## 1. What you actually carry", "",
          "| | |", "|---|---|",
          "| total debt | **%s** |" % usd(e["total_debt"]),
          "| floating | **%s** (%.0f%% of the book) |"
          % (usd(e["floating_debt"]), 100 * e["floating_share"]),
          "| repricing inside 12 months | **%s** |" % usd(e["exposed_12m"]),
          ""]
    if e["unparsed_count"]:
        L += ["**%d row(s) of your schedule could not be read and are excluded "
              "from every figure above.** They are not zero, they are unknown. "
              "They are listed in the appendix and are the first thing to "
              "resolve." % e["unparsed_count"], ""]

    L += ["---", "", "## 2. What each outcome costs you", "",
          "Every outcome is priced. **This is a range you are exposed to, not a "
          "prediction of which one happens** — see section 3 for why we do not "
          "make that prediction.", "",
          "| outcome | move | annual cost | probability |", "|---|---|---|---|"]
    for r in e["rows"]:
        p = "—" if r["probability"] is None else "%.1f%%" % (100 * r["probability"])
        L.append("| %s | %+.0fbp | **%s** | %s |"
                 % (r["outcome"], r["move_bp"], usd(r["annual_cost"]), p))
    L += ["", "**Range across the ladder: %s.**" % usd(e["spread"])]
    if e["expected_annual_cost"] is not None:
        L.append("Probability-weighted: %s." % usd(e["expected_annual_cost"]))
    L += ["", "The probabilities are the FOMC engine's, and they are used here "
          "for one reason: they are well calibrated. Over 233 meetings, when it "
          "said 0–20% a move happened 8% of the time; when it said 80–100% it "
          "happened 89%. They are not used to pick an outcome.", ""]

    if assumptions:
        L += ["---", "", "## 3. What we assumed, because your schedule did not say",
              "", "Each of these moves the figures above. None of them came "
              "from your documents.", "",
              "| field | what we assumed | affects | facilities |",
              "|---|---|---|---|"]
        for a in assumptions:
            L.append("| %s | %s | %s | %d |"
                     % (a["field"], a["assumed"], a["affects"], a["n"]))
        L.append("")
        for a in assumptions:
            L.append("- **%s** — %s" % (a["field"], a["why"]))
        L.append("")

    n = 4 if assumptions else 3
    L += ["---", "", "## %d. What we do not claim" % n, ""]
    if not g["open"]:
        L += ["**We are not selling you a Fed forecast, and here is why.**", "",
              g["reason"], ""]
        if g.get("move_direction") is not None:
            L += ["| on the %s meetings where rates moved | direction |"
                  % g.get("n_moves"), "|---|---|"]
            if g.get("curve_on_moves") is not None:
                L.append("| the freely available 1-year-minus-fed-funds spread "
                         "| **%.1f%%** |" % g["curve_on_moves"])
            L += ["| our engine | %.1f%% |" % g["move_direction"],
                  "| repeating the last decision | %.1f%% |"
                  % g["momentum_baseline"], ""]
        L += ["You can compute that spread yourself in a spreadsheet, for free. "
              "We tell you this because a diagnostic that hid it would be worth "
              "less than one that did not.", ""]
    L += ["%s" % d["scope_note"], "",
          "---", "", "## Appendix — facilities as read", "",
          "| id | lender | balance | index | spread | floating |",
          "|---|---|---|---|---|---|"]
    for f in book.facilities:
        L.append("| %s | %s | %s | %s | %+.0fbp | %s |"
                 % (f.id, f.lender or "—", usd(f.balance), f.index,
                    f.spread_bp, "yes" if f.floating else "no"))
    L.append("")
    if book.unparsed:
        L += ["### Rows we could not read", ""]
        for u in book.unparsed:
            L.append("- row %s — %s" % (u.get("row"), u.get("why")))
        L.append("")
    return "\n".join(L)


def internal_report(client: str, d: dict, book, assumptions: list[dict]) -> str:
    e, g = d["exposure"], d["gate"]
    L = ["# INTERNAL — %s" % client, "",
         "Read this before the client document. Nothing here is for the client.",
         "", "---", "", "## The gate", "",
         "**%s**" % ("OPEN" if g["open"] else "CLOSED"), "", g["reason"], ""]
    if g.get("move_direction") is not None:
        L += ["| | |", "|---|---|",
              "| headline direction | %.1f%% |" % g["headline_direction"],
              "| on moves | %.1f%% |" % g["move_direction"],
              "| momentum, on moves | %.1f%% |" % g["momentum_baseline"],
              "| always-hold | %.1f%% |" % g["always_hold"],
              "| edge vs momentum | %+.1f pts |" % g["edge_vs_momentum"],
              "| real market baseline on file | %s |"
              % ("yes" if g["has_real_market_baseline"] else "NO"), ""]
    for c in g.get("caveats", []):
        L += ["- " + c]
    L += ["", "---", "", "## What we assumed on their behalf", ""]
    if not assumptions:
        L.append("Nothing — every input came off their schedule.")
    for a in assumptions:
        L += ["- **%s** (%d facilities): %s. Affects %s. %s"
              % (a["field"], a["n"], a["assumed"], a["affects"], a["why"])]
    L += ["", "---", "", "## Exposure", "",
          "- total %s, floating %s, exposed 12mo %s"
          % (usd(e["total_debt"]), usd(e["floating_debt"]), usd(e["exposed_12m"])),
          "- ladder range %s, weighted %s"
          % (usd(e["spread"]),
             usd(e["expected_annual_cost"]) if e["expected_annual_cost"]
             is not None else "n/a"),
          "- %d uncapped floating, %d capped, %d unparsed rows"
          % (e["uncapped_floating"], e["capped_facilities"], e["unparsed_count"]),
          ""]
    if d.get("probabilities_unavailable"):
        L += ["**Probabilities unavailable:** %s"
              % d["probabilities_unavailable"], ""]
    L += ["---", "", "## Before this is sent", "",
          "- [ ] every CONTESTED field in intake.json settled with the client",
          "- [ ] as_of confirmed and frozen",
          "- [ ] repricing frequency confirmed per floating facility",
          "- [ ] caps and floors confirmed (absence of a column is not absence of a cap)",
          "- [ ] unparsed rows resolved or explicitly accepted",
          "- [ ] Ultron audit on the client directory (Class A, third-party PII)",
          ""]
    return "\n".join(L)


# --------------------------------------------------------------------------
# The assertions. These run before anything is written.
# --------------------------------------------------------------------------
class ReportRefused(Exception):
    pass


def _enforce(d: dict, client_md: str, book) -> None:
    e, g = d["exposure"], d["gate"]

    if not e["as_of"]:
        raise ReportRefused(
            "book.as_of is null. The baseline must be frozen at engagement "
            "start and stated on the document; a report with no as-of date "
            "cannot be defended three months later.")

    if d["synthetic"] and not d["banner"]:
        raise ReportRefused("synthetic book with no banner -- refusing to write")
    if d["synthetic"] and d["banner"] not in client_md:
        raise ReportRefused("banner did not reach the client document")

    # THE ONE THAT MATTERS. A closed gate must not leak a differential.
    if not g["open"]:
        lowered = client_md.lower()
        for phrase in ("differential", "we expect the fed", "our forecast is",
                       "we predict", "basis points of edge"):
            if phrase in lowered:
                raise ReportRefused(
                    "gate is CLOSED but the client document contains %r. A "
                    "differential may not be quoted, implied or narrated while "
                    "the engine has not beaten the curve." % phrase)

    # Every assumption we made must be visible in the client document, by name.
    for a in _assumptions(book):
        if a["field"] not in client_md:
            raise ReportRefused(
                "assumption %r moves the numbers but is not disclosed in the "
                "client document" % a["field"])

    # Display must equal compute.
    if usd(e["total_debt"]) not in client_md:
        raise ReportRefused("total debt in the document does not match the book")


def build(client: str) -> tuple[str, str, dict]:
    book, synthetic = G.load_book(client)
    d = G.build(book, synthetic=synthetic)
    assumptions = _assumptions(book)
    c = client_report(client, d, book, assumptions)
    i = internal_report(client, d, book, assumptions)
    _enforce(d, c, book)
    return c, i, d


def main() -> int:
    ap = argparse.ArgumentParser(description="Rate Exposure report (Class C)")
    ap.add_argument("--client", required=True)
    ap.add_argument("--stdout", action="store_true")
    a = ap.parse_args()

    try:
        c, i, _ = build(a.client)
    except ReportRefused as e:
        print("\n  REPORT REFUSED\n    %s\n" % e)
        return 2

    if a.stdout:
        print(c)
        return 0
    d = os.path.join(CLIENTS, a.client)
    os.makedirs(d, exist_ok=True)
    for name, body in (("report-client.md", c), ("report-internal.md", i)):
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            f.write(body)
    print("\n  written:\n    %s\n    %s\n"
          % (os.path.join(d, "report-internal.md"),
             os.path.join(d, "report-client.md")))
    print("  Read report-internal.md first. Always.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
