"""Voice-gated Windows shell execution.

Three layers of safety:
  1. Hard deny-list — regexes that never run regardless of allowlist.
  2. Allowlist — glob patterns from config.shell.allowlist.
  3. Spoken confirmation — JARVIS reads the command back, awaits a "yes"
     before running. The confirmation listener is supplied by the caller
     (orchestrator) so we don't pull TTS/Whisper into this module.

Output: subprocess result is logged + appended to inbox.md as [SHELL] or
[SHELL-DENIED]. Stdout summary is returned for TTS readback.
"""
from __future__ import annotations

import datetime as _dt
import fnmatch
import logging
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

log = logging.getLogger("jarvis_voice.shell_exec")

# Patterns that NEVER run, even if the allowlist matches.
_HARD_DENY = [
    re.compile(p, re.IGNORECASE)
    for p in (
        r"\brm\b",
        r"\brmdir\b",
        r"\bdel\b",
        r"\berase\b",
        r"\bformat\b",
        r"\bdiskpart\b",
        r"\bshutdown\b",
        r"\brestart-computer\b",
        r"\bstop-computer\b",
        r"\breg\s+delete\b",
        r"\btaskkill\b",
        r"\bnet\s+user\b",
        r"\bcipher\b",
        r"\bsfc\b",
        r"\bbcdedit\b",
        r"\battrib\b",
        r"\bicacls\b",
        r":\(\)\{",          # fork bomb
        r"powershell.*-enc",
        r"curl.*\|\s*(sh|bash|powershell)",
    )
]


@dataclass(frozen=True)
class ShellResult:
    command: str
    ran: bool                  # True if subprocess actually ran
    reason: str                # "ok" | "denied:hard" | "denied:not_allowlisted" | "denied:user_cancel" | "error"
    returncode: Optional[int]
    stdout: str
    stderr: str
    summary: str               # TTS-friendly one-line summary


def is_hard_denied(cmd: str) -> bool:
    return any(p.search(cmd) for p in _HARD_DENY)


def is_allowlisted(cmd: str, allowlist: list[str]) -> bool:
    cmd_lower = cmd.strip().lower()
    return any(fnmatch.fnmatchcase(cmd_lower, pat.lower()) for pat in allowlist)


def _log_to_inbox(vault_root: Path, cmd: str, tag: str, detail: str = "") -> None:
    inbox = vault_root / "inbox.md"
    ts = _dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    line = f"- [{ts}] [{tag}] `{cmd}`"
    if detail:
        line += f" — {detail}"
    line += "\n"
    try:
        with inbox.open("a", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        log.exception("Failed to append to inbox: %s", inbox)


def execute(
    cmd: str,
    *,
    vault_root: Path,
    allowlist: list[str],
    confirm_before_run: bool,
    confirm_fn: Optional[callable] = None,
    timeout_s: int = 30,
) -> ShellResult:
    """Execute cmd if it passes all gates.

    confirm_fn() -> bool: called when confirm_before_run is True. Should TTS
    the command and capture a short user response, returning True for yes.
    """
    cmd = cmd.strip()
    if not cmd:
        return ShellResult(cmd, False, "denied:empty", None, "", "", "Empty command.")

    if is_hard_denied(cmd):
        _log_to_inbox(vault_root, cmd, "SHELL-DENIED", "hard deny-list")
        log.warning("Hard deny: %s", cmd)
        return ShellResult(cmd, False, "denied:hard", None, "", "",
                           "Not on the deny list, sir. Refusing.")

    if not is_allowlisted(cmd, allowlist):
        _log_to_inbox(vault_root, cmd, "SHELL-DENIED", "not on allowlist")
        log.info("Not allowlisted: %s", cmd)
        return ShellResult(cmd, False, "denied:not_allowlisted", None, "", "",
                           "Not on the allowlist, sir. Logged to inbox.")

    if confirm_before_run:
        if confirm_fn is None:
            log.warning("confirm_before_run=True but no confirm_fn provided; refusing.")
            return ShellResult(cmd, False, "denied:no_confirm", None, "", "",
                               "Confirmation required but not wired.")
        if not confirm_fn():
            _log_to_inbox(vault_root, cmd, "SHELL-CANCELLED", "user did not confirm")
            return ShellResult(cmd, False, "denied:user_cancel", None, "", "",
                               "Cancelled, sir.")

    try:
        proc = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout_s,
        )
    except subprocess.TimeoutExpired:
        _log_to_inbox(vault_root, cmd, "SHELL-TIMEOUT", f"{timeout_s}s")
        return ShellResult(cmd, False, "error", None, "", "",
                           f"Timed out after {timeout_s} seconds.")
    except Exception as e:
        _log_to_inbox(vault_root, cmd, "SHELL-ERROR", str(e)[:120])
        return ShellResult(cmd, False, "error", None, "", str(e), f"Error: {e}")

    summary = (
        f"Done (exit {proc.returncode})."
        if proc.returncode == 0
        else f"Exit code {proc.returncode}, sir."
    )
    _log_to_inbox(vault_root, cmd, "SHELL", f"exit={proc.returncode}")
    return ShellResult(
        cmd, True, "ok", proc.returncode, proc.stdout, proc.stderr, summary
    )
