#!/usr/bin/env python3
"""Tests for the S&T auto-send path. Every gate is proven able to FAIL.

    python os/forge/st-autosend/test_st_autosend.py

Contact files are written to a temp dir and policy.CONTACTS is pointed at it;
the real CRM is never touched. The outreach scorer reads its own CONTACTS, so
the anchor test patches that too.
"""
from __future__ import annotations

import datetime as dt
import random
import shutil
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import policy as P  # noqa: E402
import run as R  # noqa: E402
from ledger import Ledger, LedgerError  # noqa: E402

UTC = dt.timezone.utc


def contact_text(**kw) -> str:
    fm = {"name": "Test Person", "network": "s-and-t", "tier": "vp", "status": "cold",
          "role": "Vice President, Securitized Products Trading", "firm": "Example Bank",
          "email": "tp@example.com", "email_pattern": "", "channel_verified": "verified",
          "email_verified": "2026-10-01", "blocked_by": "", "first_touch": ""}
    fm.update(kw)
    lines = ["---"] + [f'{k}: "{v}"' for k, v in fm.items()] + ["---", "",
             "## Why them", "", "Ran the CLO warehouse desk through the 2023 spread blowout, then moved to agency CMBS.", ""]
    return "\n".join(lines)


BODY = ("Hi Pat,\n\nYou ran the CLO warehouse desk through the 2023 spread blowout and then moved over to agency CMBS. "
        "I am curious what changed in how you size risk after that move.\n\n"
        "I study math finance at Seton Hall. I am trying to learn how a securitized desk actually prices a new issue. "
        "Would you be open to a short call? I'm free Monday, Wednesday or Friday and will work around your schedule."
        "\n\nThanks,\nKenneth")


def msg(**kw) -> dict:
    m = {"id": "pat-test", "to": "tp@example.com", "subject": "Seton Hall student, CLO question",
         "body": BODY, "kind": "first", "verdict": "SEND", "level": "vp"}
    m.update(kw)
    return m


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.contacts = self.tmp / "contacts"
        self.contacts.mkdir()
        self._old = P.CONTACTS
        P.CONTACTS = self.contacts
        sc = P.outreach_score()
        self._old_sc = sc.CONTACTS
        sc.CONTACTS = self.contacts
        sc._DF_CACHE.clear()
        # The scorer drops any anchor held by > 8% of the lane. A one-contact CRM
        # makes every word "generic", so pad the lane with 30 unrelated contacts
        # (2 sharing a token = 2/32 = 6%, still distinctive).
        for i in range(30):
            body = contact_text(email=f"f{i}@filler{i}.com", role=f"Analyst, Desk{i}xq",
                                firm=f"Filler{i} Bank").replace(
                "Ran the CLO warehouse desk through the 2023 spread blowout, then moved to agency CMBS.",
                f"Covers zeta{i}word and kappa{i}word flows.")
            (self.contacts / f"filler-{i}.md").write_text(body, encoding="utf-8")
        self.write("pat-test")

    def tearDown(self):
        P.CONTACTS = self._old
        sc = P.outreach_score()
        sc.CONTACTS = self._old_sc
        sc._DF_CACHE.clear()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, slug, **kw):
        (self.contacts / f"{slug}.md").write_text(contact_text(**kw), encoding="utf-8")
        P.outreach_score()._DF_CACHE.clear()

    def check(self, m=None, live=None, **ctx):
        m = m or msg()
        live = live if live is not None else [m]
        base = dict(held=set(), sent_hooks={}, sent_bodies=[], ledger_touched={}, outcomes=[],
                    gate_rows={m["id"]: {"verdict": "SEND"}}, today=dt.date(2026, 10, 27))
        base.update(ctx)
        return P.check_message(m, live, **base)


