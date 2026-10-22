"""Structured recap for TORQUE's follow-up gate (the "no context-free follow-ups" seam).

FRIDAY already writes `<base>.recap.md` from a fixed-section prompt. This module
turns that same text into `<base>.recap.json` deterministically: no extra model
call, no network, nothing invented. A section the model left out or wrote as
"- none" comes back empty; the parser never guesses.

Schema (version 1), per TORQUE's brief os/auctus/routed/2026-10-21-friday-web-vercel.md:
  date, started_at, title, lead_slug?, company?, summary, objections[],
  commitments[], decisions[], open_questions[], next_step, callback_time?,
  hearing_other_side, minutes, turns, sections_found[], transcript, recap_md

lead_slug is set ONLY when Kenneth armed the meeting with an explicit `#slug`
token in the title (for example "Call #acme-roofing"). Otherwise it is null and
TORQUE must match on its own evidence. company is always null in v1: FRIDAY has
no trustworthy source for it, and a guessed company would let a follow-up
through on the wrong lead.
"""
from __future__ import annotations

import re
from datetime import datetime
from typing import Optional

SCHEMA_VERSION = 1

# Heading prefix (lowercased) -> field. Matching is by prefix, so the prompt's
# "## Commitments — his and theirs, ..." maps to "commitments".
_SECTIONS = (
    ("what happened", "summary"),
    ("decisions", "decisions"),
    ("commitments", "commitments"),
    ("objections", "objections"),
    ("open questions", "open_questions"),
    ("next action", "next_step"),
    ("callback", "callback_time"),
)
_LIST_FIELDS = {"decisions", "commitments", "objections", "open_questions"}
_TEXT_FIELDS = {"summary", "next_step", "callback_time"}
_NONE_RE = re.compile(r"^\s*(?:[-*]\s*)?(?:none|n/?a|nothing|no\b.*)\.?\s*$", re.IGNORECASE)
_SLUG_RE = re.compile(r"#([a-z0-9][a-z0-9-]{1,62}[a-z0-9])\b")
_MAX_ITEM = 400
_MAX_ITEMS = 20


def _is_none(line: str) -> bool:
    return bool(_NONE_RE.match(line))


def _clean(line: str) -> str:
    s = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s*", "", line).strip()
    return s[:_MAX_ITEM]


def parse_sections(text: str) -> dict:
    """Split the recap markdown into its known sections. Unknown headings are ignored."""
    out: dict = {}
    current: Optional[str] = None
    for raw in (text or "").splitlines():
        line = raw.rstrip()
        if line.lstrip().startswith("## "):
            head = line.lstrip()[3:].strip().lower()
            current = next((f for prefix, f in _SECTIONS if head.startswith(prefix)), None)
            if current is not None:
                out.setdefault(current, [])
            continue
        if current is None or not line.strip():
            continue
        out[current].append(line)
    return out


def lead_slug_from_title(title: str) -> Optional[str]:
    m = _SLUG_RE.search((title or "").lower())
    return m.group(1) if m else None


def build_recap_json(recap_text: str, *, title: str, started_at: float, heard_them: bool,
                     stats: dict, base: str) -> dict:
    sec = parse_sections(recap_text)
    rec: dict = {
        "schema_version": SCHEMA_VERSION,
        "date": datetime.fromtimestamp(started_at).strftime("%Y-%m-%d") if started_at else None,
        "started_at": datetime.fromtimestamp(started_at).isoformat(timespec="minutes") if started_at else None,
        "title": (title or "")[:120],
        "lead_slug": lead_slug_from_title(title),
        "company": None,
        "hearing_other_side": bool(heard_them),
        "minutes": stats.get("minutes"),
        "turns": stats.get("turns"),
        "sections_found": sorted(sec.keys()),
        "transcript": f"{base}.transcript.md",
        "recap_md": f"{base}.recap.md",
    }
    for field in _LIST_FIELDS:
        items = [_clean(l) for l in sec.get(field, []) if not _is_none(l)]
        rec[field] = [i for i in items if i][:_MAX_ITEMS]
    for field in _TEXT_FIELDS:
        lines = [_clean(l) for l in sec.get(field, []) if not _is_none(l)]
        joined = " ".join(l for l in lines if l).strip()
        rec[field] = joined[: _MAX_ITEM * 2] if joined else None
    if rec["summary"] is None:
        rec["summary"] = ""
    return rec
