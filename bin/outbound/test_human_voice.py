"""Pins the human-voice gate (Kenneth 2026-09-28: auto-send OK, can't read like AI)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import human_voice as hv  # noqa: E402

ADDR = "PO Box 1, Newark NJ 07101"
FOOTER = f"\n\nIf you'd rather not hear from me, reply stop.\n{ADDR}"

HUMAN = ("Frank,\n\nSaw Camassa runs its own transaction files with no coordinator. "
         "I built a system for a Montclair brokerage that tracks every contract date "
         "and chases missing disclosures by itself, so the broker stops being the "
         "reminder service.\n\nAre you around Tuesday at 2 or Thursday at 11? I can "
         "show you what it looked like for them.\n\nKenneth" + FOOTER)

# A real 2026-09-10 cruise draft, verbatim shape.
TEMPLATE = ("Frank,\n\nA brokerage where the Broker of Record is also running the operation "
            "takes every new deal and multiplies the admin you personally absorb — "
            "disclosure, coordination, scheduling, compliance.\n\nAuctus builds AI "
            "infrastructure for owner-operated NJ brokerages.\n\nWorth 15 minutes to see "
            "what it maps to at Camassa?\n\nKenneth Lionel\nAuctus Systems & Ops" + FOOTER)


class TestCheckVoice(unittest.TestCase):
    def test_plain_human_email_passes(self):
        self.assertEqual(hv.check_voice("Tuesday at 2?", HUMAN, ADDR), [])

    def test_real_template_draft_fails_on_each_tell(self):
        r = " | ".join(hv.check_voice("AI back-office for Camassa Agency", TEMPLATE, ADDR))
        self.assertIn("dash", r)
        self.assertIn("Auctus builds", r)
        self.assertIn("15 minutes", r)

    def test_footer_is_not_scored(self):
        # The law requires the footer; it must not trip length or phrase checks.
        body = "Frank,\n\nAre you free Tuesday at 2?\n\nKenneth" + FOOTER
        self.assertEqual(hv.check_voice("Tuesday?", body, ADDR), [])

    def test_opt_out_line_mid_body_does_not_hide_the_rest(self):
        # Ultron P2 2026-09-28: an 'opt out' line early made everything after it unscored.
        body = ("Frank,\n\nYou can opt out any time.\n\n" + ("We leverage seamless ops. " * 40)
                + "\n\nKenneth" + FOOTER)
        self.assertTrue(hv.check_voice("Tuesday?", body, ADDR))

    def test_stacked_unsubscribe_lines_do_not_hide_body(self):
        # Ultron re-audit N-5: every trailing line carried "unsubscribe".
        slop = "\n".join(f"We leverage seamless ops — line {i}, unsubscribe any time." for i in range(15))
        body = "Frank,\n\nAre you free Tuesday at 2?\n" + slop + FOOTER
        self.assertTrue(hv.check_voice("Tuesday?", body, ADDR))

    def test_batch_of_one_is_compared_to_history(self):
        self.assertGreater(hv.batch_boilerplate([TEMPLATE], ADDR, history=[TEMPLATE])[0],
                           hv.MAX_BATCH_SHARE)

    def test_missing_lexicon_fails_closed(self):
        orig = hv._slop_rules
        hv._slop_rules = lambda: None
        try:
            self.assertTrue(hv.slop_hits("perfectly plain text"))
        finally:
            hv._slop_rules = orig

    def test_markdown_denied(self):
        self.assertTrue(hv.check_voice("hi", "Frank,\n\n- one\n- two\n\nKenneth", ADDR))

    def test_subject_rules(self):
        self.assertTrue(hv.check_voice("Question: your back office", HUMAN, ADDR))
        self.assertTrue(hv.check_voice("Automating Your Back Office Today", HUMAN, ADDR))
        self.assertTrue(hv.check_voice("one two three four five six seven eight", HUMAN, ADDR))

    def test_slop_lexicon_is_wired(self):
        self.assertTrue(hv.slop_hits("We foster a paradigm shift in the realm of ops."))

    def test_length_cap(self):
        long = "Frank,\n\n" + ("We run the files. " * 40) + "\n\nKenneth"
        self.assertTrue(any("words" in r for r in hv.check_voice("hi", long, ADDR)))


class TestBatchBoilerplate(unittest.TestCase):
    def test_same_template_to_many_is_caught(self):
        bodies = [TEMPLATE.replace("Frank", n).replace("Camassa", n + " Realty")
                  for n in ("Frank", "Maria", "Dave")]
        self.assertTrue(all(s > hv.MAX_BATCH_SHARE for s in hv.batch_boilerplate(bodies, ADDR)))

    def test_distinct_messages_pass_and_signature_is_ignored(self):
        a = "Frank,\n\nSaw your Hoboken office is hiring a transaction coordinator again.\n\nKenneth\nAuctus Systems & Ops" + FOOTER
        b = "Maria,\n\nYour Jersey City listings went up forty percent this spring, most without a showing agent.\n\nKenneth\nAuctus Systems & Ops" + FOOTER
        self.assertEqual(hv.batch_boilerplate([a, b], ADDR), [0.0, 0.0])


if __name__ == "__main__":
    unittest.main()
