"""Pure routing logic — text + mode → (relative_path, formatted_entry)."""
from __future__ import annotations

import datetime as _dt
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class RoutingResult:
    relative_path: str
    entry: str
    confidence: str  # "high" | "low"
    note: str


def now_stamp() -> str:
    return _dt.datetime.now().strftime("%Y-%m-%d %H:%M")


def normalize(s: str) -> str:
    return re.sub(r"[\s\-_]+", "", s.lower()).strip()


def match_area(token: str, area_slugs: list[str]) -> str | None:
    if not token or not area_slugs:
        return None
    t = normalize(token)
    if not t:
        return None
    norms = {normalize(s): s for s in area_slugs}
    if t in norms:
        return norms[t]
    starts = [orig for n, orig in norms.items() if n.startswith(t)]
    if len(starts) == 1:
        return starts[0]
    contains = [orig for n, orig in norms.items() if t in n]
    if len(contains) == 1:
        return contains[0]
    return None


def route(text: str, *, mode: str, area_slugs: list[str]) -> RoutingResult:
    text = text.strip()
    timestamp = now_stamp()

    if not text:
        return RoutingResult(
            relative_path="inbox.md",
            entry=f"- [{timestamp}] [EMPTY]",
            confidence="low",
            note="Empty transcription → inbox",
        )

    if mode == "quick":
        return RoutingResult(
            relative_path="inbox.md",
            entry=f"- [{timestamp}] {text}",
            confidence="high",
            note="→ inbox.md",
        )

    # directed
    lower = text.lower()
    words = text.split()
    lower_words = lower.split()

    if lower_words and lower_words[0] in ("decide", "decision"):
        body = " ".join(words[1:]).strip() or text
        return RoutingResult(
            relative_path="inbox.md",
            entry=f"- [{timestamp}] [DECISION] {body}",
            confidence="high",
            note="→ inbox.md [DECISION]",
        )

    if lower_words and lower_words[0] == "park" and len(words) >= 2:
        slug = match_area(words[1], area_slugs)
        if slug:
            body = " ".join(words[2:]).strip()
            entry = (
                f"\n## Voice notes\n- [{timestamp}] {body}"
                if body
                else f"\n## Voice notes\n- [{timestamp}] (no body — parked)"
            )
            return RoutingResult(
                relative_path=f"areas/{slug}/parked.md",
                entry=entry,
                confidence="high",
                note=f"→ areas/{slug}/parked.md",
            )

    colon = re.match(r"^([^\s:]+)\s*:\s*(.*)$", text)
    if colon:
        slug = match_area(colon.group(1), area_slugs)
        if slug:
            body = colon.group(2).strip()
            return RoutingResult(
                relative_path=f"areas/{slug}/state.md",
                entry=f"\n## Recent context\n- [{timestamp}] {body}",
                confidence="high",
                note=f"→ areas/{slug}/state.md",
            )

    if len(words) >= 2 and lower_words[1] == "note":
        slug = match_area(words[0], area_slugs)
        if slug:
            body = " ".join(words[2:]).strip()
            return RoutingResult(
                relative_path=f"areas/{slug}/state.md",
                entry=f"\n## Recent context\n- [{timestamp}] {body}",
                confidence="high",
                note=f"→ areas/{slug}/state.md",
            )

    if words:
        for n in (3, 2, 1):
            if len(words) < n:
                continue
            slug = match_area(" ".join(words[:n]), area_slugs)
            if slug:
                body = " ".join(words[n:]).strip()
                if body:
                    return RoutingResult(
                        relative_path=f"areas/{slug}/state.md",
                        entry=f"\n## Recent context\n- [{timestamp}] {body}",
                        confidence="high",
                        note=f"→ areas/{slug}/state.md",
                    )

    return RoutingResult(
        relative_path="inbox.md",
        entry=f"- [{timestamp}] [UNROUTED] {text}",
        confidence="low",
        note="ambiguous → inbox.md [UNROUTED]",
    )
