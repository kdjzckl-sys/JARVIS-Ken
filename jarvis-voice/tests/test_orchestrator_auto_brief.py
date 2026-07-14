"""Tests for the first-JARVIS-of-the-day auto morning brief.

On the first user turn of a new calendar day the orchestrator front-loads the
morning brief onto whatever it answers, so Kenneth hears the day's steer the
moment he fires JARVIS without asking. It must fire exactly once/day (persisted
via a marker file), never double-fire across concurrent channel threads, never
fire mid-converse, and not double-speak when his first utterance WAS "brief".
"""
from __future__ import annotations

import datetime as _dt
import threading
from pathlib import Path

from jarvis_voice import orchestrator as orch_mod
from jarvis_voice.orchestrator import Orchestrator, OrchestratorResult


class _FakeBus:
    def update(self, **k):
        pass


class _FakeSpeaker:
    def __init__(self):
        self.barge_in: list[str] = []

    def say_with_barge_in(self, text):
        self.barge_in.append(text)


def _bare(tmp_path: Path, *, channel: str, speaker=None) -> Orchestrator:
    o = object.__new__(Orchestrator)
    o._converse = None
    o._brief_lock = threading.Lock()
    o._pending_auto_brief = None
    o._brief_marker = tmp_path / "last-brief-served.txt"
    o.vault_path = tmp_path
    o.briefing_cfg = None
    o._current_channel = channel
    o._bus = _FakeBus()
    o.speaker = speaker or _FakeSpeaker()
    o.on_speak = lambda t: None
    return o


def test_primes_brief_and_writes_marker_first_time(tmp_path, monkeypatch):
    monkeypatch.setattr(orch_mod, "build_morning_brief", lambda v, c: "BRIEF-TEXT")
    o = _bare(tmp_path, channel="text")
    o._maybe_prime_auto_brief()
    assert o._pending_auto_brief == "BRIEF-TEXT"
    assert o._brief_marker.read_text(encoding="utf-8").strip() == _dt.date.today().isoformat()


def test_second_call_same_day_does_not_refire(tmp_path, monkeypatch):
    monkeypatch.setattr(orch_mod, "build_morning_brief", lambda v, c: "BRIEF-TEXT")
    o = _bare(tmp_path, channel="text")
    o._maybe_prime_auto_brief()
    o._pending_auto_brief = None  # simulate the first turn having consumed it
    o._maybe_prime_auto_brief()   # same day
    assert o._pending_auto_brief is None


def test_finalize_prepends_brief_on_text(tmp_path):
    o = _bare(tmp_path, channel="text")
    o._pending_auto_brief = "BRIEF-TEXT"
    out = o._finalize(OrchestratorResult("vault_write", "Saved to inbox, sir.", {}))
    assert out.spoken.startswith("Good morning, sir.")
    assert "BRIEF-TEXT" in out.spoken
    assert "Saved to inbox, sir." in out.spoken
    assert out.detail.get("auto_brief") == "BRIEF-TEXT"
    assert o._pending_auto_brief is None  # consumed


def test_finalize_speaks_brief_on_voice(tmp_path):
    sp = _FakeSpeaker()
    o = _bare(tmp_path, channel="voice", speaker=sp)
    o._pending_auto_brief = "BRIEF-TEXT"
    o._finalize(OrchestratorResult("vault_write", "Saved, sir.", {}))
    assert any("BRIEF-TEXT" in s for s in sp.barge_in)
    assert o._pending_auto_brief is None


def test_finalize_does_not_double_when_user_asked_for_brief(tmp_path):
    o = _bare(tmp_path, channel="text")
    o._pending_auto_brief = "BRIEF-TEXT"
    out = o._finalize(OrchestratorResult("speak_brief", "the brief script", {"script": "..."}))
    # consumed silently — no prepend, no double brief
    assert o._pending_auto_brief is None
    assert not out.spoken.startswith("Good morning")


def test_no_prime_during_converse(tmp_path, monkeypatch):
    monkeypatch.setattr(orch_mod, "build_morning_brief", lambda v, c: "BRIEF-TEXT")
    o = _bare(tmp_path, channel="voice")
    o._converse = object()  # a locked converse session is active
    o._maybe_prime_auto_brief()
    assert o._pending_auto_brief is None
    assert not o._brief_marker.exists()


def test_soft_fails_when_build_raises(tmp_path, monkeypatch):
    def _boom(v, c):
        raise RuntimeError("vault unreadable")
    monkeypatch.setattr(orch_mod, "build_morning_brief", _boom)
    o = _bare(tmp_path, channel="text")
    o._maybe_prime_auto_brief()  # must not raise
    assert o._pending_auto_brief is None
