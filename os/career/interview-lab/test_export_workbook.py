"""Tests for export_workbook.py. Class C.  py -3 -I os/career/interview-lab/test_export_workbook.py"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_workbook as ew  # noqa: E402

import openpyxl  # noqa: E402

FAKE_PERSON = "Zebulon Quarrington"  # not a real contact; stands in for a filed name


def fake_redact(text):
    out = text.replace(FAKE_PERSON, "[REDACTED:identity.term]")
    if "sk-live-" in out:
        return None  # a credential: the real filter blocks the whole field
    return out


def make_xlsx(path: Path) -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Question Bank"
    ws.append(["#", "Category", "Difficulty", "Question", "What they're testing", "A strong answer hits", "Red flags", "Your answer"])
    ws.append([1, "Fit", 1, "Why S&T?", "motivation", "contrast with IB", "cliches", f"My mentor {FAKE_PERSON} said..."])
    ws.append([None, None, None, None, None, None, None, None])  # empty row: dropped
    ws.append([2, "Rates", 2, "What is DV01?", "bond math", "P x D x 1bp", "sign errors", "key sk-live-abc123"])
    r = wb.create_sheet("Rubric")
    r.append(["Scoring rubric"])  # title row, skipped
    r.append(["Score", "Meaning"])
    r.append([8, "Offer-grade"])
    b = wb.create_sheet("Banks - Interview Intel")
    b.append(["Firm", "Target", "Type", "HQ", "Known for in markets"])
    b.append(["Goldman Sachs / GS", "Yes", "Bulge", "NYC", "FICC + equities franchise"])
    o = wb.create_sheet("Outreach Tracker")
    o.append(["Key", "Name", "Email"])
    o.append(["k1", "Real Contact", "someone@example.com"])
    wb.save(path)


class Export(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.xlsx = self.tmp / "wb.xlsx"
        make_xlsx(self.xlsx)

    def test_allowlist_never_reads_recruiting_tabs(self):
        data = ew.export(self.xlsx, fake_redact, "2026-11-06")
        blob = json.dumps(data)
        self.assertNotIn("someone@example.com", blob)
        self.assertNotIn("Real Contact", blob)
        self.assertIn("Outreach Tracker", data["meta"]["never_exported"])

    def test_title_row_skipped_and_empty_rows_dropped(self):
        data = ew.export(self.xlsx, fake_redact, "2026-11-06")
        self.assertEqual(data["rubric"], [{"score": "8", "meaning": "Offer-grade"}])
        self.assertEqual(len(data["question_bank"]), 2)

    def test_person_redacted_credential_field_dropped(self):
        data = ew.export(self.xlsx, fake_redact, "2026-11-06")
        q1, q2 = data["question_bank"]
        self.assertIn("[REDACTED:identity.term]", q1["your_answer"])
        self.assertNotIn(FAKE_PERSON, json.dumps(data))
        self.assertNotIn("your_answer", q2, "a credential-shaped field is dropped whole")
        self.assertEqual(data["meta"]["dropped_fields"], 1)
        self.assertEqual(data["meta"]["redacted_fields"], 1)

    def test_missing_tab_is_reported_not_fatal(self):
        data = ew.export(self.xlsx, fake_redact, "2026-11-06")
        self.assertEqual(data["meta"]["tabs"]["KB - Glossary"], "missing")
        self.assertEqual(data["glossary"], [])

    def test_deterministic(self):
        a = json.dumps(ew.export(self.xlsx, fake_redact, "2026-11-06"), sort_keys=True)
        b = json.dumps(ew.export(self.xlsx, fake_redact, "2026-11-06"), sort_keys=True)
        self.assertEqual(a, b)
        self.assertEqual(ew.render_md(json.loads(a)), ew.render_md(json.loads(b)))

    def test_public_orgs_from_workbook_and_constant(self):
        orgs = ew.public_orgs(self.xlsx)
        self.assertIn("goldman sachs", orgs)
        self.assertIn("gs", orgs, "split on '/'")
        self.assertIn("bloomberg", orgs)

    def test_is_public_org_word_boundary(self):
        orgs = {"morgan stanley", "citadel"}
        self.assertTrue(ew.is_public_org("Morgan Stanley Fixed Income", orgs))
        self.assertTrue(ew.is_public_org("Citadel", orgs))
        self.assertFalse(ew.is_public_org("Morganstanleyish Partners", orgs))
        self.assertFalse(ew.is_public_org(FAKE_PERSON, orgs))


class LiveFilter(unittest.TestCase):
    """The real Muse filter, with interview orgs allowed: people/emails/phones still go, firms stay."""

    @classmethod
    def setUpClass(cls):
        try:
            r, cls.n, _ = ew.muse_redactor(ew.XLSX)
            cls.redact = staticmethod(r)  # stored on the class, so stop Python binding it as a method
        except Exception as e:  # noqa: BLE001
            raise unittest.SkipTest(f"muse filter unavailable here: {e}")

    def test_emails_and_phones_still_redacted(self):
        out = self.redact("Reach me at fake.person@example.com or 212-555-0147 about the desk.")
        self.assertNotIn("fake.person@example.com", out)
        self.assertNotIn("212-555-0147", out)

    def test_interview_firms_survive(self):
        text = "Goldman Sachs and Morgan Stanley run the biggest equities franchises; Bloomberg is the terminal."
        self.assertEqual(self.redact(text), text)

    def test_many_terms_still_filtered(self):
        self.assertGreater(self.n, 1000)


if __name__ == "__main__":
    unittest.main()
