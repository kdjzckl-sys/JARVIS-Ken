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

import extract as ex  # noqa: E402

import snapshot as sn  # noqa: E402
import build_mass as bm  # noqa: E402


class _scratch_scores:
    """Point the frozen-score ledger at a temp file for the duration of a test."""

    def __enter__(self):
        import tempfile, pathlib as _pl
        self.p = _pl.Path(tempfile.mkdtemp(prefix="outreach-snap-")) / "scores.jsonl"
        self.real, sn.SCORES = sn.SCORES, self.p
        return self.p

    def __exit__(self, *exc):
        sn.SCORES = self.real
        return False


import gate as gt  # noqa: E402

GOOD = ("Securitized product sales looks like the seat where structuring and "
        "distribution have to agree before anything prints. My read is that the "
        "hard part is not explaining a structure, it is knowing which accounts "
        "still own it in a drawdown, and that is a relationship fact rather than "
        "a modelling one. Where I would expect to be wrong: how much of that read "
        "sits in the sales seat versus the trading book. Math Finance 2029 at "
        "Seton Hall; I cover a sector on our student fund. Where does that break?")

BAD = ("Mr Brown, I am a Math Finance sophomore at Seton Hall, class of 2029, "
       "targeting a Markets seat for Summer 2028. I am writing to you specifically "
       "because residential structured finance is a seat I want to understand. "
       "Background: sector coverage on the Hall Street Fund, an M&A deal-sourcing "
       "internship, and two companies I built. I am not asking for a referral, "
       "just 20 minutes on how you would tell a sophomore to spend the next "
       "18 months. Thank you for your time and consideration.")


def _queue(*entries):
    """Write a synthetic queue file and return its path. Never the real outbox."""
    import json as _json, tempfile, pathlib as _pl
    p = _pl.Path(tempfile.mkdtemp(prefix="outreach-gate-")) / "st-emails.json"
    p.write_text(_json.dumps({"generated": "test", "signature": "K",
                              "emails": list(entries)}), encoding="utf-8")
    return p


class _fixed_anchors:
    """Pin the anchor lookup for a gate test.

    Synthetic ids have no contact file, so the real lookup returns nothing, the
    message forfeits 25 SIGNAL points and even a good draft cannot clear 60.
    Reaching for a real CRM slug instead would couple these tests to whatever
    Kenneth's contact book happens to say this week.
    """

    def __init__(self, anchors):
        self.anchors = anchors

    def __enter__(self):
        self.real = gt.sc.anchors_for
        gt.sc.anchors_for = lambda slug, fm=None, **k: list(self.anchors)
        return self

    def __exit__(self, *exc):
        gt.sc.anchors_for = self.real
        return False


import learn as ln  # noqa: E402


def _learn(outcomes, scores=()):
    """Run the join against synthetic ledgers, never the real ones.

    learn.py is the most load-bearing file in the layer and, until these tests,
    the only one that had never executed against a non-empty ledger -- it has
    always had zero sends to read. A join that crashes or mis-splits on the
    first real batch fails at precisely the moment the layer starts to matter,
    which is the failure this repo has already had once with a ground-truth
    store that sat at 0 bytes while dashboards reported on it.
    """
    import json as _json, tempfile, pathlib as _pl
    d = _pl.Path(tempfile.gettempdir())
    o, s = d / "outreach-learn-o.jsonl", d / "outreach-learn-s.jsonl"
    o.write_text("\n".join(_json.dumps(r) for r in outcomes), encoding="utf-8")
    s.write_text("\n".join(_json.dumps(r) for r in scores), encoding="utf-8")
    ro, rs = ln.OUTCOMES, ln.SCORES
    ln.OUTCOMES, ln.SCORES = o, s
    try:
        return ln.join()
    finally:
        ln.OUTCOMES, ln.SCORES = ro, rs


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



# --- the learning join -----------------------------------------------------

def test_the_join_carries_the_frozen_features_onto_the_outcome():
    rows = _learn(
        [{"id": "a", "sent_at": "2026-09-01", "replied_at": "2026-09-03",
          "tier": "vp", "address_tier": "verified", "template": "vp-t1"}],
        [{"id": "a", "level": "vp", "mass": 10.0, "signal": 84.0,
          "boilerplate_share": 1.0, "ask_kind": ["reply"]}])
    r = rows[0]
    assert r["replied"] is True and r["scored"] is True
    assert r["mass"] == 10.0 and r["signal"] == 84.0


