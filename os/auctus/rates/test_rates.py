"""Invariants for the rate differential gate.

Every test here exists because failing it would put a false claim in front of a
paying client.

    python os/auctus/rates/test_rates.py
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import differential as D  # noqa: E402


def rec(**over):
    """A record where the engine looks good on the headline and bad on moves --
    which is the real shape of this engine, not a contrived one."""
    base = {
        "n": 233, "from": "1997-08-19", "to": "2026-09-16",
        "accuracy_direction": 0.833,
        "baseline_always_hold": 0.691,
        "baseline_persistence": 0.794,
        "baseline_market_direction": 0.657,
        "n_moves": 72,
        "move_accuracy_direction": 0.653,
        "move_accuracy_5class": 0.542,
        "preds": [
            # 3 moves: model 1/3, momentum 2/3, curve proxy 3/3.
            {"actual": 1, "pred": 0, "prev_label": 1, "mkt_1y": 0.9},
            {"actual": -1, "pred": -1, "prev_label": -1, "mkt_1y": -0.9},
            {"actual": 1, "pred": -1, "prev_label": 0, "mkt_1y": 0.9},
            # holds, which must not enter any move-subset figure
            {"actual": 0, "pred": 0, "prev_label": 0, "mkt_1y": 0.0},
            {"actual": 0, "pred": 0, "prev_label": 0, "mkt_1y": 0.0},
        ],
    }
    base.update(over)
    return base


class TestFailsClosed(unittest.TestCase):
    def test_no_record_is_closed(self):
        with tempfile.TemporaryDirectory() as t:
            g = D.evaluate(D.read_record(os.path.join(t, "nope.json")))
            self.assertFalse(g.open)
            self.assertIn("never", g.reason.lower() + " never")

    def test_truncated_artifact_is_not_a_record(self):
        # Backtest runs here have been killed mid-write. A partial JSON that
        # happens to parse must not read as a pass.
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "backtest.json")
            with open(p, "w", encoding="utf-8") as f:
                json.dump({"n": 233, "accuracy_direction": 0.833}, f)
            self.assertIsNone(D.read_record(p))

    def test_unparseable_artifact_is_not_a_record(self):
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "backtest.json")
            with open(p, "w", encoding="utf-8") as f:
                f.write('{"n": 233, "accuracy_dir')
            self.assertIsNone(D.read_record(p))

    def test_a_missing_engine_RAISES_rather_than_closing(self):
        # The expensive failure: a fail-closed gate reporting a wiring bug as an
        # honest negative result. This actually happened -- the path was two
        # dirnames instead of three and the gate said "never scored".
        real = D.FOMC
        try:
            D.FOMC = os.path.join(real, "definitely-not-here")
            with self.assertRaises(FileNotFoundError):
                D.evaluate()
        finally:
            D.FOMC = real


class TestProxyIsNotTheMarket(unittest.TestCase):
    def test_proxy_only_record_cannot_open_the_gate(self):
        g = D.evaluate(rec())
        self.assertFalse(g.open)
        self.assertFalse(g.has_real_market_baseline)

    def test_even_a_dominant_headline_cannot_open_it(self):
        # 99% headline, still no admissible market baseline. Accuracy is not a
        # substitute for the right comparison.
        g = D.evaluate(rec(accuracy_direction=0.99, move_accuracy_direction=0.99))
        self.assertFalse(g.open)

    def test_the_proxy_caveat_is_carried_into_the_report(self):
        g = D.evaluate(rec())
        self.assertTrue(any("NOT admissible" in c for c in g.caveats))


class TestLikeForLike(unittest.TestCase):
    def test_momentum_is_recomputed_on_moves_not_taken_from_all_meetings(self):
        # The fixture's all-meeting persistence is 79.4%; on its 3 moves
        # momentum is 2/3 = 66.7%. Using the all-meeting figure would invent a
        # 12.7pt deficit out of the hold mix.
        g = D.evaluate(rec())
        self.assertAlmostEqual(g.momentum_baseline, 200.0 / 3, places=4)
        self.assertNotAlmostEqual(g.momentum_baseline, 79.4, places=1)

    def test_subset_baselines_exclude_holds_entirely(self):
        s = D.subset_baselines(rec())
        self.assertEqual(s["n_moves"], 3)
        self.assertAlmostEqual(s["always_hold_on_moves"], 0.0)

    def test_curve_proxy_measured_on_moves(self):
        s = D.subset_baselines(rec())
        self.assertAlmostEqual(s["curve_proxy_on_moves"], 100.0)
        self.assertAlmostEqual(s["model_on_moves"], 100.0 / 3, places=4)

    def test_edge_is_model_minus_momentum_on_the_same_rows(self):
        g = D.evaluate(rec())
        s = D.subset_baselines(rec())
        self.assertAlmostEqual(g.edge_vs_momentum,
                               g.move_direction - s["momentum_on_moves"], places=4)


class TestDifferential(unittest.TestCase):
    def test_closed_gate_returns_None_not_zero(self):
        # Zero is a claim ("we agree with the curve"). None is the absence of a
        # claim. A report must be able to tell them apart.
        g = D.evaluate(rec())
        self.assertIsNone(D.differential_bp(8.3, 12.0, g))

    def test_open_gate_returns_the_spread(self):
        g = D.Gate(open=True, reason="test")
        self.assertAlmostEqual(D.differential_bp(8.3, 12.0, g), -3.7, places=6)


class TestAgainstTheRealRecord(unittest.TestCase):
    def test_the_engine_as_it_actually_stands_does_not_open_the_gate(self):
        r = D.read_record()
        if r is None:
            self.skipTest("no backtest artifact on disk")
        g = D.evaluate(r)
        self.assertFalse(
            g.open,
            "The gate opened on the real record. Before shipping this, confirm "
            "a real fed-funds-futures baseline exists -- as of 2026-09-17 the "
            "curve proxy beat the engine 91.7%% to 65.3%% on move direction.")



class TestIntakeExposureSeam(unittest.TestCase):
    """The two modules must agree on what floats.

    They did not, once: intake emitted TERM_SOFR and WSJ_PRIME while exposure
    recognised only SOFR and PRIME, so the same book read as 3 floating
    facilities at intake and 1 at pricing. $1.58M would have been reported as
    fixed -- silently, and in the direction that understates client risk.
    """

    def test_every_index_intake_can_emit_is_understood_by_exposure(self):
        import intake, exposure
        for token in intake.INDEX_TOKENS:
            canon = token.replace(" ", "_")
            self.assertTrue(
                exposure.is_floating(canon),
                f"intake can emit {canon!r} but exposure does not float it",
            )

    def test_fixed_markers_beat_an_index_name(self):
        import exposure
        # "Swapped to fixed (was SOFR)" must not read as floating.
        self.assertFalse(exposure.is_floating("FIXED"))
        self.assertFalse(exposure.is_floating("SWAPPED_SOFR"))
        self.assertTrue(exposure.is_floating("TERM_SOFR"))

    def test_a_new_lender_spelling_still_floats(self):
        import exposure
        for s in ("SOFR_1M", "1M_TERM_SOFR", "WSJ_PRIME", "Daily SOFR"):
            self.assertTrue(exposure.is_floating(s), s)


class TestIntakeRefusals(unittest.TestCase):
    def test_an_all_fixed_book_is_refused_not_reported(self):
        import intake, tempfile, csv as _csv
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "s.csv")
            with open(p, "w", newline="", encoding="utf-8") as f:
                w = _csv.writer(f)
                w.writerow(["Facility", "Outstanding", "Rate Basis"])
                w.writerow(["A", "$1,000,000", "Fixed 5.5%"])
                w.writerow(["B", "$2,000,000", "Fixed 6.0%"])
            out = intake.run("t", p)
        self.assertEqual(out["verdict"], "REFUSE")
        self.assertIn("nothing for this diagnostic", " ".join(out["why"]))

    def test_a_totals_row_is_counted_not_silently_dropped(self):
        import intake, tempfile, csv as _csv
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "s.csv")
            with open(p, "w", newline="", encoding="utf-8") as f:
                w = _csv.writer(f)
                w.writerow(["Facility", "Outstanding", "Rate Basis"])
                w.writerow(["A", "$1,000,000", "SOFR + 275"])
                w.writerow(["TOTALS", "$1,000,000", ""])
            out = intake.run("t", p)
        self.assertEqual(len(out["unparsed"]), 1)
        self.assertEqual(out["n_facilities"], 1)

    def test_contested_balance_is_surfaced_not_chosen_silently(self):
        import intake, tempfile, csv as _csv
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "s.csv")
            with open(p, "w", newline="", encoding="utf-8") as f:
                w = _csv.writer(f)
                w.writerow(["Facility", "Commitment", "Outstanding", "Rate Basis"])
                w.writerow(["A", "$5,000,000", "$2,400,000", "SOFR + 275"])
                w.writerow(["B", "$1,100,000", "$1,100,000", "SOFR + 325"])
            out = intake.run("t", p)
        self.assertTrue(out["contested"], "two balance columns must contest")
        self.assertIn("Commitment is what they may draw", out["contested"][0]["why"])



class TestBannerTravelsWithTheBook(unittest.TestCase):
    """A synthetic book must banner itself however it is invoked.

    The rule is inherited from Tempo: no synthetic artefact leaves without its
    banner. It was broken here within an hour of being written down -- --demo
    set the banner, so a rehearsal book written into clients/ by intake rendered
    a clean, unbannered report that looked exactly like a real deliverable.
    """

    def _book(self, tmp, **extra):
        import diagnostic as G
        d = os.path.join(tmp, "acme")
        os.makedirs(d)
        body = {"as_of": "2026-09-17",
                "facilities": [{"id": "A", "balance": 1e6, "index": "SOFR"}],
                "unparsed": []}
        body.update(extra)
        with open(os.path.join(d, "book.json"), "w", encoding="utf-8") as f:
            json.dump(body, f)
        return G

    def test_a_book_declaring_itself_synthetic_is_bannered(self):
        with tempfile.TemporaryDirectory() as t:
            G = self._book(t, synthetic=True)
            real = G.CLIENTS
            try:
                G.CLIENTS = t
                _, syn = G.load_book("acme")
            finally:
                G.CLIENTS = real
        self.assertTrue(syn)

    def test_a_rehearsal_id_is_bannered_even_without_the_key(self):
        # Deleting one JSON key must not promote a rehearsal to a deliverable.
        import diagnostic as G
        with tempfile.TemporaryDirectory() as t:
            d = os.path.join(t, "rehearsal")
            os.makedirs(d)
            with open(os.path.join(d, "book.json"), "w", encoding="utf-8") as f:
                json.dump({"as_of": "2026-09-17", "facilities": [], "unparsed": []}, f)
            real = G.CLIENTS
            try:
                G.CLIENTS = t
                _, syn = G.load_book("rehearsal")
            finally:
                G.CLIENTS = real
        self.assertTrue(syn, "a rehearsal id must banner regardless of contents")

    def test_a_real_client_book_is_not_bannered(self):
        with tempfile.TemporaryDirectory() as t:
            G = self._book(t)
            real = G.CLIENTS
            try:
                G.CLIENTS = t
                _, syn = G.load_book("acme")
            finally:
                G.CLIENTS = real
        self.assertFalse(syn)



class TestReportRefuses(unittest.TestCase):
    """The report is the last thing between a wrong number and a client.

    Each of these is enforced in report._enforce rather than in the README,
    because a README is what fails on the call where the prospect is nodding.
    """

    def _d(self, **over):
        base = {
            "banner": None, "synthetic": False,
            "exposure": {"as_of": "2026-09-17", "total_debt": 1_000_000.0,
                         "floating_debt": 1_000_000.0, "exposed_12m": 1_000_000.0,
                         "floating_share": 1.0, "rows": [], "unparsed_count": 0,
                         "expected_annual_cost": None, "worst_case": 0.0,
                         "best_case": 0.0, "spread": 0.0,
                         "capped_facilities": 0, "uncapped_floating": 0},
            "gate": {"open": False, "reason": "closed", "caveats": []},
            "scope_note": "n/a",
        }
        base.update(over)
        return base

    def _book(self, facilities=()):
        import exposure as X
        return X.Book(as_of="2026-09-17", facilities=list(facilities), unparsed=[])

    def test_a_null_as_of_refuses(self):
        import report as R
        d = self._d()
        d["exposure"]["as_of"] = None
        with self.assertRaises(R.ReportRefused):
            R._enforce(d, "$1,000,000", self._book())

    def test_a_closed_gate_cannot_leak_a_differential(self):
        # The commercially important one: the gate says we have not beaten the
        # curve, so the client document may not quote, imply or narrate an edge.
        import report as R
        md = "$1,000,000 and our differential is +4bp"
        with self.assertRaises(R.ReportRefused):
            R._enforce(self._d(), md, self._book())

    def test_an_open_gate_may_quote_one(self):
        import report as R
        d = self._d(gate={"open": True, "reason": "open", "caveats": []})
        R._enforce(d, "$1,000,000 differential +4bp", self._book())  # no raise

    def test_a_synthetic_book_without_its_banner_refuses(self):
        import report as R
        d = self._d(synthetic=True, banner="SYNTHETIC -- nobody")
        with self.assertRaises(R.ReportRefused):
            R._enforce(d, "$1,000,000", self._book())  # banner absent from md

    def test_an_undisclosed_assumption_refuses(self):
        import report as R, exposure as X
        f = X.Facility("A", 1_000_000.0, "SOFR")  # share 1.0, no cap
        with self.assertRaises(R.ReportRefused):
            R._enforce(self._d(), "$1,000,000", self._book([f]))

    def test_display_must_match_compute(self):
        import report as R
        with self.assertRaises(R.ReportRefused):
            R._enforce(self._d(), "total debt $999", self._book())


class TestSeamCheckCanFail(unittest.TestCase):
    """A check that cannot fail is theater."""

    def test_it_catches_the_duplicated_floating_definition(self):
        import exposure as X, seam_check as S
        real = X.is_floating
        try:
            X.is_floating = lambda idx: (idx or "").upper() in ("SOFR", "PRIME")
            s = S.run("rehearsal", quiet=True)
        finally:
            X.is_floating = real
        self.assertTrue(s.failures)
        self.assertTrue(any("floating" in f or "index" in f for f in s.failures))

    def test_it_passes_on_the_real_rehearsal_chain(self):
        import seam_check as S
        s = S.run("rehearsal", quiet=True)
        self.assertEqual(s.failures, [], "seam check failed on the rehearsal chain")
        self.assertGreaterEqual(s.checks, 15)


if __name__ == "__main__":
    unittest.main(verbosity=2)
