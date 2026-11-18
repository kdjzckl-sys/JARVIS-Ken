#!/usr/bin/env python3
"""Tests for the career autopilot. Offline, no writes outside a temp dir.

    py -3 -I os/career/autopilot/test_autopilot.py

The outreach test runs the composed email through the S&T transport's OWN content rules
(os/forge/st-autosend/policy.py first_person_problems + send_day.lint ask rule, and
bin/outbound/human_voice.check_voice), imported read-only. Recipient-state rules (verified
address, never touched, hook reuse) need a real contact file, so the dry run's `run.py check`
covers those.
"""
from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE))
import autopilot as A  # noqa: E402

FAKE_CONTACT = {
    "_slug": "test-person", "name": "Jordan Example", "role": "Head of Municipal Trading @ Example Securities",
    "email": "jordan@example.com", "network": "s-and-t", "tier": "vp", "status": "cold",
    "source_urls__list": ["https://www.example.com/team"], "_text": "Head of Municipal Trading",
}
FAKE_PK = {"slug": "example-securities-st-intern-2027", "employer": "Example Securities, LLC",
           "role": "Summer 2027 Sales & Trading Intern (NYC)"}


class Honesty(unittest.TestCase):
    def test_grad_year(self):
        self.assertTrue(A.honesty_problems("I am class of 2028.", ""))
        self.assertTrue(A.honesty_problems("Expected graduation May 2028", ""))
        self.assertFalse(A.honesty_problems("Class of 2029, expected May 2029.", ""))

    def test_relationship(self):
        self.assertTrue(A.honesty_problems("Sarah referred me to you.", ""))
        self.assertTrue(A.honesty_problems("Great meeting you last week.", ""))
        ok = {"how_met": "referral", "first_touch": "2026-10-01"}
        self.assertFalse(A.honesty_problems("Sarah referred me to you.", "", ok))

    def test_numbers_trace(self):
        self.assertTrue(A.honesty_problems("I closed $9M+ in sales.", "closed $3M+ in payment processing"))
        self.assertFalse(A.honesty_problems("I screened 300+ targets.", "Screened 300+ lower middle-market targets"))
        self.assertFalse(A.honesty_problems("growing it from 61 to 1,100+.", "from 61 to 1,100+ owners"))


class Routing(unittest.TestCase):
    def test_platforms(self):
        self.assertEqual(A.platform("mailto:interns@x.com")[0], "email")
        self.assertTrue(A.platform("https://job-boards.greenhouse.io/x/jobs/1")[1].startswith("captcha"))
        self.assertTrue(A.platform("https://jobs.ashbyhq.com/x/1")[1].startswith("captcha"))
        self.assertTrue(A.platform("https://www.linkedin.com/jobs/view/1")[1].startswith("never"))
        self.assertTrue(A.platform("https://rbc.wd3.myworkdayjobs.com/x")[1].startswith("account"))
        self.assertEqual(A.platform("https://docs.google.com/forms/d/e/x/viewform")[0], "google-form")
        self.assertTrue(A.platform("https://careers.example.com/apply")[1].startswith("no adapter"))

    def test_same_firm(self):
        al = A.load_cfg()["firm_aliases"]
        self.assertTrue(A.same_firm("Loop Capital Markets", "Loop Capital", al))
        self.assertTrue(A.same_firm("PGIM Fixed Income", "Prudential Financial", al))
        self.assertFalse(A.same_firm("New York Life Insurance Company", "Life Note (mylifenote.ai)", al))
        self.assertFalse(A.same_firm("Fox Corporation", "Foxhall Capital", al))

    def test_letter_only(self):
        t = "Dear team,\n\nPara one.\n\nBest,\nKenneth\n\n**PLAYBOOK §8 checklist:** 1. PASS. 2. PASS."
        self.assertNotIn("PLAYBOOK", A.letter_only(t))
        self.assertIn("Para one.", A.letter_only(t))

    def test_qid_matches_stdesk(self):
        self.assertRegex(A.qid("Tell me about a time you failed."), r"^st-[0-9a-f]{10}$")
        self.assertEqual(A.qid("Tell  me about"), A.qid("tell me ABOUT"))


class TransportRules(unittest.TestCase):
    """The composed email against st-autosend's own content rules."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(REPO / "os" / "forge" / "st-autosend"))
        sys.path.insert(0, str(REPO / "bin" / "outbound"))
        import policy  # noqa: E402  read-only import; nothing here sends
        import human_voice  # noqa: E402
        cls.P, cls.HV = policy, human_voice

    def bodies(self):
        out = []
        for i in range(12):  # every template slot gets exercised through the stable hash
            c = dict(FAKE_CONTACT, _slug=f"test-person-{i}")
            out.append(A.compose_outreach(FAKE_PK, c))
        return out

    def test_claims_allowlist(self):
        for m in self.bodies():
            self.assertEqual(self.P.first_person_problems(m["body"], []), [], m["body"])

    def test_ask_lint(self):
        for m in self.bodies():
            self.assertIsNone(self.P.ask_problem(m["body"]), m["body"])

    def test_human_voice(self):
        for m in self.bodies():
            self.assertEqual(self.HV.check_voice(m["subject"], m["body"]), [], (m["subject"], m["body"]))

    def test_shape(self):
        for m in self.bodies():
            self.assertTrue(m["body"].startswith("Hi Jordan,"))
            self.assertIn(A.IDENTITY, m["body"])
            self.assertTrue(m["body"].rstrip().endswith("Best,"))
            self.assertNotIn("kenneth", m["body"].lower())
            self.assertEqual(A.local_outreach_checks(m, FAKE_CONTACT), [])
            self.assertLessEqual(len(self.P.content_paragraphs(m["body"])), 3)


if __name__ == "__main__":
    unittest.main(verbosity=1)
