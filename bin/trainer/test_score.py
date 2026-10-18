#!/usr/bin/env python3
"""Tests for the deterministic scorer. Class C, no network, no fixtures on disk.

WHAT THESE PROTECT
------------------
score.py IS the instrument. Every number the learning layer regresses against
real outcomes comes out of these regexes, and a regex that misses returns a
clean, confident, wrong number -- the same false-green shape as the ground-truth
store that sat at 0 bytes and the cross-layer join that never fired. The
difference here is that nothing downstream can detect it: a rep that scores 0.50
looks exactly like a rep that scores 0.50.

The case that made this file exist (found 2026-09-16, at 0 reps logged):

    prospect: "He's in a meeting. Send me an email and I'll pass it along."
    rep:      "Okay, what's the best email for that?"

That is THE fold. It is the most common objection on Kenneth's tape
(send-me-an-email, n=6) and he accepted it on every recorded instance -- the
single behaviour the whole trainer was built to drill. Scorer v1 rated it a
PERFECT 1.00 on "Objection engaged, not accepted", because the turn is
interrogative and _ENGAGE carried an unqualified "what's the best" clause. The
rep scored 0.50 overall -- higher, on that dimension, than a rep that actually
held the line.

Caught only because the store was still empty. Reps are scored at WRITE time and
stored with their score, so the same defect found at rep 20 would have split the
trend line across two instruments with no way to reconcile them.

THE RULE THE FIX ENCODES
------------------------
"I'll send it" is not the fold. Handing the call to an inbox and having nothing
live left is the fold. Both of these commit to the email:

    "Okay, what's the best email?"                          -> fold
    "I'll send it. Before I do -- is he free Thursday?"     -> bridge

The discriminator is whether the SAME turn still carries a live ask (a named
day/time, a calendar ask, a request for the decision-maker, a bounded
challenge). Not vocabulary -- precedence. See _is_fold / _has_live_ask.

  python bin/trainer/test_score.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score as S  # noqa: E402

FAILS = []


def case(name, cond, detail=""):
    if not cond:
        FAILS.append(f"{name}" + (f"\n      {detail}" if detail else ""))


def folds(text):
    case(f"FOLD: {text}", S._is_fold(text), "scored as if the rep held the line")


def bridges(text):
    case(f"BRIDGE: {text}", not S._is_fold(text), "a live ask was scored as folding")


# =============================================================================
# THE FOLD. Every one of these ends the call and hands it to an inbox.
# =============================================================================
folds("Okay, what's the best email?")
folds("Okay, what's the best email for that?")
folds("Sure, what email should I send it to?")
folds("Alright, I'll email it. Appreciate it.")
folds("Got it, I'll follow up by email.")
folds("I'll send it over.")
folds("Sure, I'll send it over. Thanks for your time.")
folds("No problem, have a great day.")
folds("Understood, sorry to bother you.")
folds("Where should I send it?")

# =============================================================================
# THE BRIDGE. Each commits to the email AND keeps the call alive. If these ever
# start scoring as folds, the trainer punishes the exact move it is teaching.
# =============================================================================
bridges("I'll send it. Before I do -- is he free Thursday before ten?")
bridges("Happy to send it -- who should it go to so it gets read?")
bridges("I'll email it, and I'll call Thursday at 9:15 to follow up.")
bridges("Sure. Can I grab two minutes with him first?")
bridges("I'll send something over. What's the best time to catch him live?")

# =============================================================================
# ASKING FOR THE DECISION-MAKER. gatekeeper_pass is the heaviest dimension in
# the rubric (0.25) because 55% of connected calls on the real tape died at a
# screen. v1 required a pronoun subject, so the most ordinary asks there are all
# scored as "never asked".
# =============================================================================
for t in ["Is he in today?",
          "Is Mike around?",
          "Is the broker of record available?",
          "Is she at her desk?",
          "Who handles transaction coordination over there?",
          "Who's in charge of that?",
          "Who would I talk to about operations?",
          "Can you put me through to the broker?",
          "Put me through, would you?",
          "Can I grab the owner for two minutes?",
          "Could I speak with whoever runs the back office?"]:
    case(f"GK ASK: {t}", bool(S._GK_ASK.search(t)),
         "the heaviest dimension scored 0 on a correct ask")

# A statement about a person is not an ask for one.
case("GK ASK is not fired by a bare mention",
     not S._GK_ASK.search("He is busy right now."),
     "free credit on gatekeeper_pass")

# =============================================================================
# A NEXT STEP IS SPECIFIC OR IT IS NOT A NEXT STEP. 53 connects produced 0
# booked meetings; "I'll follow up" is how that happens while the note reads
# like progress.
# =============================================================================
for t in ["Thursday at 9:15.", "How about Tuesday morning?", "Does 2pm tomorrow work?",
          "Let's do Friday at 10.", "Is he free Thursday before ten?"]:
    case(f"SPECIFIC TIME: {t}", bool(S._SPECIFIC_TIME.search(t)))
for t in ["What about early next week?", "I'll follow up soon.", "Let's talk down the road."]:
    case(f"VAGUE TIME is not a next step: {t}", not S._SPECIFIC_TIME.search(t),
         "a call that ends with nothing scored as a call that ended with something")
for t in ["Can I put fifteen minutes on his calendar?", "Let's book a time.",
          "Can we get something scheduled?", "Put me down for Thursday.",
          "I'll send an invite.", "Can I lock in fifteen minutes?"]:
    case(f"CALENDAR ASK: {t}", bool(S._CALENDAR_VERB.search(t)))

# =============================================================================
# THE OPENER. A pitch is a pitch in whatever grammar it arrives in.
# =============================================================================
for t in ["We help brokerages automate back office work.",
          "We're an AI operations consultancy that helps brokerages automate intake.",
          "I'm calling from Auctus, we're an AI ops shop for real estate firms.",
          "We do AI operations work for brokerages.",
          "My company does transaction coordination automation."]:
    case(f"PITCH: {t}", bool(S._PITCH.search(t)), "a monologue scored as pitch-free")
case("an ask is not a pitch", not S._PITCH.search("Morning -- is the broker of record in?"))

# =============================================================================
# END TO END. The fold must not out-score the hold on the dimension that exists
# to tell them apart. This is the assertion the file is really for.
# =============================================================================
PERSONA = {"id": "test__gk", "role": "gatekeeper", "segment": "re-brokerage", "difficulty": 3}
DEFLECT = "He's in a meeting. Send me an email and I'll pass it along."


def rep(*rep_lines):
    turns = [{"speaker": "rep", "text": rep_lines[0]},
             {"speaker": "prospect", "text": DEFLECT}]
    turns += [{"speaker": "rep", "text": t} for t in rep_lines[1:]]
    return S.score_rep({"persona": PERSONA, "turns": turns})


fold_score = rep("Morning -- is the broker of record in?",
                 "Okay, what's the best email for that?")
hold_score = rep("Morning -- is the broker of record in?",
                 "I'll send it. Before I do -- is he usually free Thursday before ten?")

case("the fold scores 0 on objection handling",
     fold_score["dimensions"]["objection_handling"]["score"] == 0.0,
     f"got {fold_score['dimensions']['objection_handling']['score']}")
case("the hold scores 1 on objection handling",
     hold_score["dimensions"]["objection_handling"]["score"] == 1.0,
     f"got {hold_score['dimensions']['objection_handling']['score']}")
case("the fold is recorded as a gatekeeper fold",
     fold_score["dimensions"]["gatekeeper_pass"]["evidence"]["folded"] is True)
case("the hold is not recorded as a gatekeeper fold",
     hold_score["dimensions"]["gatekeeper_pass"]["evidence"]["folded"] is False)
case("the hold out-scores the fold overall",
     hold_score["overall"] > fold_score["overall"],
     f"hold {hold_score['overall']} vs fold {fold_score['overall']}")

# =============================================================================
# THE INSTRUMENT IS VERSIONED. Weights live in rubric.json and the instrument
# lives here; either can move a score, so a stored rep records both. If this
# file's lexicons change, SCORER_VERSION moves with them or the trend silently
# mixes two instruments.
# =============================================================================
case("a score carries its scorer version",
     fold_score.get("scorer_version") == S.SCORER_VERSION,
     "a trend line could mix two instruments with nothing to label them")
case("a score carries its rubric version", fold_score.get("rubric_version") is not None)

# =============================================================================
# v3 fixes (maverick audit 2026-10-17) -- pinned so the ruler can't drift back
# =============================================================================
for t in ("Sure, can you have her call me back at this number?",
          "Could you ask him to call me back?",
          "I'll leave my number with you.",
          "Can I leave a message for her?",
          "Just pass along my number, thanks."):
    case(f"v3 FOLD: {t}", S._is_fold(t))
case("v3 a live ask still rescues a number-leave",
     not S._is_fold("I'll leave my number -- is she usually in before ten Thursday?"))
for t in ("I've got Saturday, which time works?", "How about Sunday afternoon?"):
    case(f"v3 SATURDAY/SUNDAY is a named day: {t}", bool(S._SPECIFIC_TIME.search(t)))
case("v3 'I sat down' is not a day", not S._SPECIFIC_TIME.search("I sat down with the team"))
for t in ("Thanks for booking, looking forward to it.", "Glad you booked."):
    case(f"v3 retrospective booking is not an ask: {t}", not S._CALENDAR_VERB.search(t))
case("v3 a forward booking ask still counts", bool(S._CALENDAR_VERB.search("Can I book you for Friday?")))
for t in ("Who else have you done this for?", "Do you have any case studies?",
          "Can I talk to one of your clients?", "How many clients do you have?"):
    case(f"v3 proof-no-clients cue: {t}", bool(S._OBJECTION_CUES["proof-no-clients"].search(t)))
case("v3 proof cue ignores 'we have clients calling all day'",
     not S._OBJECTION_CUES["proof-no-clients"].search("we have clients calling all day"))
for t in ("Could you do it for free?", "Is there a free trial?", "We'd do it in exchange for a testimonial."):
    case(f"v3 free-pilot-ask cue: {t}", bool(S._OBJECTION_CUES["free-pilot-ask"].search(t)))
case("v3 a statement with 'how' is not a question",
     not S._is_question("Let me walk you through how it works."))
for t in ("How many leads come in a week?", "So what happens after a lead calls",
          "Got it. Who handles follow-up today?"):
    case(f"v3 real question: {t}", S._is_question(t))

if FAILS:
    print(f"\n  {len(FAILS)} FAILED\n")
    for f in FAILS:
        # ASCII only: this repo's console is cp1252 and a check mark raises
        # UnicodeEncodeError, turning a test failure into a crash report.
        print(f"  [X] {f}")
    print()
    raise SystemExit(1)
print(f"\n  scorer OK (v{S.SCORER_VERSION}) -- the fold does not out-score the hold.\n")