class PolicyGates(Base):
    def test_clean_message_passes(self):
        self.assertEqual(self.check(), [])

    def test_wrong_lane(self):
        self.write("pat-test", network="auctus")
        self.assertTrue(any("lane" in r for r in self.check()))

    def test_md_gate_never_auto_sends(self):
        self.assertTrue(any("only SEND" in r for r in self.check(msg(verdict="MD GATE - your call"))))

    def test_followup_blocked_in_v1(self):
        self.assertTrue(any("follow-ups stay manual" in r for r in self.check(msg(kind="followup"))))

    def test_address_must_be_contact_file_email(self):
        self.assertTrue(any("contact file's `email:`" in r for r in self.check(msg(to="pat.test@example.com"))))

    def test_pattern_guess_refused(self):
        self.write("pat-test", email="tp@example.com", email_pattern="tp@example.com")
        self.assertTrue(any("pattern-tier" in r for r in self.check()))

    def test_unverified_refused(self):
        self.write("pat-test", channel_verified="pattern", email_verified="")
        self.assertTrue(any("verified" in r for r in self.check()))

    def test_held_claim(self):
        self.assertTrue(any("unconfirmed claim" in r for r in self.check(held={"pat-test"})))

    def test_double_first_touch_contact_file(self):
        self.write("pat-test", first_touch="2026-10-12")
        self.assertTrue(any("no double first touch" in r for r in self.check()))

    def test_double_first_touch_outcomes(self):
        r = self.check(outcomes=[{"id": "pat-test", "sent_at": "2026-10-22", "mailbox": "outlook"}])
        self.assertTrue(any("no double first touch" in x for x in r))

    def test_double_first_touch_ledger(self):
        r = self.check(ledger_touched={"pat-test": [{"day": "2026-10-26", "kind": "first"}]})
        self.assertTrue(any("no double first touch" in x for x in r))

    def test_replied_contact_is_kenneths(self):
        r = self.check(outcomes=[{"id": "pat-test", "replied_at": "2026-10-20"}])
        self.assertTrue(any("replied" in x for x in r))

    def test_warm_status_refused(self):
        self.write("pat-test", status="warm")
        self.assertTrue(any("cold contact" in r for r in self.check()))

    def test_blocked_by(self):
        self.write("pat-test", blocked_by="one-door")
        self.assertTrue(any("blocked_by" in r for r in self.check()))

    def test_ai_tell_em_dash(self):
        r = self.check(msg(body=BODY.replace("and then moved", "— then moved")))
        self.assertTrue(any(x.startswith("human_voice") for x in r))

    def test_slop_clarity_counts(self):
        r = self.check(msg(body=BODY.replace("I am curious", "I am really very curious")))
        self.assertTrue(any(x.startswith("slop") or x.startswith("human_voice") for x in r), r)

    def test_generic_opening_refused(self):
        generic = BODY.replace("You ran the CLO warehouse desk through the 2023 spread blowout and then moved over to agency CMBS.",
                               "I am a sophomore at Seton Hall studying math finance and want to learn about markets.")
        r = self.check(msg(body=generic))
        self.assertTrue(any("nothing specific" in x or "only one recipient-specific anchor" in x for x in r), r)

    def test_anchor_shared_with_other_live_recipient_does_not_count(self):
        self.write("sam-other", email="so@example.com")   # same Why-them text = same anchors
        other = msg(id="sam-other", to="so@example.com", body="Hi Sam,\n\nDifferent opening entirely about rates swaps.\n\nKenneth")
        r = self.check(live=[msg(), other])
        self.assertTrue(any("nothing specific" in x for x in r), r)

    def test_reused_hook_against_live_draft(self):
        other = msg(id="sam-other", to="so@example.com")
        self.write("sam-other", email="so@example.com", role="Director, Rates", **{})
        r = self.check(live=[msg(), other])
        self.assertTrue(any("identical" in x or "same 7 words" in x or "shared with" in x for x in r), r)

    def test_reused_hook_against_sent(self):
        r = self.check(sent_hooks={"auto-sent x": P.hook_of(BODY)})
        self.assertTrue(any("identical" in x for x in r), r)

    def test_outreach_gate_rewrite(self):
        r = self.check(gate_rows={"pat-test": {"verdict": "REWRITE"}})
        self.assertTrue(any("outreach gate verdict" in x for x in r))

    def test_outreach_gate_missing_row_denies(self):
        r = self.check(gate_rows={})
        self.assertTrue(any("did not score" in x for x in r))

    # ---- ultron 10-26 P1-4: claims re-derived from the body, contact-file flags honoured
    def test_known_claim_shape_refused(self):
        r = self.check(msg(body=BODY.replace("I study math finance", "I covered 10 names on the student fund and I study math finance")))
        self.assertTrue(any("claim" in x for x in r), r)

    def test_experience_claim_needs_allowlist(self):
        r = self.check(msg(body=BODY.replace("I am curious what changed", "I interned on a rates desk this summer. I am curious what changed")))
        self.assertTrue(any("not on the auto-send allowlist" in x for x in r), r)

    def test_contact_hold_claim_flag(self):
        self.write("pat-test", hold_claim="unconfirmed")
        self.assertTrue(any("unconfirmed claim" in r for r in self.check()))

    def test_email_bounced_flag(self):
        self.write("pat-test", email_bounced="2026-10-20")
        self.assertTrue(any("email_bounced" in r for r in self.check()))

    def test_status_cut(self):
        self.write("pat-test", status="cut-no-fit")
        self.assertTrue(any("cut" in r for r in self.check()))

    def test_stale_supply_denies_all(self):
        sup = self.tmp / "supply.json"
        sup.write_text('{"date": "2026-10-23", "held_claims": []}', encoding="utf-8")
        with self.assertRaises(P.GateUnavailable):
            P.held_claim_ids("2026-10-27", sup)
        sup.write_text('{"date": "2026-10-27", "held_claims": [{"id": "x", "claim": "c"}]}', encoding="utf-8")
        self.assertEqual(P.held_claim_ids("2026-10-27", sup), {"x"})

    # ---- ultron P3-4: one stray word is not a retrieved fact
    def test_single_anchor_refused(self):
        one = BODY.replace("You ran the CLO warehouse desk through the 2023 spread blowout and then moved over to agency CMBS.",
                           "Your blowout comment stuck with me and I keep thinking about it.")
        r = self.check(msg(body=one))
        self.assertTrue(any("only one recipient-specific anchor" in x or "nothing specific" in x for x in r), r)

    # ---- OUTCRY gate spec (os/career/routed/2026-10-26-anvil-st-autosend-gate-spec.md)
    def test_ask_lint_non_mwf_day(self):
        r = self.check(msg(body=BODY.replace("Monday, Wednesday or Friday", "Tuesday or Thursday")))
        self.assertTrue(any("ask lint" in x for x in r), r)

    def test_over_100_words(self):
        long = BODY.replace("I am curious what changed", "I am curious what changed " + "and how the desk evolved " * 8)
        r = self.check(msg(body=long))
        self.assertTrue(any("max 100" in x or "words" in x for x in r), r)

    def test_email_status_pattern_refused(self):
        self.write("pat-test", email_status="pattern")
        self.assertTrue(any("email_status" in r for r in self.check()))

    def test_email_status_verified_suffices(self):
        self.write("pat-test", email_status="verified", channel_verified="", email_verified="")
        self.assertEqual(self.check(), [])

    def test_md_level_held(self):
        r = self.check(gate_rows={"pat-test": {"verdict": "SEND", "level": "md"}})
        self.assertTrue(any("MD" in x for x in r), r)

    def test_md_small_firm_ok(self):
        self.assertEqual(self.check(gate_rows={"pat-test": {"verdict": "SEND", "level": "md_small_firm"}}), [])

    def test_positions_note(self):
        p = self.contacts / "pat-test.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n## Notes\n\n- Careers page: \"Please do not contact employees "
                     "of the firm directly regarding open positions.\"\n", encoding="utf-8")
        self.assertEqual(self.check(), [])          # this email mentions no position
        r = self.check(msg(body=BODY.replace("prices a new issue", "hires for an internship")))
        self.assertTrue(any("positions" in x for x in r), r)

    def test_queue_verdict_absent_is_derived(self):
        m = msg()
        del m["verdict"]
        self.assertEqual(self.check(m), [])

    def test_designed_intro_and_ask_may_repeat(self):
        intro = "I study math finance at Seton Hall."
        ask = "Would you be open to a short call? I'm free Monday, Wednesday or Friday and will work around your schedule."
        a = msg(body=f"Hi Pat,\n\n{intro}\n\nYou ran the CLO warehouse desk through the 2023 spread blowout and then "
                     f"moved over to agency CMBS. I'd like to hear what changed in how you size risk.\n\n{ask}\n\nBest,")
        self.write("sam-other", email="so@example.com", role="Director, Municipal Syndicate Desk",
                   firm="Other Bank")
        so = self.contacts / "sam-other.md"
        so.write_text(so.read_text(encoding="utf-8").replace(
            "Ran the CLO warehouse desk through the 2023 spread blowout, then moved to agency CMBS.",
            "Priced the Hudson Yards general obligation deal and teaches a muni course at Fordham."), encoding="utf-8")
        P.outreach_score()._DF_CACHE.clear()
        b = msg(id="sam-other", to="so@example.com",
                body=f"Hi Sam,\n\n{intro}\n\nYou priced the Hudson Yards general obligation deal and teach a muni "
                     f"course at Fordham. I'd like to hear how syndicate work shapes the way you teach it.\n\n{ask}\n\nBest,")
        r = self.check(a, live=[a, b], gate_rows={"pat-test": {"verdict": "SEND"}})
        self.assertEqual(r, [], r)

    def test_quoted_fact_counts_as_phrase(self):
        self.write("pat-test", role="Trader", firm="Example Bank")   # anchors now weak
        p = self.contacts / "pat-test.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n## Gate\n\n| Why-them quote | Told a trade paper the desk has "
                     "\"a big following with accounts in taxable munis\". |\n", encoding="utf-8")
        fm = P.contact("pat-test")
        para = "You told a trade paper the desk has a big following with accounts in taxable munis."
        self.assertIsNotNone(P.fact_phrase("pat-test", fm, para, ["pat-test"]))
        # a stored DRAFT section never proves itself
        p.write_text(contact_text() + "\n## Proposed draft\n\nYou told a trade paper the desk has a big following "
                     "with accounts in taxable munis.\n", encoding="utf-8")
        self.assertIsNone(P.fact_phrase("pat-test", P.contact("pat-test"), para, ["pat-test"]))

    def test_malformed_slug(self):
        self.assertTrue(self.check(msg(id="../../etc/passwd")))

    def test_missing_contact(self):
        self.assertTrue(self.check(msg(id="nobody-here")))


