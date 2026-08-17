"""Gated `claude -p` dispatch path for the hermes-mail email-triage agent.

WHY THIS IS NOT A HERMES DISPATCH (unlike the other 15 agents)
-------------------------------------------------------------
`subagent_client.py` shells out to `hermes --profile <code>`. Hermes profiles
can only reach the MCP servers they declare themselves (e.g. Canva via
`mcp-remote` on midas/pagani). They CANNOT reach the **claude.ai Gmail
connector** (`mcp__claude_ai_Gmail__*`) — that connector is a first-party
Claude-Code / claude.ai capability, retained only by `claude -p` on a box that
is logged into Kenneth's claude.ai account (see memory
`project_headless_claude_connectors`). So triage dispatches through
`claude -p --agent hermes-mail`, NOT through Hermes. The park-note step that
said "register hermes-mail on a Cerebras bucket" was the Hermes path and is
wrong for this agent — Cerebras can't read Gmail.

THE SECURITY GATE (P1 -> P0 enforcement point)
----------------------------------------------
`GMAIL_ALLOWLIST` below is the entire blast-radius control. With drafts-only +
these 7 read/label/draft verbs and NOTHING else, a successful prompt injection
yields at worst a BAD DRAFT a human catches. The Gmail connector has no "send"
verb, so drafts-only is enforced by the toolset, not just the prompt. The
moment a send verb, Bash, Write, or any other tool is added here, the injection
finding escalates P1 -> P0 (a crafted email becomes an autonomous action
trigger). `_assert_gate()` runs at import and refuses to load if the allowlist
is ever widened past the frozen set or contains a forbidden action word. This
mirrors the hard-gate comment in `.claude/agents/hermes-mail.md` and the spec
§3 gate (`JARVIS/wiki/raw/agents/ultron/2026-06-09-email-triage-hermes-agent-spec.md`).

THE SANITIZER IN THE LOOP
-------------------------
`fence_thread()` routes any thread fields fetched in the orchestration layer
through `mail_sanitizer.fence_untrusted_email()` before they reach the model, so
sender-controlled text arrives as nonce-fenced USER-role data. This is the
choke point that makes the Odysseus PART-4 system-role injection bug
unrepresentable (see `mail_sanitizer.py`).

NOT AUTO-WIRED. This module is intentionally not called from any cron, channel,
or scheduler. The live path is a MANUAL run + Kenneth reading the one-thread
result (the human gate is load-bearing — spec §4 residual risk). Wiring a cron
is a deliberate, later step that only follows a clean manual verify.
"""
from __future__ import annotations

import datetime as _dt
import json
import logging
import os
import shutil
import subprocess
from pathlib import Path
from typing import Optional

from .mail_sanitizer import FencedEmail, fence_untrusted_email

log = logging.getLogger("jarvis_voice.mail_triage_dispatch")

# ──────────────────────────────────────────────────────────────────────────
# THE ALLOWLIST — the security gate. Read the module docstring before editing.
# Exactly these 7 Gmail MCP verbs. No send. No Bash. No Write. No other MCP.
# ──────────────────────────────────────────────────────────────────────────
_GMAIL = "mcp__claude_ai_Gmail__"

GMAIL_READ_TOOLS = (
    _GMAIL + "search_threads",
    _GMAIL + "get_thread",
    _GMAIL + "list_labels",
)
GMAIL_LABEL_TOOLS = (
    _GMAIL + "label_thread",
    _GMAIL + "label_message",
    _GMAIL + "create_label",
)
GMAIL_DRAFT_TOOLS = (_GMAIL + "create_draft",)

# The complete, frozen tool allowlist passed to `claude -p --allowedTools`.
GMAIL_ALLOWLIST: tuple[str, ...] = GMAIL_READ_TOOLS + GMAIL_LABEL_TOOLS + GMAIL_DRAFT_TOOLS

# The exact expected set — _assert_gate() refuses to load if reality drifts.
_EXPECTED_ALLOWLIST = frozenset(
    {
        _GMAIL + "search_threads",
        _GMAIL + "get_thread",
        _GMAIL + "list_labels",
        _GMAIL + "label_thread",
        _GMAIL + "label_message",
        _GMAIL + "create_label",
        _GMAIL + "create_draft",
    }
)

