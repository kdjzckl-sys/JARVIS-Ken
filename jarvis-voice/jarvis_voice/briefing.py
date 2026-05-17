"""Generate the spoken daily briefing from vault markdown.

Pure functions where possible. The text returned by build_briefing() is
the script JARVIS will read. Keep it crisp — movie JARVIS is concise.
"""
from __future__ import annotations

import datetime as _dt
import re
from pathlib import Path
from typing import Optional

from .config import BriefingConfig


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""
    except OSError:
        return ""


def _split_h2(md: str) -> dict[str, str]:
    """Return {normalized_heading: section_body}."""
    sections: dict[str, str] = {}
    current = "_pre"
    buf: list[str] = []

    def flush() -> None:
        sections[current] = (sections.get(current, "") + "\n".join(buf)).strip()

    for line in md.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            flush()
            buf = []
            current = m.group(1).strip().lower().strip(" .:")
        else:
            buf.append(line)
    flush()
    return sections


def _bullets(md: str) -> list[str]:
    items: list[str] = []
    for line in md.splitlines():
        m = re.match(r"^[-*]\s+(.+)$", line)
        if m:
            items.append(m.group(1).strip())
    return items


def _today_iso() -> str:
    return _dt.date.today().isoformat()


def _format_date_spoken(d: _dt.date) -> str:
    return d.strftime("%A, %B %-d") if hasattr(d, "strftime") else d.isoformat()
    # Note: %-d isn't portable to Windows; fall back below.


def _today_spoken() -> str:
    d = _dt.date.today()
    # Windows-safe formatting
    weekday = d.strftime("%A")
    month = d.strftime("%B")
    day = d.day
    return f"{weekday}, {month} {day}"


def get_compass_bet(vault: Path) -> Optional[str]:
    md = _read(vault / "compass.md")
    if not md:
        return None
    sections = _split_h2(md)
    bet = sections.get("the bet", "")
    # Strip the "What am I actually betting…" template prefix paragraph if present.
    lines = [ln.strip() for ln in bet.splitlines() if ln.strip()]
    # Skip lines that look like the template question prompt (start with a question word).
    answer: list[str] = []
    for ln in lines:
        if ln == "[ ]" or ln == "[]":
            continue
        if ln.endswith("?"):
            continue
        if re.match(r"^[A-Z][^.?!]{0,140}\?", ln):
            continue
        if ln.lower().startswith(("what ", "who ", "when ", "where ", "why ", "how ", "if ")):
            continue
        answer.append(ln)
    text = " ".join(answer).strip()
    return text or None


def get_compass_days_until_refresh(vault: Path) -> Optional[int]:
    md = _read(vault / "compass.md")
    if not md:
        return None
    m = re.search(r"Next refresh due:\s*\[?([^\]\n]+?)\]?\s*$", md, re.MULTILINE)
    if not m:
        return None
    raw = m.group(1).strip()
    if raw in ("", "—", "date + 90 days"):
        return None
    try:
        # try ISO first
        if re.match(r"^\d{4}-\d{2}-\d{2}$", raw):
            target = _dt.date.fromisoformat(raw)
        else:
            target = _dt.datetime.strptime(raw, "%B %d, %Y").date()
    except ValueError:
        return None
    return (target - _dt.date.today()).days


def get_focus_contract(vault: Path) -> tuple[list[str], list[str]]:
    """(on_outcomes, off_returns) for today's contract, if any.
    Returns flattened phrasings suitable for speech."""
    md = _read(vault / "today.md")
    if not md or "_No contract yet" in md:
        return [], []
    sections = _split_h2(md)
    on_md = sections.get("on today", "")
    off_md = sections.get("off today (and when they come back)", "")
    on: list[str] = []
    for line in _bullets(on_md):
        # **Area** — outcome: thing
        m = re.match(r"\*\*(.+?)\*\*\s*—\s*outcome:\s*(.+)$", line, re.I)
        if m:
            on.append(f"{m.group(1).strip()} — {m.group(2).strip()}")
        else:
            on.append(line)
    off: list[str] = []
    for line in _bullets(off_md):
        m = re.match(r"^(.+?)\s*→\s*(.+)$", line)
        if m:
            off.append(f"{m.group(1).strip()}, returning {m.group(2).strip()}")
        else:
            off.append(line)
    return on, off