def test_a_send_with_no_frozen_score_is_marked_unscored_not_dropped():
    """A send without features still owns a place in the denominator. Dropping it
    would quietly inflate every rate computed from the scored subset."""
    rows = _learn([{"id": "a", "sent_at": "2026-09-01", "tier": "md"}])
    assert len(rows) == 1
    assert rows[0]["scored"] is False
    assert rows[0]["mass"] is None


def test_the_later_snapshot_wins_when_a_message_was_rewritten():
    rows = _learn(
        [{"id": "a", "sent_at": "2026-09-10", "tier": "vp"}],
        [{"id": "a", "level": "vp", "mass": 46.0, "signal": 66.0},
         {"id": "a", "level": "vp", "mass": 10.0, "signal": 84.0}])
    assert rows[0]["mass"] == 10.0


def test_a_constructed_address_is_kept_separable_from_a_verified_one():
    """The confound that would ruin the first batch: silence from a guessed
    address may be a bounce, so copy conclusions must be drawable from the
    verified subset alone."""
    rows = _learn([
        {"id": "a", "sent_at": "2026-09-01", "address_tier": "pattern", "tier": "md"},
        {"id": "b", "sent_at": "2026-09-01", "address_tier": "verified",
         "replied_at": "2026-09-02", "tier": "vp"}])
    verified = [r for r in rows if r["address_tier"] == "verified"]
    guessed = [r for r in rows if r["address_tier"] == "pattern"]
    assert len(verified) == 1 and len(guessed) == 1
    assert verified[0]["replied"] is True


def test_an_unsent_row_never_enters_the_denominator():
    rows = _learn([{"id": "a", "sent_at": None, "tier": "vp"}])
    assert [r for r in rows if r["sent_at"]] == []


# --- the power arithmetic --------------------------------------------------

def test_a_smaller_lift_needs_a_bigger_sample():
    assert ln.required_n(0.10, 0.05) > ln.required_n(0.10, 0.10) > ln.required_n(0.10, 0.20)


def test_the_power_table_says_this_lane_cannot_run_a_template_ab_test():
    """170 contacts total. Separating a 10-point difference at a 10% baseline
    needs a few hundred sends PER ARM, which is the whole argument for a gate
    plus per-message diagnosis instead of an experiment."""
    assert ln.required_n(0.10, 0.10) > 170


def test_the_band_helper_labels_every_score_including_a_missing_one():
    assert ln.band(None) == "?"
    assert ln.band(5) == "<20" and ln.band(50) == "<60" and ln.band(95) == ">=60"



# --- the gate on the path to the mailbox -----------------------------------

def test_a_clean_queue_passes_and_writes_no_blocked_file():
    q = _queue({"id": "clean-one", "subject": "Which accounts own it in a drawdown",
                "body": GOOD, "tier": "vp"})
    with _fixed_anchors(["Securitized product sales"]):
        res = gt.run(q, dry=False, echo=lambda *a: None)
    assert res["dropped"] == []
    assert not q.with_name("st-emails.blocked.json").exists()


def test_a_failing_message_is_held_back_with_its_reasons():
    q = _queue({"id": "clean-one", "subject": "Which accounts own it in a drawdown",
                "body": GOOD, "tier": "vp"},
               {"id": "mass-one", "subject": "Resi structured finance - Seton Hall '29",
                "body": BAD, "tier": "md"})
    with _fixed_anchors(["Securitized product sales"]):
        res = gt.run(q, dry=False, echo=lambda *a: None)
    assert [e["id"] for e in res["kept"]] == ["clean-one"]
    assert [e["id"] for e in res["dropped"]] == ["mass-one"]

    import json as _json
    payload = _json.loads(q.with_name("st-emails.blocked.json").read_text(encoding="utf-8"))
    row = payload["blocked"][0]
    assert row["id"] == "mass-one" and row["fixes"]
    # the queue itself is rewritten to the cleared subset, and says who did it
    d = _json.loads(q.read_text(encoding="utf-8-sig"))
    assert [e["id"] for e in d["emails"]] == ["clean-one"]
    assert d["gated_by"] == "os/career/outreach"