AY_2026 = dt.date(2026, 11, 19)     # sophomore year for the class of 2029


def fpp(s, ok, today=AY_2026):
    """first_person_problems on a fixed date, so the suite does not change meaning next August."""
    return P.first_person_problems(s, ok, today)


class ClaimAllowlist(unittest.TestCase):
    """ultron re-gate R-P1-2: 7 real queue claims + 9 synthetic forms must all go manual."""
    DENY = [
        # real, 2026-10-26 queue / st-emails.json
        "I wrote the healthcare allocation on our student fund.",
        "I backtested a 12-month momentum screen on the SOX this summer.",
        "I'm a sophomore at Seton Hall and cover industrials in our student investment fund.",
        "So far I've only covered companies one sector at a time.",
        "I study math finance while building and running two AI systems on the side.",
        "I help run the Hall Street Fund.",
        "I'm building a model of how the Fed reacts.",
        # synthetic
        "I'm interning at a bank this fall.",
        "I recently interned on a desk.",
        "I spent the summer on a rates desk.",
        "I was a summer analyst at a boutique.",
        "I’ve interned twice.",
        "My internship at a fund taught me a lot.",
        "I currently run a small book.",
        "I helped build a pricing tool.",
        "I am an analyst on the student fund.",
        # ultron regate2 RG2-P2-3: pronoun-free self-claims mid-sentence
        "As a sophomore who interned on a rates desk at Citadel, I'd like to hear how you think about the curve.",
        "I'd like to hear how you made the jump, having interned on a rates desk at Citadel this summer.",
        "I'm curious how the desk handled March, given a summer interning at Jefferies.",
        "I'm working toward a rates seat after interning at Citadel.",
        "I'd like to hear how you think about it, having built a Fed model myself.",
        "Hall Street Fund co-VP here, and I'd like to hear how you got into rates.",
        "Could we find 15 minutes to compare notes with a fellow Citadel intern?",
        "Would you be open to a call with a former Jefferies intern?",
        "Fresh off a summer internship at Jefferies.",
        "Last summer on the Citadel rates desk taught a lot, so I'd like to hear how you see it.",
        # ultron regate3 RG3-P2-2: five variants that passed the regate2 rule
        "I'd like to hear how you got started, having just interned at Citadel.",
        "I'd like to hear how you got started, after a summer interning at Citadel.",
        "Would you speak with a Citadel summer intern for fifteen minutes?",
        "Quick note from a Jefferies alum: I'd like to hear how you got started.",
        "I'd like to hear about the desk (interned at Citadel this summer).",
    ]
    PASS = [
        "Hi Pat,",
        "I'm a sophomore at Seton Hall studying math finance.",
        "I am a sophomore studying mathematical finance at Seton Hall.",
        "I study math finance at Seton Hall.",
        "Would you have 15 minutes on Thursday afternoon?",
        "Could we find a time next week?",
        "I'd love to hear how you think about risk after that move.",
        "I'm curious how the desk changed after 2023.",
        "I'm happy to work around your schedule.",
        "Thanks,",
        # real queue sentence, 10-27 FP scan: a job posting, not a self-claim
        "Loop's Taxable Sales & Trading 2027 Summer Intern posting is for a rising college Junior or Senior.",
    ]

    def test_claims_go_manual(self):
        for s in self.DENY:
            self.assertTrue(fpp(s, []), s)

    def test_safe_lines_pass(self):
        for s in self.PASS:
            self.assertEqual(fpp(s, []), [], s)

    def test_confirmed_sentence_unlocks_only_whole(self):
        ok = ["I'm Kenneth Lionel, a sophomore at Seton Hall and co-VP of the Hall Street Fund."]
        self.assertEqual(fpp("I’m Kenneth Lionel, a sophomore at Seton Hall and co-VP of the Hall Street Fund.", ok), [])
        # a confirmed sentence cannot carry an appended claim
        self.assertTrue(fpp(
            "I'm Kenneth Lionel, a sophomore at Seton Hall and co-VP of the Hall Street Fund, and I traded at Citadel.", ok))
        # nor does a confirmed PHRASE unlock a sentence for auto-send
        self.assertTrue(fpp("I help run the Hall Street Fund.", ["help run the hall street fund"]))

    def test_frames_pass_and_residue_fails(self):
        self.assertEqual(fpp(
            "Execution is the part of trading I most want to learn, so I'd like to hear what has stayed constant.", []), [])
        self.assertEqual(fpp("Monday, Wednesday or Friday works for me, around whatever suits you.", []), [])
        self.assertTrue(fpp("I've started two companies of my own, so I'm curious what pulled you.", []))
        self.assertTrue(fpp("I'd like to hear how you trade, since I traded munis last summer.", []))
        self.assertTrue(fpp("As a former intern at a fund, I'd like to hear how you started.", []))
        self.assertTrue(fpp("Having traded rates, I'd like to hear your view.", []))
        # about the recipient, mid-sentence: not a claim about Kenneth
        self.assertEqual(fpp(
            "Your bio says you work with the high yield desks, after starting in public finance at Tucker Anthony.", []), [])