# Action words that must NEVER appear in an allowlisted verb. A Gmail "send",
# "trash"/"delete", or any shell/file/exec verb crosses the P1->P0 gate.
_FORBIDDEN_SUBSTRINGS = (
    "send",
    "trash",
    "delete",
    "archive",
    "bash",
    "shell",
    "exec",
    "write",
    "subprocess",
    "terminal",
    "command",
)


class TriageGateError(RuntimeError):
    """Raised when the tool allowlist has been widened past the frozen gate."""


def _assert_gate() -> None:
    """Fail closed if the allowlist drifts from the frozen 7-verb set.

    Runs at import and again inside every command build, so neither a code edit
    nor a runtime monkeypatch can widen the surface without tripping this.
    """
    actual = set(GMAIL_ALLOWLIST)
    if len(GMAIL_ALLOWLIST) != len(actual):
        raise TriageGateError("hermes-mail allowlist contains duplicates")
    if actual != set(_EXPECTED_ALLOWLIST):
        extra = actual - set(_EXPECTED_ALLOWLIST)
        missing = set(_EXPECTED_ALLOWLIST) - actual
        raise TriageGateError(
            f"hermes-mail allowlist drift — extra={sorted(extra)} missing={sorted(missing)}. "
            "Widening this set crosses the P1->P0 gate; that needs a fresh "
            "threat-model pass and a decisions/ entry, not a code edit."
        )
    for verb in GMAIL_ALLOWLIST:
        if not verb.startswith(_GMAIL):
            raise TriageGateError(f"non-Gmail-MCP tool in allowlist: {verb!r}")
        low = verb.lower()
        for bad in _FORBIDDEN_SUBSTRINGS:
            if bad in low:
                raise TriageGateError(
                    f"forbidden action word {bad!r} in allowlisted verb {verb!r} — "
                    "this is the autosend/tool escalation the gate exists to stop."
                )


# Enforce at import. If someone ships a widened allowlist, the module won't load.
_assert_gate()


# ──────────────────────────────────────────────────────────────────────────
# Sanitizer-in-the-loop: pre-fence thread fields before they reach the model.
# ──────────────────────────────────────────────────────────────────────────


def fence_thread(
    *,
    body: Optional[str] = None,
    subject: Optional[str] = None,
    sender_name: Optional[str] = None,
    sender_addr: Optional[str] = None,
    attachment_text: Optional[str] = None,
    attachment_name: Optional[str] = None,
    attachment_mime: Optional[str] = None,
    thread_context: Optional[str] = None,
) -> FencedEmail:
    """Route one inbound thread's untrusted fields through the choke-point
    sanitizer. Returns a `FencedEmail` whose only content accessor is
    `.user_message` (role hardcoded "user"). Delegates entirely to
    `mail_sanitizer.fence_untrusted_email` — no second, un-hardened path."""
    return fence_untrusted_email(
        body=body,
        subject=subject,
        sender_name=sender_name,
        sender_addr=sender_addr,
        attachment_text=attachment_text,
        attachment_name=attachment_name,
        attachment_mime=attachment_mime,
        thread_context=thread_context,
    )


# ──────────────────────────────────────────────────────────────────────────
# Command construction — the verifiable surface of the security gate.
# ──────────────────────────────────────────────────────────────────────────

# Hard cap per dispatch (triage of a small thread set should be well under this).
_DISPATCH_TIMEOUT_S = 240

# Routine triage is classification, not reasoning — default to a cheap, fast
# model. Bump to a sonnet/opus id via the `model` param if phishing/urgency
# nuance starts slipping. (A single Opus run measured ~$0.67; Haiku is far
# cheaper for the same read-only classify.)
_DEFAULT_MODEL = "claude-haiku-4-5-20251001"