def test_a_dry_run_changes_nothing_on_disk():
    """Writing the blocked file or rewriting the queue from inside a --dry-run is
    the same defect as a scorer that reports on a file it just altered. This was
    the live bug in the first version."""
    q = _queue({"id": "mass-one", "subject": "Resi structured finance - Seton Hall '29",
                "body": BAD, "tier": "md"})
    before = q.read_bytes()
    res = gt.run(q, dry=True, echo=lambda *a: None)
    assert res["dropped"] and q.read_bytes() == before
    assert not q.with_name("st-emails.blocked.json").exists()


def test_an_unreadable_queue_fails_OPEN():
    """Fail-closed on the messages, fail-open on the tool: a gate that cannot read
    the queue must not be able to stop a send Kenneth has decided to make."""
    said = []
    assert gt.run("no-such-file.json", echo=said.append) is None
    assert "UNGATED" in " ".join(said)


def test_an_empty_queue_is_not_an_error():
    q = _queue()
    assert gt.run(q, echo=lambda *a: None) is None


def test_the_blocked_payload_carries_the_numbers_the_report_shows():
    q = _queue({"id": "mass-one", "subject": "Resi structured finance - Seton Hall '29",
                "body": BAD, "tier": "md"})
    rows = gt.score_queue([{"id": "mass-one", "subject": "x", "body": BAD, "tier": "md"}])
    payload = gt.blocked_payload([{"id": "mass-one"}], rows)["blocked"][0]
    for k in ("mass", "signal", "boilerplate_share", "level", "fixes"):
        assert k in payload



# --- the freeze seam -------------------------------------------------------

def test_a_rewritten_message_gets_a_NEW_snapshot():
    """The live bug, found by rewriting two drafts after freezing them: ensure()
    deduped on the contact id alone, so the rewrite kept the OLD features and a
    reply to the new copy would have been credited to the draft it replaced.
    Dedupe is on (id, body hash)."""
    import json as _json
    with _scratch_scores() as p:
        first = sn.ensure_body("someone", "vp", "First body. Where does it break?")
        again = sn.ensure_body("someone", "vp", "First body. Where does it break?")
        second = sn.ensure_body("someone", "vp", "Rewritten body. Which is it?")
    assert first is not None
    assert again is None, "the identical body must not be frozen twice"
    assert second is not None, "a rewritten body must get its own row"
    assert first["body_sha"] != second["body_sha"]


def test_a_frozen_row_carries_the_features_learn_joins_on():
    with _scratch_scores():
        row = sn.ensure_body("someone", "vp", "A claim about the desk. Which is it?")
    for k in ("id", "level", "mass", "signal", "verdict", "body_sha", "words"):
        assert k in row, k


def test_a_solo_snapshot_records_boilerplate_as_unknown_not_zero():
    """With no cohort there is nothing to share 5-grams with, so a 0% would be a
    flattering artefact of the batch size rather than a measurement."""
    with _scratch_scores():
        row = sn.ensure_body("someone", "vp", "A claim about the desk. Which is it?")
    assert row["boilerplate_share"] is None


def test_ensure_never_raises_into_the_caller():
    """mark_sent.py calls this while recording a send. A scoring failure must cost
    one row of learning, never the denominator."""
    real = sn.sc.score_batch
    sn.sc.score_batch = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("boom"))
    try:
        with _scratch_scores():
            assert sn.ensure_body("someone", "vp", "Body. Which is it?") is None
    finally:
        sn.sc.score_batch = real


# --- the citation validator ------------------------------------------------

def test_the_validator_rejects_an_uncited_rule():
    """A validator that never fails is decoration. This is what stops a cliche
    rule being added from memory instead of from the corpus."""
    assert bm.problems_for([{"id": "made-up", "pattern": "widget",
                             "sources": 1, "urls": []}], "corpus text")


def test_the_validator_rejects_a_url_that_is_not_in_the_evidence_file():
    assert bm.problems_for([{"id": "x", "pattern": "widget", "sources": 1,
                             "urls": ["https://example.com/not-read"]}],
                           "corpus text with other urls")


