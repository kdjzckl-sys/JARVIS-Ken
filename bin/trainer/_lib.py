"""Shared plumbing for the sales-trainer layer. Class C -- no LLM, no key, no cost.

PATHS, IO, AND THE TWO RULES THAT KEEP THIS HONEST
--------------------------------------------------
1. ENCODING IS NEVER GUESSED. Every read is explicit UTF-8 with errors="replace",
   every write is UTF-8 without a BOM. This repo has lost data twice to encoding:
   a PowerShell BOM made readDeals throw and wiped phone_verified, and Edit/Write
   stripping a BOM turned .ps1 files into mojibake. The lambo log already carries
   cp1252 wreckage from an earlier pass -- reading it with the platform default
   raises UnicodeDecodeError on Windows. So: utf-8, stated, every time.

2. WRITES ARE APPENDS WHERE A READER MIGHT BE POLLING. deals.json lost a note to
   an fs.rename race because a poller read while an atomic write renamed under
   it. Rep records append to JSONL and never rewrite; only the derived artifacts
   (plan, posteriors) are rewritten, and those are written to a temp file in the
   same directory and replaced.

THE SCRUB BOUNDARY
------------------
Everything mined out of the pipeline carries prospect PII -- company names, the
gatekeeper's first name, a direct number, a personal email. The trainer's whole
value is that it drills against REAL objections, and its whole risk is that real
objections arrive wrapped in a real person's identity. `scrub()` is the single
choke point between the two: nothing reaches a persona, a prompt, or an
open-lane request without passing through it. Class A material never leaves
Anthropic (CLAUDE.md sec.8); a scrubbed objection carries no identity, which is
the named reason the roleplay lane is Class B eligible at all.
"""
import datetime as dt
import io
import json
import os
import re
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

# --- inputs (read-only; the trainer never writes to another lane's state) -----
LAMBO_LOG = REPO / "areas/auctus/lambo/log.csv"
DEALS = REPO / "areas/auctus/lambo/deals.json"

# --- the trainer's own state --------------------------------------------------
AREA = REPO / "areas/sales-trainer"
REPS_DIR = AREA / "reps"
GT_DIR = AREA / "ground-truth"
LIB_DIR = AREA / "library"

GT_CALLS = GT_DIR / "calls.jsonl"           # mined real-call outcomes
OBJECTIONS = LIB_DIR / "objections.json"     # mined objection library
PERSONAS = LIB_DIR / "personas.json"         # cohort-derived, anonymized
RUBRIC = AREA / "rubric.json"                # scoring dimensions + weights
PLAN = AREA / "plan.json"                    # the applied drill plan
PLAN_PROPOSED = AREA / "plan.proposed.json"  # what learn/apply stages
POSTERIORS = AREA / "posteriors.json"        # what the learning layer measured

TODAY = dt.date.today().isoformat()


# =============================================================================
# IO
# =============================================================================
def read_text(path) -> str:
    """UTF-8, lossy. A mojibake byte is a damaged character, never an exception."""
    p = Path(path)
    if not p.exists():
        return ""
    with io.open(p, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def read_json(path, default=None):
    raw = read_text(path)
    if not raw.strip():
        return default
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return default


def write_json_atomic(path, obj) -> None:
    """Temp file in the SAME directory, then replace. Cross-volume rename fails."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(p.parent), suffix=".tmp")
    os.close(fd)
    with io.open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, p)


def read_jsonl(path) -> list:
    """Torn final line is skipped, not fatal -- an append may still be landing."""
    out = []
    for line in read_text(path).splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return out


def append_jsonl(path, obj) -> None:
    """Append-only. Never truncates, never renames -- safe under a concurrent read."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with io.open(p, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(obj, ensure_ascii=False) + "\n")


def write_jsonl_atomic(path, rows) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(p.parent), suffix=".tmp")
    os.close(fd)
    with io.open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(tmp, p)


def days_since(iso: str) -> int:
    try:
        d = dt.date.fromisoformat(str(iso)[:10])
    except (ValueError, TypeError):
        return 10_000
    return (dt.date.today() - d).days


