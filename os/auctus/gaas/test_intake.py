#!/usr/bin/env python3
"""Tempo intake tests. Class C. Adversarial, not confirmatory.

The engine's own tests cover ways to report a number that is not true. These
cover the step before that, which is worse, because it is invisible: ways to
measure the WRONG COLUMN and then report a perfectly honest number about it.

A cycle time computed off `Last Contacted` instead of `First Contact` is not
wrong in any way the survival maths can detect. Every gate downstream passes.
The report is internally consistent, the seam check is green, and the number is
meaningless. So the mapping is the seam that needs the adversary, and every test
here is a way a real export could quietly produce the wrong one.

  python test_intake.py
"""
import csv
import io
import os
import sys
import tempfile
import unittest
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import HERE, parse_day_loose, read_json
import intake

ALIASES = read_json(HERE / "crm-aliases.json")
MODELS = read_json(HERE / "cycle-models.json")["models"]


def write_csv(rows, headers=None):
    """A throwaway export on disk. Returns the path; the caller does not clean
    up because tempfile does."""
    headers = headers or list(rows[0].keys())
    fd, path = tempfile.mkstemp(suffix=".csv")
    os.close(fd)
    with io.open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=headers)
        w.writeheader()
        for r in rows:
            w.writerow({h: r.get(h, "") for h in headers})
    return path


def run(rows, headers=None, model="re-listing"):
    path = write_csv(rows, headers)
    return intake.analyze("test", path, model, ALIASES, MODELS)