def test_the_validator_rejects_a_rule_that_flags_a_control_phrase():
    """'Thanks either way' is the one closer in 22 sources that releases the
    recipient. A lexicon punishing it would push every draft back to the mass."""
    assert bm.problems_for([{"id": "x", "pattern": "thanks either way",
                             "sources": 1, "urls": ["https://u"]}],
                           "https://u")


def test_the_live_lexicon_passes_its_own_validator():
    import json as _json
    d = _json.loads((HERE / "mass.json").read_text(encoding="utf-8"))
    ev = (HERE / "corpus" / "mass-evidence.md").read_text(encoding="utf-8",
                                                          errors="replace")
    assert bm.problems_for(d["rules"], ev) == []



# --- body extraction -------------------------------------------------------
#
# These exist because the first backlog audit reported that 69 of 88 drafts
# failed on length and 69 on the ask. Both numbers were artefacts: only 15 of
# 110 drafts use the fenced convention, and the crude extractor threw away the
# blockquoted email and scored the surrounding provenance prose. A score over
# the wrong text is worse than no score, because it looks like a measurement.

def test_a_fenced_draft_is_read_from_the_fence():
    body, shape = ex.body_of("christine-milano")
    assert shape == "fenced"
    assert "Career Center" in body


def test_a_blockquoted_draft_is_read_from_the_quote():
    body, shape = ex.body_of("aidan-kelly")
    assert shape == "blockquote"
    assert "Buccino" in body or "panel" in body


def test_the_longest_quote_run_wins_not_the_first():
    """These sections open with short quoted fragments of EVIDENCE before the
    draft itself. Taking the first run would score a citation."""
    section = ("> a short quoted fact\n\nsome prose\n\n"
               "> the actual email body which is much longer than the fragment\n"
               "> and continues onto a second line with the question in it\n")
    assert "actual email body" in ex._blockquote(section)


def test_the_subject_line_and_signature_are_not_body():
    section = ("> **Subject:** Something\n>\n> The claim about the desk. "
               "Which is it? This body is long enough to clear the floor and "
               "then some, so the word count is real.\n>\n> Kenneth Lionel\n"
               "> B.S. Mathematical Finance '29\n")
    b = ex._blockquote(section)
    b = ex.SUBJECT_LINE.sub("", b)
    b = ex.SIG.sub("", b).strip()
    assert "Subject" not in b and "Mathematical Finance" not in b
    assert "Which is it?" in b


def test_a_draft_too_short_to_be_an_email_is_refused():
    assert ex.body_of("no-such-contact-at-all") == ("", "none")


# --- tier aliases ----------------------------------------------------------

def test_an_ed_or_director_tier_scores_as_the_vp_seat():
    """levels.json labels that seat "VP / ED". An unmapped tier fell through to
    score.py's hard-coded band and an empty allowed_asks -- wrong, and silent."""
    r = one("A claim about their desk. Where does it break?", level="director")
    assert r["level"] == "vp" and r["level_raw"] == "director"
    assert r["signal"]["word_band"] == LEVELS["levels"]["vp"]["word_band"]


def test_an_unknown_tier_still_lands_on_a_declared_level():
    r = one("A claim about their desk. Where does it break?", level="")
    assert r["signal"]["word_band"] == LEVELS["levels"]["unknown"]["word_band"]


def test_there_is_no_word_floor_worth_failing_on():
    """The floors fired on 64 of 95 real drafts. The measured prior says reply
    rate falls monotonically with length, so there is no evidence for a floor at
    all, and "the ask is missing" is now detected directly."""
    for lid, lv in LEVELS["levels"].items():
        assert lv["word_band"][0] <= 25, lid


# ------------------------------------------------------------- two mailboxes
# The SHU Outlook backup (routed brief 2026-10-05). The decisions live in
# mailroute.py; st_line / mail_sync are exercised with every browser call stubbed.

import mailroute as mb  # noqa: E402

REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "bin" / "network"))


def _raises(fn, exc=mb.LaneRefused):
    try:
        fn()
    except exc:
        return True
    return False


