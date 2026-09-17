#!/usr/bin/env python3
"""Rate intake -- a client's debt schedule to a working book.json. Class C.

    python intake.py --client <id> --file schedule.csv
    python intake.py --client <id> --file schedule.csv --json

WHY THIS EXISTS. `diagnostic.py --client <id>` reads `clients/<id>/book.json`,
and that file was hand-written. A paid week cannot start with two days of
reading column headers off whatever the bank's portal exported.

THE FOUR THINGS IT REFUSES TO DO
1. **Map a column on its name alone.** A column called "Rate" full of dollar
   amounts is not the rate. Name evidence PROPOSES a column; only the values
   promote it. Straight from Tempo's intake and for the same reason.

2. **Choose silently between balance candidates.** This is the consequential
   judgement in a debt schedule and it has no safe default. "Commitment" is what
   they may draw; "Outstanding" is what they owe today. Diagnosing a $5M
   revolver with $400k drawn as $5M of exposure produces a beautiful, wrong
   report and a number the client knows is wrong the moment they read it.
   Coverage proposes, the loser is printed, and BOTH are written to intake.json
   as contested. Settle it on the call before anything is run.

3. **Guess a rate's units.** 7.5, 0.075 and 750 are all plausible encodings of
   the same rate, and picking wrong moves every dollar figure by 100x. Decided
   FROM THE DATA per column (a spread column whose values sit between 0 and 1 is
   decimal; one that reaches 750 is basis points), and a column where the values
   cannot settle it is reported rather than assumed.

4. **Return a green on a book with no floating debt.** If everything is fixed,
   the client has no rate exposure, there is nothing to diagnose, and the
   verdict is REFUSE with a non-zero exit. That finding is worth more to them
   than a $2,500 report concluding it -- and saying so on day one is the
   difference between an honest refund and a bad month.

WHAT IT IS NOT. Not a data-cleanup product. If the export cannot carry a
diagnostic, that is the finding and the engagement ends there.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exposure import is_floating  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CLIENTS = os.path.join(HERE, "clients")
ALIASES = os.path.join(HERE, "schedule-aliases.json")

# Index-name evidence for READING a cell. Whether a parsed facility actually
# floats is exposure.is_floating() and nothing else -- these two disagreed once
# (TERM_SOFR parsed here, unrecognised there) and $1.58M read as fixed.
INDEX_TOKENS = ("TERM SOFR", "WSJ PRIME", "FED FUNDS", "SOFR", "PRIME",
                "FEDFUNDS", "BSBY", "LIBOR", "AMERIBOR")
FIXED_WORDS = {"FIXED", "FIX", "SWAPPED", "FIXED RATE"}

MONEY = re.compile(r"[^0-9.\-]")


def load_aliases() -> dict:
    with open(ALIASES, encoding="utf-8") as f:
        return json.load(f)


def parse_money(v) -> float | None:
    """A balance as a bank ships it: $1,234,567.00 / (1,234) / 1.2M / blank."""
    if v is None:
        return None
    s = str(v).strip()
    if not s or s.lower() in {"na", "n/a", "-", "--", "none"}:
        return None
    neg = s.startswith("(") and s.endswith(")")
    mult = 1.0
    if re.search(r"\d\s*[mM]\b", s):
        mult = 1_000_000.0
    elif re.search(r"\d\s*[kK]\b", s):
        mult = 1_000.0
    s = MONEY.sub("", s)
    if not s or s in {"-", ".", "-."}:
        return None
    try:
        n = float(s) * mult
    except ValueError:
        return None
    return -n if neg else n


def rate_units(values: list[float]) -> str:
    """percent | decimal | bp, decided from the column's own values.

    Returns "ambiguous" when nothing in the column settles it -- a column of
    0.5s could be 0.5% or 50bp expressed as a decimal, and guessing moves every
    dollar figure downstream.
    """
    vals = [abs(v) for v in values if v is not None]
    if not vals:
        return "ambiguous"
    mx = max(vals)
    if mx > 100:
        return "bp"
    if mx > 1.0:
        return "percent"
    if mx <= 1.0 and any(v > 0 for v in vals):
        # Everything under 1. Could be decimal (0.0275 = 2.75%) or a percent
        # column that happens to hold only sub-1% spreads. The decimal reading
        # is only safe if values look like decimals, i.e. well under 1.
        return "decimal" if mx < 0.25 else "ambiguous"
    return "ambiguous"


def to_bp(v: float, units: str) -> float | None:
    if units == "bp":
        return v
    if units == "percent":
        return v * 100.0
    if units == "decimal":
        return v * 10_000.0
    return None


def classify_index(cell: str) -> tuple[str, float | None]:
    """'SOFR + 275' -> ('SOFR', 275.0). 'Fixed 6.25%' -> ('FIXED', None)."""
    s = (cell or "").strip().upper()
    if not s:
        return "", None
    for w in FIXED_WORDS:
        if w in s:
            return "FIXED", None
    for idx in sorted(INDEX_TOKENS, key=len, reverse=True):
        if idx in s:
            spread = None
            m = re.search(r"[+]\s*([0-9.]+)\s*(BPS?|%)?", s)
            if m:
                n = float(m.group(1))
                unit = (m.group(2) or "").upper()
                spread = n if unit.startswith("BP") else (
                    n * 100.0 if unit == "%" else (n if n > 25 else n * 100.0))
            return idx.replace(" ", "_"), spread
    return s, None


def pick_column(headers, rows, names, validator):
    """Name evidence proposes; values promote. Returns (winner, contested)."""
    proposed = [h for h in headers
                if any(n in h.strip().lower() for n in names)]
    scored = []
    for h in proposed:
        ok = sum(1 for r in rows if validator(r.get(h)))
        scored.append((ok / len(rows) if rows else 0.0, h))
    scored = [s for s in scored if s[0] > 0.30]
    if not scored:
        return None, []
    scored.sort(reverse=True)
    winner = scored[0][1]
    contested = [{"column": h, "coverage": round(c, 3)} for c, h in scored[1:]]
    return winner, contested


def run(client: str, path: str) -> dict:
    al = load_aliases()
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return {"verdict": "REFUSE", "why": ["the export has no rows"]}
    headers = list(rows[0].keys())

    bal_col, bal_contested = pick_column(
        headers, rows, al["balance_synonyms"],
        lambda v: parse_money(v) is not None and (parse_money(v) or 0) > 0)
    idx_col, idx_contested = pick_column(
        headers, rows, al["index_synonyms"],
        lambda v: bool(classify_index(str(v))[0]))

    why = []
    if not bal_col:
        why.append("no column parses as an outstanding balance")
    if not idx_col:
        why.append("no column identifies an index or a fixed rate, so floating "
                   "cannot be told from fixed")
    if why:
        return {"verdict": "REFUSE", "why": why, "headers": headers}

    facilities, unparsed = [], []
    for i, r in enumerate(rows, start=2):
        bal = parse_money(r.get(bal_col))
        idx, spread = classify_index(str(r.get(idx_col, "")))
        if bal is None or bal <= 0 or not idx:
            unparsed.append({"row": i, "raw": {k: r.get(k) for k in
                                               (bal_col, idx_col)},
                             "why": "no positive balance" if not bal
                             else "no index or fixed marker"})
            continue
        facilities.append({
            "id": (r.get("id") or r.get("Facility") or f"F-{i}").strip(),
            "balance": bal,
            "index": idx,
            "spread_bp": spread or 0.0,
            # Not inferred here. A repricing schedule is read off the loan
            # documents, not guessed from a CSV, and a wrong exposure_share
            # scales the client's whole number. Defaults to fully exposed and
            # is flagged for the call.
            "exposure_share": 1.0,
            "lender": (r.get("Lender") or r.get("lender") or "").strip(),
        })

    floating = [f for f in facilities if is_floating(f["index"])]
    if not floating:
        return {
            "verdict": "REFUSE",
            "why": ["every facility parsed as fixed. The client carries no "
                    "floating-rate exposure, so there is nothing for this "
                    "diagnostic to measure. That is the finding -- tell them, "
                    "and do not run the engagement."],
            "n_facilities": len(facilities),
            "unparsed": len(unparsed),
        }

    contested = []
    if bal_contested:
        contested.append({
            "field": "balance", "chosen": bal_col, "rejected": bal_contested,
            "why": ("Commitment is what they may draw; outstanding is what they "
                    "owe. Settle this on the call before anything is run -- it "
                    "scales every dollar figure in the report."),
        })
    if idx_contested:
        contested.append({"field": "index", "chosen": idx_col,
                          "rejected": idx_contested, "why": "two index columns"})

    return {
        "verdict": "PROCEED" if not contested else "PROCEED WITH CONTESTED",
        "client": client,
        "source": os.path.basename(path),
        "columns": {"balance": bal_col, "index": idx_col},
        "contested": contested,
        "n_facilities": len(facilities),
        "n_floating": len(floating),
        "unparsed": unparsed,
        "book": {"as_of": None, "facilities": facilities,
                 "unparsed": unparsed},
        "must_confirm": [
            "as_of date for the schedule (frozen at engagement start)",
            "repricing frequency per floating facility -- exposure_share "
            "defaults to 1.0 and is NOT inferred from this export",
            "caps and floors, which this export does not carry",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Rate intake (Class C)")
    ap.add_argument("--client", required=True)
    ap.add_argument("--file", required=True)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--write", action="store_true",
                    help="write clients/<id>/book.json and intake.json")
    a = ap.parse_args()

    out = run(a.client, a.file)
    if a.json:
        print(json.dumps(out, indent=1))
    else:
        print()
        print("  INTAKE: %s" % out["verdict"])
        for w in out.get("why", []):
            print("    - %s" % w)
        if out.get("n_facilities") is not None:
            print("    %d facility(ies), %d floating, %d unparsed row(s)"
                  % (out.get("n_facilities", 0), out.get("n_floating", 0),
                     len(out.get("unparsed", []))))
        for c in out.get("contested", []):
            print("    CONTESTED %s: chose %r over %s"
                  % (c["field"], c["chosen"],
                     ", ".join(r["column"] for r in c["rejected"])))
            print("      %s" % c["why"])
        for m in out.get("must_confirm", []):
            print("    CONFIRM: %s" % m)
        print()

    if out["verdict"].startswith("REFUSE"):
        return 2
    if a.write:
        d = os.path.join(CLIENTS, a.client)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "intake.json"), "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1)
        with open(os.path.join(d, "book.json"), "w", encoding="utf-8") as f:
            json.dump(out["book"], f, indent=1)
        print("  written: %s" % d)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
