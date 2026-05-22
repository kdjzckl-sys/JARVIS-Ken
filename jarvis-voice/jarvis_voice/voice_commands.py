"""Intent matcher for voice-out commands.

This is the pre-orchestrator dispatch. It runs BEFORE the existing keyword
path in orchestrator.py and only fires for voice-out triggers — morning
brief, resume <area>, decide <topic>, coach, stop. Anything else falls
through to the orchestrator's normal classifier.

Why a separate module: the orchestrator already routes capture / shell /
subagent dispatch. Voice-out has its own family of intents with their own
side effects (speech, dialogue mode). Keeping that matcher here keeps the
orchestrator readable and lets the patterns evolve without touching it.

Zero hotkeys, so everything in this module gets triggered by spoken
intent after the wake word.
"""
from __future__ import annotations

import difflib
import re
from dataclasses import dataclass
from typing import Optional, Sequence


# Intent kinds — caller checks `kind` and acts.
KIND_MORNING_BRIEF = "morning_brief"
KIND_RESUME = "resume"
KIND_DECIDE = "decide"
KIND_COACH = "coach"
KIND_STOP = "stop"
KIND_NONE = "none"


@dataclass(frozen=True)
class Intent:
    kind: str
    area_slug: Optional[str] = None   # for KIND_RESUME
    topic: Optional[str] = None       # for KIND_DECIDE / KIND_COACH


# ─────────────────────────────────────────────────────────────────────────
# Patterns
# ─────────────────────────────────────────────────────────────────────────


_MORNING_PHRASES = (
    # Direct asks for the brief
    "morning brief",
    "morning briefing",
    "brief me",
    "the brief",
    "today's brief",
    "today's briefing",
    "today brief",
    "what's today",
    "what's the brief",
    "what's on today",
    "what's on my plate",
    "what is on my plate",
    "what's on my agenda",
    "what is on my agenda",
    "what do i have",
    "what do i have today",
    "give me the brief",
    "give me today",
    "give me my day",
    "read the brief",
    "read today",
    "read today's contract",
    "what's the contract",
    "today's contract",
    "today's focus",
    "focus contract",
    # Greeting-style triggers (no other verb)
    "good morning jarvis",
    "good morning sir",
    "morning jarvis",
    "hey jarvis good morning",
    "start the day",
    "let's start the day",
    "let's get going",
    "what's the play",
    "where are we",
)

_RESUME_PREFIXES = (
    r"resume",
    r"resuming",
    r"let'?s resume",
    r"let'?s get back to",
    r"let'?s pick up",
    r"let'?s pick this up",
    r"let'?s get into",
    r"let'?s jump back to",
    r"let'?s jump into",
    r"jump back to",
    r"pick up on",
    r"pick this up on",
    r"back to",
    r"get me back to",
    r"reopen",
    r"reload",
    r"open",
    r"context on",
    r"give me context on",
    r"catch me up on",
    r"catch up on",
    r"where am i on",
    r"where was i on",
    r"where did i leave off on",
    r"remind me about",
    r"refresh me on",
    r"what'?s the state of",
    r"what was i doing with",
)

_DECIDE_PREFIXES = (
    r"decide",
    r"deciding",
    r"i need to decide",
    r"i'?m deciding",
    r"i have to decide",
    r"i'?ve gotta decide",
    r"i gotta decide",
    r"i need to figure out",
    r"i'?m trying to decide",
    r"let'?s decide",
    r"let'?s figure out",
    r"let'?s work through",
    r"let'?s think through",
    r"help me decide",
    r"help me think through",
    r"help me work through",
    r"think through",
    r"work through",
    r"decision about",
    r"decision on",
    r"decision time on",
    r"walk me through a decision on",
    r"walk me through the decision on",
    r"i need a decision on",
)

_COACH_PHRASES = (
    "coach me",
    "coach mode",
    "let'?s talk",
    "let'?s talk it out",
    "talk to me",
    "talk me through",
    "push me",
    "push back on me",
    "challenge me",
    "ask me hard questions",
    "ask me questions",
    "grill me",
    "socratic",
    "i'?m stuck on",
    "i'?m stuck",
    "play devil'?s advocate",
)

_STOP_PHRASES = (
    "stop",
    "stop speaking",
    "stop talking",
    "shut up",
    "be quiet",
    "quiet",
    "cancel",
    "nevermind",
    "never mind",
    "enough",
    "that's enough",
    "done",
)


# Compile the prefix matchers once.
_RESUME_RE = re.compile(
    r"^\s*(?:" + "|".join(_RESUME_PREFIXES) + r")\s+(.+?)\s*[.!?]*\s*$",
    re.IGNORECASE,
)
_DECIDE_RE = re.compile(
    r"^\s*(?:" + "|".join(_DECIDE_PREFIXES) + r")(?:\s+(.+?))?\s*[.!?]*\s*$",
    re.IGNORECASE,
)
_COACH_RE = re.compile(
    r"^\s*(?:" + "|".join(_COACH_PHRASES) + r")"
    r"(?:\s+(?:about|on|with|over|through)\s+(.+?))?"
    r"\s*[.!?]*\s*$",
    re.IGNORECASE,
)


