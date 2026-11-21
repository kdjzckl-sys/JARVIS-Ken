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

    def test_numbers_are_whole_tokens(self):
        """checker 11-18: '70+' passed because it sits inside '970+'; '110' inside '1,100+'."""
        self.assertTrue(A.honesty_problems("I moved 70+ to LOI.", "screened 970+ targets"))
        self.assertTrue(A.honesty_problems("grew from 6 to 110 owners", "from 61 to 1,100+ owners"))
        self.assertFalse(A.honesty_problems("screened 300 targets", "Screened 300+ targets"))

    def test_standing_claims(self):
        """ultron RG4-P2-3: 'freshman' / 'first-year' are false for class of 2029 this year."""
        self.assertTrue(A.honesty_problems("I'm a freshman at Seton Hall.", ""))
        self.assertTrue(A.honesty_problems("I am a first-year student.", ""))
        self.assertFalse(A.honesty_problems("You started as a first-year analyst at Lazard.", ""))

    def test_relationship_without_i(self):
        """ultron RG4-P2-4: referral lines with no I/me."""
        for s in ("Sarah recommended reaching out.", "Mike mentioned you might be open to it.",
                  "Great seeing you at the panel.", "Dana passed along your name."):
            self.assertTrue(A.honesty_problems(s, ""), s)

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

    def test_same_firm_split_names(self):
        """checker 11-18 #5: one firm, different spellings."""
        al = A.load_cfg()["firm_aliases"]
        self.assertTrue(A.same_firm("Citi (Citigroup)", "Citigroup Global Markets Inc. (Citi)", al))
        self.assertTrue(A.same_firm("Citadel / Citadel Securities", "Citadel", al))
        self.assertTrue(A.same_firm("Stifel Financial Corp.", "Stifel, Nicolaus & Company", al))
        self.assertTrue(A.same_firm("Royal Bank of Canada", "RBC Capital Markets", al))

    def test_door_mirrors_transport_verification(self):
        """email_status decides alone (policy.check_message); without it, a DATED email_verified is needed."""
        c = {"_slug": "x", "email": "a@b.com", "email_status": "verified", "email_verified": "true", "status": "cold"}
        self.assertIsNone(A.door_problem(c, set(), set(), set()))
        self.assertIsNotNone(A.door_problem(c, set(), set(), {"a@b.com"}))  # an SHU-sent address counts as touched
        old = {"_slug": "y", "email": "c@d.com", "email_verified": "true", "status": "cold"}
        self.assertEqual(A.door_problem(old, set(), set(), set()), "no verified email")
        old["email_verified"] = "2026-11-01"
        self.assertIsNone(A.door_problem(old, set(), set(), set()))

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

    def test_wrong_greeting_name(self):
        """checker 11-18 #2: 'Hi Madison,' to Jordan passed every gate."""
        d = {"id": "test-person", "subject": "Your move to munis", "body": "Hi Madison,\n\nYou trade munis.\n\nBest,"}
        probs = A.local_outreach_checks(A.outreach_from_draft(d, FAKE_CONTACT, FAKE_PK), FAKE_CONTACT)
        self.assertTrue(any("greeting names" in x for x in probs), probs)

    def test_crm_note_text(self):
        """checker 11-18 #1: the amy-raymond sentence built from a notes-laden role field."""
        c = dict(FAKE_CONTACT, name="Amy Raymond",
                 role="Senior Fixed Income Trader (bio: 'VP and Senior Fixed Income Trader') @ Cumberland Advisors")
        body = ("Hi Amy,\n\nYou're listed as Senior Fixed Income Trader (bio: 'VP and Senior Fixed Income Trader') "
                "at Cumberland Advisors.\n\nBest,")
        probs = A.local_outreach_checks(A.outreach_from_draft({"subject": "Munis", "body": body}, c, FAKE_PK), c)
        self.assertTrue(any("CRM-note" in x or "role:" in x for x in probs), probs)

    def test_light_packet_keeps_prior_problems(self):
        """checker 11-18 #6: an earlier day's 'Check first' warning must survive."""
        self.assertTrue(callable(A._light_packet))
        import inspect
        self.assertIn("prior", inspect.signature(A._light_packet).parameters)

    def test_reviewer_gate(self):
        self.assertEqual(A.reviewed_ok("self-review by hunter, not a fresh-context reviewer"), "")
        self.assertEqual(A.reviewed_ok("2026-11-12"), "2026-11-12")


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
        firms = [f for f, _ in A.firms_touched(led, contacts, today, 30, ttl_days=30)]
        self.assertIn("RBC Capital Markets", firms)
        self.assertIn("Jefferies", firms)
        self.assertNotIn("Nomura", firms)

    def test_shu_sent_cools_firm(self):
        import datetime as dt
        today = dt.date(2026, 11, 18)
        contacts = [{"_slug": "s", "firm": "Stifel", "email": "x@stifel.com"}]
        firms = [f for f, _ in A.firms_touched([], contacts, today, 30, 10, {"x@stifel.com": dt.date(2026, 11, 10)})]
        self.assertIn("Stifel", firms)

    def test_unsent_queue_stops_counting_after_ttl(self):
        """checker 11-18 #4: a queued-but-never-sent item must not burn the door forever."""
        import datetime as dt
        today = dt.date(2026, 11, 18)
        led = [{"ev": "OUTREACH_QUEUED", "day": "2026-10-20", "contact": "old"},
               {"ev": "OUTREACH_QUEUED", "day": "2026-11-15", "contact": "new"},
               {"ev": "OUTREACH_QUEUED", "day": "2026-10-01", "contact": "sent"},
               {"ev": "OUTREACH_SENT", "day": "2026-10-02", "contact": "sent"}]
        live = {x["contact"] for x in A.live_queued(led, today, 10)}
        self.assertEqual(live, {"new", "sent"})


