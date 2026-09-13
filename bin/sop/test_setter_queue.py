#!/usr/bin/env python3
"""Pins on the setter queue's two expensive mistakes.

Both were live on 2026-09-12 against the real August threads:

  1. Every draft named the SAME two slots, so one Monday 2pm was promised to thirty
     people. The collision lands on the only stage that counts.
  2. A decline was read as `interested` by the August classifier and came back with a
     slot offer attached. Re-pitching a no spends the relationship, and this lane
     cannot buy another warm network.

A rule nobody can regress is a test, not a comment.
"""
from __future__ import annotations

import json
import unittest

import setter_queue as sq


class SlotSpread(unittest.TestCase):
    def test_pairs_are_disjoint(self):
        slots = ["Monday 2pm", "Tuesday 3pm", "Wednesday 4pm",
                 "Thursday 2pm", "Monday 7:30pm", "Tuesday 8:30pm"]
        pairs = sq.slot_pairs(slots)
        self.assertEqual(len(pairs), 3)
        flat = [s for p in pairs for s in p]
        self.assertEqual(sorted(flat), sorted(slots), "a slot was dropped or reused")

    def test_an_odd_slot_still_gets_offered(self):
        pairs = sq.slot_pairs(["A", "B", "C"])
        self.assertIn("C", [s for p in pairs for s in p])

    def test_empty_availability_does_not_invent_a_time(self):
        pairs = sq.slot_pairs([])
        self.assertEqual(pairs, [("(set availability)", "(set availability)")])

    def test_the_default_ships_no_slots(self):
        """2026-09-12: the six reconstructed August slots were discarded.

        A default that regenerates a time is the tool committing Kenneth to an
        appointment he never agreed to. Times come from --slots or the file, or
        no draft names one.
        """
        self.assertEqual(sq.DEFAULT_AVAIL["slots"], [])

    def test_a_missing_file_does_not_get_scaffolded_with_times(self):
        avail, fresh = sq.load_availability(cli_slots=None)
        self.assertTrue(fresh or avail.get("slots") is not None)
        if not (sq.AVAIL.exists() and json.loads(
                sq.AVAIL.read_text(encoding="utf-8-sig")).get("slots")):
            self.assertEqual(avail.get("slots"), [], "a time was invented from nowhere")

    def test_cli_slots_win_over_the_file(self):
        avail, fresh = sq.load_availability(cli_slots=["Mon 2pm", "Tue 7pm"])
        self.assertEqual(avail["slots"], ["Mon 2pm", "Tue 7pm"])
        self.assertFalse(fresh)

    def test_consecutive_threads_get_different_offers(self):
        pairs = sq.slot_pairs(["A", "B", "C", "D"])
        self.assertNotEqual(pairs[0 % len(pairs)], pairs[1 % len(pairs)],
                            "two threads in a row were offered the same slot pair")


class DeclineDetection(unittest.TestCase):
    # The two real declines, verbatim from the August threads.
    REAL = [
        "I don't think I have the bandwidth for it currently. Thank you so much for "
        "your consideration of this opportunity and I wish you the best.",
        "Kenneth being honest with you, I looked into this more and it's not something "
        "I would be interested in.",
    ]

    def test_the_real_declines_are_caught(self):
        for text in self.REAL:
            self.assertTrue(sq.DECLINE_RE.search(text), f"missed a decline: {text[:40]}")

    def test_a_decline_has_no_draft_template(self):
        # The state carries no template on purpose -- there is no next message to send.
        self.assertNotIn("declined", sq.DRAFTS)

    def test_a_decline_never_gets_a_slot(self):
        self.assertNotIn("declined", sq.NEEDS_SLOT)

    def test_polite_interest_is_not_read_as_a_decline(self):
        for text in ("Sounds good, Monday 2pm works", "Yes so sorry, one second",
                     "I would love to hear what you have been working on!",
                     "Could we reschedule for the following week?"):
            self.assertIsNone(sq.DECLINE_RE.search(text), f"false decline on: {text}")


class ThreadStates(unittest.TestCase):
    def test_a_handoff_is_detected(self):
        for text in ("Text me 856-418-7047", "Let's take this off LinkedIn my cell is "
                     "267-945-8683 text me there", "Perfect! Text me at 8059060860"):
            self.assertTrue(sq.OFF_PLATFORM_RE.search(text), f"missed a handoff: {text}")

    def test_an_agreed_time_is_detected(self):
        text = "Friday at 2:30PM works, see you then"
        self.assertTrue(sq.TIME_RE.search(text) and sq.ACCEPT_RE.search(text))

    def test_a_reschedule_is_detected(self):
        for text in ("is there a way we could reschedule?",
                     "I have my MCAT that weekend. Could we reschedule for the "
                     "following week?", "I'll have to put a pin in the training"):
            self.assertTrue(sq.RESCHEDULE_RE.search(text), f"missed: {text}")

    def test_every_state_that_names_a_time_has_a_draft(self):
        for state in sq.NEEDS_SLOT:
            self.assertIn(state, sq.DRAFTS)
            self.assertIn("{slot_a}", sq.DRAFTS[state])

    def test_no_draft_names_a_product(self):
        # Kenneth is not licensed. The permitted motion is an invitation, nothing else.
        banned = ("insurance", "policy", "premium", "coverage", "term life", "IUL",
                  "annuity", "investment", "return", "%", "$", "FNA")
        for state, body in sq.DRAFTS.items():
            for word in banned:
                self.assertNotIn(word.lower(), body.lower(),
                                 f"{state} draft names '{word}'")



class VoiceBoundaries(unittest.TestCase):
    """What the tool may say in his voice, and what it must refuse to invent.

    The off_platform draft used to read "texting you now" -- a promise of immediacy
    that was 15-33 days false on every thread in that state. The replacement is
    assembled only from sentences he actually sent. There is no gap-acknowledging
    line in his history, so the queue flags the gap instead of writing one.
    """

    def test_the_number_is_never_baked_in(self):
        """He has used several numbers in the export. Guessing picks the wrong one."""
        import re as _re
        for state, body in sq.DRAFTS.items():
            self.assertIsNone(_re.search(r"\d{3}[-.\s]?\d{3}[-.\s]?\d{4}", body),
                              f"{state} hardcodes a phone number")

    def test_the_phone_handoff_takes_the_number_as_a_parameter(self):
        self.assertIn("{my_number}", sq.DRAFTS["gave_phone"])

    def test_an_email_handoff_does_not_offer_to_text(self):
        """They typed an address. Handing back a phone number answers a different
        message than the one they sent -- the two handoffs were one state until
        2026-09-12 and an email-giver was told "I'll text you"."""
        body = sq.DRAFTS["gave_email"].lower()
        for wrong in ("text", "number", "cell", "call"):
            self.assertNotIn(wrong, body, f"the email handoff mentions '{wrong}'")

    def test_no_draft_promises_immediacy(self):
        for state, body in sq.DRAFTS.items():
            low = body.lower()
            for phrase in ("right now", "texting you now", "calling you now", "just now"):
                self.assertNotIn(phrase, low, f"{state} claims immediacy")

    def test_the_gap_threshold_is_shorter_than_the_real_backlog(self):
        """Every thread in the live queue is well past it; a flag nobody trips is decor."""
        self.assertLess(sq.GAP_FLAG_DAYS, 15)


if __name__ == "__main__":
    unittest.main()
