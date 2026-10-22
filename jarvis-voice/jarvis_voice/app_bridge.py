"""App-account bridge — read Kenneth's cloud accounts via the local `claude` CLI.

Phase 1 of phone-JARVIS app access (decisions/2026-06-05-phone-jarvis-app-access.md).

The jarvis-voice orchestrator has no credentials for Gmail / Calendar / Drive.
The local `claude` CLI does — the claude.ai MCP connectors are authorized on this
box (verified 2026-06-05: `claude -p` reads a real Calendar event once the tool is
allow-listed). So we shell out to:

    claude -p "<task>" --allowedTools <read-only connector tools…>

and hand the text answer back to whatever channel asked (text / voice).

READ-ONLY BY DESIGN. The allow-list below contains only search / list / get tools —
no send, no create, no delete. Write actions are Phase 3 and must sit behind a
confirm gate (see the decision doc). The allow-list IS the enforcement: even if the
classifier or the model decides to send mail, the tool simply isn't permitted, so
the worst a misfire can do is read.

This bridge dies the day the daemon leaves this claude.ai-logged-in machine (e.g. a
VPS move). That's expected — Path 2 (a dedicated chief-of-staff Hermes profile with
its own OAuth) is the headless-proof successor. This is the fast v1.
"""
from __future__ import annotations

import logging
import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

log = logging.getLogger("jarvis_voice.app_bridge")


# Curated read-only connector allow-list. Adding a tool here is a deliberate act —
# keep it to search / list / get. Anything that mutates an account stays out until
# Phase 3 wires a confirm gate.
_READONLY_TOOLS: tuple[str, ...] = (
    # Gmail (read)
    "mcp__claude_ai_Gmail__search_threads",
    "mcp__claude_ai_Gmail__get_thread",
    "mcp__claude_ai_Gmail__list_labels",
    "mcp__claude_ai_Gmail__list_drafts",
    # Google Calendar (read)
    "mcp__claude_ai_Google_Calendar__list_events",
    "mcp__claude_ai_Google_Calendar__list_calendars",
    "mcp__claude_ai_Google_Calendar__get_event",
    "mcp__claude_ai_Google_Calendar__suggest_time",
    # Google Drive (read)
    "mcp__claude_ai_Google_Drive__search_files",
    "mcp__claude_ai_Google_Drive__read_file_content",
    "mcp__claude_ai_Google_Drive__get_file_metadata",
    "mcp__claude_ai_Google_Drive__list_recent_files",
    # Microsoft 365 (read)
    "mcp__claude_ai_Microsoft_365__outlook_email_search",
    "mcp__claude_ai_Microsoft_365__outlook_calendar_search",
    "mcp__claude_ai_Microsoft_365__find_meeting_availability",
    "mcp__claude_ai_Microsoft_365__read_resource",
    # Spotify (read)
    "mcp__claude_ai_Spotify__get_currently_playing",
    "mcp__claude_ai_Spotify__search",
)

# Remote channels (Teams, SMS, email): calendar + Spotify only. No mail, no files.
_REMOTE_READONLY_TOOLS: tuple[str, ...] = (
    "mcp__claude_ai_Google_Calendar__list_events",
    "mcp__claude_ai_Google_Calendar__get_event",
    "mcp__claude_ai_Google_Calendar__list_calendars",
    "mcp__claude_ai_Google_Calendar__suggest_time",
    "mcp__claude_ai_Microsoft_365__outlook_calendar_search",
    "mcp__claude_ai_Spotify__get_currently_playing",
)

# Built-ins the sub-Claude may hold at all (availability allowlist). ToolSearch is
# needed to load connector schemas lazily (`--tools ""` loads ~200 inline).
_APP_QUERY_BUILTINS = "ToolSearch"
_APP_QUERY_DENY = (
    "SendMessage", "ListAgents", "RemoteTrigger", "PowerShell", "Bash", "Read",
    "Write", "Edit", "WebFetch", "Agent", "Skill", "Workflow", "CronCreate",
)

# Prepended to every task so the sub-Claude answers like JARVIS on a phone:
# real data only, terse, no markdown. The 4-line cap keeps text/voice replies sane.
_BRIEF_PREFIX = (
    "You are JARVIS reading Kenneth's own connected accounts (Gmail, Google "
    "Calendar, Google Drive, Microsoft 365, Spotify) to answer ONE question for "
    "him on his phone. Use the tools to fetch real data — never guess or invent. "
    "Answer in at most 4 short lines of plain text: no markdown headers, no "
    "bullet scaffolding, no preamble like 'According to'. If a connector returns "
    "nothing, say so plainly. Question:\n\n"
)

