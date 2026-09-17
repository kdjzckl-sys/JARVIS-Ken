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

import followups as fu  # noqa: E402


def _schedule(rows, today=None):
    """Run the scheduler against a synthetic ledger, never the real one."""
    import datetime as _dt, json as _json, tempfile, pathlib as _pl
    tmp = _pl.Path(tempfile.gettempdir()) / "outreach-fu-test.jsonl"
    tmp.write_text("\n".join(_json.dumps(r) for r in rows), encoding="utf-8")
    real, fu.OUTCOMES = fu.OUTCOMES, tmp
    try:
        return fu.schedule(today or _dt.date(2026, 9, 17))
    finally:
        fu.OUTCOMES = real


LEX = sc.Lexicon(HERE / "mass.json")
LEVELS = json.loads((HERE / "levels.json").read_text(encoding="utf-8"))
TH = LEVELS["thresholds"]


def one(body, level="analyst", subject="", anchors=None):
    # `anchors or [...]` would turn an EXPLICIT empty list back into the default,
    # which is the difference between "no facts on file" and "one fact on file" --
    # the exact distinction the anchor tests exist to pin. None means unspecified.
    if anchors is None:
        anchors = ["widget"]
    rows = sc.score_batch([{"id": "t", "subject": subject, "body": body,
                            "level": level, "anchors": anchors}],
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



# --- the anchor gate -------------------------------------------------------
#
# Every test below is here because the behaviour it pins was WRONG once and the
# wrongness was invisible in the score. An anchor bug does not make a message
# look bad; it makes a generic message look fine.

def test_no_anchor_is_a_hard_fail_when_we_can_judge():
    """A message with nothing recipient-specific in it IS mass mail -- it would
    still parse with another name at the top. As 25% of a weighted SIGNAL, a
    strong claim bought it back: a draft naming only the industry scored SEND."""
    r = one("The desk decides what gets shown, not the client. Which is it?",
            level="vp", anchors=["Securitized Product"])
    assert r["signal"]["anchor"] is False
    assert r["verdict"] == "REWRITE"


def test_an_unjudgeable_anchor_fails_DIFFERENTLY_from_a_missing_one():
    """The distinction the gate has to keep: "we hold facts about this person and
    none of them are in the message" is a hard fail; "we hold no facts" is a
    score, not a verdict. Failing on unknown would have the gate claim knowledge
    it does not have.

    Note what this also shows. Without an anchor a message forfeits 25 of the 100
    SIGNAL points, so it will usually fail on the score anyway. The distinction is
    about WHY it failed -- and that is the line Kenneth reads in the fix list.
    """
    body = ("Securitized product sales looks like the seat where structuring and "
            "distribution have to agree before anything prints. The hard part is "
            "not explaining a structure, it is knowing which accounts still own it "
            "in a drawdown. Where does that break?")

    unknown = one(body, level="vp", anchors=[])
    assert unknown["signal"]["anchor_judgeable"] is False
    assert "cannot judge" in " ".join(unknown["fixes"])

    judged = one(body, level="vp", anchors=["Municipal Derivatives"])
    assert judged["signal"]["anchor_judgeable"] is True
    assert "(hard fail)" in " ".join(judged["fixes"])
    assert judged["verdict"] == "REWRITE"

    hit = one(body, level="vp", anchors=["Securitized product sales"])
    assert hit["signal"]["anchor"] is True


def test_a_two_letter_title_is_never_an_anchor():
    """The live bug: the role "ED" matched inside the word "priced", so a message
    with no retrieved fact in it passed the anchor gate on a two-letter rank."""
    assert not sc._anchor_in("ED", "the client can see where it priced")
    assert not sc._anchor_in("MD", "we modelled it")


def test_an_anchor_must_match_on_a_word_boundary():
    assert sc._anchor_in("Securitized", "securitized product sales")
    assert not sc._anchor_in("Equities", "equitiesaurus")


def test_industry_words_are_not_anchors_inside_their_own_lane():
    """Scored against the whole 254-contact book, "Sales" and "Trading" came out
    at 5-6% -- rare, because half the book never uses the words. Inside the
    s-and-t lane they are the water everyone swims in, and an anchor test that
    accepts them accepts "I'm interested in Sales & Trading" as research."""
    a = [x.lower() for x in sc.anchors_for("jody-parker")]
    assert "sales" not in a and "trading" not in a
    assert "securitized" in a


def test_the_desk_phrase_survives_even_though_its_words_do_not():
    """A multi-word desk name is specific even when each word is generic."""
    a = sc.anchors_for("jody-parker")
    assert any(" " in x for x in a)


# --- the follow-up cadence -------------------------------------------------

def test_the_cadence_never_lands_on_a_weekend():
    """+5 and +10 BUSINESS days. A calendar-day cadence puts the first follow-up
    on a Saturday roughly two times in seven, into an inbox that does not exist
    on a Saturday."""
    import datetime as _dt
    for start in (_dt.date(2026, 9, 1) + _dt.timedelta(days=i) for i in range(14)):
        for step in (5, 10):
            assert fu.business_days_after(start, step).weekday() < 5


def test_the_cadence_stops_at_two():
    """The measured series is 4.1% -> 6.6% -> 6.9%, then flat. The stop is the
    useful half: a third follow-up is spend with no measured return."""
    assert fu.CAP == 2
    rows = _schedule([{"id": "x", "sent_at": "2026-08-20", "followups_sent": 2}])
    assert rows[0]["state"] == "closed"
    assert rows[0]["next_step"] is None


def test_a_reply_ends_the_sequence():
    rows = _schedule([{"id": "x", "sent_at": "2026-09-01",
                       "replied_at": "2026-09-03"}])
    assert rows[0]["state"] == "answered"


def test_the_first_follow_up_comes_due_five_business_days_later():
    rows = _schedule([{"id": "x", "sent_at": "2026-09-04"}],
                     today=__import__("datetime").date(2026, 9, 11))
    assert rows[0]["next_step"] == "followup-t1"
    assert rows[0]["due"] == "2026-09-11"
    assert rows[0]["state"] == "due"


def test_a_follow_up_to_an_unrecorded_send_is_refused():
    """A follow-up counted against a send with no denominator would make the
    reply rate look better than it is."""
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fu.record(["nobody-on-file"])
    assert rc == 1
    assert "no send on record" in buf.getvalue() or "empty" in buf.getvalue()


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
