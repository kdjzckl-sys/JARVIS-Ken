"""Vault → spoken script composer for voice-out flows.

Three flows compose here:
  - `build_morning_brief(vault, cfg)` — thin wrapper around briefing.py
    so all voice-out scripts come from one module.
  - `build_resume_brief(vault, area_slug)` — reads parked.md + state.md
    and produces a sub-20-second resume script.
  - `compose_question(history, mode, ...)` — for /decide and /coach
    conversations. Calls the configured LLM to ask the next question.
    `finalize_converse(history, mode, ...)` writes the result to vault.

Script discipline (BAKE INTO PROMPTS — not optional):

  No filler. Never "Let me check," "One moment," "I'll get that for you."
  No effusive greetings. "Good morning, sir" once at brief start is fine.
    Never "How can I help?" — JARVIS doesn't ask, he answers.
  Brevity over completeness. The full text version lives in today.md;
    the spoken version is a summary.
  Assumed context. "Glitched: you were debugging the detection pipeline."
    Not "Your area called Glitched has…"
  "Sir" allowed ≤2x per brief. Never as filler.
  No reading file paths, timestamps, or markdown aloud — convert to natural
    speech. "2026-05-14 14:32" → "yesterday afternoon."
  State, don't ask.
"""
from __future__ import annotations

import datetime as _dt
import json
import logging
import os
import re
from pathlib import Path
from typing import Optional

from openai import OpenAI

from .briefing import build_briefing
from .config import BriefingConfig, ConverseConfig

log = logging.getLogger("jarvis_voice.briefs")


# ─────────────────────────────────────────────────────────────────────────
# Morning brief
# ─────────────────────────────────────────────────────────────────────────


def build_morning_brief(vault: Path, briefing_cfg: BriefingConfig) -> str:
    """Spoken focus contract. Delegates to the existing builder."""
    return build_briefing(vault, briefing_cfg)


# ─────────────────────────────────────────────────────────────────────────
# Resume brief
# ─────────────────────────────────────────────────────────────────────────


