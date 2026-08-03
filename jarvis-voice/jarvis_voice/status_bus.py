"""Single source of truth for runtime/status.json.

The Next.js UI polls this file at /api/status. Everything that wants to surface
its state to the cockpit goes through StatusBus.update().

Atomic write (tmp + os.replace) so partial reads can't corrupt the JSON.
"""
from __future__ import annotations

import json
import logging
import os
import threading
import time
from pathlib import Path
from typing import Any, Optional

log = logging.getLogger("jarvis_voice.status_bus")

_RUNTIME_DIR = Path(__file__).resolve().parents[1] / "runtime"
_STATUS_FILE = _RUNTIME_DIR / "status.json"
_AGENTS = (
    "mercedes", "aston", "bmw", "lambo", "bugatti", "ferrari", "bolt",
    "midas", "pagani", "extro", "ford", "kenny", "nissan",
    "ultron", "vision", "structuro",
    # Chiefs of staff + outbound channel team. These have NO Hermes profile —
    # they run via the `claude` engine (.claude/agents/<code>.md). Added so the
    # /dash cockpit tracks them and the bus can route to them. See
    # subagent_client._CLAUDE_ONLY_AGENTS.
    "rolls", "maybach", "dyno", "cruise", "apex", "paddock", "spark",
)


class StatusBus:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._state: dict[str, Any] = {
            "online": True,
            "started_at": time.time(),
            "main": "idle",
            "last_wake": None,
            "last_utterance": None,
            "last_response": None,
            # mic_amp/tts_amp: normalized RMS in [0, 1] for live audio reactivity
            # on the UI side. Updated at ~15 Hz during recording / playback;
            # decay-to-zero handled by the audio path, not the bus.
            "mic_amp": 0.0,
            "tts_amp": 0.0,
            "agents": {
                a: {"state": "idle", "last_run": None, "last_brief": None, "last_error": None}
                for a in _AGENTS
            },
            "pending_escalations": [],
            "pending_questions": [],
        }
        _RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
        self._flush()

    def update(self, **fields: Any) -> None:
        with self._lock:
            self._state.update(fields)
            self._flush()

    def set_agent(self, codename: str, **fields: Any) -> None:
        if codename not in _AGENTS:
            log.warning("Unknown agent codename: %s", codename)
            return
        with self._lock:
            self._state["agents"][codename].update(fields)
            self._flush()

    def set_amp(self, channel: str, value: float) -> None:
        """Hot-path amplitude write. Called at ~15 Hz from the audio threads.

        `channel` is "mic" or "tts". The bus rounds + clamps and skips the
        flush if the value is unchanged at three decimal places — keeps the
        SSE delta dedupe and disk I/O honest under bursty input.
        """
        key = "mic_amp" if channel == "mic" else "tts_amp" if channel == "tts" else None
        if key is None:
            return
        v = 0.0 if value < 0 else 1.0 if value > 1 else float(value)
        v = round(v, 3)
        with self._lock:
            if self._state.get(key) == v:
                return
            self._state[key] = v
            self._flush()

    def set_agent_error(self, codename: str, error: str | None) -> None:
        """Set last_error + state='error' atomically (or clear on None)."""
        if codename not in _AGENTS:
            return
        with self._lock:
            if error is None:
                # Clearing the message alone would leave state=='error' and the
                # cockpit badge red with nothing behind it. Drop the state too —
                # "cleared" has to mean cleared on both fields or the caller has
                # no way to actually un-flag an agent.
                self._state["agents"][codename]["last_error"] = None
                if self._state["agents"][codename].get("state") == "error":
                    self._state["agents"][codename]["state"] = "idle"
            else:
                self._state["agents"][codename]["last_error"] = error[:240]
                self._state["agents"][codename]["state"] = "error"
            self._flush()

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            return json.loads(json.dumps(self._state))

    def _flush(self) -> None:
        tmp = _STATUS_FILE.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(self._state, indent=2), encoding="utf-8")
        os.replace(tmp, _STATUS_FILE)


def status_file() -> Path:
    """Path to status.json.

    Exposed so the AgentBusWatcher can compare what's on disk against what the
    daemon holds in memory without hard-coding the path a second time.
    """
    return _STATUS_FILE


_singleton: Optional[StatusBus] = None


def get_bus() -> StatusBus:
    global _singleton
    if _singleton is None:
        _singleton = StatusBus()
    return _singleton
