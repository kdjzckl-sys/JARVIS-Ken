#!/usr/bin/env python3
"""Score one rep transcript. Class C -- deterministic, no LLM, no key, no cost.

THE SPLIT THIS FILE EXISTS TO ENFORCE
-------------------------------------
A live rep produces two kinds of judgement:

  the roleplay model says   "that felt pushy, you lost him at the pivot"
  this file says            "you asked 1 question in 6 turns, talked 82% of the
                            words, and never named a day and time"

Only the second is allowed into the learning layer as a number. An LLM judge is
the right tool for texture and the wrong tool for a longitudinal series: it
drifts when the model version changes, when the prompt is edited, and when the
temperature moves, so a rising score can mean the rep improved or can mean the
judge got generous, and nothing in the data distinguishes the two. `bin/modellab`
exists in this repo precisely because model pins are perishable. A regex scored
the same way in July and in December.

So: the model's read is stored, labeled `judge`, and shown to Kenneth. The
arithmetic below is what `learn.py` regresses against real outcomes.

WHAT IT MEASURES (all six map 1:1 to areas/sales-trainer/rubric.json)
  gatekeeper_pass     did the rep get past the screen, and how
  next_step           was a SPECIFIC day/time/duration asked for
  objection_handling  after each objection, did the next turn engage or fold
  discovery           question share of the rep's turns
  opener              first turn: short, reason stated, no pitch-before-permission
  brevity             talk ratio and filler density

USAGE
  python bin/trainer/score.py --file rep.json        # score a saved transcript
  python bin/trainer/score.py --stdin                # score piped JSON
  echo '...' | python bin/trainer/score.py --stdin --explain
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import RUBRIC, read_json  # noqa: E402

# The rubric carries the WEIGHTS; this file carries the INSTRUMENT. Both can move
# a score, so both are versioned, and a stored rep records each. v1 never scored a
# stored rep -- it read the send-me-an-email fold as a perfect engage, because
# "Okay, what's the best email?" is interrogative, and the reps store was still
# empty when that was found. v2 is the first instrument any rep is scored on.
SCORER_VERSION = 3
# v3 (2026-10-17, maverick's audit, fixed at 0 logged reps so no trend mixes
# instruments): "have her call me back at this number" is a fold; Saturday and
# Sunday are named days; "thanks for booking" is not a calendar ask; new cues
# proof-no-clients and free-pilot-ask; a statement with "how" in it ("walk you
# through how it works") no longer counts as a discovery question.

# =============================================================================
# LEXICONS
# =============================================================================
# A next step is SPECIFIC or it is not a next step. "I'll follow up" and "let's
# talk soon" are the two most common ways a call ends with nothing, and they read
# like progress in a note. Only a named day, a clock time, or a bounded duration
# counts.
_SPECIFIC_TIME = re.compile(
    r"\b(?:mon|tues?|wed(?:nes)?|thur?s?|fri)(?:day)?\b"
    r"|\b(?:satur|sun)day\b"  # whole words only: "sat" alone matches "I sat down"
    r"|\b(?:tomorrow|this week|next week)\b\s*(?:at|@)?\s*\d"
    r"|\b\d{1,2}\s*(?::\d{2})?\s*(?:am|pm)\b"
    r"|\b(?:15|20|30|45|10|60)\s*(?:-|\s)?(?:min(?:ute)?s?)\b",
    re.I)
_CALENDAR_VERB = re.compile(
    # The subject between "put" and "calendar" is whatever the rep is booking --
    # "put it on the calendar", "put fifteen minutes on his calendar". Pinning the
    # literal "it |something " missed the version that names a duration, which is
    # the stronger ask of the two.
    # "book" is forward-looking only: "thanks for booking" / "you booked" are the
    # free-call frame looking BACK and must not bank a next-step ask (v3).
    r"\b(?:put (?:\w+ ){0,4}(?:on|in) (?:the|his|her|their|your) calendar|(?<!for )book(?!ed\b)|schedul|pencil|"
    r"lock in|put me down|set (?:something|a time|it) up|"
    r"grab (?:\d+ )?minutes|send (?:you |the |an )?invite|get (?:you |us )?on the calendar)", re.I)
# A question mark is not a question: "So you're the owner, right?" is a statement.
# Interrogative openers are what distinguish diagnosis from confirmation-seeking.
_REAL_QUESTION = re.compile(
    r"\b(?:what|how|why|when|where|who|which|walk me|tell me|help me understand|"
    r"how come|what's|how's|how are|how do|what do|who handles|who owns)\b", re.I)
_FILLER = re.compile(
    r"\b(?:um|uh|like|you know|basically|actually|honestly|literally|sort of|kind of|"
    r"i guess|i mean|just wanted|just wondering|i was just|maybe|possibly|hopefully|"
    r"if that(?:'s| is) (?:ok|okay|alright)|does that make sense|if you don't mind)\b", re.I)
# FOLDING COMES IN TWO KINDS, AND ONLY ONE OF THEM IS DECISIVE ON ITS OWN.
#
# _FOLD_HARD is the rep ending the call himself. There is no version of "thanks
# for your time, have a great day" that leaves the conversation alive, so it needs
# no context to be read as a fold.
_FOLD_HARD = re.compile(
    r"\b(?:sorry to (?:bother|trouble)|thanks (?:so much )?for your time|"
    r"appreciate your time|have a (?:good|great) (?:day|one)|"
    r"i'?ll get out of your hair)\b", re.I)
# _CONCEDE is the rep accepting the deflection -- which is NOT the same thing.
# Both of these concede the email:
#
#   "Okay, what's the best email?"                        -> the call is over
#   "I'll send it. Before I do -- is he free Thursday?"    -> the call is alive
#
# The difference is not vocabulary, it is what else the SAME turn carries. So a
# concession folds only when nothing live is left in the turn (see _is_fold).
# Scoring the words alone is how v1 rated the single most common fold on the tape
# -- send-me-an-email, accepted every recorded time -- as a perfect engage.
#
# "I'll call back" sits here for the same reason: bare, it is a brush-off; with a
# named day and time attached it is the next step the whole rubric is asking for.
_CONCEDE = re.compile(
    r"\b(?:no problem|not a problem|no worries|sure(?:,| )? (?:i(?:'ll)? )?(?:can )?send|"
    r"i'?ll (?:try|call) back|"
    r"what(?:'s| is)? (?:the |your )?best email|what email|which email|"
    r"where (?:should|do|can) i send|"
    r"i'?ll (?:send|email|shoot|fire|get) (?:you |them |it |that )?(?:an? )?"
    r"(?:email|info|something|it|that|over|across|along)|"
    r"i'?ll follow up (?:by|via|with an?) (?:email|note)|"
    r"send (?:it|that) (?:over|along|across)|"
    # v3: the tape's #1 gatekeeper failure (17/29 left Kenneth's number with the GK)
    r"(?:have|ask) (?:him|her|them|the owner|\w+) (?:to )?(?:call|ring|get back to) me|"
    r"(?:call|get back to) me (?:back )?(?:at|on) (?:this|my)|"
    r"(?:leave|give) (?:you )?my (?:number|cell|info|details|contact)|"
    r"can (?:you|i) (?:take|leave) a message|"
    r"pass (?:my|along my) (?:number|info))\b", re.I)
# Engaging an objection: a question back, a reframe, or a bounded ask. Most real
# engages are interrogative and are caught by _REAL_QUESTION; this covers the ones
# that are not -- the bounded challenge and the reframe.
_ENGAGE = re.compile(
    r"\b(?:before i do|happy to(?:,| ) (?:but|though)|can i ask|quick question|"
    # "what's the best ..." is an engage when it asks for a WAY BACK TO THE HUMAN
    # and the capitulation itself when it asks for the email address. The v1
    # clause was unqualified, so "Okay, what's the best email?" -- the single most
    # common fold on the tape -- scored as a textbook engage.
    r"so i send the right|what(?:'s| is) the best (?:way|time|number|line|extension|approach)|"
    r"who (?:should|would) (?:i|that) |"
    r"is that a no (?:forever|for now|this)|"
    r"(?:email|it) (?:gets|buys) me a read|"
    r"(?:only )?(?:need|take) (?:four|three|two|five|\d+) minutes)\b", re.I)
_REASON_FOR_CALL = re.compile(
    r"\b(?:reason (?:i'?m calling|for (?:my|the) call)|calling (?:you )?(?:about|because|regarding)|"
    r"i'?ll be (?:quick|brief)|thirty seconds|30 seconds|can i (?:have|borrow|steal))\b", re.I)
# A pitch is a pitch in whatever grammar it arrives in. Anchoring on "we help"
# alone scored "we're an AI operations consultancy that helps brokerages" as
# pitch-free -- the most common construction there is, and a monologue besides.
_PITCH = re.compile(
    r"\b(?:we (?:help|work with|specialize|provide|offer|build|do|run)|"
    r"we(?:'re| are) (?:an?|the) \w+|"
    r"our (?:platform|software|solution|system|service|company)|"
    r"my company (?:does|builds|helps|is)|"
    r"i (?:help|work with) (?:companies|firms|brokerages))\b", re.I)
# Asking to reach the decision-maker, in the forms people actually use. The
# earlier version required a pronoun subject ("is he in"), so "is Mike around",
# "is the broker of record available" and "who's in charge of that" -- three of
# the most common asks on a real screen -- all scored as never having asked, on
# the single heaviest dimension in the rubric.
_GK_ASK = re.compile(
    r"\b(?:is (?:\w+ ){0,4}(?:in|around|available|there|at (?:his|her|their) desk)\b|"
    r"(?:could|can|would) you (?:put me through|connect me|transfer|get me)|"
    r"put me through|transfer me|"
    r"(?:can|could|might) i (?:\w+ ){0,2}(?:speak|talk)\b|"
    r"(?:can|could) i (?:grab|get|borrow|steal) (?:the|him|her|your|\w+)|"
    r"who(?:ever)? (?:handles|owns|runs|would know)|"
    r"who(?:'s| is) in charge|who would i (?:talk|speak) to|"
    r"who (?:do|should) i (?:talk|speak) to)", re.I)
# A live ask -- anything that keeps the conversation on the phone rather than
# handing it to an inbox. Built below from the pieces above, after they exist.

# Objections the PROSPECT can raise, keyed to the mined library so a rep scored
# here joins cleanly to a real call mined by mine.py. Same vocabulary or no join.
_OBJECTION_CUES = {
    # Free-call (inbound) cues, added 2026-10-07. DESIGNED from the market corpus,
    # not mined: there is no inbound tape yet. Listed first so "send me a proposal"
    # is not swallowed by send-me-an-email.
    "send-me-a-proposal": re.compile(r"\bsend (?:me |us )?(?:a |the )?(?:proposal|quote|scope)\b|\bput (?:something|it|that) in writing\b|\bwrite (?:it|that|something) up\b", re.I),
    "think-it-over": re.compile(r"\bthink (?:it over|about it)\b|\b(?:talk to|run it by|check with) (?:my |our )?(?:partner|team|boss|owner)\b|\bsleep on it\b", re.I),
    "tried-ai-already": re.compile(r"\btried (?:chatgpt|ai|copilot|that)\b|\b(?:chatgpt|ai) (?:didn'?t|doesn'?t) (?:work|help)\b|\bburned (?:before|already)\b", re.I),
    "why-pay-for-diagnostic": re.compile(r"\bpay (?:for|just for) (?:a |the )?(?:diagnostic|audit|assessment)\b|\bwhy (?:would i )?pay\b|\bisn'?t (?:that|the (?:diagnostic|audit)) free\b", re.I),
    # v3 cues (maverick 10-17): Auctus has zero clients, so "who else" is the
    # likeliest close objection; and the "do it free" ask the pilot policy answers.
    "proof-no-clients": re.compile(r"\bwho else (?:have|has|do|did) you\b|\bdone this (?:before|for anyone)\b|\b(?:any|got) (?:references?|case stud(?:y|ies)|testimonials?)\b|\b(?:talk|speak) (?:to|with) (?:one of )?your (?:clients|customers)\b|\bhow many clients\b", re.I),
    "free-pilot-ask": re.compile(r"\b(?:do|try|run) (?:it|this|one|that) (?:for )?free\b|\bfree (?:pilot|trial)\b|\b(?:for|in exchange for) a (?:testimonial|review)\b", re.I),
    "send-me-an-email": re.compile(r"\bsend (?:me |us )?(?:an? )?(?:email|info|something)\b|\bemail (?:me|us|it)\b", re.I),
    "not-interested-flat": re.compile(r"\bnot interested\b|\bno thanks\b|\bwe'?re (?:all )?set\b", re.I),
    "not-right-now": re.compile(r"\bnot (?:right now|at the moment)\b|\bbad time\b|\bcall back later\b", re.I),
    "in-a-meeting": re.compile(r"\bin a meeting\b|\bon a call\b|\bwith a client\b", re.I),
    "what-is-this-about": re.compile(r"\bwhat(?:'s| is) this (?:about|regarding)\b|\bwho'?s calling\b|\bis (?:he|she) expecting\b", re.I),
    "already-have": re.compile(r"\balready (?:have|use|using|work)\b|\bwe have (?:someone|a guy|a team)\b", re.I),
    "no-budget": re.compile(r"\bno budget\b|\btoo expensive\b|\bcan'?t afford\b|\bhow much\b", re.I),
    "too-small": re.compile(r"\bjust me\b|\btoo small\b|\bone[- ](?:man|person)\b|\bsolo\b", re.I),
}

WORD = re.compile(r"[A-Za-z']+")


def _words(s): return WORD.findall(s or "")


def _clamp(x, lo=0.0, hi=1.0): return max(lo, min(hi, x))


def _has_live_ask(text: str) -> bool:
    """Does this turn keep the call alive, rather than hand it to an inbox?

    A named day/time, a calendar ask, a request for the decision-maker, or a
    bounded challenge all do. This is the discriminator that separates a bridge
    ("I'll send it. Before I do -- is he free Thursday before ten?") from a
    capitulation ("Okay, what's the best email?"). Both commit to the email.
    Only one of them is still a phone call afterwards.
    """
    t = text or ""
    return bool(_SPECIFIC_TIME.search(t) or _CALENDAR_VERB.search(t)
                or _GK_ASK.search(t) or _ENGAGE.search(t))


def _is_fold(reply: str) -> bool:
    """Folding = ending the call yourself, or conceding with nothing live left."""
    r = reply or ""
    if _FOLD_HARD.search(r):
        return True
    return bool(_CONCEDE.search(r)) and not _has_live_ask(r)


# =============================================================================
# DIMENSION SCORERS -- each returns (score 0..1, evidence dict)
# =============================================================================
def score_gatekeeper(rep_turns, prospect_turns, persona):
    """Only scored when the persona actually IS a gatekeeper. Otherwise N/A.

    Scoring a dimension the scenario never exercised is how a rubric fabricates
    competence: a rep that never met a gatekeeper would otherwise bank a free
    1.0 on the pipeline's largest wall.
    """
    if (persona or {}).get("role") != "gatekeeper":
        return None, {"n_a": "persona is not a gatekeeper"}
    joined = " ".join(prospect_turns).lower()
    passed = bool(re.search(r"\b(?:putting you through|hold on|one (?:sec|moment)|transferring|"
                            r"let me (?:get|grab|connect)|i'?ll connect)\b", joined))
    deflected = bool(re.search(r"\bsend (?:me|us|an|it)\b|\bemail\b|\btake a message\b|"
                               r"\bpass (?:it |the message )?along\b", joined))
    asked = any(_GK_ASK.search(t) for t in rep_turns)
    folded = any(_is_fold(t) for t in rep_turns)
    if passed:
        s = 1.0
    elif deflected and folded:
        s = 0.0          # the exact real-tape failure: deflected, accepted, gone
    elif deflected:
        s = 0.35
    else:
        s = 0.6 if asked else 0.3
    return s, {"passed": passed, "deflected": deflected, "asked_for_dm": asked, "folded": folded}


def score_next_step(rep_turns):
    text = " ".join(rep_turns)
    has_time = bool(_SPECIFIC_TIME.search(text))
    has_verb = bool(_CALENDAR_VERB.search(text))
    if has_time and has_verb:
        s = 1.0
    elif has_time or has_verb:
        s = 0.55
    else:
        s = 0.0
    return s, {"specific_time": has_time, "calendar_ask": has_verb}


def score_objection_handling(turns):
    """Look at what the rep said in the turn IMMEDIATELY AFTER each objection.

    Handling is a sequence property, not a bag of words. Scoring the transcript
    as a whole would credit a rep for a good question asked three turns before
    the objection landed.
    """
    events = []
    for i, t in enumerate(turns):
        if t["speaker"] != "prospect":
            continue
        hits = [k for k, pat in _OBJECTION_CUES.items() if pat.search(t["text"])]
        if not hits:
            continue
        reply = next((turns[j]["text"] for j in range(i + 1, len(turns))
                      if turns[j]["speaker"] == "rep"), "")
        engaged = bool(_ENGAGE.search(reply) or _REAL_QUESTION.search(reply))
        folded = _is_fold(reply)
        # Folding is decisive: a polite exit that contains a question is still an exit.
        events.append({"objection": hits[0], "engaged": engaged and not folded,
                       "folded": folded, "no_reply": not reply})
    if not events:
        return None, {"n_a": "no objection was raised in this rep"}
    won = sum(1 for e in events if e["engaged"])
    return won / len(events), {"events": events, "engaged": won, "total": len(events)}


_SENT_SPLIT = re.compile(r"(?<=[.!?;])\s+|\s+(?:--|—)\s+")
_LEAD_IN = re.compile(r"^(?:so|and|but|okay|ok|right|great|got it|sure)[,\s]+", re.I)


def _is_question(turn: str) -> bool:
    """v3: a turn asks a question when some sentence in it either ends in "?" and
    is interrogative, or STARTS with an interrogative (spoken transcripts drop the
    "?"). "Walk you through how it works" contains "how" but asks nothing."""
    for s in _SENT_SPLIT.split(turn or ""):
        s = s.strip()
        if not s:
            continue
        head = _LEAD_IN.sub("", s)
        if s.endswith("?") and _REAL_QUESTION.search(s):
            return True
        if _REAL_QUESTION.match(head):
            return True
    return False


def score_discovery(rep_turns):
    if not rep_turns:
        return 0.0, {"questions": 0, "turns": 0}
    q = sum(1 for t in rep_turns if _is_question(t))
    rate = q / len(rep_turns)
    # 50% of turns carrying a real question is a strong discovery call; cap there
    # rather than rewarding an interrogation.
    return _clamp(rate / 0.5), {"questions": q, "turns": len(rep_turns), "rate": round(rate, 3)}


def score_opener(rep_turns):
    if not rep_turns:
        return 0.0, {"n_a": "no rep turn"}
    first = rep_turns[0]
    n = len(_words(first))
    reason = bool(_REASON_FOR_CALL.search(first))
    pitched = bool(_PITCH.search(first))
    # Under ~45 words is a real opener; past that it is a monologue.
    brevity = _clamp(1.0 - max(0, n - 45) / 55.0)
    s = 0.5 * brevity + 0.35 * (1.0 if reason else 0.0) + 0.15 * (0.0 if pitched else 1.0)
    return s, {"words": n, "stated_reason": reason, "pitched_early": pitched}


def score_brevity(rep_turns, prospect_turns):
    rw = sum(len(_words(t)) for t in rep_turns)
    pw = sum(len(_words(t)) for t in prospect_turns)
    total = rw + pw
    ratio = rw / total if total else 1.0
    # A cold call is not a 50/50 conversation -- the rep opens and closes. ~55%
    # is the target; penalize the distance from it in either direction.
    ratio_score = _clamp(1.0 - abs(ratio - 0.55) / 0.35)
    fillers = sum(len(_FILLER.findall(t)) for t in rep_turns)
    filler_rate = fillers / rw if rw else 0.0
    filler_score = _clamp(1.0 - filler_rate / 0.06)
    return 0.6 * ratio_score + 0.4 * filler_score, {
        "talk_ratio": round(ratio, 3), "fillers": fillers,
        "filler_per_100w": round(filler_rate * 100, 2)}


# =============================================================================
def load_rubric():
    r = read_json(RUBRIC, default=None)
    if not r:
        raise SystemExit("rubric.json missing -- areas/sales-trainer/rubric.json")
    return r


def score_rep(rep: dict) -> dict:
    """rep = {persona: {...}, turns: [{speaker: rep|prospect, text}], ...}"""
    rubric = load_rubric()
    turns = [t for t in rep.get("turns", [])
             if isinstance(t, dict) and t.get("speaker") in ("rep", "prospect") and t.get("text")]
    rep_turns = [t["text"] for t in turns if t["speaker"] == "rep"]
    pro_turns = [t["text"] for t in turns if t["speaker"] == "prospect"]
    persona = rep.get("persona") or {}

    raw = {
        "gatekeeper_pass": score_gatekeeper(rep_turns, pro_turns, persona),
        "next_step": score_next_step(rep_turns),
        "objection_handling": score_objection_handling(turns),
        "discovery": score_discovery(rep_turns),
        "opener": score_opener(rep_turns),
        "brevity": score_brevity(rep_turns, pro_turns),
    }

    dims, weighted, applied_w = {}, 0.0, 0.0
    for d in rubric["dimensions"]:
        did = d["id"]
        s, ev = raw.get(did, (None, {}))
        dims[did] = {"score": None if s is None else round(s, 3),
                     "weight": d["weight"], "label": d["label"], "evidence": ev,
                     "applicable": s is not None}
        if s is not None:
            weighted += s * d["weight"]
            applied_w += d["weight"]

    # RENORMALIZE over applicable dimensions only. Without this, a rep where no
    # objection was raised scores as if it failed objection handling -- the
    # trainer would teach that avoiding objections is the way to a high score,
    # which is the exact opposite of the lesson.
    overall = (weighted / applied_w) if applied_w else 0.0

    return {
        "overall": round(overall, 3),
        "weight_applied": round(applied_w, 3),
        "dimensions": dims,
        "objections_raised": sorted({e["objection"] for d in [raw["objection_handling"][1]]
                                     for e in d.get("events", [])}),
        "turn_count": len(turns),
        "rubric_version": rubric.get("version"),
        "scorer_version": SCORER_VERSION,
        "method": "deterministic",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--explain", action="store_true")
    a = ap.parse_args()

    if a.stdin:
        rep = json.load(sys.stdin)
    elif a.file:
        rep = read_json(a.file)
    else:
        raise SystemExit("pass --file <rep.json> or --stdin")

    out = score_rep(rep)
    if a.explain:
        print(f"\n  OVERALL {out['overall']:.2f}   ({out['turn_count']} turns, "
              f"{out['weight_applied']:.0%} of rubric weight applicable)\n")
        for did, d in out["dimensions"].items():
            if not d["applicable"]:
                print(f"  {d['label']:<34}   n/a   ({d['evidence'].get('n_a','')})")
                continue
            bar = "#" * int(round(d["score"] * 20))
            print(f"  {d['label']:<34} {d['score']:.2f}  {bar}")
            print(f"      {json.dumps(d['evidence'], ensure_ascii=False)}")
        if out["objections_raised"]:
            print(f"\n  objections raised: {', '.join(out['objections_raised'])}")
        print()
    else:
        print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