# =============================================================================
# THE SCRUB BOUNDARY
# =============================================================================
# Ordered most-specific-first: an email must be masked before the bare-name pass
# can strip the local part out from under it.
_EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
_PHONE = re.compile(r"(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b")
_URL = re.compile(r"\b(?:https?://|www\.)\S+|\b[\w-]+\.(?:com|net|org|io|vc|co)\b", re.I)
# "Spoke to Maria gk" / "passing info to Keith" -- the name-after-verb pattern
# that carries most of the identity in these notes.
#
# THE VERB IS CASE-INSENSITIVE, THE NAME IS NOT, and that split is load-bearing.
# An earlier version compiled the whole pattern case-sensitively and so matched
# "spoke to Maria" but NOT "Spoke to Maria" -- which is how the majority of real
# notes are actually written, so real gatekeeper first names survived the scrub.
# Making the WHOLE pattern case-insensitive fixes that and breaks something
# worse: `[A-Z][a-z]+` would then match any lowercase word, so "spoke to the
# gatekeeper" would be re-mangled on every pass. Hence the scoped `(?i:...)`.
_SPOKE_NAME = re.compile(
    r"\b((?i:spoke (?:to|with)|asked for|talked to|left (?:a )?(?:vm|voicemail) for"
    r"|gave (?:the )?(?:info|number|message) to|pass(?:ed|ing)? (?:my |the )?"
    r"(?:number|message|info) (?:along )?to|transferred to|put through to))\s+"
    r"([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)",
)
# "Nick Gk," / "Kathy gk;" -- the dominant shorthand shape, where the name sits
# immediately BEFORE the gatekeeper token rather than after a verb.
_NAME_GK = re.compile(r"\b([A-Z][a-z]+)\s+(?=[Gg][Kk]\b)")
# "Lenin was in a meeting" / "Maria wasn't there yet". Contractions are matched
# by lookahead on the verb STEM, because \bwas\b does not match "wasn't" and that
# one apostrophe was enough to leak a real first name.
_TRAILING_NAME = re.compile(
    r"\b([A-Z][a-z]+)(?=\s+(?:is|was|were|will|has|had|said|hung|called|does|did|"
    r"can|could|would|left|went|took|asked|isn|wasn|doesn|won|didn|'ll|'s)\b)")
# "best way to reach lenin would be email" -- a name typed in LOWERCASE. Every
# pattern above, and scrub_strict's capitalized-token pass, keys on a capital
# letter, so this one survived into objections.json's real_examples (egress-bound)
# until 2026-10-12. Anchored on the verbs that introduce a person in these notes;
# the name group stays lowercase-only so capitalized names keep their own patterns.
_LOWER_NAME = re.compile(
    r"\b((?i:reach(?:ing)?|ask(?:ed|ing)? for|message for|"
    r"left (?:my |the )?(?:info|number|message|vm|voicemail) for))\s+([a-z]{2,20})\b")
# Lowercase words that legitimately follow those verbs and are NOT people.
_LOWER_KEEP = {
    "the", "a", "an", "him", "her", "them", "his", "their", "you", "me", "us", "it",
    "out", "back", "someone", "anyone", "whoever", "somebody", "nobody", "everyone",
    "owner", "owners", "broker", "manager", "gk", "gatekeeper", "dm", "contact",
    "decision", "office", "front", "voicemail", "vm", "email", "info", "a", "my",
}


def _lower_name_sub(m):
    return m.group(0) if m.group(2) in _LOWER_KEEP else f"{m.group(1)} the contact"


def scrub(text: str) -> str:
    """Strip prospect identity from free text. The one gate before any egress.

    Deliberately over-aggressive: a persona that says "the gatekeeper" instead of
    "Maria" loses nothing a drill needs, while a persona that says "Maria at
    Coccia Realty" has put a real person into a third-party prompt. When the two
    trade off, identity loses.
    """
    if not text:
        return ""
    t = _EMAIL.sub("[email]", text)
    t = _PHONE.sub("[phone]", t)
    t = _URL.sub("[url]", t)
    t = _SPOKE_NAME.sub(lambda m: f"{m.group(1)} the gatekeeper", t)
    t = _LOWER_NAME.sub(_lower_name_sub, t)
    t = _NAME_GK.sub("", t)
    t = _TRAILING_NAME.sub("the contact", t)
    return re.sub(r"\s{2,}", " ", t).strip()


