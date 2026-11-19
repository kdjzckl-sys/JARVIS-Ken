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

    def test_superseded_numbers_fail(self):
        """verifier #4: the trace source is content.py's DATA, never its comments (which hold rejected values)."""
        src = A.record_source(A.load_content())
        self.assertTrue(A.honesty_problems("My GPA is 3.8 (expected).", src))
        self.assertTrue(A.honesty_problems("My GPA is 3.7.", src))
        self.assertFalse(A.honesty_problems("My GPA is 3.9.", src))

    def test_class_standing(self):
        import datetime as dt
        self.assertEqual(A.class_standing(dt.date(2026, 11, 18)), "sophomore")
        self.assertEqual(A.class_standing(dt.date(2027, 9, 1)), "junior")
        self.assertEqual(A.class_standing(dt.date(2027, 4, 1)), "sophomore")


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
        self.assertTrue(A.same_firm("Fox Corporation", "FOX", al))

    def test_same_firm_wrong_doors(self):
        """verifier #2: a shared first word is not the same firm."""
        al = A.load_cfg()["firm_aliases"]
        self.assertFalse(A.same_firm("Hudson River Trading", "Hudson Bay Capital", al))
        self.assertFalse(A.same_firm("Hudson River Trading", "Hudson Edge", al))
        self.assertFalse(A.same_firm("Bessemer Venture Partners", "Bessemer Trust", al))
        self.assertFalse(A.same_firm("State Street", "State of New Jersey Treasury", al))
        self.assertFalse(A.same_firm("University of Chicago", "University of Miami", al))
        self.assertTrue(A.same_firm("Citadel Securities", "Citadel", al))

    def test_door_needs_dated_verification(self):
        """verifier #11a: the transport requires a verification date."""
        c = {"_slug": "x", "email": "a@b.com", "email_status": "verified", "email_verified": "true", "status": "cold"}
        self.assertIn("not a date", A.door_problem(c, set(), set(), set()))
        c["email_verified"] = "2026-11-01"
        self.assertIsNone(A.door_problem(c, set(), set(), set()))
        self.assertIsNotNone(A.door_problem(c, set(), set(), {"a@b.com"}))  # an SHU-sent address counts as touched

    def test_letter_only(self):
        t = "Dear team,\n\nPara one.\n\nBest,\nKenneth\n\n**PLAYBOOK §8 checklist:** 1. PASS. 2. PASS."
        self.assertNotIn("PLAYBOOK", A.letter_only(t))
        self.assertIn("Para one.", A.letter_only(t))

    def test_qid_matches_stdesk(self):
        self.assertRegex(A.qid("Tell me about a time you failed."), r"^st-[0-9a-f]{10}$")
        self.assertEqual(A.qid("Tell  me about"), A.qid("tell me ABOUT"))


class Outreach(unittest.TestCase):
    """No template composer exists any more (verifier #1/#7); extro writes, the autopilot gates."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(REPO / "os" / "forge" / "st-autosend"))
        import policy  # noqa: E402  read-only import; nothing here sends
        cls.P = policy

    def test_no_template_composer(self):
        self.assertFalse(hasattr(A, "compose_outreach"))

    def test_identity_line_passes_claims_allowlist(self):
        import datetime as dt
        body = "Hi Jordan,\n\n" + A.identity_line(dt.date(2026, 11, 18)) + "\n\nBest,"
        self.assertEqual(self.P.first_person_problems(body, []), [], body)

    def test_gate_holds_bad_drafts(self):
        d = {"id": "test-person", "subject": "Your move to munis", "body": "Hi Jordan,\n\nSee https://x.com\n\nBest,"}
        m = A.outreach_from_draft(d, FAKE_CONTACT, FAKE_PK)
        self.assertTrue(any("link" in x for x in A.local_outreach_checks(m, FAKE_CONTACT)))
        d["body"] = "Hi Jordan,\n\nI'm class of 2028 and Sarah referred me.\n\nBest,"
        probs = A.local_outreach_checks(A.outreach_from_draft(d, FAKE_CONTACT, FAKE_PK), FAKE_CONTACT)
        self.assertTrue(any("grad year" in x for x in probs) and any("relationship" in x for x in probs))


class Ledger(unittest.TestCase):
    """Per-day caps and one-door-per-firm across runs (verifier #8/#9)."""

    def test_ev_rows_by_day(self):
        import datetime as dt
        led = [{"ev": "OUTREACH_QUEUED", "day": "2026-11-18"}, {"ev": "OUTREACH_QUEUED", "day": "2026-11-17"},
               {"ev": "APPLY_ATTEMPT", "day": "2026-11-18"}]
        self.assertEqual(len(A.ev_rows(led, "OUTREACH_QUEUED", dt.date(2026, 11, 18))), 1)
        self.assertEqual(len(A.ev_rows(led, ("OUTREACH_QUEUED", "APPLY_ATTEMPT"))), 3)

    def test_firm_cooldown(self):
        import datetime as dt
        today = dt.date(2026, 11, 18)
        led = [{"ev": "OUTREACH_QUEUED", "day": "2026-11-01", "employer": "RBC Capital Markets", "contact": "a"}]
        contacts = [{"_slug": "b", "firm": "Jefferies", "first_touch": "2026-11-10"},
                    {"_slug": "c", "firm": "Nomura", "first_touch": "2026-08-01"}]
        firms = [f for f, _ in A.firms_touched(led, contacts, today, 30)]
        self.assertIn("RBC Capital Markets", firms)
        self.assertIn("Jefferies", firms)
        self.assertNotIn("Nomura", firms)


if __name__ == "__main__":
    unittest.main(verbosity=1)
