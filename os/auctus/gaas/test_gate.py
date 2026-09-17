#!/usr/bin/env python3
"""Cycle Diagnostic volume-gate tests. Class C. Adversarial, not confirmatory.

This gate decides who gets called, so its failure mode is not a wrong number on
a report -- it is a week spent on firms that can never buy, or a good firm
struck off on a regex. Every test here is one of those two.

Nothing in this file touches `deals.json` or `discovery.json`. `assess()` is
called on dicts built in the test, because a gate test that writes a call
outcome against a real firm has manufactured the exact evidence the gate exists
to keep honest.

  python test_gate.py
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prospect_gate as G


def deal(title="Acme Realty", subtitle="Pat Doe - Broker of Record",
         notes="", phone="201-555-0100", **kw):
    d = {"id": kw.get("id", "acme-realty"), "title": title, "subtitle": subtitle,
         "notes": notes, "stage": "sourced", "channels": {"phone": phone},
         "qual": {"fit": 40}}
    d.update({k: v for k, v in kw.items() if k != "id"})
    return d


class TestSegment(unittest.TestCase):
    """The wrong segment sold the right product is still a wasted week."""

    def test_a_brokerage_is_in_segment(self):
        self.assertTrue(G.assess(deal("Russo Real Estate"))["re_segment"])

    def test_a_lender_is_not_a_brokerage(self):
        # A mortgage lender has a cycle. It is not a listing cycle, and the
        # stage model would be wrong end to end.
        self.assertFalse(G.assess(deal("Summit Mortgage Lending"))["re_segment"])

    def test_title_and_settlement_is_a_different_vertical(self):
        # Keel's vertical. Selling it this diagnostic sells the wrong product
        # to a real prospect, which is worse than not calling them.
        self.assertFalse(G.assess(deal("Garden State Title Agency"))["re_segment"])

    def test_a_note_mentioning_real_estate_does_not_make_a_brokerage(self):
        # The first run of this gate put a vertical farming corporation in the
        # shortlist because a note said "real estate".
        r = G.assess(deal("Vertical Harvest Corp", subtitle="CEO",
                          notes="owns real estate across three states"))
        self.assertFalse(r["re_segment"])


class TestSizeEvidence(unittest.TestCase):
    def test_a_stated_agent_count_passes(self):
        self.assertEqual(G.assess(deal(notes="16 agents"))["tier"], "PASS")

    def test_a_year_is_not_a_headcount(self):
        # Three firms were promoted to PASS on "stated headcount 2026" when the
        # regex walked into the next clause and took the year.
        r = G.assess(deal(notes="Headcount estimate (inference) 2026 outlook"))
        self.assertNotEqual(r["tier"], "PASS")

    def test_a_solo_agent_is_failed_not_queued(self):
        r = G.assess(deal(notes="solo agent, works referrals only"))
        self.assertEqual(r["tier"], "FAIL")

    def test_no_signal_is_unknown_not_a_guess(self):
        r = G.assess(deal(notes="great conversation, follow up in spring"))
        self.assertEqual(r["tier"], "UNKNOWN")
        self.assertEqual(r["evidence"], "parsed")


class TestAskedBeatsParsed(unittest.TestCase):
    """The only mechanism that drains the 433 UNKNOWN records. A human on a
    call outranks every regex in the file -- including one that disagrees."""

    def test_an_answer_promotes_an_unknown(self):
        d = deal(notes="no size signal here")
        r = G.assess(d, {"opportunities": 180})
        self.assertEqual(r["tier"], "PASS")
        self.assertEqual(r["evidence"], "asked")

    def test_an_answer_demotes_a_firm_the_regex_liked(self):
        # 48 agents parsed, 22 opportunities stated on the phone. The phone wins.
        d = deal(notes="48 agents across the region")
        self.assertEqual(G.assess(d)["tier"], "PASS")
        r = G.assess(d, {"opportunities": 22})
        self.assertEqual(r["tier"], "FAIL")
        self.assertIn("volume problem", r["why"])

    def test_a_thin_answer_is_flagged_not_hidden(self):
        # 40-99 is sellable but may return NO BASELINE. Say it on the call, not
        # in week two.
        r = G.assess(deal(), {"opportunities": 60})
        self.assertEqual(r["tier"], "LIKELY")
        self.assertIn("NO BASELINE", r["why"])

    def test_a_refusal_is_a_worked_record_not_an_open_queue_item(self):
        r = G.assess(deal(), {"declined": True})
        self.assertEqual(r["tier"], "UNKNOWN")
        self.assertEqual(r["evidence"], "asked",
                         "asked-and-refused must not read the same as never asked")

    def test_a_worked_record_outranks_an_equal_tier_guess(self):
        asked = G.assess(deal(notes="no signal"), {"opportunities": 150})
        parsed = G.assess(deal(notes="30 agents"))
        self.assertEqual(asked["tier"], parsed["tier"])
        self.assertGreater(asked["rank"], parsed["rank"],
                           "a firm that answered should be called before one that was guessed at")


class TestReachability(unittest.TestCase):
    def test_no_channel_is_not_reachable(self):
        d = deal(phone="")
        d["channels"] = {}
        self.assertFalse(G.assess(d)["reachable"])

    def test_reachable_outranks_unreachable_at_the_same_tier(self):
        a = G.assess(deal(notes="30 agents"))
        b = deal(notes="30 agents", phone="")
        b["channels"] = {}
        self.assertGreater(a["rank"], G.assess(b)["rank"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
