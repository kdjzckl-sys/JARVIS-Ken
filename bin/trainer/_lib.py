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
# "Spoke to Maria gk" / "Spoke to gk" -- the first-name-after-verb pattern that
# carries most of the identity in these notes.
_SPOKE_NAME = re.compile(
    r"\b(spoke (?:to|with)|asked for|left (?:a )?(?:vm|voicemail) for|talked to)\s+"
    r"([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)",
)
_TRAILING_NAME = re.compile(r"\b([A-Z][a-z]+)\s+(?:is|was|will|said|hung|called)\b")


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
    t = _TRAILING_NAME.sub(lambda m: f"the contact {m.group(0).split()[-1]}", t)
    return re.sub(r"\s{2,}", " ", t).strip()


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
CONNECTED = {"gatekeeper", "conversation", "meeting", "callback", "not-interested", "dnc"}


def load_deals() -> list:
    d = read_json(DEALS, default={}) or {}
    return d.get("deals", []) if isinstance(d, dict) else (d or [])