class PostPieces(unittest.TestCase):
    """2026-11-20: prompts 1+3 (LinkedIn authority) and 6 (offer negotiation) from the source post."""

    def _role(self, **kw):
        r = {"_slug": "example-st-2028", "_path": REPO / "areas" / "career" / "roles" / "example-st-2028.md",
             "employer": "Example Securities, LLC", "role": "2028 Sales & Trading Summer Analyst",
             "status": "offer", "track_class": "st",
             "pay_note": "\"The good-faith expected salary range for the above position is $100,000 to $110,000\""}
        r.update(kw)
        return r

    def test_money_units(self):
        self.assertEqual([round(v) for v, _, _ in A.money("$100,000 to $110,000")], [100000, 110000])
        self.assertEqual(A.money("$35/hr")[0][1], "hour")
        self.assertEqual(A.money("$110k")[0][0], 110000)

    def test_pay_ask_is_top_of_band_and_traces(self):
        r = self._role(offer_amount="$100,000", offer_contact="Dana Recruiter")
        text = "offer_amount: $100,000\npay_note: " + r["pay_note"]
        card, probs = A.negotiation_card(r, text, "", A.dt.date(2026, 11, 20), [r])
        self.assertIn("$110,000, the top of the posted range", card)
        self.assertIn("Hi Dana,", card)
        self.assertEqual(probs, [])
        self.assertIn("pay is set for the whole class", card)  # bank SA caveat

    def test_no_counter_above_band(self):
        r = self._role(offer_amount="$110,000")
        card, _ = A.negotiation_card(r, "", "", A.dt.date(2026, 11, 20), [r])
        self.assertIn("Don't counter on base", card)
        self.assertNotIn("bring the base", card)

    def test_no_band_names_no_figure(self):
        r = self._role(offer_amount="$30/hr", pay_note="", track_class="", role="Trading Intern")
        card, _ = A.negotiation_card(r, "", "", A.dt.date(2026, 11, 20), [r])
        self.assertIn("don't name a figure", card)
        self.assertNotIn("bring the base", card)

    def test_no_invented_leverage(self):
        r = self._role(offer_amount="$100,000")
        card, _ = A.negotiation_card(r, "", "", A.dt.date(2026, 11, 20), [r])
        self.assertIn("Don't mention another process", card)

    def test_posting_txt_never_crosses_roles(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "rbc-2027-global-markets-summer-analyst-origination-delaware.txt").write_text("x", encoding="utf-8")
            (d / "fox-ad-sales-intern.txt").write_text("x", encoding="utf-8")
            self.assertIsNone(A.posting_txt("rbc-2028-capital-markets-global-markets-sales-trading-summer-analyst", d))
            self.assertEqual(A.posting_txt("fox-ad-sales-intern-s2027", d).name, "fox-ad-sales-intern.txt")
            self.assertIsNone(A.posting_txt("rbc-capital", d))
            (d / "ms-early-insights-2026-10-16.txt").write_text("x", encoding="utf-8")
            self.assertEqual(A.posting_txt("ms-early-insights", d).name, "ms-early-insights-2026-10-16.txt")

    def test_ready_posts(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "a.md").write_text("# Post A\nStatus: DRAFT, **READY** (2026-11-14).\n", encoding="utf-8")
            (d / "b.md").write_text("# Post B\nStatus: POSTED 2026-11-01, was READY\n", encoding="utf-8")
            (d / "c.md").write_text("# Post C\nStatus: HELD until the refresh\n", encoding="utf-8")
            got = A.ready_posts(d)
            self.assertEqual([t for _, t in got], ["Post A"])
            lines = A.authority_lines(d, d / "missing.md")
            self.assertTrue(lines[0].startswith("- READY, not posted: Post A"))
            self.assertIn("no variants drafted", lines[-1])


if __name__ == "__main__":
    unittest.main(verbosity=1)
