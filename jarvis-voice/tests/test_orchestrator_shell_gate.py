"""Tests for the orchestrator's shell privilege gate (channel binding).

Shell is VOICE-ONLY. The text channels (HTTP cockpit, SMS, email) must never
reach the Windows shell. The original gate read `self._current_channel`, a
mutable instance var shared across every channel's worker thread — a TOCTOU
hole where a concurrent voice handle() (or the finally-block reset to "voice")
could flip it to "voice" between a text request entering and the gate firing,
letting the text channel borrow shell authority. [Ultron P0, 2026-06-30]

The fix threads the originating channel as an explicit per-request ARGUMENT
through handle() -> _llm_path() -> _shell(), so the gate evaluates the same
channel that initiated the command. These tests pin that invariant: if anyone
reverts the gate to read shared state, the race test below goes red.
"""
from __future__ import annotations

import inspect
from pathlib import Path

import pytest

from jarvis_voice import orchestrator as orch_mod
from jarvis_voice.orchestrator import Orchestrator, ShellSettings


def _bare_orchestrator(*, current_channel: str) -> Orchestrator:
    """Build an Orchestrator without its heavy constructor.

    Only the attributes `_shell` touches are populated. `_current_channel` is
    set to simulate whatever a *concurrent* call on another channel's worker
    thread may have left in the shared instance var.
    """
    o = object.__new__(Orchestrator)
    o.shell_cfg = ShellSettings(
        enabled=True,
        allowlist=["echo"],
        confirm_before_run=False,
        timeout_s=5,
    )
    o.on_confirm = None
    o.repo_root = Path(".")
    o._current_channel = current_channel
    return o


class _FakeShellResult:
    summary = "ran"


def test_shell_channel_is_keyword_only_and_required():
    """The gate's authority must be passed in, never defaulted.

    A default would fail-OPEN: a future caller that forgets the arg would get
    the default. Keyword-only + no default forces every caller to bind the
    originating channel explicitly.
    """
    sig = inspect.signature(Orchestrator._shell)
    param = sig.parameters["channel"]
    assert param.kind is inspect.Parameter.KEYWORD_ONLY
    assert param.default is inspect.Parameter.empty, "channel must have no default (fail-closed)"


def test_text_channel_refused_even_when_shared_state_says_voice(monkeypatch):
    """The race, reproduced: shared state lies and says 'voice', but the
    request originated on 'text'. The gate MUST refuse — it reads the arg.

    If this goes red, the gate has been reverted to self._current_channel and
    the TOCTOU privilege-escalation hole is back open.
    """
    o = _bare_orchestrator(current_channel="voice")  # concurrent voice call clobbered it

    def _boom(*a, **k):  # shell must NOT be reached on a text request
        raise AssertionError("shell_execute reached from a text channel")

    monkeypatch.setattr(orch_mod, "shell_execute", _boom)

    result = o._shell("echo pwned", channel="text")
    assert result.action == "noop"
    assert "voice-only" in result.spoken.lower()


@pytest.mark.parametrize("channel", ["text", "sms", "email", "", "http", "unknown"])
def test_only_exact_voice_is_allowed_fail_closed(channel, monkeypatch):
    """Fail-closed: anything that is not exactly 'voice' is denied, regardless
    of what the shared instance var holds."""
    o = _bare_orchestrator(current_channel="voice")
    monkeypatch.setattr(
        orch_mod, "shell_execute",
        lambda *a, **k: (_ for _ in ()).throw(AssertionError("shell reached")),
    )
    result = o._shell("echo x", channel=channel)
    assert result.action == "noop"


def test_voice_request_allowed_even_when_shared_state_says_text(monkeypatch):
    """The benign opposite race: a legit voice command must still run even if a
    concurrent text call left self._current_channel == 'text'. Proves the fix
    is behavior-preserving for legitimate flows, not just restrictive."""
    o = _bare_orchestrator(current_channel="text")  # concurrent text call clobbered it
    monkeypatch.setattr(orch_mod, "shell_execute", lambda *a, **k: _FakeShellResult())

    result = o._shell("echo hello", channel="voice")
    assert result.action == "shell"
    assert result.detail["result"] is not None


def test_disabled_shell_short_circuits_before_channel_check(monkeypatch):
    """Shell disabled is denied regardless of channel — defense in depth."""
    o = _bare_orchestrator(current_channel="voice")
    o.shell_cfg = ShellSettings(enabled=False, allowlist=[], confirm_before_run=False, timeout_s=5)
    monkeypatch.setattr(
        orch_mod, "shell_execute",
        lambda *a, **k: (_ for _ in ()).throw(AssertionError("shell reached")),
    )
    result = o._shell("echo x", channel="voice")
    assert result.action == "noop"
    assert "disabled" in result.spoken.lower()