# Read-only operating posture (shipped 2026-06-10): the claude.ai Gmail
# connector grants only read scopes, so label/draft writes fail at the OAuth
# layer regardless of the allowlist. Read-only mode passes ONLY the 3 read verbs
# — a tighter surface than the full gate and a match for what actually works.
# The full GMAIL_ALLOWLIST (7) stays the designed gate for if/when a write-scoped
# Gmail MCP (Path 2) is added; call build with read_only=False to use it then.
READ_ONLY_TOOLS = GMAIL_READ_TOOLS


def build_triage_command(
    prompt: str,
    *,
    claude_exe: str = "claude",
    permission_mode: str = "dontAsk",
    output_json: bool = True,
    read_only: bool = True,
    model: Optional[str] = _DEFAULT_MODEL,
) -> list[str]:
    """Build the exact `claude -p` argv for a hermes-mail triage run.

    The allowlist is re-checked here (`_assert_gate`) so a runtime monkeypatch
    of GMAIL_ALLOWLIST can't slip a widened surface into a live command.

    Notably this NEVER emits `--dangerously-skip-permissions`. In headless `-p`
    mode a tool that is not allow-listed cannot be granted (there is no
    interactive prompt), so the allowlist is a hard deny of everything else.

    NOTE: the precise `--allowedTools` arg form and the `--permission-mode`
    value should be confirmed against `claude --help` on the installed version
    during the manual verify; the allowlist *content* is what the unit tests pin.
    """
    _assert_gate()
    if not prompt or not prompt.strip():
        raise ValueError("empty triage prompt")
    tools = READ_ONLY_TOOLS if read_only else GMAIL_ALLOWLIST
    cmd = [claude_exe, "-p", prompt, "--agent", "hermes-mail"]
    # Space-joined single argument — the most widely-compatible --allowedTools form.
    cmd += ["--allowedTools", " ".join(tools)]
    if model:
        cmd += ["--model", model]
    if permission_mode:
        cmd += ["--permission-mode", permission_mode]
    if output_json:
        cmd += ["--output-format", "json"]
    # Defense in depth: assert no dangerous flag ever leaks into the argv.
    joined = " ".join(cmd).lower()
    if "skip-permission" in joined or "--dangerously" in joined:
        raise TriageGateError("refusing to build a permission-skipping triage command")
    return cmd


def _resolve_claude_exe() -> str:
    on_path = shutil.which("claude")
    if on_path:
        return on_path
    raise RuntimeError(
        "claude CLI not found on PATH. Triage rides the claude.ai Gmail "
        "connector via `claude -p`, which requires Claude Code installed and "
        "logged into Kenneth's claude.ai account on this box."
    )


def dispatch_triage(
    prompt: str,
    *,
    repo_root: Path,
    permission_mode: str = "dontAsk",
    timeout_s: int = _DISPATCH_TIMEOUT_S,
    claude_exe: Optional[str] = None,
    write_log: bool = True,
    read_only: bool = True,
    model: Optional[str] = _DEFAULT_MODEL,
) -> dict:
    """Run one hermes-mail triage pass via `claude -p` and return the parsed
    result. Writes the triage log to JARVIS/wiki/raw/agents/hermes-mail/triage/ when
    `write_log` is set.

    This is the MANUAL entry point for Kenneth's one-thread verify (spec §4).
    It is not called by any cron/channel — wiring a cadence is a later, separate
    decision that follows a clean verify.
    """
    exe = claude_exe or _resolve_claude_exe()
    cmd = build_triage_command(
        prompt,
        claude_exe=exe,
        permission_mode=permission_mode,
        read_only=read_only,
        model=model,
    )

    n_tools = len(READ_ONLY_TOOLS if read_only else GMAIL_ALLOWLIST)
    log.info("hermes-mail triage dispatch (read_only=%s, %d-verb allowlist)", read_only, n_tools)
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout_s,
        cwd=str(repo_root),
        check=False,
    )
    if proc.returncode != 0:
        err = (proc.stderr or "").strip()[:500]
        raise RuntimeError(f"hermes-mail triage failed (exit {proc.returncode}): {err}")

    raw = (proc.stdout or "").strip()
    if not raw:
        raise RuntimeError("hermes-mail triage returned empty output")

    # `--output-format json` wraps the agent text in a result envelope.
    try:
        envelope = json.loads(raw)
        result_text = envelope.get("result", raw) if isinstance(envelope, dict) else raw
    except json.JSONDecodeError:
        envelope = {"result": raw}
        result_text = raw

    # COST LEDGER (2026-08-17). Triage runs on the same Anthropic budget as every
    # scheduled agent and was invisible to runtime/agent-usage.log. Draft-only
    # still costs money. Best-effort: never fail a completed triage on a log write.
    try:
        from .usage_ledger import ledger_from_envelope

        ledger_from_envelope(
            "hermes-mail", "triage",
            envelope if isinstance(envelope, dict) and "total_cost_usd" in envelope else None,
            extra={"read_only": str(bool(read_only)).lower()},
            repo_root=repo_root,
            fallback_detail="triage output was not a cost envelope; cost UNKNOWN, not zero",
        )
    except Exception:
        log.debug("usage ledger write failed for hermes-mail triage", exc_info=True)

    if write_log and result_text:
        _write_triage_log(repo_root, result_text)
    return envelope if isinstance(envelope, dict) else {"result": result_text}


