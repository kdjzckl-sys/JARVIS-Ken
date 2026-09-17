#!/usr/bin/env python3
"""Tests for the outreach lab. No network, no model, no fixtures on disk.

    py -3 -m pytest os/career/outreach/test_outreach.py -q
    py -3 os/career/outreach/test_outreach.py          # same, without pytest
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import score as sc  # noqa: E402

LEX = sc.Lexicon(HERE / "mass.json")
LEVELS = json.loads((HERE / "levels.json").read_text(encoding="utf-8"))
TH = LEVELS["thresholds"]


def one(body, level="analyst", subject="", anchors=None):
    rows = sc.score_batch([{"id": "t", "subject": subject, "body": body,
                            "level": level, "anchors": anchors or ["widget"]}],
                          LEX, LEVELS, TH)
    return rows[0]


# --- boilerplate ------------------------------------------------------------

def test_identical_messages_read_as_fully_shared():
    body = ("Sophomore at Seton Hall, Math Finance, sector coverage on our student "
            "fund and two companies I built. Summer 2028 Markets is the target. "
            "Which is it?")
    rows = sc.score_batch(
        [{"id": "a", "body": body, "level": "analyst", "anchors": []},
         {"id": "b", "body": body, "level": "analyst", "anchors": []}],
        LEX, LEVELS, TH)
    assert rows[0]["mass"]["boilerplate_share"] == 100.0
    assert rows[0]["verdict"] == "REWRITE"


def test_distinct_messages_share_nothing():
    rows = sc.score_batch(
        [{"id": "a", "body": "Gamma unwinds cluster into the close. Which is it?",
          "level": "analyst", "anchors": []},
         {"id": "b", "body": "Repo specials drive the basis here. Where does it break?",
          "level": "analyst", "anchors": []}],
        LEX, LEVELS, TH)
    assert rows[0]["mass"]["boilerplate_share"] == 0.0


# --- the negation clause boundary -------------------------------------------

def test_negation_does_not_leak_across_a_clause_boundary():
    """The live bug: "Not asking for a referral - 15 minutes on X" scored as
    having NO ask, because the negation reached across the dash."""
    body = "Not asking for a referral or a resume read — 15 minutes on flow."
    asks = {a["kind"] for a in sc.detect_asks(body)}
    assert "call" in asks
    assert "referral" not in asks


def test_negation_still_suppresses_inside_its_own_clause():
    assert not any(a["kind"] == "referral"
                   for a in sc.detect_asks("I am not asking for a referral."))


# --- the ask generalization -------------------------------------------------

def test_a_question_mark_aimed_at_them_counts_as_an_ask():
    r = one("The book decides what gets shown, not the client. Which is it?")
    assert r["signal"]["ask_cost_min"] <= 2
    assert r["signal"]["level_fit"] == 100.0


# --- level fit --------------------------------------------------------------

def test_md_time_request_fails_however_well_written():
    r = one("Your read on the basis is the one I want. 15 minutes?", level="md")
    assert r["verdict"] == "REWRITE"
    assert any(f.startswith("ASK:") for f in r["fixes"])


def test_md_invitation_passes():
    body = ("The Hall Street Fund is Stillman's student fund; I cover rates. You "
            "built the widget desk. Would you speak to the fund for thirty minutes "
            "this term? If it is not your semester, I will ask again in the spring.")
    r = one(body, level="md")
    assert r["signal"]["level_fit"] == 100.0


def test_recruiter_without_a_program_cannot_be_acted_on():
    r = one("Is there anything open for someone like me? Which is it?",
            level="recruiter")
    assert r["signal"]["missing_requires"]
    assert r["verdict"] == "REWRITE"


# --- the compliance rules ---------------------------------------------------

def test_asking_to_move_off_channel_is_fatal():
    r = one("Happy to text — what is your cell number? Which is it?")
    assert [f["id"] for f in r["signal"]["fatal"]] == ["channel_migration"]
    assert r["verdict"] == "REWRITE"


def test_linkedin_as_the_channel_is_flagged():
    r = one("Connect with me on LinkedIn and we can talk there. Which is it?")
    assert any(f["id"] == "linkedin_primary" for f in r["signal"]["fatal"])


# --- the lexicon ------------------------------------------------------------

def test_every_rule_is_cited_in_the_corpus():
    ev = (HERE / "corpus" / "mass-evidence.md").read_text(encoding="utf-8",
                                                          errors="replace")
    d = json.loads((HERE / "mass.json").read_text(encoding="utf-8"))
    for r in d["rules"]:
        assert r["urls"], r["id"]
        for u in r["urls"]:
            assert u in ev, (r["id"], u)


def test_the_control_phrases_are_not_punished():
    """'Thanks either way' is the one closer in 22 sources that releases the
    recipient. A lexicon that flagged it would push drafts back to the mass."""
    hits = LEX.hits("", "Thanks either way, Kenneth")
    assert not hits


def test_the_two_most_universal_moves_carry_the_most_weight():
    """The corpus names two different champions: the name+school+class-year
    opener is the most universal OPENER (8 of 22 sources), the 15-minute ask is
    the most standardized SENTENCE (7). Weight has to reflect that, or the
    lexicon is scoring someone's taste rather than the corpus."""
    d = json.loads((HERE / "mass.json").read_text(encoding="utf-8"))
    by = {r["id"]: r["sources"] for r in d["rules"]}
    top2 = sorted(by, key=by.get, reverse=True)[:2]
    assert set(top2) == {"self-id-opener", "ask-15-minutes"}


# --- scope ------------------------------------------------------------------

def test_opener_rules_are_scoped_to_the_body_not_the_subject():
    """An \\A-anchored opener rule tested against subject+body would anchor on
    the subject and never fire."""
    hits = [h["id"] for h in LEX.hits("Seton Hall student question",
                                      "My name is Kenneth and I am a sophomore at "
                                      "Seton Hall studying math finance.")]
    assert "self-id-opener" in hits


def _main():
    fns = [(n, f) for n, f in sorted(globals().items())
           if n.startswith("test_") and callable(f)]
    failed = 0
    for n, f in fns:
        try:
            f()
            print("  PASS  %s" % n)
        except AssertionError as exc:
            failed += 1
            print("  FAIL  %s  %s" % (n, exc))
    print("\n%d passed, %d failed" % (len(fns) - failed, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_main())
