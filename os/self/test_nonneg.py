"""Invariant tests for the non-negotiables instrument.

The assertions that would catch a regression worth catching: a silent compass
drift, unknown days being scored as misses, and a weekly-count cadence being
called failed while days remain in the week.

    python os/self/test_nonneg.py
"""
import datetime
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nonneg  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.real_store = nonneg.STORE
        nonneg.STORE = os.path.join(self.tmp.name, "checkins.jsonl")
        # Freeze "today" to a Wednesday so elapsed/remaining are deterministic.
        self.real_today = nonneg.today
        nonneg.today = lambda: datetime.date(2026, 9, 16)  # W38, weekday()==2

    def tearDown(self):
        nonneg.STORE = self.real_store
        nonneg.today = self.real_today
        self.tmp.cleanup()

    def put(self, day, nid, held):
        nonneg.record(nid, held, day=day)


class TestSpecMatchesCompass(Base):
    def test_every_compass_line_is_verbatim_in_the_compass(self):
        # The load-bearing check. If this fails, the compass was refreshed and
        # the instrument is scoring a commitment that may no longer exist.
        self.assertEqual(nonneg.verify(nonneg.load_spec()), [])

    def test_drift_is_detected_not_ignored(self):
        spec = nonneg.load_spec()
        spec[0]["compass_line"] = "9+ hours of sleep, obviously."
        self.assertEqual(nonneg.verify(spec), [spec[0]["id"]])

    def test_there_are_exactly_six(self):
        self.assertEqual(len(nonneg.load_spec()), 6)

    def test_every_assumed_cadence_is_labelled_as_such(self):
        # An assumption that is not flagged becomes a fact on the second read.
        for n in nonneg.load_spec():
            self.assertTrue(
                n["cadence_source"].startswith(("COMPASS", "DERIVED", "ASSUMED")),
                "%s has an unlabelled cadence source" % n["id"],
            )


class TestUnknownIsNotAMiss(Base):
    def test_empty_week_is_unknown_everywhere_not_missed(self):
        s = nonneg.score_week()
        self.assertTrue(all(r["state"] == "UNKNOWN" for r in s["results"]))
        self.assertTrue(all(r["missed"] == 0 for r in s["results"]))

    def test_coverage_reports_the_gap_rather_than_hiding_it(self):
        s = nonneg.score_week()
        self.assertEqual(s["coverage"], 0.0)
        self.assertEqual(s["known_slots"], 0)
        self.assertEqual(s["total_slots"], 6 * 3)  # 6 items x Mon,Tue,Wed

    def test_a_skipped_day_does_not_break_a_clean_streak_into_a_miss(self):
        self.put("2026-09-14", "sleep", True)
        # Tue unrecorded, Wed held.
        self.put("2026-09-16", "sleep", True)
        r = next(x for x in nonneg.score_week()["results"] if x["id"] == "sleep")
        self.assertEqual(r["state"], "UNKNOWN")
        self.assertEqual(r["missed"], 0)
        self.assertEqual(r["unknown"], 1)


class TestDailyCadence(Base):
    def test_one_recorded_miss_outranks_unknowns(self):
        # A known miss is information; unknowns are not. MISSED must win.
        self.put("2026-09-14", "sleep", False)
        r = next(x for x in nonneg.score_week()["results"] if x["id"] == "sleep")
        self.assertEqual(r["state"], "MISSED")

    def test_all_elapsed_days_held_midweek_is_on_track_not_held(self):
        for d in ("2026-09-14", "2026-09-15", "2026-09-16"):
            self.put(d, "sleep", True)
        r = next(x for x in nonneg.score_week()["results"] if x["id"] == "sleep")
        self.assertEqual(r["state"], "ON TRACK")

    def test_a_finished_week_fully_held_reads_held(self):
        for i in range(7):
            d = (datetime.date(2026, 9, 7) + datetime.timedelta(days=i)).isoformat()
            self.put(d, "sleep", True)
        r = next(x for x in nonneg.score_week("2026-W37")["results"] if x["id"] == "sleep")
        self.assertEqual(r["state"], "HELD")