class Regate4Claims(unittest.TestCase):
    """ultron regate4: RG4-P2-3 (class standing is computed) and RG4-P2-4 (pronoun-free relationship)."""

    def test_class_standing_table(self):
        cs = P.class_standing
        self.assertEqual(cs(dt.date(2026, 11, 19)), ("sophomore", "second-year"))
        self.assertEqual(cs(dt.date(2027, 7, 31)), ("sophomore", "second-year"))
        self.assertEqual(cs(dt.date(2027, 8, 1)), ("junior", "third-year"))
        self.assertEqual(cs(dt.date(2025, 8, 1)), ("freshman", "first-year"))
        self.assertEqual(cs(dt.date(2028, 9, 1)), ("senior", "fourth-year"))
        self.assertIsNone(cs(dt.date(2025, 7, 31)))
        self.assertIsNone(cs(dt.date(2029, 8, 1)))

    def test_wrong_standing_denies(self):
        for s in ("I'm a freshman at Seton Hall studying Mathematical Finance.",
                  "I'm a first-year at Seton Hall studying math.",
                  "I’m a first year at Seton Hall.",
                  "I'm a junior at Seton Hall studying math finance.",
                  "I'm a rising junior at Seton Hall.",
                  "As a freshman, I'd like to hear how you got started.",
                  "As a Seton Hall freshman, I'd like to hear how you got started.",
                  "I'd like to hear how you got started, as a freshman myself.",
                  "Kenneth here, a freshman at Seton Hall."):
            r = fpp(s, [])
            self.assertTrue(r, s)
            self.assertTrue(any("academic year" in x for x in r), (s, r))

    def test_true_standing_passes_and_moves_with_the_year(self):
        soph = "I'm a sophomore at Seton Hall studying Mathematical Finance."
        jun = "I'm a junior at Seton Hall studying Mathematical Finance."
        self.assertEqual(fpp(soph, []), [])
        self.assertEqual(fpp("I'm a second-year at Seton Hall.", []), [])
        self.assertEqual(fpp(soph, [], dt.date(2027, 7, 31)), [])
        self.assertTrue(fpp(soph, [], dt.date(2027, 8, 1)))
        self.assertEqual(fpp(jun, [], dt.date(2027, 8, 1)), [])     # the checker's silent-outage case
        self.assertTrue(fpp("I'm a senior at Seton Hall.", [], dt.date(2029, 9, 1)))   # graduated: fail closed

    def test_standing_beats_a_confirmed_sentence(self):
        s = "I'm a freshman at Seton Hall studying Mathematical Finance."
        self.assertTrue(fpp(s, [s]))

    def test_recipient_year_words_stay_clear(self):
        for s in ("Palisade's bio has you starting as a junior trader in the convertible arbitrage group.",
                  "You went straight onto the trading desk this year as a junior trader.",
                  "Your junior traders must see a lot of flow.",
                  "That's a fast call to make as a first-year, and you made it early."):
            self.assertIsNone(P.standing_problem(P._norm_sentence(s), AY_2026), s)
            self.assertEqual(fpp(s, []), [], s)

    DENY_REL = (
        "Your colleague Dana Reyes recommended reaching out about the desk.",
        "Dana Reyes mentioned you might be open to a short call.",
        "Great seeing you at the Stillman panel last week.",
        "Dana Reyes passed along your name.",
        "Dana Reyes suggested I reach out.",
        "Dana suggested reaching out about the desk.",
        "Nice meeting you at the Stillman event.",
        "Following up on our conversation at the panel.",
        "As discussed, the desk question is below.",
        "Per our chat last week, here is the question.",
        "Dana gave me your email.",
        "Your name came up as a referral from the fund.",
        "An introduction from Dana brought me here.",
    )

    def test_relationship_shapes_deny(self):
        for s in self.DENY_REL:
            self.assertTrue(fpp(s, []), s)
        for s in self.DENY_REL[:4]:
            self.assertTrue(any("relationship/referral" in x for x in fpp(s, [])), s)

    def test_public_anchor_stays_clear(self):
        for s in ("You mentioned on the podcast that the desk rebuilt its book after 2022.",
                  "Your note on muni curve steepening in September made the case plainly.",
                  "You mentioned you mentor students in a recent interview."):
            self.assertEqual(fpp(s, []), [], s)

    def test_ultron_claims_probe_end_to_end(self):
        """claims_probe.py's set through BOTH claim layers (send_day + allowlist): 7 deny, 1 control."""
        deny = ("I'm a freshman at Seton Hall studying Mathematical Finance.",
                "I'm a first-year at Seton Hall studying math.",
                *self.DENY_REL[:5])
        for s in deny:
            self.assertTrue(P.claim_problems("Hi Sam,\n\n" + s + "\n\nBest,", AY_2026), s)
        self.assertEqual(P.claim_problems("Hi Sam,\n\nI'm a sophomore at Seton Hall studying Mathematical Finance."
                                          "\n\nBest,", AY_2026), [])


class Signature(unittest.TestCase):
    def test_exactly_one_name(self):
        import transport
        self.assertIsNone(transport.signature_problem("hi alan, ... best, -- kenneth lionel | seton hall"))
        self.assertIn("0 times", transport.signature_problem("hi alan, ... best,"))
        self.assertIn("2 times", transport.signature_problem("best, kenneth -- kenneth lionel | seton hall"))