# Connectors + model round-trip. The spike ran in ~15s; 150s is generous headroom
# for a multi-tool answer (e.g. "summarize my unread from this week").
_DEFAULT_TIMEOUT_S = 150


@dataclass(frozen=True)
class AppQueryResult:
    ok: bool
    answer: str          # spoken/shippable text (the model's reply, or an error line)
    reason: str          # "ok" | "no_cli" | "timeout" | "error"


def _resolve_claude_exe(explicit: Optional[str] = None) -> Optional[str]:
    """Find the `claude` CLI. Prefer an explicit path, then PATH, then ~/.local/bin."""
    if explicit and Path(explicit).exists():
        return explicit
    on_path = shutil.which("claude")
    if on_path:
        return on_path
    fallback = Path.home() / ".local" / "bin" / "claude"
    return str(fallback) if fallback.exists() else None


def query(
    task: str,
    *,
    timeout_s: int = _DEFAULT_TIMEOUT_S,
    claude_exe: Optional[str] = None,
    remote: bool = True,
) -> AppQueryResult:
    """Answer `task` by reading Kenneth's accounts through the local `claude` CLI.

    Soft-fails to a spoken-friendly error line (never raises) so the orchestrator
    can ship the result to any channel without special-casing failure.
    """
    task = (task or "").strip()
    if not task:
        return AppQueryResult(False, "No question to look up, sir.", "error")

    exe = _resolve_claude_exe(claude_exe)
    if exe is None:
        log.warning("app_bridge: claude CLI not found; cannot reach connectors.")
        return AppQueryResult(
            False,
            "I can't reach your accounts from here — the claude CLI isn't on this box.",
            "no_cli",
        )

    prompt = _BRIEF_PREFIX + task
    # Neutral cwd so no stray CLAUDE.md is auto-injected into the sub-Claude.
    cwd = os.environ.get("TEMP") or str(Path.home())
    tools = _REMOTE_READONLY_TOOLS if remote else _READONLY_TOOLS
    argv = [
        exe, "-p", prompt,
        "--tools", _APP_QUERY_BUILTINS,
        "--permission-mode", "dontAsk",
        "--allowedTools", *tools,
        "--disallowedTools", ",".join(_APP_QUERY_DENY),
    ]
    log.info("app_bridge -> claude -p (%d chars, remote=%s)", len(task), remote)
    try:
        proc = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout_s,
            cwd=cwd,
            env=dict(os.environ),
            check=False,
        )
    except subprocess.TimeoutExpired:
        log.error("app_bridge: claude -p timed out after %ds.", timeout_s)
        return AppQueryResult(
            False, "That account lookup took too long and I bailed, sir.", "timeout",
        )
    except Exception:
        log.exception("app_bridge: claude -p failed to launch.")
        return AppQueryResult(False, "Couldn't run the account lookup, sir.", "error")

    if proc.returncode != 0:
        err = (proc.stderr or "").strip()[:300]
        log.error("app_bridge: claude -p exit %d: %s", proc.returncode, err)
        return AppQueryResult(False, "The account lookup errored out, sir.", "error")

    answer = (proc.stdout or "").strip()

    # COST LEDGER (2026-08-17). Connector lookups spend on the same Anthropic
    # budget as every scheduled agent and were invisible to
    # runtime/agent-usage.log. This call deliberately runs with a NEUTRAL cwd so
    # no CLAUDE.md is auto-injected, and it does NOT ask for --output-format json
    # (the answer is spoken back verbatim, and switching the format would change
    # what the voice path reads). So the exact cost is not recoverable here: the
    # row is written with cost_usd=0 and reason=cost_not_captured, which reads as
    # "a call happened, amount unknown" rather than silently as free. Fixing it
    # properly means moving this path to the json envelope -- a change to what the
    # voice layer parses, not a logging change.
    try:
        from .usage_ledger import write_agent_usage

        write_agent_usage(
            "app-bridge", "connector",
            status="ok" if answer else "error",
            reason="cost_not_captured",
            cost_usd=0,
            extra={"chars": len(answer)},
            detail="text output-format; see app_bridge.py for why cost is unknown",
        )
    except Exception:
        log.debug("usage ledger write failed for app_bridge", exc_info=True)

    if not answer:
        return AppQueryResult(False, "Nothing came back from that lookup, sir.", "error")
    return AppQueryResult(True, answer, "ok")
