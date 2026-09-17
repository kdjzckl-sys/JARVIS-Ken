#!/usr/bin/env python3
"""Rate seam check. Class C. It RAISES.

Every assertion here sits on a JOINT between two stores that are supposed to
agree, and the check exists because in this repo they have not.

`docs/learning-layers-audit.md` section 3.2 states the rule this file follows:

  "The general shape of both failures in this document, and of the ground-truth
   seam that never fired, is a display path and a scoring path reading different
   stores with nothing reconciling them. Every such pair deserves one assertion.
   The rule that makes it work is that IT RAISES."

This lane has already produced two of exactly that shape, within an hour of
being written, both silent and both understating client risk:

  - intake said 3 floating facilities, exposure said 1, because each module
    carried its own list of index names. $1.58M read as fixed. No error.
  - the synthetic banner was attached to the COMMAND rather than the book, so a
    rehearsal book rendered a clean report indistinguishable from a deliverable.

Neither raised. Both were found by reading output, which does not scale.

Usage
  python seam_check.py --client rehearsal
  python seam_check.py --client rehearsal --quiet
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import diagnostic as G          # noqa: E402
import differential as D        # noqa: E402
import exposure as X            # noqa: E402
import report as R              # noqa: E402


class Seam:
    def __init__(self, quiet: bool = False):
        self.failures: list[str] = []
        self.checks = 0
        self.quiet = quiet

    def check(self, name: str, ok: bool, detail: str = "") -> None:
        self.checks += 1
        if not self.quiet:
            print(("  PASS  " if ok else "  FAIL  ") + name
                  + (("\n          " + detail) if detail and not ok else ""))
        if not ok:
            self.failures.append("%s: %s" % (name, detail) if detail else name)


def run(client: str, quiet: bool = False) -> Seam:
    s = Seam(quiet)
    cdir = os.path.join(G.CLIENTS, client)

    book, synthetic = G.load_book(client)
    d = G.build(book, synthetic=synthetic)
    e, g = d["exposure"], d["gate"]

    # ---- joint 1: intake.json <-> book.json ------------------------------
    ipath = os.path.join(cdir, "intake.json")
    intake = None
    if os.path.isfile(ipath):
        with open(ipath, encoding="utf-8") as f:
            intake = json.load(f)
        s.check("intake facility count == book facility count",
                intake.get("n_facilities") == len(book.facilities),
                "intake %s, book %d" % (intake.get("n_facilities"),
                                        len(book.facilities)))
        # THE BUG THAT ALREADY HAPPENED. Two modules, two definitions of
        # floating, one book, two answers.
        book_floating = sum(1 for f in book.facilities if f.floating)
        s.check("intake floating count == exposure floating count",
                intake.get("n_floating") == book_floating,
                "intake %s, exposure %d -- the two modules disagree about what "
                "floats, which is how $1.58M was once reported as fixed"
                % (intake.get("n_floating"), book_floating))
        s.check("intake unparsed count == book unparsed count",
                len(intake.get("unparsed", [])) == len(book.unparsed),
                "intake %d, book %d" % (len(intake.get("unparsed", [])),
                                        len(book.unparsed)))

    # ---- joint 2: book <-> exposure engine -------------------------------
    unknown = [f.index for f in book.facilities
               if f.index and not X.is_floating(f.index)
               and not any(m in f.index.upper() for m in X.FIXED_MARKERS)]
    s.check("every index is either floating or explicitly fixed",
            not unknown,
            "unrecognised, and silently treated as fixed: %s" % sorted(set(unknown)))

    s.check("book.as_of is set",
            bool(e["as_of"]),
            "a report with no as-of date cannot be defended in three months")

    s.check("floating total <= total debt",
            e["floating_debt"] <= e["total_debt"] + 1e-6)

    s.check("exposed_12m <= floating total",
            e["exposed_12m"] <= e["floating_debt"] + 1e-6,
            "exposure_share cannot make a facility more than fully exposed")

    # ---- joint 3: the ladder <-> the book --------------------------------
    recomputed = X.scenarios(book, d["probabilities"])
    s.check("ladder recomputes to the same numbers",
            all(abs(a["annual_cost"] - b["annual_cost"]) < 1e-6
                for a, b in zip(e["rows"], recomputed["rows"])))
    s.check("hold costs exactly zero",
            next(r["annual_cost"] for r in e["rows"] if r["outcome"] == "hold") == 0.0,
            "a hold that costs money means a sign or a share is wrong")
    if d["probabilities"]:
        total_p = sum(r["probability"] for r in e["rows"]
                      if r["probability"] is not None)
        s.check("probabilities sum to 1",
                abs(total_p - 1.0) < 0.02, "sum = %.4f" % total_p)

    # ---- joint 4: the gate <-> the backtest artifact on disk -------------
    rec = D.read_record()
    if rec is not None and g.get("move_direction") is not None:
        s.check("gate's move accuracy == the artifact's",
                abs(g["move_direction"] - 100.0 * rec["move_accuracy_direction"]) < 1e-6,
                "gate %.3f vs artifact %.3f"
                % (g["move_direction"], 100.0 * rec["move_accuracy_direction"]))
        sub = D.subset_baselines(rec)
        if sub:
            s.check("gate's momentum is the MOVE-subset figure, not all-meeting",
                    abs(g["momentum_baseline"] - sub["momentum_on_moves"]) < 1e-6,
                    "using the all-meeting baseline invents an edge out of the "
                    "hold mix")

    # ---- joint 4b: the DASHBOARD payload <-> the markdown deliverable ----
    # The gap that let a display bug through. report.py discloses every
    # assumption and refuses to write without it; the /rates page read the same
    # diagnostic JSON, which did not carry them, and showed
    # "repricing inside 12mo" in gold as a measured fact. Two surfaces, one
    # book, different honesty. The seam check only read the markdown, so
    # nothing caught it.
    import exposure as _X
    expected = _X.assumptions(book)
    s.check("diagnostic payload carries the assumptions",
            "assumptions" in d,
            "the dashboard reads this payload; without them the page shows an "
            "assumed figure as a measured one")
    s.check("payload assumptions == the report's assumptions",
            [a["field"] for a in d.get("assumptions", [])] ==
            [a["field"] for a in expected],
            "two surfaces computing assumptions separately is the is_floating "
            "bug again")
    if expected:
        s.check("an assumed exposure figure is not presented as measured",
                any(a["field"] == "repricing frequency" for a in d.get("assumptions", []))
                or all(f.exposure_share != 1.0 for f in book.facilities if f.floating),
                "exposed_12m equals the floating balance because share "
                "defaulted to 1.0, and nothing says so")

    # ---- joint 5: the computed state <-> the written document ------------
    cpath = os.path.join(cdir, "report-client.md")
    if os.path.isfile(cpath):
        with open(cpath, encoding="utf-8") as f:
            md = f.read()
        s.check("client doc's total debt matches the book",
                R.usd(e["total_debt"]) in md)
        s.check("client doc's exposed figure matches the book",
                R.usd(e["exposed_12m"]) in md)
        s.check("synthetic book -> banner in the client doc",
                (not d["synthetic"]) or (d["banner"] and d["banner"] in md),
                "a synthetic artefact reached a deliverable without its banner")
        # The one that matters commercially.
        if not g["open"]:
            leaked = [p for p in ("differential", "we predict", "our forecast is",
                                  "we expect the fed")
                      if p in md.lower()]
            s.check("closed gate -> no differential language in the client doc",
                    not leaked, "found %s" % leaked)
        for a in R._assumptions(book):
            s.check("assumption disclosed: %s" % a["field"],
                    a["field"] in md,
                    "it moves the client's numbers and is not named in the doc")
        s.check("unparsed rows disclosed when present",
                e["unparsed_count"] == 0 or "could not be read" in md)

        ipath_internal = os.path.join(cdir, "report-internal.md")
        s.check("internal report exists beside the client one",
                os.path.isfile(ipath_internal),
                "the client doc must never be the only document")

    return s


def main() -> int:
    ap = argparse.ArgumentParser(description="Rate seam check (Class C, raises)")
    ap.add_argument("--client", required=True)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    print("\n  SEAM CHECK -- %s\n" % a.client)
    s = run(a.client, a.quiet)
    print()
    if s.failures:
        print("  %d of %d FAILED\n" % (len(s.failures), s.checks))
        for f in s.failures:
            print("    - %s" % f)
        print()
        # It raises. A chain that produced a beautiful report over a book that
        # does not support it must not exit 0.
        raise SystemExit(1)
    print("  %d checks, all pass.\n" % s.checks)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
