"""Bridge agent lifecycle events to the jarvis-ui event bus (port 8300).

The web orb's satellite agents light up off a WebSocket bus fed by HTTP
`POST /emit`. Dispatch happens here in jarvis-voice (SubagentClient → Hermes),
across every channel — voice, Telegram, and the web orb's /respond — so this
is the single place that knows when an agent starts, finishes, or errors.

Fire-and-forget on a daemon thread: if the bus is offline (orb not open), the
POST fails silently and dispatch is unaffected. The orbs just don't light up.
"""
from __future__ import annotations

import json
import logging
import os
import threading
import urllib.request

log = logging.getLogger("jarvis_voice.events_bridge")

_BUS_URL = os.environ.get("EVENT_BUS_URL", "http://127.0.0.1:8300").rstrip("/")


def emit(event: dict) -> None:
    """POST a JarvisEvent to the bus without blocking the caller.

    Expected shapes (see jarvis-ui/apps/events/types.ts):
      {"type": "agent.dispatched", "agent", "correlationId", "task", "ts"}
      {"type": "agent.complete",   "agent", "correlationId", "ts"}
      {"type": "agent.error",      "agent", "correlationId", "error", "ts"}
    """
    def _send() -> None:
        try:
            data = json.dumps(event).encode("utf-8")
            req = urllib.request.Request(
                f"{_BUS_URL}/emit",
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            urllib.request.urlopen(req, timeout=2).read()
        except Exception:
            # Bus offline (orb not open) is expected and fine.
            pass

    threading.Thread(target=_send, daemon=True, name="events-emit").start()
