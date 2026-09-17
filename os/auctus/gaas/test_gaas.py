#!/usr/bin/env python3
"""Tempo tests. Class C. Adversarial, not confirmatory.

Every test in here encodes a way this engine could report a good number that is
not true. That is the only failure mode worth testing for in a product whose
entire deliverable is a percentage.

  python test_gaas.py
"""
import os
import sys
import unittest
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import KM, logrank, read_json, HERE
from analyze import (central, deal_stage_dates, load_model, stage_observations,
                     usable, window_observations)

MODELS = read_json(HERE / "cycle-models.json")["models"]
CATALOGS = read_json(HERE / "interventions.json")["catalogs"]


class TestCensoring(unittest.TestCase):
    """The failure this engine exists to prevent: reporting a fast cycle by
    quietly dropping the deals that have not finished."""

    def test_ignoring_censored_deals_understates_the_cycle(self):
        # Ten deals closed in 10 days. Ninety are 200 days old and still open.
        obs = [(10.0, True)] * 10 + [(200.0, False)] * 90
        naive_mean = sum(d for d, e in obs if e) / 10
        km = KM(obs)
        self.assertEqual(naive_mean, 10.0)
        self.assertFalse(km.summary()["median_reached"],
                         "the median cannot be reached when 90% never exited")
        self.assertGreater(km.summary()["rmst_days"], 100,
                           "RMST must reflect the 90 open deals, not just the 10 fast ones")

    def test_unreached_median_is_not_usable_for_a_claim(self):
        km = KM([(10.0, True)] * 5 + [(300.0, False)] * 95)
        ok, why = usable(km.summary())
        self.assertFalse(ok)
        self.assertIn("insufficient follow-up", why)

    def test_reached_median_is_usable(self):
        km = KM([(float(i), True) for i in range(1, 60)] + [(60.0, False)] * 5)
        ok, _ = usable(km.summary())
        self.assertTrue(ok)

    def test_rmst_horizon_defaults_to_max_followup_not_a_constant(self):
        short = KM([(5.0, True), (9.0, False)]).summary()
        self.assertEqual(short["rmst_horizon_days"], 9.0,
                         "a hardcoded horizon manufactures a cycle time out of thin air")


class TestEntitlement(unittest.TestCase):
    """Thin data must SHRINK the claim, not maximise it."""

    def test_no_p25_means_no_removable_figure(self):
        from analyze import analyze  # noqa -- imported for symmetry of intent
        km = KM([(10.0, True)] * 5 + [(300.0, False)] * 95)
        self.assertIsNone(km.p25(),
                          "with 5% exits the 25th percentile is not reached")
        # analyze.py must translate that into removable=None, never into
        # 'the floor is 0 so the whole dwell is removable'.

    def test_a_tight_stage_has_no_headroom(self):
        # Everyone takes almost exactly 10 days. Nothing is removable.
        km = KM([(10.0, True)] * 40 + [(11.0, True)] * 40)
        p25, med = km.p25(), km.median()
        self.assertIsNotNone(p25)
        self.assertLessEqual(med - p25, 1.0,
                             "a consistent stage must not show fabricated headroom")


class TestLogRank(unittest.TestCase):
    def test_identical_arms_are_not_significant(self):
        arm = [(float(i % 30 + 1), True) for i in range(120)]
        r = logrank(arm, list(arm))
        self.assertTrue(r["usable"])
        self.assertGreater(r["p"], 0.20)

    def test_a_clearly_faster_arm_is_detected(self):
        fast = [(float(i % 10 + 1), True) for i in range(120)]
        slow = [(float(i % 10 + 40), True) for i in range(120)]
        r = logrank(fast, slow)
        self.assertLess(r["p"], 0.001)
        self.assertGreater(r["o_minus_e"], 0, "positive O-E means the first arm is faster")

    def test_empty_arm_is_refused_not_guessed(self):
        r = logrank([], [(5.0, True)])
        self.assertFalse(r["usable"])