def test_the_shu_mailbox_refuses_every_lane_but_st():
    mb.assert_lane("outlook", "s-and-t")
    for lane in ("auctus", "", "personal", "S&T", None):
        assert _raises(lambda lane=lane: mb.assert_lane("outlook", lane)), lane
    mb.assert_lane("gmail", "auctus")               # gmail is unchanged
    assert _raises(lambda: mb.assert_lane("yahoo", "s-and-t"))


def test_one_stray_auctus_contact_refuses_the_whole_outlook_batch():
    lanes = {"a": "s-and-t", "b": "auctus", "c": "s-and-t"}
    items = [{"id": k} for k in lanes]
    assert _raises(lambda: mb.assert_queue_lane("outlook", items, lanes.get))
    assert _raises(lambda: mb.assert_queue_lane("outlook", [{"id": "ghost"}], lambda _: ""))
    mb.assert_queue_lane("outlook", [{"id": "a"}, {"id": "c"}], lanes.get)


def test_a_guessed_address_never_reaches_the_shu_mailbox():
    keep, drop = mb.verified_only([{"id": "v", "email_status": "verified"},
                                   {"id": "p", "email_status": "pattern"},
                                   {"id": "n"}])
    assert [e["id"] for e in keep] == ["v"] and drop == ["p", "n"]


def test_a_sending_limit_HALTS_and_never_fails_over():
    banner = "You have reached a limit for sending mail. You may not be able to send"
    ok_title = "Inbox - kenneth.lionel73@gmail.com - Gmail"
    assert mb.preflight({"cdp": True, "title": ok_title, "text": banner})[0] == mb.HALT
    # Limit beats a login fault: a throttled account mid-login still halts.
    assert mb.preflight({"cdp": True, "title": "Sign in", "text": banner})[0] == mb.HALT
    rows = [{"id": "x", "ok": False, "error": "Sending limit exceeded"}]
    assert mb.message_failures(rows, ["x"], 1) == {}
    assert mb.run_hit_limit(rows) and mb.run_hit_limit([], "temporarily blocked from sending")


def test_a_transport_fault_fails_over():
    assert mb.preflight(None)[0] == mb.FAILOVER
    assert mb.preflight({"cdp": False})[0] == mb.FAILOVER
    act, why = mb.preflight({"cdp": True, "title": "Inbox - kdjzck.l@gmail.com - Gmail", "text": ""})
    assert act == mb.FAILOVER and "wrong-account" in why
    assert mb.preflight({"cdp": True, "title": "Inbox - kenneth.lionel73@gmail.com", "text": ""})[0] == mb.OK


def test_a_simulated_gmail_failure_fails_over_per_message_with_its_reason():
    rows = [
        {"id": "crash", "ok": False, "error": "ConnectionClosedError()"},
        {"id": "short", "ok": False, "save": "discarded-short-body"},
        {"id": "lag", "ok": True},
        {"id": "lag", "ok": False, "reason": "not present in Drafts folder after run"},
        {"id": "fine", "ok": True},
    ]
    bad = mb.message_failures(rows, ["crash", "short", "lag", "fine"], 0)
    assert set(bad) == {"crash", "short"}, bad      # the reconcile lag retries in Gmail
    assert bad["crash"].startswith("gmail-cdp-error") and bad["short"] == "gmail-compose-discarded-short-body"
    # The drafter died before writing a row: every id in the run fails over.
    assert set(mb.message_failures([], ["a", "b"], 2)) == {"a", "b"}
    # ...but not when something in the run did land.
    assert mb.message_failures([{"id": "a", "ok": True}], ["a", "b"], 1) == {}
    row = mb.failover_row("crash", bad["crash"])
    assert row["from"] == "gmail" and row["to"] == "outlook" and row["reason"] == bad["crash"]


def test_a_draft_in_outlook_is_never_redrafted_in_gmail():
    g = [{"id": "a", "ok": True, "ts": "2026-10-05T09:00:00"}]
    skip = mb.skip_rows_for_gmail({"a", "b"}, g, "2026-10-05T10:00:00")
    assert [r["id"] for r in skip] == ["b"] and skip[0]["ok"] and skip[0]["mailbox"] == "outlook"
    rows = g + skip
    assert mb.landed_ids(rows) == {"a", "b"}           # the Gmail drafter skips b
    assert mb.landed_ids(rows, "gmail") == {"a"}       # but b is not a Gmail draft
    assert mb.drafted_today(rows, "2026-10-05") == 1   # nor counted against Gmail's cap
    keep, elsewhere = mb.exclude_drafted_elsewhere([{"id": "a"}, {"id": "c"}], {"a"})
    assert [e["id"] for e in keep] == ["c"] and elsewhere == ["a"]