def get_top3_from_latest_daily(vault: Path) -> list[str]:
    """Fallback when today.md has no contract — pull Top 3 from most recent daily note."""
    daily_dir = vault / "journal" / "daily"
    if not daily_dir.is_dir():
        return []
    candidates = sorted(
        [p for p in daily_dir.glob("*.md") if re.match(r"^\d{4}-\d{2}-\d{2}\.md$", p.name)],
        reverse=True,
    )
    for f in candidates[:5]:
        md = _read(f)
        if not md:
            continue
        sections = _split_h2(md)
        top3 = _bullets(sections.get("top 3", ""))
        if top3:
            return top3[:3]
    return []


def get_inbox_count(vault: Path) -> int:
    md = _read(vault / "inbox.md")
    return len(_bullets(md))


def number_word(n: int) -> str:
    table = {
        0: "zero",
        1: "one",
        2: "two",
        3: "three",
        4: "four",
        5: "five",
        6: "six",
        7: "seven",
        8: "eight",
        9: "nine",
        10: "ten",
    }
    return table.get(n, str(n))


def build_briefing(vault: Path, cfg: BriefingConfig) -> str:
    """Compose the spoken script. One paragraph per section."""
    parts: list[str] = []

    # Greeting + date — adapt greeting tone to time of day.
    hour = _dt.datetime.now().hour
    greeting = cfg.greeting
    if "morning" in greeting.lower() and hour >= 12:
        if hour < 17:
            greeting = greeting.replace("morning", "afternoon").replace("Morning", "Afternoon")
        else:
            greeting = greeting.replace("morning", "evening").replace("Morning", "Evening")
    parts.append(f"{greeting} It is {_today_spoken()}.")

    # Compass bet
    if cfg.include_compass_bet:
        bet = get_compass_bet(vault)
        if bet:
            parts.append(f"The bet, as written: {bet}")

    # Top 3 / focus contract
    if cfg.include_top3:
        on, off = get_focus_contract(vault)
        if on:
            ordinals = ["First,", "Second,", "Third,"]
            on_lines = [
                f"{ordinals[i] if i < 3 else f'Number {i + 1}.'} {line}."
                for i, line in enumerate(on[:3])
            ]
            parts.append("On today's contract: " + " ".join(on_lines))
            if off:
                parts.append(
                    "Off the table: "
                    + "; ".join(off[:4])
                    + "."
                )
        else:
            fallback = get_top3_from_latest_daily(vault)
            if fallback:
                parts.append(
                    "No contract today. Last logged top three: "
                    + "; ".join(fallback)
                    + "."
                )
            else:
                parts.append("Today is unset — no contract, no recent top three.")

    # Inbox
    if cfg.include_inbox_count:
        n = get_inbox_count(vault)
        if n == 0:
            parts.append("Inbox is empty.")
        elif n == 1:
            parts.append("One item in the inbox.")
        else:
            parts.append(f"{number_word(n).capitalize()} items in the inbox awaiting routing.")

    # Compass refresh due
    if cfg.include_compass_refresh_due:
        days = get_compass_days_until_refresh(vault)
        if days is not None:
            if days < 0:
                parts.append(
                    f"Compass refresh is {abs(days)} days overdue. Sacred ritual, sir."
                )
            elif days <= 3:
                parts.append(f"Compass refresh due in {days} days.")
            elif days <= 14:
                parts.append(f"Compass refresh due in {days} days.")
            # else stay quiet — no need to mention a refresh 80 days away

    parts.append("Standing by.")
    return " ".join(parts)