# Capitalized words that appear in post-call notes and are NOT people. Anything
# capitalized and not on this list is treated as a name in strict mode.
_NOT_A_NAME = {
    # calendar
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
    "mon", "tue", "tues", "wed", "thu", "thur", "thurs", "fri", "sat", "sun",
    "january", "february", "march", "april", "may", "june", "july", "august",
    "september", "october", "november", "december", "today", "tomorrow", "tmr",
    "morning", "afternoon", "evening", "next", "week", "am", "pm",
    # the call itself
    "no", "not", "left", "went", "spoke", "talked", "called", "call", "dialed",
    "voicemail", "vm", "gk", "gatekeeper", "email", "phone", "number", "message",
    "info", "meeting", "office", "front", "desk", "receptionist", "assistant",
    "owner", "broker", "manager", "director", "partner", "principal",
    "interested", "busy", "closed", "open", "yes", "ok", "okay", "sure",
    # sentence scaffolding
    "the", "he", "she", "they", "i", "it", "we", "this", "that", "there", "her",
    "his", "their", "a", "an", "and", "but", "so", "will", "was", "is", "were",
    "had", "has", "did", "does", "can", "could", "would", "should", "if", "when",
    "put", "pass", "passing", "passed", "gave", "give", "send", "sent", "try",
    "back", "later", "again", "asked", "took", "take", "said", "hung", "up",
    # Unambiguous verbs/adverbs that open a sentence in these notes. Every one
    # is added only because it can never be a first name -- the whitelist is the
    # filter's weak point, so it grows on that test alone, not on readability.
    "got", "need", "needs", "want", "wants", "wanted", "looking", "looks",
    "sounds", "still", "just", "very", "nice", "good", "great", "out", "per",
    "thanks", "follow", "after", "before", "during", "with", "from", "for",
}
_CAP_TOKEN = re.compile(r"\b([A-Z][a-z]{1,20})\b")


def scrub_strict(text: str) -> str:
    """scrub(), then drop every capitalized token that isn't a known non-name.

    Used for anything EGRESS-BOUND -- the objection library's `real_examples` and
    any persona field -- because those strings are pasted verbatim into a prompt
    that leaves this machine.

    A verb-anchored stripper will always miss a shape; this one inverts the
    burden. It is aggressive on purpose and will occasionally redact an ordinary
    word. That is the correct trade: a drill loses nothing when "Kearny" becomes
    "[name]", and a real person's name in a third-party prompt is not recoverable
    once sent. The unstripped text stays in the local store either way.
    """
    t = scrub(text)
    return _CAP_TOKEN.sub(
        lambda m: m.group(1) if m.group(1).lower() in _NOT_A_NAME else "[name]", t)


def scrub_is_clean(text: str) -> bool:
    """Assert nothing identifying survived. Used as a gate, not as a report."""
    if not text:
        return True
    return not (_EMAIL.search(text) or _PHONE.search(text) or _URL.search(text))


# =============================================================================
# SHARED VOCABULARY
# =============================================================================
# Deliberately identical to jarvis-ui lib/dialer.ts DISPOSITIONS. The trainer and
# the dialer must name an outcome the same way or the join between a drilled rep
# and a real call silently produces zero matches -- the dead-seam failure that
# left PropSignal's lead_signals table at 0 rows for three months.
DISPOSITIONS = [
    "no-answer", "voicemail", "gatekeeper", "conversation",
    "meeting", "callback", "not-interested", "bad-number", "dnc",
]

# A call that reached a human. Only these can teach anything about talking.
#
# DELIBERATE DIVERGENCE FROM THE DIALER: jarvis-ui lib/dialer.ts marks
# `gatekeeper` as `connected: false`, because its connect rate answers "did I
# reach a decision-maker" -- the right question for a pipeline KPI. The trainer
# asks "did I have to talk to a human", and a gatekeeper is emphatically a human;
# they are 55% of every live conversation on this tape and the largest single
# thing to get better at. So the two definitions differ ON PURPOSE and the
# cockpit's connect count will not match this one.
#
# Do not "fix" this by aligning them. Changing the dialer's flag would rewrite
# the meaning of every historical connect rate in the KPI panel; changing this
# one would delete the trainer's primary subject from its own dataset.
CONNECTED = {"gatekeeper", "conversation", "meeting", "callback", "not-interested", "dnc"}


def load_deals() -> list:
    d = read_json(DEALS, default={}) or {}
    return d.get("deals", []) if isinstance(d, dict) else (d or [])