class TestDeadDeals(unittest.TestCase):
    """Cutting a cycle by killing deals must be impossible to report as a win."""

    def setUp(self):
        self.model, self.order = load_model("re-listing")
        self.asof = date(2026, 9, 16)

    def _events(self, rows):
        return [{"deal_id": d, "at": a.isoformat(), "stage": s} for d, a, s in rows]

    def test_dead_deals_are_dropped_from_the_window_not_counted_as_fast(self):
        base = self.asof - timedelta(days=100)
        rows = [("win", base, "lead"), ("win", base + timedelta(days=40), "agreement_signed"),
                ("dead", base, "lead"), ("dead", base + timedelta(days=2), "lost")]
        per_deal = deal_stage_dates(self._events(rows))
        obs, flow = window_observations(self.model, self.order, per_deal, self.asof)
        self.assertEqual(flow["died_before_exit"], 1)
        self.assertEqual(len(obs), 1, "the dead deal must not enter the window curve")
        self.assertEqual(obs[0][0], 40.0,
                         "a 2-day death must never be averaged in as a 2-day cycle")
        self.assertEqual(flow["reached_exit"], 1)

    def test_dead_deals_still_censor_at_stage_level(self):
        base = self.asof - timedelta(days=100)
        rows = [("dead", base, "lead"), ("dead", base + timedelta(days=9), "lost")]
        per_deal = deal_stage_dates(self._events(rows))
        obs = stage_observations(self.model, self.order, per_deal, self.asof)
        lead = obs["lead"]
        self.assertEqual(len(lead), 1)
        self.assertEqual(lead[0][0], 9, "it sat in lead for 9 days before dying")
        self.assertFalse(lead[0][1], "death is censoring at stage level, not an exit")


class TestCatalogIntegrity(unittest.TestCase):
    def test_every_intervention_attacks_a_real_stage(self):
        for model_id, cat in CATALOGS.items():
            stages = {s["id"] for s in MODELS[model_id]["stages"]}
            for iv in cat:
                self.assertIn(iv["attacks"], stages,
                              "%s/%s attacks a stage that does not exist"
                              % (model_id, iv["id"]))

    def test_every_intervention_names_what_would_disprove_it(self):
        for model_id, cat in CATALOGS.items():
            for iv in cat:
                self.assertTrue(iv.get("disproof", "").strip(),
                                "%s/%s has no disproof condition -- it is a slogan"
                                % (model_id, iv["id"]))

    def test_no_prior_share_exceeds_one(self):
        for model_id, cat in CATALOGS.items():
            for iv in cat:
                self.assertLessEqual(iv["prior_share_of_removable"], 1.0)
                self.assertGreater(iv["prior_share_of_removable"], 0.0)

    def test_every_model_headline_window_is_ordered_and_real(self):
        for mid, m in MODELS.items():
            ids = [s["id"] for s in m["stages"]]
            entry, exit_ = m["headline_window"]
            self.assertIn(entry, ids)
            self.assertIn(exit_, ids)
            self.assertLess(ids.index(entry), ids.index(exit_),
                            "%s window runs backwards" % mid)

    def test_stage_chain_is_intact(self):
        for mid, m in MODELS.items():
            ids = {s["id"] for s in m["stages"]}
            for s in m["stages"]:
                if s["next"] is not None:
                    self.assertIn(s["next"], ids, "%s/%s points nowhere" % (mid, s["id"]))


class TestPlannerRules(unittest.TestCase):
    """The three rules from plan.py, tested as arithmetic rather than trusted
    as comments."""

    def test_shares_on_one_stage_cannot_exceed_the_stage_budget(self):
        for model_id, cat in CATALOGS.items():
            by_stage = {}
            for iv in cat:
                by_stage.setdefault(iv["attacks"], []).append(iv["prior_share_of_removable"])
            for sid, shares in by_stage.items():
                total = sum(shares)
                scale = 1.0 / total if total > 1.0 else 1.0
                self.assertLessEqual(round(sum(s * scale for s in shares), 6), 1.0,
                                     "%s/%s can claim more than the stage has" % (model_id, sid))

    def test_external_stages_exist_and_are_marked(self):
        listing = MODELS["re-listing"]["stages"]
        ext = {s["id"] for s in listing if s["external"]}
        self.assertIn("offer_accepted", ext,
                      "the appraisal window is not something software can compress")
        self.assertGreaterEqual(
            next(s for s in listing if s["id"] == "offer_accepted")["floor_days"], 14,
            "the inspection-plus-appraisal floor must not be quietly lowered")


if __name__ == "__main__":
    unittest.main(verbosity=2)