def ladder(n=120, span_days=400, with_lost=True):
    """A minimally healthy export: n deals walking a real ladder over a real
    window, with the dead ones marked. Tests break ONE thing off this."""
    start = date.today() - timedelta(days=span_days)
    rows = []
    for i in range(n):
        d0 = start + timedelta(days=(i * span_days) // n)
        row = {
            "Opportunity ID": "OPP-%04d" % i,
            "Created": "%d/%d/%d" % (d0.month, d0.day, d0.year),
            "First Communication": "",
            "Listing Agreement Date": "",
            "Lost Date": "",
            "Auto Responder": "Yes" if i % 2 else "No",
            "Lead Source": ["portal", "referral", "sign call"][i % 3],
        }
        d1 = d0 + timedelta(days=4)
        row["First Communication"] = "%d/%d/%d" % (d1.month, d1.day, d1.year)
        if i % 3 == 0:
            d2 = d1 + timedelta(days=9)
            row["Listing Agreement Date"] = d2.isoformat()
        elif with_lost:
            d2 = d1 + timedelta(days=6)
            row["Lost Date"] = "%d/%d/%d" % (d2.month, d2.day, d2.year)
        rows.append(row)
    return rows


class TestLooseDates(unittest.TestCase):
    """`parse_day` takes ISO and nothing else. Every non-ISO export would have
    ingested as zero events and read as 'your CRM data is unusable'."""

    def test_the_formats_a_crm_actually_ships(self):
        want = date(2025, 3, 14)
        for v in ["2025-03-14", "2025-03-14T09:41:00Z", "2025-03-14 09:41:00",
                  "2025/03/14", "3/14/2025", "03/14/2025 9:41 AM", "3-14-2025",
                  "3/14/25", "Mar 14, 2025", "March 14, 2025", "14 Mar 2025"]:
            self.assertEqual(parse_day_loose(v), want, "failed to read %r" % v)

    def test_a_non_date_is_not_a_date(self):
        for v in ["", None, "N/A", "null", "-", "not a date", "$425,000", "0000-00-00"]:
            self.assertIsNone(parse_day_loose(v), "%r must not parse" % v)

    def test_an_id_shaped_number_is_not_silently_a_date(self):
        # A column of opportunity ids must never look like a date column.
        self.assertIsNone(parse_day_loose("100234"))
        self.assertIsNone(parse_day_loose("OPP-00412"))

    def test_day_over_twelve_settles_the_order_regardless_of_the_hint(self):
        # 25 cannot be a month in any locale, so the hint must not win.
        self.assertEqual(parse_day_loose("25/03/2025", dayfirst=False), date(2025, 3, 25))
        self.assertEqual(parse_day_loose("03/25/2025", dayfirst=True), date(2025, 3, 25))


class TestValuesDecide(unittest.TestCase):
    """A name proposes a column. Only the values may promote it."""

    def test_a_money_column_named_like_a_stage_is_not_that_stage(self):
        rows = ladder()
        for i, r in enumerate(rows):
            r["Closing Price"] = "$%d,000" % (300 + i)
        _, res, _, chosen = run(rows)
        self.assertNotIn("Closing Price", res["column_sniff"] and
                         [c["column"] for c in chosen.values()],
                         "a column of dollars was mapped to a stage on its name alone")

    def test_a_date_column_with_no_name_match_is_not_conscripted(self):
        rows = ladder()
        for r in rows:
            r["Random Audit Date"] = "01/05/2025"
        _, _, _, chosen = run(rows)
        self.assertNotIn("Random Audit Date", [c["column"] for c in chosen.values()])


class TestContested(unittest.TestCase):
    """The judgement that decides whether the report measures a first touch or
    a recency field. It may never be made silently."""

    def test_two_candidates_for_one_stage_are_reported(self):
        rows = ladder()
        for i, r in enumerate(rows):
            # A sparser duplicate of the same event.
            r["Contacted"] = r["First Communication"] if i % 4 == 0 else ""
        _, res, _, chosen = run(rows)
        self.assertTrue(res["contested"], "a two-candidate stage was resolved in silence")
        self.assertEqual(chosen["contacted"]["column"], "First Communication",
                         "coverage must break a tie on name")
        self.assertIn("Contacted",
                      [x["column"] for c in res["contested"] for x in c["also_matched"]])

    def test_one_column_is_never_two_stages(self):
        _, _, _, chosen = run(ladder())
        cols = [c["column"] for c in chosen.values()]
        self.assertEqual(len(cols), len(set(cols)),
                         "one column mapped to two stages would double-count a clock")


class TestRefusal(unittest.TestCase):
    """A thin export must return a refusal on day one, not a report in week two."""

    def test_too_few_deals_is_refused(self):
        _, res, _, _ = run(ladder(n=20))
        self.assertEqual(res["verdict"], "REFUSE")
        self.assertTrue(any("needs >= %d" % intake.MIN_ENTRY_DEALS in b
                            for b in res["blockers"]))

    def test_a_window_shorter_than_two_quarters_is_refused(self):
        # Entitlement is the firm's own best quarter. Without quarters there is
        # no entitlement, and without entitlement there is no removable figure.
        _, res, _, _ = run(ladder(n=120, span_days=60))
        self.assertEqual(res["verdict"], "REFUSE")
        self.assertTrue(any("best quarter" in b for b in res["blockers"]))

    def test_one_timestamp_is_not_a_cycle(self):
        rows = ladder()
        for r in rows:
            r["First Communication"] = ""
            r["Listing Agreement Date"] = ""
        _, res, _, _ = run(rows)
        self.assertEqual(res["verdict"], "REFUSE")

    def test_a_date_column_is_never_the_row_identifier(self):
        # `Created` with a timestamp is unique on nearly every row, so a pure
        # uniqueness test would elect it -- and then two deals created in the
        # same minute quietly become one deal with a spliced clock.
        rows = ladder()
        for i, r in enumerate(rows):
            r["Opportunity ID"] = "dup"
            r["Created"] = r["Created"] + " %d:%02d AM" % (1 + i % 11, i % 60)
        _, res, _, _ = run(rows)
        self.assertNotEqual(res["id_column"], "Created")

    def test_no_id_column_is_refused_rather_than_invented(self):
        rows = ladder()
        for r in rows:
            r["Opportunity ID"] = "dup"
        _, res, _, _ = run(rows)
        self.assertEqual(res["verdict"], "REFUSE")
        self.assertIsNone(res["id_column"])


class TestDeadDeals(unittest.TestCase):
    """The conversion rate is the column that proves the cycle was not
    shortened by dropping the hard deals. It cannot be optional."""

    def test_a_dead_deal_column_is_wired_to_the_lost_stage(self):
        mapping, res, _, _ = run(ladder())
        self.assertEqual(res["lost_stage_column"], "Lost Date")
        self.assertEqual(mapping["stage_columns"]["Lost Date"], "lost")

    def test_no_dead_deal_column_blocks_the_run(self):
        rows = ladder(with_lost=False)
        for r in rows:
            r.pop("Lost Date", None)
        _, res, _, _ = run(rows, headers=[h for h in rows[0].keys()])
        self.assertEqual(res["verdict"], "REFUSE")
        self.assertTrue(any("conversion rate cannot be computed" in b
                            for b in res["blockers"]))

    def test_a_dateless_dead_marker_blocks_rather_than_being_ignored(self):
        rows = ladder()
        for i, r in enumerate(rows):
            r["Lost Date"] = ""
            r["Lost"] = "Yes" if i % 3 else "No"      # a checkbox, not a clock
        _, res, _, _ = run(rows)
        self.assertEqual(res["verdict"], "REFUSE")
        self.assertIn("Lost", res["dead_markers_without_dates"])


class TestArmsAndCohorts(unittest.TestCase):
    def test_a_text_field_is_not_an_arm(self):
        rows = ladder()
        for i, r in enumerate(rows):
            r["Action Plan"] = ["Seller 30-day", "Buyer nurture", "Past client",
                                "Farm", "Open house"][i % 5]
        mapping, _, _, _ = run(rows)
        self.assertNotIn("Action Plan", mapping["arm_columns"],
                         "a five-valued text field is a cohort at best, never an arm")

    def test_every_proposed_arm_is_one_the_catalog_actually_scores(self):
        # An arm the catalog never scores arrives, goes degenerate, and reads as
        # missing data instead of as a naming mistake.
        catalog = read_json(HERE / "interventions.json")["catalogs"]["re-listing"]
        fields = {iv["arm_field"] for iv in catalog}
        for name in ALIASES["arm_synonyms"]:
            if name.startswith("_"):
                continue
            self.assertIn(name, fields,
                          "%r is in crm-aliases.json but no intervention scores it" % name)

    def test_a_column_is_never_both_an_arm_and_a_cohort(self):
        # The collinearity trap that already shipped here once: an arm derived
        # from the same field as its cohort key measures a variable on itself.
        mapping, _, _, _ = run(ladder())
        self.assertFalse(set(mapping["arm_columns"]) & set(mapping["cohort_columns"]))


class TestRoundTrip(unittest.TestCase):
    """The whole point: a raw export must reach the same curve as the canonical
    store. If it does not, every client number is off by the import."""

    def test_the_messy_export_reproduces_the_canonical_stages(self):
        import demo
        fd, path = tempfile.mkstemp(suffix=".csv")
        os.close(fd)
        demo.to_export(path, client="test-roundtrip", n=420)

        canonical = {}
        for e in demo.read_jsonl_rows(intake.CLIENTS / "test-roundtrip" / "events.jsonl"):
            canonical.setdefault(e["stage"], set()).add((e["deal_id"], e["at"]))

        mapping, res, _, _ = intake.analyze("test-roundtrip", path, "re-listing",
                                            ALIASES, MODELS)
        self.assertNotEqual(res["verdict"], "REFUSE")

        # Re-read the export through the mapping the way ingest does.
        rebuilt = {}
        with io.open(path, "r", encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                did = r[mapping["id_column"]]
                for col, stage in mapping["stage_columns"].items():
                    d = parse_day_loose(r.get(col),
                                        dayfirst=bool(mapping["_dayfirst"].get(col)))
                    if d:
                        rebuilt.setdefault(stage, set()).add((did, d.isoformat()))

        for stage, want in canonical.items():
            self.assertIn(stage, rebuilt, "stage %r was lost in the export round trip" % stage)
            self.assertEqual(rebuilt[stage], want,
                             "stage %r does not round-trip: %d in, %d out"
                             % (stage, len(want), len(rebuilt[stage])))


if __name__ == "__main__":
    unittest.main(verbosity=2)