# ──────────────────────────────────────────────────────────────────────────
# Path 2 bridge — apply the read-only agent's decisions via the SEND-LESS Node
# executor. The agent never gets a write tool; this trusted bridge is the only
# write path and it cannot send (see jarvis-ui/apps/web/scripts/gmail-apply.mjs).
# ──────────────────────────────────────────────────────────────────────────


def gmail_apply_script(repo_root: Path) -> Path:
    """Path to the send-less Gmail executor."""
    return repo_root / "jarvis-ui" / "apps" / "web" / "scripts" / "gmail-apply.mjs"


def gmail_actions_payload(actions: list[dict]) -> str:
    """The exact JSON piped to the executor's stdin. Pure — unit-testable."""
    return json.dumps({"actions": list(actions)})


def apply_gmail_actions(
    actions: list[dict],
    *,
    repo_root: Path,
    node_exe: str = "node",
    timeout_s: int = 60,
) -> dict:
    """Apply triage write actions (labels + drafts) via the trusted send-less
    executor. `actions` is a list of {threadId, labels?, draft?} dicts — already
    structured by the dispatch layer, NEVER raw email. Returns the executor's
    parsed result. Raises if the script is missing or the run fails.

    This is gated behind Path 2 (a Gmail-scoped GMAIL_REFRESH_TOKEN); until that
    token exists the executor returns an auth error, which surfaces here.
    """
    script = gmail_apply_script(repo_root)
    if not script.exists():
        raise FileNotFoundError(f"gmail-apply.mjs not found at {script}")
    proc = subprocess.run(
        [node_exe, str(script)],
        input=gmail_actions_payload(actions),
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=timeout_s,
        cwd=str(script.parent.parent),  # apps/web — so the executor finds .env.local
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"gmail-apply failed (exit {proc.returncode}): "
            f"{(proc.stderr or proc.stdout or '').strip()[:400]}"
        )
    return json.loads(proc.stdout or "{}")


def _write_triage_log(repo_root: Path, result_text: str) -> Path:
    """Save the agent's triage rows under its own vault subtree (the only place
    hermes-mail output is allowed to land)."""
    date = _dt.datetime.now().strftime("%Y-%m-%d")
    # Canonical Obsidian vault is <repo_root>/JARVIS/wiki/ (matches the agent's
    # output contract in .claude/agents/hermes-mail.md and HybridRetriever's
    # vault root). NOT the stray root-level wiki/.
    out_dir = repo_root / "JARVIS" / "wiki" / "raw" / "agents" / "hermes-mail" / "triage"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{date}.md"
    # The agent's output already carries its own "# Email triage — <date>" header
    # (per the .claude/agents/hermes-mail.md output contract) — do NOT add a
    # second one. On a same-day re-run, separate the appended block with a rule.
    sep = "\n\n---\n\n" if path.exists() else ""
    with path.open("a", encoding="utf-8") as f:
        f.write(sep + result_text.rstrip() + "\n")
    return path
