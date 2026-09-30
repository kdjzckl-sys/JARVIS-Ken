#!/usr/bin/env python3
"""Connect tests. Offline, synthetic contacts only, no LinkedIn export needed.

    py -3 test_connect.py

Every false positive found while calibrating on the real CRM (2026-09-30) is
pinned here as a case, so a later edit cannot quietly bring it back.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bridges  # noqa: E402
import connect  # noqa: E402

PROFILE = bridges.load_profile()


def contact(slug: str, fm: dict, body: str = "") -> tuple[str, str]:
    lines = ["---"] + ["%s: %s" % (k, json.dumps(v) if isinstance(v, str) else v) for k, v in fm.items()] + ["---"]
    return slug, "\n".join(lines) + "\n\n# X\n\n" + body


def scan(*files) -> dict:
    with tempfile.TemporaryDirectory() as d:
        for slug, text in files:
            Path(d, slug + ".md").write_text(text, encoding="utf-8")
        return {r["id"]: r for r in bridges.scan(Path(d), PROFILE, graph=False)}


GATE = "## Gate fields\n\n| Field | Value |\n|---|---|\n| Current seat | %s |\n| Why-them | %s |\n"


class Ladder(unittest.TestCase):
    def test_spoke_is_known_and_reports_back(self):
        r = scan(contact("a", {"name": "A", "status": "spoke", "firm": "Boutique LLC"}))["a"]
        self.assertEqual((r["rung"], r["move"]), ("known", "report_back"))

    def test_accepted_connection_is_not_known(self):
        r = scan(contact("a", {"name": "A", "status": "connected-no-reply", "firm": "X"}))["a"]
        self.assertEqual(r["rung"], "connected")

    def test_same_small_firm_as_known_is_intro(self):
        rows = scan(contact("k", {"name": "K", "status": "met-in-person", "firm": "Lazard Asset Management"}),
                    contact("t", {"name": "T", "status": "cold", "firm": "Lazard Asset Management LLC", "tier": "analyst"}))
        self.assertEqual(rows["t"]["rung"], "intro")
        self.assertEqual(rows["t"]["move"], "ask_for_intro")

    def test_same_megabank_is_a_hook_not_an_intro(self):
        rows = scan(contact("k", {"name": "K", "status": "spoke", "firm": "JPMorganChase"}),
                    contact("t", {"name": "T", "status": "cold", "firm": "JPMorgan Chase & Co.", "tier": "analyst"}))
        self.assertNotEqual(rows["t"]["rung"], "intro")
        self.assertIn("inside_contact", [h["id"] for h in rows["t"]["hooks"]])

    def test_md_without_warm_path_goes_to_pirate(self):
        r = scan(contact("m", {"name": "M", "status": "cold", "tier": "md", "role": "Managing Director, Rates"}))["m"]
        self.assertEqual(r["move"], "hsf_invite")

    def test_nothing_is_parked(self):
        r = scan(contact("c", {"name": "C", "status": "cold", "role": "Paralegal", "firm": "Nowhere"}))["c"]
        self.assertEqual((r["rung"], r["move"]), ("cold", "park"))


class NoFalseBridges(unittest.TestCase):
    """Each of these was a real hit in the 2026-09-30 calibration run."""

    def rung(self, why, seat="Analyst, Somewhere", **fm):
        base = {"name": "P", "status": "cold", "role": seat}
        base.update(fm)
        return scan(contact("p", base, GATE % (seat, why)))["p"]

    def test_leading_negation(self):
        self.assertNotEqual(self.rung("New house. No Seton Hall tie found; none claimed.")["rung"], "institution")

    def test_trailing_negation(self):
        self.assertNotEqual(self.rung("Seton Hall tie: none. Do not imply one.")["rung"], "institution")

    def test_kenneths_own_class_year(self):
        self.assertNotEqual(self.rung("A Florham Park question from a Seton Hall '29")["rung"], "institution")

    def test_geography_is_not_a_tie(self):
        self.assertNotEqual(self.rung("The nearest serious quant equity shop to Seton Hall.")["rung"], "institution")

    def test_sentence_about_kenneth_is_dropped(self):
        self.assertNotEqual(self.rung("Kenneth is a Seton Hall '29 student and alumnus-to-be.")["rung"], "institution")

    def test_surname_is_not_philosophy(self):
        r = self.rung("Full name Jason Philosophos, research analyst.")
        self.assertNotIn("philosophy", [e["id"] for e in r["evidence"].get("affinity", [])])

    def test_school_programme_is_not_an_interest(self):
        r = self.rung("BA in finance from Siena College. Siena is a MAAC basketball school.")
        self.assertNotIn("basketball", [e["id"] for e in r["evidence"].get("affinity", [])])

    def test_another_schools_smif_is_affinity_not_hsf(self):
        r = self.rung("Chief Faculty Advisor, Student Managed Investment Fund, Hofstra.")
        self.assertEqual(r["rung"], "affinity")
        self.assertIn("student_fund", [e["id"] for e in r["evidence"]["affinity"]])

    def test_draft_prose_is_not_read(self):
        text = contact("p", {"name": "P", "status": "cold", "role": "Analyst"},
                       "## Draft - first touch\n\n> I'm a Seton Hall '29 who plays lacrosse.\n")
        r = scan(text)["p"]
        self.assertNotIn(r["rung"], ("institution", "affinity"))

    def test_headline_is_kenneths_framing(self):
        r = scan(contact("p", {"name": "P", "status": "cold", "role": "Macro PM",
                               "headline": "Quant Macro: a Seton Hall question"}))["p"]
        self.assertNotEqual(r["rung"], "institution")


class RealBridges(unittest.TestCase):
    def test_alum_by_class_year(self):
        r = scan(contact("g", {"name": "G", "status": "cold", "role": "CEO"},
                         GATE % ("CEO, Saphyre", "Full name Gabino Roche Jr. (Seton Hall '98)")))["g"]
        self.assertEqual((r["rung"], r["move"]), ("institution", "exchange_feature"))

    def test_shu_professor_is_office_hours(self):
        seat = "Assistant Professor of Finance, Seton Hall University"
        r = scan(contact("f", {"name": "F", "status": "cold", "role": seat}, GATE % (seat, "Teaches FIN 2201.")))["f"]
        self.assertEqual(r["move"], "office_hours")

    def test_alumni_page_url_does_not_make_staff(self):
        seat = "AVP, Blackstone"
        why = "A Stillman mentor at Blackstone, Seton Hall alumna https://advancement.shu.edu/get-involved/mentor"
        r = scan(contact("a", {"name": "A", "status": "cold", "role": seat}, GATE % (seat, why)))["a"]
        self.assertEqual(r["move"], "exchange_feature")

    def test_personal_hook_line_inside_draft_is_read(self):
        body = ("## Draft - first touch\n\n**Personal hook:** Played boys lacrosse for Liberty HS, named in "
                "the Hillsboro News-Times. Kenneth plays lacrosse.\n\n> draft text\n")
        r = scan(contact("o", {"name": "O", "status": "cold", "role": "Research Analyst"}, body))["o"]
        self.assertEqual(r["rung"], "affinity")

    def test_improbable_path_is_a_hook(self):
        r = scan(contact("h", {"name": "H", "status": "cold", "role": "Credit trader"},
                         GATE % ("Credit trader", "He holds a BA in history from Fordham.")))["h"]
        self.assertIn("improbable_path", [x["id"] for x in r["hooks"]])

    def test_rates_seat_gets_the_fomc_engine(self):
        r = scan(contact("r", {"name": "R", "status": "cold", "role": "Rates Strategist", "tier": "analyst"}))["r"]
        self.assertEqual(r["move"], "fomc")


class Stats(unittest.TestCase):
    def test_zero_events_prints_a_bound_not_a_rate(self):
        self.assertIn("rule of three", connect.fmt_rate(0, 67))
        self.assertIn("4.5%", connect.fmt_rate(0, 67))

    def test_empty_prints_no_rate(self):
        self.assertIn("no rate", connect.fmt_rate(0, 0))

    def test_wilson_bounds(self):
        lo, hi = connect.wilson(89, 213)
        self.assertTrue(0.34 < lo < 0.36 and 0.48 < hi < 0.49)


class Freeze(unittest.TestCase):
    def test_first_freeze_wins(self):
        with tempfile.TemporaryDirectory() as d:
            old = (connect.PATHS, connect.LEARNING, bridges.CONTACTS)
            try:
                connect.LEARNING = Path(d)
                connect.PATHS = Path(d, "paths.jsonl")
                cdir = Path(d, "contacts")
                cdir.mkdir()
                slug, text = contact("z", {"name": "Z", "status": "spoke"})
                (cdir / "z.md").write_text(text, encoding="utf-8")
                orig = bridges.scan
                bridges.scan = lambda **kw: orig(cdir, PROFILE, graph=False)
                self.assertEqual(connect.freeze(["z"], "2026-10-01"), 1)
                self.assertEqual(connect.freeze(["z"], "2026-10-09"), 0)
                rows = connect.read_jsonl(connect.PATHS)
                self.assertEqual([(r["id"], r["rung"], r["frozen_at"]) for r in rows],
                                 [("z", "known", "2026-10-01")])
            finally:
                bridges.scan = orig
                connect.PATHS, connect.LEARNING, bridges.CONTACTS = old


class DailyLoop(unittest.TestCase):
    """The background loop: queue -> extro drafts -> sheet, in a sandbox."""

    def setUp(self):
        import daily  # noqa: PLC0415
        import datetime as dt  # noqa: PLC0415
        self.daily, self.dt = daily, dt
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        self.saved = {k: getattr(daily, k) for k in ("OUT", "QUEUE", "SERVED", "TODAY", "DRAFTS", "DAILY")}
        daily.OUT, daily.QUEUE, daily.SERVED = d, d / "queue.json", d / "served.jsonl"
        daily.TODAY, daily.DRAFTS, daily.DAILY = d / "today.md", d / "drafts", d / "journal"
        self.saved_fu = daily.due_followups
        daily.due_followups = lambda: []
        cdir = d / "contacts"
        cdir.mkdir()
        for i in range(6):
            slug, text = contact("k%d" % i, {"name": "Known %d" % i, "status": "spoke", "firm": "F%d" % i})
            (cdir / (slug + ".md")).write_text(text, encoding="utf-8")
        self.rows = bridges.scan(cdir, PROFILE, graph=False)

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(self.daily, k, v)
        self.daily.due_followups = self.saved_fu
        self.tmp.cleanup()

    def test_daily_cap_and_rotation(self):
        day1 = self.dt.date(2026, 10, 1)
        q1 = self.daily.build_queue(day1, self.rows)
        self.assertEqual(len(q1["moves"]), self.daily.DAY_CAPS["report_back"])
        self.daily.QUEUE.write_text(json.dumps(q1), encoding="utf-8")
        self.daily.cmd_sheet(day1)
        q2 = self.daily.build_queue(self.dt.date(2026, 10, 2), self.rows)
        self.assertFalse({m["id"] for m in q1["moves"]} & {m["id"] for m in q2["moves"]})

    def test_sheet_merges_drafts_and_keeps_the_note(self):
        day = self.dt.date(2026, 10, 1)
        q = self.daily.build_queue(day, self.rows)
        self.daily.QUEUE.write_text(json.dumps(q), encoding="utf-8")
        first = q["moves"][0]["id"]
        self.daily.DRAFTS.mkdir()
        (self.daily.DRAFTS / "2026-10-01.md").write_text(
            "## %s\n\n**Channel:** LinkedIn\n\n> Hello there.\n" % first, encoding="utf-8")
        self.daily.DAILY.mkdir()
        note = self.daily.DAILY / "2026-10-01.md"
        note.write_text("# 2026-10-01\n\n## Top 3\n\nmine\n", encoding="utf-8")
        self.daily.cmd_sheet(day)
        self.daily.cmd_sheet(day)
        text = note.read_text(encoding="utf-8")
        self.assertIn("mine", text)
        self.assertEqual(text.count("JARVIS:CONNECT:END"), 1)
        self.assertIn("> Hello there.", self.daily.TODAY.read_text(encoding="utf-8"))
        self.assertEqual(len(connect.read_jsonl(self.daily.SERVED)), len(q["moves"]))


if __name__ == "__main__":
    unittest.main(verbosity=1)