# ─────────────────────────────────────────────────────────────────────────
# Entry
# ─────────────────────────────────────────────────────────────────────────


def match(utterance: str, *, area_slugs: Sequence[str] = ()) -> Intent:
    """Return the matching voice-out intent, or Intent(KIND_NONE)."""
    if not utterance or not utterance.strip():
        return Intent(KIND_NONE)
    text = utterance.strip().lower()

    # Stop is a single-word-ish gate. Check first so it always wins.
    if _is_stop(text):
        return Intent(KIND_STOP)

    # Morning brief — apostrophe-loose substring check. Whisper renders
    # "what's today" with the curly apostrophe; CLI/typed input often drops
    # it entirely ("whats today"). Normalize both sides so any of those
    # variants hit the same matcher.
    text_n = _strip_apostrophes(text)
    for phrase in _MORNING_PHRASES:
        if _strip_apostrophes(phrase) in text_n:
            return Intent(KIND_MORNING_BRIEF)

    # Resume.
    m = _RESUME_RE.match(text)
    if m:
        tail = m.group(1).strip()
        slug = resolve_area(tail, area_slugs)
        if slug is not None:
            return Intent(KIND_RESUME, area_slug=slug)
        # Resume with unresolvable area → still a resume intent; caller
        # decides how to soft-fail (chime + log).
        return Intent(KIND_RESUME, area_slug=None, topic=tail or None)

    # Decide.
    m = _DECIDE_RE.match(text)
    if m:
        topic = (m.group(1) or "").strip(" .,!?") or None
        return Intent(KIND_DECIDE, topic=topic)

    # Coach.
    m = _COACH_RE.match(text)
    if m:
        topic = (m.group(1) or "").strip(" .,!?") or None
        return Intent(KIND_COACH, topic=topic)

    return Intent(KIND_NONE)


def _strip_apostrophes(s: str) -> str:
    """Remove straight and curly apostrophes for punctuation-tolerant matching."""
    return s.replace("'", "").replace("’", "").replace("ʼ", "")


def _is_stop(text: str) -> bool:
    cleaned = text.strip(" .,!?")
    if cleaned in (p.replace("'?", "'") for p in _STOP_PHRASES):
        return True
    # Allow "jarvis stop" / "stop jarvis" prefixes too.
    if re.match(r"^(jarvis[, ]+)?(stop|quiet|enough|done|cancel)([, .]|$)", cleaned):
        return True
    return False


# ─────────────────────────────────────────────────────────────────────────
# Area slug resolution
# ─────────────────────────────────────────────────────────────────────────


# Manual aliases — speech-to-text often mangles short area names. Keep this
# list short; let difflib do the heavy lifting for everything else.
_AREA_ALIASES: dict[str, tuple[str, ...]] = {
    "alt-ego": ("altego", "altee", "alt ego app", "altigo", "alter ego", "alto ego"),
    "auctus": ("octus", "octis", "auctis", "aucta", "ocktus"),
}


def resolve_area(spoken: str, area_slugs: Sequence[str]) -> Optional[str]:
    """Best-effort match from a spoken phrase to an area slug.

    Strategy:
      1. Exact match against slug (after normalizing).
      2. Match against slug with hyphens → spaces.
      3. Hand-rolled aliases for slugs Whisper tends to mangle.
      4. Token-anywhere match.
      5. First-word fallback.
      6. difflib.get_close_matches as a last resort (cutoff 0.6).

    Caller soft-fails (chime, no fabricated content) on None.
    """
    if not spoken:
        return None
    tokens = re.sub(r"[^a-z0-9 -]", " ", spoken.lower()).split()
    if not tokens:
        return None
    candidates = [s.lower() for s in area_slugs]
    spaced = " ".join(tokens)
    rejoined = "-".join(tokens)

    # 1. Direct slug match
    if rejoined in candidates:
        return rejoined
    # 2. Spaced slug match ("alt ego" → "alt-ego")
    for slug in candidates:
        if slug.replace("-", " ") == spaced:
            return slug
    # 3. Manual alias table — handles Whisper artifacts cleanly.
    for slug, aliases in _AREA_ALIASES.items():
        if slug not in candidates:
            continue
        if spaced in aliases or rejoined in aliases:
            return slug
    # 4. Token-anywhere match
    for slug in candidates:
        slug_tokens = slug.split("-")
        if any(t in slug_tokens for t in tokens):
            return slug
    # 5. First-word fallback
    if tokens[0] in candidates:
        return tokens[0]
    # 6. difflib fuzzy match — covers single-character substitutions,
    # missing/extra letters, etc. Cutoff 0.6 trades a few false positives
    # for catching most slurred or mistranscribed area names.
    close = difflib.get_close_matches(rejoined, candidates, n=1, cutoff=0.6)
    if close:
        return close[0]
    # Try against the spaced form too — useful when slugs are multi-word.
    spaced_cands = [s.replace("-", " ") for s in candidates]
    close = difflib.get_close_matches(spaced, spaced_cands, n=1, cutoff=0.6)
    if close:
        return candidates[spaced_cands.index(close[0])]
    return None
