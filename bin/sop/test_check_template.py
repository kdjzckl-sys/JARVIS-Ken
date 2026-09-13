#!/usr/bin/env python3
"""Tests for the channel-aware template gate.

Class C. Stdlib only, no network, no send path.

The gate now applies CAN-SPAM only to the email channel, because CAN-SPAM governs
"commercial electronic mail messages" and a LinkedIn DM is not one. The risk in
that change is obvious: a channel flag that switches off one check must not
switch off the others. Kenneth's LICENSE does not change with the transport, so
every unlicensed-solicitation and income-claim check has to survive the switch.
That is most of what is pinned below.

  python bin/sop/test_check_template.py
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import check_template as gate  # noqa: E402

APPROVED = """compliance_approval: PFS-2026-0906-114
approved_on: 2026-09-06
audience: Warm network."""


def template(body, extra=""):
    fm = APPROVED + ("\n" + extra if extra else "")
    return "---\n" + fm + "\n---\n\n" + body + "\n"


class Harness(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def check(self, body, extra=""):
        p = self.tmp / "t.md"
        p.write_text(template(body, extra), encoding="utf-8")
        _, findings = gate.check(str(p))
        return findings

    def kinds(self, findings, level="BLOCK"):
        return [f["kind"] for f in findings if f["level"] == level]


class CanSpamByChannel(Harness):
    NO_OPTOUT = "Hey {{first_name}}, quick one. Free for a call?"
    WITH_OPTOUT = NO_OPTOUT + "\n\nReply stop and you're off this list."

    def test_email_without_optout_is_blocked(self):
        self.assertIn("can-spam", self.kinds(self.check(self.NO_OPTOUT, "channel: email")))

    def test_email_with_optout_is_clean(self):
        self.assertEqual(self.kinds(self.check(self.WITH_OPTOUT, "channel: email")), [])

    def test_linkedin_without_optout_is_fine(self):
        """CAN-SPAM does not reach a LinkedIn DM. LinkedIn's own ToS does, and
        no regex can check that one."""
        self.assertEqual(self.kinds(self.check(self.NO_OPTOUT, "channel: linkedin")), [])

    def test_missing_channel_defaults_to_the_STRICTER_regime(self):
        """A template that forgets to declare a channel must not get the lenient one."""
        self.assertIn("can-spam", self.kinds(self.check(self.NO_OPTOUT)))

    def test_unknown_channel_is_blocked_not_assumed(self):
        k = self.kinds(self.check(self.NO_OPTOUT, "channel: carrier-pigeon"))
        self.assertIn("frontmatter", k)


class LicenseSurvivesTheChannel(Harness):
    """The whole risk of the channel flag, pinned. His license is not a transport."""

    def test_linkedin_still_blocks_a_named_product(self):
        k = self.kinds(self.check("Hey {{first_name}}, ask me about term life.",
                                  "channel: linkedin"))
        self.assertIn("unlicensed", k)

    def test_linkedin_still_blocks_policy_mechanics(self):
        k = self.kinds(self.check("Hey {{first_name}}, your premium would be low.",
                                  "channel: linkedin"))
        self.assertIn("unlicensed", k)

    def test_linkedin_still_blocks_a_securities_product(self):
        k = self.kinds(self.check("Hey {{first_name}}, want to talk 401k rollover?",
                                  "channel: linkedin"))
        self.assertIn("unlicensed", k)

    def test_linkedin_still_blocks_an_fna(self):
        k = self.kinds(self.check("Hey {{first_name}}, let's run a financial needs analysis.",
                                  "channel: linkedin"))
        self.assertIn("unlicensed", k)

    def test_linkedin_still_blocks_an_income_claim(self):
        k = self.kinds(self.check("Hey {{first_name}}, this is real passive income.",
                                  "channel: linkedin"))
        self.assertIn("income-claim", k)

    def test_linkedin_still_blocks_a_dollar_figure(self):
        k = self.kinds(self.check("Hey {{first_name}}, guys are making $5,000 a month.",
                                  "channel: linkedin"))
        self.assertIn("income-claim", k)

    def test_linkedin_still_requires_the_approval_reference(self):
        p = self.tmp / "t.md"
        p.write_text("---\ncompliance_approval: PENDING\napproved_on: TBD\n"
                     "audience: warm\nchannel: linkedin\n---\n\nHey {{first_name}}, hi.\n",
                     encoding="utf-8")
        _, findings = gate.check(str(p))
        self.assertEqual(self.kinds(findings).count("frontmatter"), 2)


class LinkedInLength(Harness):
    def test_connect_note_over_300_is_blocked(self):
        body = "Hey {{first_name}}, " + ("x" * 300)
        k = self.kinds(self.check(body, "channel: linkedin\nlinkedin_form: connect"))
        self.assertIn("length", k)

    def test_connect_note_under_300_is_clean(self):
        body = "Hey {{first_name}}, quick one. Free for a call this week?"
        self.assertEqual(self.kinds(self.check(body, "channel: linkedin\nlinkedin_form: connect")), [])

    def test_length_is_measured_against_a_LONG_first_name(self):
        """293 body chars fits 'Sam' and truncates 'Christopher'. The gate must
        fail it -- the version that ships is the one that breaks for someone."""
        body = "{{first_name}}" + ("x" * 293)   # 293 + 12 = 305 > 300
        k = self.kinds(self.check(body, "channel: linkedin\nlinkedin_form: connect"))
        self.assertIn("length", k)

    def test_dm_gets_the_1900_limit_not_300(self):
        body = "Hey {{first_name}}, " + ("x" * 400)
        self.assertEqual(self.kinds(self.check(body, "channel: linkedin\nlinkedin_form: dm")), [])

    def test_dm_over_1900_is_still_blocked(self):
        body = "Hey {{first_name}}, " + ("x" * 2000)
        self.assertIn("length", self.kinds(self.check(body, "channel: linkedin\nlinkedin_form: dm")))


class KennethsActualMessage(unittest.TestCase):
    """The message from the 2026-08 run: 99 sent, 40 replied, 0 rejections.

    It is content-clean and this pins that, so a later tightening of the rules
    cannot quietly break the one message with measured results behind it.
    """

    PATH = HERE.parent.parent / "areas" / "primerica" / "templates" / "first-touch-linkedin.md"

    def test_only_the_compliance_fields_block_it(self):
        if not self.PATH.exists():
            self.skipTest("template not present")
        _, findings = gate.check(str(self.PATH))
        blocks = [f for f in findings if f["level"] == "BLOCK"]
        # Whether the approval fields are filled in is Kenneth's state on any given
        # day, not an invariant -- they were unset when this was written and he set
        # them on 2026-09-06. What must never drift is that the CONTENT is clean, so
        # pin only that: if anything blocks, it is frontmatter and nothing else.
        self.assertEqual({f["kind"] for f in blocks} - {"frontmatter"}, set(),
                         "a non-frontmatter finding appeared on a message that was clean")

    def test_it_carries_a_personalization_token(self):
        if not self.PATH.exists():
            self.skipTest("template not present")
        _, findings = gate.check(str(self.PATH))
        self.assertNotIn("personalization", [f["kind"] for f in findings])


if __name__ == "__main__":
    unittest.main(verbosity=2)
