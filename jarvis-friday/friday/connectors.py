"""What FRIDAY can reach outside itself — the "one system" layer.

Every connector JARVIS already runs is declared once, in the repo's .mcp.json.
FRIDAY reuses that file rather than keeping its own list, so a server added for
the fleet is available to the meeting HUD with no code change here.

The calendar is the one connector FRIDAY polls on its own (for auto-arm). It
degrades in three honest steps:
    tool exists          -> use calendar_current_meeting
    tool not there yet   -> compute current/next from calendar_list_events
    nothing authorized   -> return a reason, never a fabricated "you're free"
An unreadable calendar is never reported as an empty one.
"""
from __future__ import annotations

import re
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .mcpclient import McpError, StdioMcpClient, load_servers


# The calendar server fences third-party text as «untrusted:NONCE»…«/untrusted:NONCE»
# so a meeting invite from a stranger cannot issue instructions to the model.
# That fencing must SURVIVE into the prompt and must NOT survive into a window
# title or a filename, so there are two accessors, not one.
_FENCE = re.compile(r"«/?untrusted:[^»]*»")


def unfence(text: object) -> str:
    """Human-facing form: markers removed, content unchanged. Never feed this
    to the model — the fence is what marks it as data rather than instruction."""
    return _FENCE.sub("", str(text or "")).strip()


@dataclass
class MeetingNow:
    current: list[dict]
    next: dict | None
    warning: str | None = None
    reason: str | None = None          # why nothing came back, when nothing did
    legend: str | None = None          # the server's explanation of its fence

    @property
    def ok(self) -> bool:
        return self.reason is None

    def title(self) -> str | None:
        """For the HUD and the transcript filename — unfenced, display-safe."""
        e = (self.current[0] if self.current else None) or self.next
        return unfence(e.get("title")) if e else None

    def note(self) -> str | None:
        """One line of calendar context for the brain. Keeps the fence, and
        carries the server's legend so the model knows what the fence means."""
        if self.current:
            e = self.current[0]
            who = f", {e.get('attendees_count') or e.get('attendees') or 0} attendees" \
                if (e.get("attendees_count") or e.get("attendees")) else ""
            line = f"In progress: {e.get('title')} ({e.get('account')}{who})."
        elif self.next:
            line = f"Next up: {self.next.get('title')} at {self.next.get('start')}."
        else:
            return None
        return f"{line}\n{self.legend}" if self.legend else line


def _parse_iso(s: Any) -> datetime | None:
    if not s or not isinstance(s, str):
        return None
    txt = s.replace("Z", "+00:00")
    try:
        dt = datetime.fromisoformat(txt)
    except ValueError:
        try:
            dt = datetime.fromisoformat(txt[:19])
        except ValueError:
            return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _epoch(s: Any) -> float | None:
    dt = _parse_iso(s)
    return dt.timestamp() if dt else None


def available(mcp_config: Path) -> dict[str, str]:
    """Declared connectors and their transport — for the HUD's status view."""
    out = {}
    for name, spec in load_servers(mcp_config).items():
        out[name] = "http" if (spec.get("type") == "http" or spec.get("url")) else "stdio"
    return out


def calendar_snapshot(mcp_config: Path, grace_minutes: int = 5,
                      timeout: float = 25.0) -> MeetingNow:
    servers = load_servers(mcp_config)
    spec = servers.get("calendar")
    if not spec:
        return MeetingNow([], None, reason="no `calendar` server in .mcp.json")

    try:
        with StdioMcpClient("calendar", spec, cwd=mcp_config.parent, timeout=timeout) as c:
            tools = set(c.list_tools())

            if "calendar_current_meeting" in tools:
                data = c.call("calendar_current_meeting", {"grace_minutes": grace_minutes})
                if isinstance(data, dict):
                    return MeetingNow(
                        current=list(data.get("current") or []),
                        next=data.get("next"),
                        warning=data.get("warning"),
                        legend=data.get("_untrusted_note"),
                    )

            if "calendar_list_events" not in tools:
                return MeetingNow([], None, reason="calendar server exposes no readable event tool")

            now = time.time()
            data = c.call("calendar_list_events", {
                "time_min": datetime.fromtimestamp(now - 3600, timezone.utc).isoformat(),
                "time_max": datetime.fromtimestamp(now + 6 * 3600, timezone.utc).isoformat(),
            })
    except McpError as e:
        return MeetingNow([], None, reason=str(e))
    except Exception as e:
        return MeetingNow([], None, reason=f"{type(e).__name__}: {e}")

    if not isinstance(data, dict):
        return MeetingNow([], None, reason="calendar returned an unreadable payload")

    events = [e for e in (data.get("events") or []) if not e.get("all_day")]
    warning = data.get("warning")
    if data.get("errors") and not warning:
        warning = "Some calendar accounts failed to read — an unreadable calendar is not an empty one."

    now = time.time()
    grace = grace_minutes * 60
    current, upcoming = [], []
    for e in events:
        s, en = _epoch(e.get("start")), _epoch(e.get("end"))
        if s is None:
            continue
        if en is None:
            en = s + 1800
        if s - grace <= now <= en:
            current.append({**e, "minutes_elapsed": round((now - s) / 60),
                            "minutes_remaining": round((en - now) / 60)})
        elif s > now:
            upcoming.append({**e, "minutes_until": round((s - now) / 60)})

    current.sort(key=lambda e: _epoch(e.get("start")) or 0)
    upcoming.sort(key=lambda e: _epoch(e.get("start")) or 0)

    if not events and not warning and not data.get("accounts_checked"):
        return MeetingNow([], None, reason="no calendar account is authorized yet")

    return MeetingNow(current=current, next=(upcoming[0] if upcoming else None),
                      warning=warning, legend=data.get("_untrusted_note"))