def test_the_daily_cap_counts_only_todays_landed_drafts():
    rows = ([{"id": f"t{i}", "ok": True, "ts": f"2026-10-05T0{i % 9}:00:00"} for i in range(15)]
            + [{"id": "y", "ok": True, "ts": "2026-10-04T09:00:00"},
               {"id": "f", "ok": False, "ts": "2026-10-05T09:00:00"},
               {"id": "d", "ok": True, "ts": "2026-10-05T09:00:00",
                "reason": "already present in Drafts folder"}])
    assert mb.drafted_today(rows, "2026-10-05") == 15
    assert mb.cap_remaining(rows, "2026-10-05") == mb.DAILY_CAP - 15
    assert mb.cap_remaining(rows * 2, "2026-10-05", cap=10) == 0


def test_one_banker_emailed_from_both_mailboxes_is_one_first_touch():
    import mail_sync as ms  # noqa: PLC0415
    book = {"jane.doe@bank.com": "jane-doe"}
    gmail_thread = {"th": "g1", "subject": "Rates question", "msgs": [
        {"from": "kenneth.lionel73@gmail.com", "name": "Kenneth", "date": "2026-10-06",
         "to": ["jane.doe@bank.com"], "body": "gmail body"}]}
    export = {"messages": [
        {"id": "o1", "subject": "Rates question", "sender": "kenneth.lionel@student.shu.edu",
         "recipients": ["Jane.Doe@bank.com"], "sentDateTime": "2026-10-05T14:00:00Z",
         "summary": "first 255 chars only"},
        {"id": "o2", "subject": "Re: Rates question", "sender": "jane.doe@bank.com",
         "recipients": ["kenneth.lionel@student.shu.edu"], "receivedDateTime": "2026-10-07T09:00:00Z",
         "body": "Happy to chat"}]}
    g, o = {}, {}
    ms.absorb(gmail_thread, book, g, mailbox="gmail")
    for t in mb.outlook_threads(export):
        ms.absorb(t, book, o, mailbox="outlook")
    merged = mb.merge_hits(g, o)
    assert list(merged) == ["jane-doe"]                # keyed on the SLUG, not the address
    c = merged["jane-doe"]
    first = mb.first_touch(c)
    assert first["mailbox"] == "outlook" and first["date"] == "2026-10-05"
    assert first["body"] == ""                          # a summary is never frozen as the body
    assert mb.double_first_touch(c) == ["gmail", "outlook"]
    assert c["replies"] and c["replies"][0]["mailbox"] == "outlook"
    rep = ms.apply(merged, write=False)                 # report only: nothing written
    assert rep["double"] == [("jane-doe", ["gmail", "outlook"])]
    # No contact file in the test, so it lands in `missing` -- exactly once.
    assert rep["missing"] == ["jane-doe"] and rep["stamped"] == []


def test_the_outlook_alias_upn_counts_as_mine():
    assert mb.all_mine()["lionelke@shu.edu"] == "outlook"
    assert "kenneth.lionel@student.shu.edu" in mb.addresses("outlook")


def test_the_cdp_drafter_has_no_send_path():
    src = (REPO / "bin" / "network" / "mailbox_cdp.py").read_text(encoding="utf-8")
    code = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith("#"))
    assert ".click()" not in code and 'aria-label^="Send' not in code
    assert "Input.dispatchKeyEvent" in code and '"s", "KeyS"' in code   # Ctrl+S = save, only