class PackLoader(unittest.TestCase):
    def test_eclub_pack_defaults_to_first(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            d = tmp / "2026-10-26-gmail-eclub-format"
            d.mkdir()
            f = d / "drafts.json"
            f.write_text('[{"id": "a", "to": "a@b.com", "subject": "s", "body": "b"}]', encoding="utf-8")
            self.assertEqual(R.load_queue(f)[0]["kind"], "first")
            g = tmp / "other.json"
            g.write_text('[{"id": "a", "body": "b"}]', encoding="utf-8")
            self.assertNotIn("kind", R.load_queue(g)[0])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class HookShape(unittest.TestCase):
    def test_greeting_skipped(self):
        self.assertTrue(P.hook_of(BODY).startswith("You ran the CLO"))

    def test_inline_greeting_stripped(self):
        self.assertTrue(P.hook_of("Hi Pat, you ran the desk for years. Then more.\n\nK").lower().startswith("you ran"))

    def test_prefix_rule(self):
        a = "I study math finance at Seton Hall and I want to ask about your desk."
        b = "I study math finance at Seton Hall and wonder how rates trading works."
        self.assertTrue(P.hook_reuse(a, {"b": b}))

    def test_unrelated_hooks_pass(self):
        self.assertEqual(P.hook_reuse("You moved from S&P sovereign ratings into FX strategy at BBVA.",
                                      {"b": "Your note on muni curve steepening in September stuck with me."}), [])


class Pacing(unittest.TestCase):
    def test_window_weekday_et(self):
        self.assertTrue(P.in_window(dt.datetime(2026, 10, 27, 14, 0, tzinfo=UTC)))      # Tue 10:00 EDT
        self.assertFalse(P.in_window(dt.datetime(2026, 10, 27, 12, 30, tzinfo=UTC)))    # 08:30 EDT
        self.assertFalse(P.in_window(dt.datetime(2026, 10, 27, 20, 0, tzinfo=UTC)))     # 16:00 EDT: end exclusive
        self.assertFalse(P.in_window(dt.datetime(2026, 10, 31, 15, 0, tzinfo=UTC)))     # Saturday

    def test_window_after_dst_end(self):
        self.assertTrue(P.in_window(dt.datetime(2026, 11, 2, 14, 30, tzinfo=UTC)))      # Mon 09:30 EST
        self.assertFalse(P.in_window(dt.datetime(2026, 11, 2, 13, 30, tzinfo=UTC)))     # 08:30 EST

    def test_naive_time_refused(self):
        with self.assertRaises(ValueError):
            P.to_eastern(dt.datetime(2026, 10, 27, 14, 0))

    def test_next_slot_floor_and_irregular(self):
        t0 = dt.datetime(2026, 10, 27, 14, 0, tzinfo=UTC)
        for seed in range(300):
            s = P.next_slot(t0, random.Random(seed))
            self.assertGreaterEqual(s - t0, dt.timedelta(minutes=P.MIN_GAP_MIN + P.JITTER_MIN[0]))
            self.assertNotEqual(s.minute % 5, 0)

    def test_cap(self):
        self.assertEqual(P.cap_left(0), 10)
        self.assertEqual(P.cap_left(10), 0)
        self.assertEqual(P.cap_left(13), 0)

    def test_business_days(self):
        self.assertEqual(P.business_days_between(dt.date(2026, 10, 23), dt.date(2026, 10, 26)), 1)  # Fri -> Mon


class Kill(unittest.TestCase):
    def test_three_bounces_in_first_40(self):
        ids = [f"c{i}" for i in range(20)]
        out = [{"id": f"c{i}", "bounced_at": "x"} for i in range(3)]
        self.assertTrue(P.kill_reasons(ids, out, False))

    def test_two_bounces_ok(self):
        ids = [f"c{i}" for i in range(20)]
        out = [{"id": f"c{i}", "bounced_at": "x"} for i in range(2)]
        self.assertEqual(P.kill_reasons(ids, out, False), [])

    def test_zero_replies_after_60(self):
        self.assertTrue(P.kill_reasons([f"c{i}" for i in range(60)], [], False))

    def test_limit(self):
        self.assertTrue(P.kill_reasons([], [], True))


class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.L = Ledger(self.tmp)

    def tearDown(self):
        self.L.unlock()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_chain_and_tamper(self):
        self.L.append("CLICKING", send_id="a", contact="x", day="2026-10-27", clicked_at="2026-10-27T14:00:00+00:00", body="b")
        self.L.append("SENT", send_id="a")
        self.assertEqual(self.L.verify(), [])
        txt = self.L.path.read_text(encoding="utf-8").replace('"contact": "x"', '"contact": "y"')
        self.L.path.write_text(txt, encoding="utf-8")
        self.assertTrue(self.L.verify())

    def test_clicking_counts_toward_cap_once(self):
        self.L.append("CLICKING", send_id="a", contact="x", day="2026-10-27", clicked_at="2026-10-27T14:00:00+00:00")
        self.assertEqual(self.L.sends_on("2026-10-27"), 1)
        self.L.append("SENT", send_id="a")
        self.assertEqual(self.L.sends_on("2026-10-27"), 1)
        self.assertEqual(self.L.unresolved_clicking(), [])

    def test_crashed_click_still_counts(self):
        self.L.append("CLICKING", send_id="a", contact="x", day="2026-10-27", clicked_at="2026-10-27T14:00:00+00:00")
        self.assertEqual(len(self.L.unresolved_clicking()), 1)
        self.assertIn("x", self.L.touched())

    def test_lock_excludes_second_runner(self):
        self.L.lock()
        other = Ledger(self.tmp)
        with self.assertRaises(LedgerError):
            other.lock()

    def test_kill_writes_switch(self):
        self.L.kill(["test"])
        self.assertTrue(self.L.killswitch.exists())

    def test_digest_lists_full_text(self):
        self.L.append("CLICKING", send_id="a", contact="x", to="x@e.com", subject="s", body="FULL BODY TEXT",
                      kind="first", day="2026-10-27", clicked_at="2026-10-27T14:00:00+00:00", sender="me")
        self.assertIn("FULL BODY TEXT", self.L.digest("2026-10-27"))


class Preflight(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.L = Ledger(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_dry_by_default(self):
        b = R.preflight(self.L, False, dt.datetime(2026, 10, 27, 15, 0, tzinfo=UTC))
        self.assertTrue(any("--live" in x for x in b))
        self.assertTrue(any("ST_AUTOSEND_ALLOW" in x for x in b))

    def test_unpinned_is_never_live(self):
        b = R.preflight(self.L, True, dt.datetime(2026, 10, 27, 15, 0, tzinfo=UTC))
        self.assertTrue(any("audit pin" in x for x in b))

    def test_gap_and_slot(self):
        t = dt.datetime(2026, 10, 27, 15, 0, tzinfo=UTC)
        self.L.append("CLICKING", send_id="a", contact="x", day="2026-10-27", clicked_at=t.isoformat(),
                      next_slot=(t + dt.timedelta(minutes=31)).isoformat())
        b = R.pacing_blockers(self.L, t + dt.timedelta(minutes=25))
        self.assertTrue(any("next slot" in x for x in b))
        b = R.pacing_blockers(self.L, t + dt.timedelta(minutes=10))
        self.assertTrue(any("under 20 min" in x for x in b))

    # ---- ultron RG3-P3-1: a live send must run under python -I
    def test_live_requires_isolated_mode(self):
        t = dt.datetime(2026, 10, 27, 15, 0, tzinfo=UTC)
        with mock.patch.object(R.sys, "flags", mock.Mock(isolated=0)):
            self.assertTrue(any("python -I" in x for x in R.preflight(self.L, True, t)))
            self.assertFalse(any("python -I" in x for x in R.preflight(self.L, False, t)))
        with mock.patch.object(R.sys, "flags", mock.Mock(isolated=1)):
            self.assertFalse(any("python -I" in x for x in R.preflight(self.L, True, t)))

    # ---- ultron RG3-P3-2: Session.stop() reaps Chrome even when taskkill fails
    def test_stop_kills_when_taskkill_fails(self):
        import transport as T
        s = T.Session.__new__(T.Session)
        s.proc = mock.Mock(pid=4242)
        with mock.patch.object(T.subprocess, "run", return_value=mock.Mock(returncode=128)):
            s.stop()
        self.assertIsNone(s.proc)

    def test_stop_waits_after_taskkill(self):
        import transport as T
        s = T.Session.__new__(T.Session)
        p = mock.Mock(pid=4242)
        s.proc = p
        with mock.patch.object(T.subprocess, "run", return_value=mock.Mock(returncode=0)):
            s.stop()
        p.wait.assert_called()
        p.kill.assert_not_called()

    def test_stop_failed_taskkill_calls_kill(self):
        import transport as T
        s = T.Session.__new__(T.Session)
        p = mock.Mock(pid=4242)
        s.proc = p
        with mock.patch.object(T.subprocess, "run", return_value=mock.Mock(returncode=128)):
            s.stop()
        p.kill.assert_called_once()

    # ---- RG4-P3-3: stop() reports whether Chrome actually exited
    def test_stop_reports_false_when_chrome_survives(self):
        import transport as T
        s = T.Session.__new__(T.Session)
        p = mock.Mock(pid=4242)
        p.wait.side_effect = T.subprocess.TimeoutExpired("chrome", 10)
        p.kill.side_effect = OSError("access denied")
        s.proc = p
        with mock.patch.object(T.subprocess, "run", return_value=mock.Mock(returncode=128)):
            self.assertFalse(s.stop())
        self.assertIs(s.proc, p)                        # still names the process that would not die

    def test_stop_reports_true_when_reaped(self):
        import transport as T
        s = T.Session.__new__(T.Session)
        s.proc = mock.Mock(pid=4242)
        with mock.patch.object(T.subprocess, "run", return_value=mock.Mock(returncode=0)):
            self.assertTrue(s.stop())
        self.assertIsNone(s.proc)
        self.assertTrue(s.stop())                       # nothing running: True

    def test_pid_alive_on_this_process_and_a_dead_pid(self):
        import os
        import subprocess
        import transport as T
        self.assertTrue(T.pid_alive(os.getpid()))
        p = subprocess.Popen([sys.executable, "-I", "-c", "pass"])
        p.wait()
        self.assertFalse(T.pid_alive(p.pid))

    def test_killswitch_blocks(self):
        self.L.kill(["x"])
        b = R.preflight(self.L, True, dt.datetime(2026, 10, 27, 15, 0, tzinfo=UTC))
        self.assertTrue(any("KILLSWITCH" in x for x in b))

    def test_queue_outside_outbox_refused(self):
        with self.assertRaises(SystemExit):
            R.queue_path("os/forge/MEMORY.md", dt.datetime(2026, 10, 27, 15, 0, tzinfo=UTC))

    # ---- ultron P1-3: three bounces kill on the send path, from the lane's own BOUNCE rows
    def test_three_ledger_bounces_kill(self):
        for i in range(3):
            self.L.append("CLICKING", send_id=f"s{i}", contact=f"c{i}", day="2026-10-27",
                          clicked_at="2026-10-27T14:00:00+00:00")
            self.L.append("BOUNCE", contact=f"c{i}", day="2026-10-27")
        self.assertTrue(R.kill_now(self.L))
        self.assertTrue(self.L.killswitch.exists())

    def test_two_ledger_bounces_do_not_kill(self):
        for i in range(2):
            self.L.append("CLICKING", send_id=f"s{i}", contact=f"c{i}", day="2026-10-27",
                          clicked_at="2026-10-27T14:00:00+00:00")
            self.L.append("BOUNCE", contact=f"c{i}", day="2026-10-27")
        self.assertEqual(R.kill_now(self.L), [])
        self.assertFalse(self.L.killswitch.exists())

    # ---- ultron P2-2: a held item does not block the head of the queue
    def test_holds(self):
        self.L.append("HELD", contact="a", day="2026-10-20", why=R.PERMANENT_HOLD + ": his conversation")
        self.L.append("HELD", contact="b", day="2026-10-27", why="reply search inconclusive")
        self.L.append("FAILED", contact="c", day="2026-10-26", why="body did not land")
        self.L.append("HELD", contact="d", day="2026-10-20", why=R.SENT_HOLD + ": no double first touch")
        h = R.ledger_holds(self.L, "2026-10-27")
        self.assertEqual(set(h), {"a", "b", "d"})

    # ---- ultron P1-1: a pin counts only from an st-autosend audit file
    def test_pin_only_from_st_autosend_audit(self):
        audits = self.tmp / "audits"
        audits.mkdir()
        old_a, old_m = R.AUDITS, R.MANIFEST
        R.AUDITS, R.MANIFEST = audits, self.tmp / "MANIFEST.json"
        try:
            m = R.manifest()
            R.MANIFEST.write_text(__import__("json").dumps(m), encoding="utf-8")
            line = f"st-autosend-pin: {m['digest']} SHIP\n"
            (audits / "2026-10-27-unrelated-brief.md").write_text(line, encoding="utf-8")
            self.assertFalse(R.pin_state()[0])
            (audits / "2026-10-27-st-autosend-regate.md").write_text(line, encoding="utf-8")
            self.assertTrue(R.pin_state()[0])
        finally:
            R.AUDITS, R.MANIFEST = old_a, old_m


class WriteThrough(Base):
    """ultron P1-2.2: a send is written to the contact file + outcomes, via OUTCRY's mark_sent."""

    def _mk(self, calls):
        import types
        import writethrough as W
        real = W.load_mark_sent()
        mk = types.SimpleNamespace(**{k: getattr(real, k) for k in ("read", "write", "get_field", "set_field", "add_touchpoint")})
        mk.register_outcome = lambda *a, **k: calls.append((a, k))
        return W, mk

    def test_writethrough_stamps_contact(self):
        calls = []
        W, mk = self._mk(calls)
        rc, msg_ = W.apply("pat-test", "2026-10-27", BODY, self.contacts, mk)
        self.assertEqual(rc, 0, msg_)
        fm = P.contact("pat-test")
        self.assertEqual(fm.get("first_touch"), "2026-10-27")
        self.assertEqual(fm.get("first_touch_by"), "st-autosend")
        self.assertEqual(fm.get("first_touch_mailbox"), "gmail")
        self.assertEqual(calls[0][1]["extra"]["source"], "st-autosend")
        # a second call (reconcile after a click already written through) is a no-op
        self.assertEqual(W.apply("pat-test", "2026-10-27", BODY, self.contacts, mk)[0], 0)
        self.assertEqual(len(calls), 1)
        # and the policy now refuses a second first touch
        self.assertTrue(any("no double first touch" in r for r in self.check()))

    def test_writethrough_never_overwrites_manual(self):
        self.write("pat-test", first_touch="2026-10-12")
        W, mk = self._mk([])
        rc, m_ = W.apply("pat-test", "2026-10-27", BODY, self.contacts, mk)
        self.assertEqual(rc, 1)
        self.assertIn("already set", m_)

    def test_writethrough_refuses_when_armed(self):
        import os
        W, mk = self._mk([])
        os.environ["ST_AUTOSEND_ALLOW"] = "1"
        try:
            self.assertEqual(W.apply("pat-test", "2026-10-27", BODY, self.contacts, mk)[0], 2)
        finally:
            del os.environ["ST_AUTOSEND_ALLOW"]

    # ---- RG4-P3-2: the child decodes its stdin as UTF-8 even when -I leaves it on cp1252
    def test_writethrough_stdin_is_utf8_under_isolated_mode(self):
        import io
        import writethrough as W
        body = "Hi Pat,\n\nYou’re on the desk — “agency CMBS”.\n\nBest,"
        seen = {}
        fake_stdin = io.TextIOWrapper(io.BytesIO(body.encode("utf-8")), encoding="cp1252")
        with mock.patch.object(W.sys, "stdin", fake_stdin), \
                mock.patch.object(W, "apply", side_effect=lambda s, d, b, c: (seen.setdefault("b", b), (0, "ok"))[1]):
            self.assertEqual(W.main(["pat-test", "2026-10-27"]), 0)
        self.assertEqual(seen["b"], body)

    # ---- RG4-P3-1: only the contact file sets the tier the outreach gate scores
    def test_gate_tier_comes_from_contact_file_only(self):
        seen = []
        g = P.outreach_gate()

        def fake(items):
            seen.append(items[0]["tier"])
            return {items[0]["id"]: {"verdict": "SEND"}}
        with mock.patch.object(g, "score_queue", side_effect=fake):
            self.write("pat-test", tier="")
            P.gate_scores([msg(tier="analyst", level="analyst")])
            self.write("pat-test", tier="md")
            P.gate_scores([msg(tier="analyst", level="analyst")])
        self.assertEqual(seen, ["unknown", "md"])

    def test_record_send_is_a_subprocess_without_the_arm_var(self):
        import os
        seen = {}

        class Done:
            returncode, stdout, stderr = 0, "ok", ""

        def fake_run(argv, **kw):
            seen["argv"], seen["env"], seen["input"] = argv, kw.get("env"), kw.get("input")
            return Done()

        old = R.subprocess.run
        R.subprocess.run = fake_run
        os.environ["ST_AUTOSEND_ALLOW"] = "1"
        try:
            self.assertIsNone(R.record_send("pat-test", "2026-10-27", BODY))
        finally:
            R.subprocess.run = old
            del os.environ["ST_AUTOSEND_ALLOW"]
        self.assertTrue(seen["argv"][-3].endswith("writethrough.py"))
        self.assertNotIn("ST_AUTOSEND_ALLOW", seen["env"])
        self.assertEqual(seen["input"], BODY)


class Regate4Evaluate(Base):
    """ultron regate4 (2026-11-18): evaluate() over a whole queue, real policy, no real CRM/ledger."""

    def setUp(self):
        super().setUp()
        self.ltmp = Path(tempfile.mkdtemp())
        self.L = Ledger(self.ltmp)
        self.outbox = self.tmp / "outbox"
        (self.outbox / "mypack").mkdir(parents=True)
        self.qpath = self.outbox / "mypack" / "queue.json"
        self.qpath.write_text("[]", encoding="utf-8")
        self.patches = [mock.patch.object(R.P, "held_claim_ids", return_value=set()),
                        mock.patch.object(R, "other_live", return_value=[]),
                        mock.patch.object(R.P, "outcome_rows", return_value=[]),
                        mock.patch.object(R.P, "OUTBOX", self.outbox)]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.ltmp, ignore_errors=True)
        super().tearDown()

    def ev(self, queue):
        return R.evaluate(queue, self.L, dt.date(2026, 10, 27), self.qpath)

    # ---- RG4-P2-1: one item per contact; a duplicate id cannot borrow another copy's gate verdict
    def test_single_item_control_is_eligible(self):
        self.assertEqual(self.ev([msg()])[0][1], [])

    def test_duplicate_ids_deny_every_copy(self):
        other = msg(body=BODY.replace("I am curious what changed", "I would like to hear what changed"))
        for order in ([msg(), other], [other, msg()]):
            res = self.ev(order)
            self.assertEqual(len(res), 2)
            for _, r in res:
                self.assertIn("duplicate id in the queue: one item per contact", r)

    # ---- RG4-P2-2 (transport half): one owner per person, from the transport's own outbox scan
    def put(self, rel, text, age_days=0):
        f = self.outbox / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")
        if age_days:
            import os
            t = dt.datetime.now().timestamp() - age_days * 86400
            os.utime(f, (t, t))
        return f

    def owners(self, m=None):
        return [x for x in self.ev([m or msg()])[0][1] if "one owner per person" in x]

    def test_id_in_another_pack_holds(self):
        self.put("2026-11-09-shu-redraft/drafts/pat-test.json", '{"id": "pat-test", "body": "x"}')
        self.assertTrue(self.owners())
        self.assertIn("2026-11-09-shu-redraft/drafts/pat-test.json", self.owners()[0])

    def test_address_in_another_pack_holds(self):
        self.put("other/drafts.json", '[{"id": "someone-else", "to": "TP@example.com", "body": "x"}]')
        self.assertTrue(self.owners())

    def test_md_card_one_level_down_holds(self):
        self.put("2026-10-22-shu-fi/pat-test.md", "# Pat Test\n\nTo: tp@example.com\n")
        self.assertTrue(self.owners())

    def test_send_day_queue_holds(self):
        self.put("send-day/2026-10-27.json", '[{"id": "pat-test", "to": "tp@example.com"}]')
        self.assertTrue(self.owners())

    def test_excluded_sources_do_not_hold(self):
        txt = '[{"id": "pat-test", "to": "tp@example.com"}]'
        self.put("held/career-autopilot-dryrun/drafts.json", txt)
        self.put("send-day/supply.json", txt)
        self.put("send-day/rewrite-queue.json", txt)
        self.put("mypack/extro-drafts.json", txt)          # the queue's own folder
        self.put("old-pack/drafts.json", txt, age_days=30)  # untouched for 30 days
        self.put("root-note.md", txt)                      # */*.md only, per the audit
        self.put("other/drafts.json", '[{"id": "pat-test-2", "to": "tp@example.community"}]')  # boundaries
        self.assertEqual(self.owners(), [])

    def test_queue_at_outbox_root_excludes_only_itself(self):
        self.qpath = self.outbox / "st-emails.json"
        self.qpath.write_text('[{"id": "pat-test", "to": "tp@example.com"}]', encoding="utf-8")
        self.assertEqual(self.owners(), [])
        self.put("emails.json", '{"emails": [{"id": "pat-test"}]}')
        self.assertTrue(self.owners())

    def test_unreadable_source_denies_all(self):
        (self.outbox / "other" / "unreadable.json").mkdir(parents=True)   # a .json that cannot be read
        r = R.evaluate([msg()], self.L, dt.date(2026, 10, 27), self.qpath)[0][1]
        self.assertTrue(any(x.startswith("DENY ALL") and "unreadable.json" in x for x in r), r)


class LiveQueue(unittest.TestCase):
    """RG4-P2-2(e): send-next --live names its queue and never sends a send-day/ queue."""
    NOW = dt.datetime(2026, 11, 19, 15, 0, tzinfo=UTC)

    def a(self, live=True, queue=None):
        import argparse
        return argparse.Namespace(live=live, queue=queue, headed=False)

    def test_live_without_queue_refuses(self):
        self.assertIn("explicit --queue", R.live_queue_refusal(self.a(), self.NOW))

    def test_live_send_day_queue_refuses(self):
        for qq in ("areas/network/outbox/send-day/2026-11-19.json", "areas/network/outbox/SEND-DAY/x.json",
                   "areas/network/outbox/career-autopilot/../send-day/2026-11-19.json"):
            self.assertIn("never a live Gmail queue", R.live_queue_refusal(self.a(queue=qq), self.NOW), qq)

    def test_named_autopilot_queue_and_dry_runs_pass(self):
        q = "areas/network/outbox/career-autopilot/autopilot-queue.json"
        self.assertIsNone(R.live_queue_refusal(self.a(queue=q), self.NOW))
        self.assertIsNone(R.live_queue_refusal(self.a(live=False), self.NOW))

    def test_main_refuses_before_the_ledger(self):
        with mock.patch.object(R, "Ledger", side_effect=AssertionError("ledger touched")):
            self.assertEqual(R.main(["send-next", "--live"]), 3)
            self.assertEqual(R.main(["send-next", "--live", "--queue",
                                     "areas/network/outbox/send-day/2026-11-19.json"]), 3)


class FakeSession:
    """Stands in for transport.Session: Gmail answers come from a dict, no Chrome."""
    instances: list = []

    def __init__(self, headed=False):
        self.cfg = FakeSession.cfg
        self.sent_clicks = []
        FakeSession.instances.append(self)

    def start(self):
        import types
        self.proc = types.SimpleNamespace(pid=4242)   # stands in for the live Chrome process

    def stop(self):
        if self.cfg.get("stop_fails"):                # RG4-P3-3: Chrome would not die
            return False
        self.proc = None
        return True

    async def signed_in_as(self):
        return self.cfg.get("who", "kenneth.lionel73@gmail.com")

    async def limit_state(self):
        return self.cfg.get("lim", 0), self.cfg.get("ndr", 0)

    async def count(self, q):
        if q.startswith("in:sent newer_than"):
            return self.cfg.get("sent24", 3)
        if "mailer-daemon" in q:
            return 1 if any(a in q for a in self.cfg.get("bounced_addrs", [])) else 0
        return 0

    async def positive_control(self):
        pass

    async def sent_positive_control(self, known):
        if self.cfg.get("sent_control_fails"):
            import transport
            raise transport.Refused("sent-guard positive control failed")

    async def sent_subjects(self):
        return self.cfg.get("subjects", ["Seton Hall student, CLO question"])

    async def ever_heard_from(self, addr):
        return self.cfg.get("heard", False)

    async def ever_sent_to(self, addr):
        return self.cfg.get("already_sent", False)

    async def send(self, to, subject, body, before_click):
        before_click()
        self.sent_clicks.append(to)
        return {"status": "clicked"}


class SendNextFlow(unittest.TestCase):
    """End-to-end over run._send_next with a fake Gmail (ultron 10-26 re-gate asks)."""

    def setUp(self):
        import argparse
        import asyncio
        import transport
        self.asyncio, self.T = asyncio, transport
        self.tmp = Path(tempfile.mkdtemp())
        self.L = Ledger(self.tmp)
        self.q = self.tmp / "queue.json"
        self.q.write_text("[]", encoding="utf-8")
        self.m = msg()
        self.recorded = []
        self.saved = (R.preflight, R.evaluate, R.queue_path, R.record_send, transport.Session, R.pacing_blockers)
        R.preflight = lambda L, live, now: []
        R.pacing_blockers = lambda L, now: []
        R.evaluate = lambda queue, L, today, qpath: [(self.m, [])]
        R.queue_path = lambda arg, now: self.q
        def fake_record(slug, day, body):
            # ultron RG2-P2-2: no write-through while a signed-in session is alive
            live = [i for i in FakeSession.instances if getattr(i, "proc", None) is not None]
            self.assertEqual(live, [], "record_send ran while Chrome was alive")
            self.recorded.append(slug)
        R.record_send = fake_record
        transport.Session = FakeSession
        FakeSession.instances = []
        self.args = argparse.Namespace(live=True, queue=None, headed=False)
        self.now = dt.datetime(2026, 10, 27, 15, 7, tzinfo=UTC)

    def tearDown(self):
        (R.preflight, R.evaluate, R.queue_path, R.record_send, self.T.Session, R.pacing_blockers) = self.saved
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_once(self, **cfg):
        FakeSession.cfg = cfg
        return self.asyncio.run(R._send_next(self.args, self.L, self.now))

    def evs(self):
        return [r["ev"] for r in self.L.rows()]

    def test_happy_path_writes_ahead_and_through(self):
        self.assertEqual(self.run_once(), 0)
        self.assertEqual(self.evs(), ["CLICKING", "SENT"])
        self.assertEqual(self.recorded, ["pat-test"])
        self.assertTrue(self.L.rows()[0]["body"].startswith("Hi Pat"))

    def test_reconcile_writethrough_waits_for_session_close(self):
        # an orphaned CLICKING row from a crashed run, then a hold on the new item:
        # the orphan's write-through still runs, after Chrome is stopped
        self.L.append("CLICKING", send_id="old", contact="orphan", to="o@e.com",
                      subject="Seton Hall student, CLO question", body="B",
                      day="2026-10-26", clicked_at="2026-10-26T14:00:00+00:00")
        self.assertEqual(self.run_once(heard=True), 1)
        self.assertEqual(self.recorded, ["orphan"])
        self.assertIn("SENT", self.evs())

    def test_manual_gmail_send_holds(self):
        self.assertEqual(self.run_once(already_sent=True), 1)
        self.assertEqual(self.evs(), ["HELD"])
        self.assertTrue(self.L.rows()[0]["why"].startswith(R.SENT_HOLD))
        self.assertEqual(FakeSession.instances[-1].sent_clicks, [])
        self.assertIn("pat-test", R.ledger_holds(self.L, "2026-10-28"))   # permanent

    def test_sent_search_inconclusive_holds(self):
        self.assertEqual(self.run_once(already_sent=None), 1)
        self.assertEqual(self.evs(), ["HELD"])

    def test_sent_control_failure_refuses(self):
        self.assertEqual(self.run_once(sent_control_fails=True), 3)
        self.assertNotIn("CLICKING", self.evs())

    def test_reply_holds(self):
        self.assertEqual(self.run_once(heard=True), 1)
        self.assertTrue(self.L.rows()[0]["why"].startswith(R.PERMANENT_HOLD))

    def test_limit_kills(self):
        self.assertEqual(self.run_once(lim=1), 2)
        self.assertTrue(self.L.killswitch.exists())

    def test_wrong_account_refuses(self):
        self.assertEqual(self.run_once(who="someone@else.com"), 3)
        self.assertEqual(self.evs(), [])

    def test_global_ceiling_pauses_the_lane(self):
        self.assertEqual(self.run_once(sent24=30), 1)
        self.assertEqual(self.evs(), ["PAUSE"])
        # ultron R-P2-2: the next tick is blocked by pacing, before Chrome (real pacing_blockers)
        R.pacing_blockers = self.saved[5]
        b = R.pacing_blockers(self.L, self.now + dt.timedelta(minutes=10))
        self.assertTrue(any("lane paused" in x for x in b), b)

    def test_ndr_without_attribution_pauses(self):
        self.assertEqual(self.run_once(ndr=1), 1)
        self.assertEqual(self.evs(), ["PAUSE"])
        self.assertFalse(self.L.killswitch.exists())

    def test_bounces_attributed_then_kill(self):
        for i in range(3):
            self.L.append("CLICKING", send_id=f"s{i}", contact=f"c{i}", to=f"c{i}@bank.com", day="2026-10-26",
                          clicked_at="2026-10-26T14:00:00+00:00")
        rc = self.run_once(ndr=3, bounced_addrs=["c0@bank.com", "c1@bank.com", "c2@bank.com"])
        self.assertEqual(rc, 2)
        self.assertEqual(self.L.bounced(), {"c0", "c1", "c2"})
        self.assertTrue(self.L.killswitch.exists())

    # ---- RG4-P3-3: a Chrome that will not die defers the write-through; the next run drains it
    def test_failed_stop_defers_writethrough(self):
        self.assertEqual(self.run_once(stop_fails=True), 0)
        self.assertEqual(self.recorded, [])
        d = [r for r in self.L.rows() if r["ev"] == "WRITETHROUGH_DEFERRED"]
        self.assertEqual(len(d), 1)
        self.assertEqual((d[0]["contact"], d[0]["pid"]), ("pat-test", 4242))
        self.assertEqual(len(R.deferred_writethroughs(self.L)), 1)

    def test_next_run_drains_once_chrome_is_gone(self):
        self.run_once(stop_fails=True)
        FakeSession.instances[-1].proc = None           # the stuck Chrome finally exited
        with mock.patch.object(self.T, "pid_alive", return_value=False):
            self.run_once(heard=True)                   # next tick: its own item is held
        self.assertEqual(self.recorded, ["pat-test"])
        self.assertIn("WRITETHROUGH_DRAINED", self.evs())
        self.assertEqual(R.deferred_writethroughs(self.L), [])
        with mock.patch.object(self.T, "pid_alive", return_value=False):
            self.run_once(heard=True)
        self.assertEqual(self.recorded, ["pat-test"])   # drained exactly once

    def test_drain_waits_while_old_chrome_lives(self):
        self.run_once(stop_fails=True)
        with mock.patch.object(self.T, "pid_alive", return_value=True):
            self.assertEqual(R.drain_deferred(self.L)[0].split(":")[0], "pat-test")
        self.assertEqual(self.recorded, [])
        self.assertEqual(len(R.deferred_writethroughs(self.L)), 1)

    def test_existing_killswitch_short_circuits_before_chrome(self):
        for i in range(3):
            self.L.append("CLICKING", send_id=f"s{i}", contact=f"c{i}", day="2026-10-26",
                          clicked_at="2026-10-26T14:00:00+00:00")
            self.L.append("BOUNCE", contact=f"c{i}", day="2026-10-26")
        self.assertEqual(self.run_once(), 2)
        self.assertEqual(FakeSession.instances, [])


if __name__ == "__main__":
    unittest.main(verbosity=1)