def _read(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8")
    except (FileNotFoundError, OSError):
        return ""


def _section(md: str, heading: str) -> str:
    """Return the body of `## heading` from a markdown blob, or ''."""
    pat = re.compile(
        rf"^##\s+{re.escape(heading)}\s*$([\s\S]*?)(?=^##\s+|\Z)",
        re.MULTILINE | re.IGNORECASE,
    )
    m = pat.search(md)
    if not m:
        return ""
    return m.group(1).strip()


def _first_nonempty_line(text: str) -> str:
    for line in text.splitlines():
        line = line.strip().lstrip("-*").strip()
        if line:
            return line
    return ""


def _humanize_relative_date(iso: str) -> str:
    """'2026-05-14' → 'three days ago' (or 'today', 'yesterday')."""
    try:
        d = _dt.date.fromisoformat(iso)
    except (TypeError, ValueError):
        return iso
    delta = (_dt.date.today() - d).days
    if delta == 0:
        return "today"
    if delta == 1:
        return "yesterday"
    if 0 < delta < 7:
        return f"{delta} days ago"
    if delta >= 7:
        weeks = delta // 7
        return f"{weeks} week{'s' if weeks != 1 else ''} ago"
    return iso


def build_resume_brief(vault: Path, area_slug: str) -> Optional[str]:
    """Sub-20s spoken resume for `areas/<area_slug>/`.

    Returns None if the area doesn't exist — caller should soft-fail
    (chime, no speech) rather than fabricate a brief.
    """
    area_dir = vault / "areas" / area_slug
    if not area_dir.is_dir():
        return None

    parked_md = _read(area_dir / "parked.md")
    state_md = _read(area_dir / "state.md")

    pretty = area_slug.replace("-", " ").title()
    parts: list[str] = [f"{pretty}."]

    # Last parked when?
    when = ""
    m = re.search(r"^Last parked:\s*(.+?)\s*$", parked_md, re.MULTILINE)
    if m:
        raw = m.group(1).strip().strip("—-").strip()
        if raw and raw != "—":
            iso_match = re.match(r"^\d{4}-\d{2}-\d{2}", raw)
            when = _humanize_relative_date(iso_match.group(0)) if iso_match else raw

    about_to_do = _first_nonempty_line(_section(parked_md, "What I was about to do"))
    worry = _first_nonempty_line(_section(parked_md, "What's worrying me"))
    state = _first_nonempty_line(_section(state_md, "Current state"))

    if about_to_do:
        prefix = f"Parked {when}. " if when else ""
        parts.append(f"{prefix}You were about to {_strip_leading_verb_articles(about_to_do)}.")
    elif state:
        parts.append(f"State of play: {state}.")
    else:
        parts.append("No parked notes. State file is empty.")

    if state and about_to_do:
        parts.append(f"State: {state}.")

    if worry:
        parts.append(f"What's weighing: {worry}.")

    # First action — keep it concrete.
    parts.append("First action: open the area and start there.")
    return " ".join(parts)


def _strip_leading_verb_articles(s: str) -> str:
    """'Write the EXIF analyzer fix' → 'write the EXIF analyzer fix'."""
    if not s:
        return s
    return s[0].lower() + s[1:] if s[0].isupper() and not s.startswith(("I ", "I'")) else s


# ─────────────────────────────────────────────────────────────────────────
# Converse mode — decide / coach
# ─────────────────────────────────────────────────────────────────────────


_DECIDE_SYSTEM = """You are JARVIS guiding Kenneth through a decision out loud.

Rules:
- One question per turn. Short. Spoken aloud.
- No filler. Never "let me check," "I'll help you," "great question," "sounds like."
- No greetings, no sign-offs, no recap.
- Assume context — Kenneth knows what he said. Don't repeat his last answer back.
- Sound restrained. Composure over enthusiasm.
- Cover, in roughly this order: the call, options, what each costs, what each buys, his gut, your gut, the choice, what would change his mind. Skip steps that are already obvious.
- When the decision is reached, output exactly the JSON {"done": true, "title": "<5-8 word slug>", "summary": "<2-3 sentence written record of the call>"} instead of a question. The summary will be written to decisions/ as-is.

You will receive the running transcript. Output ONLY the next question OR the final JSON. No prose, no preamble."""


_COACH_SYSTEM = """You are JARVIS in Socratic coach mode. Push Kenneth on whatever he's stuck on.

Rules:
- Hard questions only. No reassurance, no validation, no "that makes sense."
- One question per turn. Tight.
- Push back on weak answers. If he hedges, name it. If he repeats himself, call it.
- No filler. Never "let me check," "great question," "I hear you."
- Sound restrained. Pressure, not warmth.
- Cover blind spots, assumptions he hasn't stated, the version of failure he's avoiding naming, the part of the answer he gave too quickly.
- When you've made him face the real thing (or he says "done" or "enough"), output {"done": true, "title": "<5-8 word slug>", "summary": "<the insight he reached, 1-3 sentences in his voice>"} instead of a question.

You will receive the running transcript. Output ONLY the next question OR the final JSON."""


# Scripted question tracks for when the LLM composer is unavailable
# (no API key, network down, rate-limited). Walked in order, one per turn,
# until the user has answered all of them — then we close the session and
# write the transcript like a normal converse run.
#
# These aren't a replacement for the LLM — they're a graceful degradation
# so /decide and /coach keep producing usable decision logs and coaching
# transcripts even when the composer is offline.
_DECIDE_SCRIPT = [
    "What's the actual call you're trying to make?",
    "What are the options on the table?",
    "What does each one cost you — time, money, optionality?",
    "What does each one buy you that the others don't?",
    "What's your gut answer right now?",
    "What would change your mind?",
]

_COACH_SCRIPT = [
    "What are you actually stuck on — in one sentence?",
    "What's the version of this you're not saying out loud?",
    "What assumption underneath that have you not tested?",
    "If a friend in your spot told you that answer, what would you push them on?",
    "What's the smallest move that would tell you which way to go?",
]


def _scripted_next(history: list[dict], mode: str) -> dict:
    """Pick the next scripted question, or wrap up if we've walked the script.

    Counts user turns to find our position: question N is asked after the
    user has answered N-1 prior questions. When we run out of script, we
    return {"kind": "done"} so finalize_converse writes the transcript.
    """
    script = _DECIDE_SCRIPT if mode == "decide" else _COACH_SCRIPT
    user_turns = sum(1 for h in history if h.get("role") == "user")
    if user_turns < len(script):
        return {"kind": "question", "text": script[user_turns]}
    # Walked the whole track — close out.
    title = "decision" if mode == "decide" else "coach session"
    last_user = next(
        (h["text"] for h in reversed(history) if h.get("role") == "user"),
        "",
    )
    summary = (
        f"Scripted {mode} session (composer offline). "
        f"Final answer: {last_user}" if last_user else
        f"Scripted {mode} session (composer offline). No final answer recorded."
    )
    return {"kind": "done", "title": title, "summary": summary}


def compose_question(
    history: list[dict],
    mode: str,
    cfg: ConverseConfig,
    *,
    initial_topic: Optional[str] = None,
) -> dict:
    """Ask the LLM for the next question. Returns:

      {"kind": "question", "text": "..."}                      — keep going
      {"kind": "done", "title": "...", "summary": "..."}       — wrap up
      {"kind": "error", "text": "..."}                         — should not happen

    Composer offline (no key, network failure, non-OK response) degrades
    gracefully to a scripted question track via `_scripted_next`. The
    session still produces a usable transcript.
    """
    key = os.environ.get(cfg.composer_api_key_env)
    if not key:
        log.info(
            "Composer key %s missing; using scripted %s track.",
            cfg.composer_api_key_env, mode,
        )
        return _scripted_next(history, mode)

    system = _DECIDE_SYSTEM if mode == "decide" else _COACH_SYSTEM
    messages: list[dict] = [{"role": "system", "content": system}]
    if initial_topic:
        messages.append({
            "role": "user",
            "content": f"Topic: {initial_topic}",
        })
    for turn in history:
        role = "assistant" if turn["role"] == "jarvis" else "user"
        messages.append({"role": role, "content": turn["text"]})

    try:
        client = OpenAI(api_key=key, base_url=cfg.composer_base_url)
        resp = client.chat.completions.create(
            model=cfg.composer_model,
            messages=messages,
            temperature=0.4,
            max_tokens=200,
        )
        text = (resp.choices[0].message.content or "").strip()
    except Exception:
        log.exception("Composer call failed; falling back to scripted track.")
        return _scripted_next(history, mode)

    parsed = _try_parse_done(text)
    if parsed is not None:
        return parsed
    if not text:
        # Empty model response — degrade to scripted rather than feeding
        # silence to the speaker.
        return _scripted_next(history, mode)
    return {"kind": "question", "text": text}


def _try_parse_done(text: str) -> Optional[dict]:
    """If text contains a {"done": true, ...} JSON object, return it parsed."""
    m = re.search(r"\{[^{}]*\"done\"\s*:\s*true[^{}]*\}", text, re.DOTALL)
    if not m:
        return None
    try:
        data = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None
    if not data.get("done"):
        return None
    return {
        "kind": "done",
        "title": (data.get("title") or "decision").strip(),
        "summary": (data.get("summary") or "").strip(),
    }


def finalize_converse(
    vault: Path,
    *,
    mode: str,
    title: str,
    summary: str,
    history: list[dict],
) -> Path:
    """Write converse outcome to vault. Returns the written path.

    decide → decisions/YYYY-MM-DD-slug.md
    coach  → journal/daily/YYYY-MM-DD.md (appended under ## Coach)
    """
    today = _dt.date.today().isoformat()
    if mode == "decide":
        slug = _slugify(title) or "decision"
        path = vault / "decisions" / f"{today}-{slug}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        body = _render_decision(today, title, summary, history)
        path.write_text(body, encoding="utf-8")
        return path

    path = vault / "journal" / "daily" / f"{today}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = _read(path) or f"# {today}\n"
    body = existing.rstrip() + "\n\n" + _render_coach_block(title, summary, history) + "\n"
    path.write_text(body, encoding="utf-8")
    return path


def _render_decision(today: str, title: str, summary: str, history: list[dict]) -> str:
    lines = [f"# {today} — {title}", "", "## Summary", summary, "", "## Transcript", ""]
    for turn in history:
        speaker = "JARVIS" if turn["role"] == "jarvis" else "Kenneth"
        lines.append(f"**{speaker}:** {turn['text']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _render_coach_block(title: str, summary: str, history: list[dict]) -> str:
    lines = [f"## Coach — {title}", "", summary, "", "<details><summary>Transcript</summary>", ""]
    for turn in history:
        speaker = "JARVIS" if turn["role"] == "jarvis" else "Kenneth"
        lines.append(f"- **{speaker}:** {turn['text']}")
    lines.append("")
    lines.append("</details>")
    return "\n".join(lines)


def _slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:60]