def _st_line_with_stubs(tmp, gate_result, probe):
    """Import st_line with OUTBOX in a temp dir and every external call recorded."""
    import importlib  # noqa: PLC0415
    import st_line as st  # noqa: PLC0415
    st = importlib.reload(st)
    st.OUTBOX = tmp
    calls = {"gate": 0, "outlook": [], "gmail_drafter": 0}

    def fake_gate(src, dry=False):
        calls["gate"] += 1
        return gate_result
    st.gate_queue = fake_gate
    st.mailbox_cdp.probe_gmail = lambda: probe

    def fake_outlook(src, limit, dry, lane="s-and-t", only=None):
        calls["outlook"].append(only)
        return {"todo": only or ["a"], "unverified": [], "in_gmail": [], "already": [],
                "cap_room": 20, "landed": [], "failed": []}
    st.mailbox_cdp.draft_outlook = fake_outlook

    class _P:
        returncode, stdout, stderr = 0, "", ""

    def fake_run(*a, **k):
        calls["gmail_drafter"] += 1
        return _P()
    st.subprocess.run = fake_run
    st.CDP_SCRIPT = Path(__file__)                      # "exists"
    st._log_failover = lambda rows: calls.setdefault("log", []).extend(rows)
    return st, calls


def _tmp_queue():
    import tempfile  # noqa: PLC0415
    d = Path(tempfile.mkdtemp(prefix="two-mailbox-"))
    (d / "st-emails.json").write_text(json.dumps({"lane": "s-and-t", "emails": [
        {"id": "a", "to": "a@x.com", "subject": "s", "body": "b", "email_status": "verified"}]}),
        encoding="utf-8")
    return d


def test_gate_parity_both_stages_run_the_same_gate_once():
    try:
        import openpyxl  # noqa: F401,PLC0415
    except ImportError:
        print("    (skipped: st_line needs openpyxl -- run under py -3)")
        return
    ok = {"kept": [{"id": "a"}], "dropped": [], "rows": {}}
    good = {"cdp": True, "title": "Inbox - kenneth.lionel73@gmail.com", "text": ""}
    import subprocess as _sp  # noqa: PLC0415
    real_run = _sp.run
    try:
        st, calls = _st_line_with_stubs(_tmp_queue(), ok, good)
        st.stage_outlook(False, 5, reasons={})
        assert calls["gate"] == 1 and len(calls["outlook"]) == 1
        st, calls = _st_line_with_stubs(_tmp_queue(), ok, good)
        st.stage_gmail(False, 5)
        assert calls["gate"] == 1 and calls["gmail_drafter"] == 1 and not calls["outlook"]
        st, calls = _st_line_with_stubs(_tmp_queue(), ok, good)
        st.stage_gmail(False, 5, mailbox="outlook")
        assert calls["gate"] == 1 and len(calls["outlook"]) == 1 and calls["gmail_drafter"] == 0
        # Nothing clears the gate: NEITHER mailbox gets a draft.
        none = {"kept": [], "dropped": [{"id": "a"}], "rows": {}}
        for fn in (lambda s: s.stage_outlook(False, 5, reasons={}),
                   lambda s: s.stage_gmail(False, 5),
                   lambda s: s.stage_gmail(False, 5, mailbox="outlook")):
            st, calls = _st_line_with_stubs(_tmp_queue(), none, good)
            assert fn(st) == 1
            assert calls["gmail_drafter"] == 0 and not calls["outlook"]
    finally:
        _sp.run = real_run


def test_st_line_halts_on_a_limit_and_fails_over_on_a_dead_port():
    try:
        import openpyxl  # noqa: F401,PLC0415
    except ImportError:
        print("    (skipped: st_line needs openpyxl -- run under py -3)")
        return
    ok = {"kept": [{"id": "a"}], "dropped": [], "rows": {}}
    import subprocess as _sp  # noqa: PLC0415
    real_run = _sp.run
    try:
        st, calls = _st_line_with_stubs(_tmp_queue(), ok, {"cdp": True, "title": "x",
                                        "text": "You have reached a limit for sending mail"})
        assert st.stage_gmail(False, 5) == 3
        assert calls["gmail_drafter"] == 0 and not calls["outlook"]
        assert all(r.get("halted") and r["to"] == "none" for r in calls["log"])
        st, calls = _st_line_with_stubs(_tmp_queue(), ok, {"cdp": False})
        st.stage_gmail(False, 5)
        assert calls["gmail_drafter"] == 0 and calls["outlook"] == [["a"]]
        st, calls = _st_line_with_stubs(_tmp_queue(), ok, {"cdp": False})
        assert st.stage_gmail(False, 5, failover=False) == 2 and not calls["outlook"]
    finally:
        _sp.run = real_run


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