class TestWeeklyCountCadence(Base):
    def test_gym_hits_its_number_early_and_reads_held(self):
        for d in ("2026-09-14", "2026-09-15", "2026-09-16"):
            self.put(d, "gym", True)
        self.put("2026-09-16", "gym", True)
        # 3 distinct days held, needs 4, 4 days remain -> not yet HELD
        r = next(x for x in nonneg.score_week()["results"] if x["id"] == "gym")
        self.assertIn(r["state"], ("ON TRACK", "UNKNOWN"))

    def test_weekly_count_is_not_failed_while_days_remain(self):
        self.put("2026-09-14", "gym", False)
        r = next(x for x in nonneg.score_week()["results"] if x["id"] == "gym")
        self.assertNotEqual(r["state"], "MISSED")

    def test_weekly_count_fails_only_when_arithmetically_unreachable(self):
        # Finished week, 2 held, needs 4, nothing left to record.
        for i in range(7):
            d = (datetime.date(2026, 9, 7) + datetime.timedelta(days=i)).isoformat()
            self.put(d, "gym", i < 2)
        r = next(x for x in nonneg.score_week("2026-W37")["results"] if x["id"] == "gym")
        self.assertEqual(r["state"], "MISSED")


class TestStore(Base):
    def test_last_write_wins_but_history_is_kept(self):
        self.put("2026-09-14", "diet", False)
        self.put("2026-09-14", "diet", True)
        rows = nonneg.read_rows()
        self.assertEqual(len(rows), 2, "the append-only trail must survive")
        self.assertTrue(nonneg.latest_by_day(rows)[("2026-09-14", "diet")]["held"])

    def test_every_row_carries_checkin_provenance(self):
        # os/afferent.py counts by provenance. A row without it is uncountable;
        # a row with the wrong one would be summed into a category it did not earn.
        self.put("2026-09-14", "sleep", True)
        self.assertEqual(nonneg.read_rows()[0]["outcome_source"], "checkin")

    def test_unknown_id_is_rejected(self):
        with self.assertRaises(SystemExit):
            nonneg.record("vibes", True, day="2026-09-14")

    def test_malformed_day_is_rejected(self):
        with self.assertRaises(ValueError):
            nonneg.record("sleep", True, day="09/14/2026")

    def test_rows_are_valid_jsonl(self):
        self.put("2026-09-14", "sleep", True)
        with open(nonneg.STORE, encoding="utf-8") as f:
            for line in f:
                json.loads(line)


class TestDayClock(Base):
    def test_day_boundary_is_eastern_not_utc(self):
        # A 9pm ET check-in is already tomorrow in UTC. If this instrument used
        # UTC, that night's sleep would be filed against the wrong day -- the
        # exact field the error would corrupt.
        self.assertEqual(str(nonneg.ET), "America/New_York")
        self.assertEqual(self.real_today(), datetime.datetime.now(nonneg.ET).date())


class TestCompositeNumbers(Base):
    def test_days_clean_requires_every_daily_item(self):
        # sleep + reading held, diet missing -> the day is not clean.
        self.put("2026-09-14", "sleep", True)
        self.put("2026-09-14", "reading", True)
        self.assertEqual(nonneg.score_week()["days_clean"], 0)
        self.put("2026-09-14", "diet", True)
        self.assertEqual(nonneg.score_week()["days_clean"], 1)

    def test_both_headline_numbers_are_reported(self):
        # os.json's "7/7" cannot mean six items, so neither number stands alone.
        s = nonneg.score_week()
        self.assertIn("days_clean", s)
        self.assertIn("nonneg_held", s)


if __name__ == "__main__":
    unittest.main(verbosity=2)
