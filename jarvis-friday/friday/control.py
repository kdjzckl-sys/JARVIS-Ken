"""Loopback control surface — how the rest of JARVIS fires FRIDAY.

Same posture as the other local panels: 127.0.0.1 only, no auth beyond the
loopback bind. It exposes exactly the verbs a voice router or a cron task
needs, and nothing that could reach outside this box.

    GET  /status              -> session state, audio health, connectors
    POST /arm    {title?}     -> arm a session   (this is the "say meeting" path
                                 when it comes from jarvis-voice instead of the mic)
    POST /disarm              -> stop answering, keep the transcript
    POST /ask    {question?}  -> answer now; question optional
    POST /end                 -> close out + write the recap
    POST /show | /hide        -> HUD visibility
"""
from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .config import ControlConfig


def make_server(cfg: ControlConfig, session, hud) -> ThreadingHTTPServer | None:
    if not cfg.enabled:
        return None

    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *_args):        # stdout belongs to the app, not the server
            pass

        def _json(self, code: int, payload: dict) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _body(self) -> dict:
            try:
                n = int(self.headers.get("Content-Length") or 0)
                return json.loads(self.rfile.read(n) or b"{}") if n else {}
            except Exception:
                return {}

        def do_GET(self):
            if self.path.rstrip("/") in ("", "/status"):
                cap = session.capture
                return self._json(200, {
                    "state": session.state,
                    "auto_assist": session.auto,
                    "title": session.meta.title,
                    "armed_by": session.meta.source,
                    "transcript": session.transcript.stats(),
                    "audio": {k: {"device": v.device_name, "live": v.live, "detail": v.detail}
                              for k, v in cap.status.items()},
                    "hearing_other_side": cap.hearing_them(),
                    "last_answer": session.last_answer,
                    "calendar": (None if session.calendar is None else {
                        "ok": session.calendar.ok,
                        "reason": session.calendar.reason,
                        "note": session.calendar.note(),
                    }),
                })
            return self._json(404, {"error": "not found"})

        def do_POST(self):
            route = self.path.rstrip("/").lstrip("/")
            body = self._body()
            if route == "arm":
                session.arm("control", title=body.get("title"))
            elif route == "disarm":
                session.disarm()
            elif route == "ask":
                session.ask("question" if body.get("question") else "ask",
                            body.get("question"), deep=body.get("deep"))
            elif route == "end":
                session.end()
            elif route == "show":
                hud.show()
            elif route == "hide":
                hud.hide()
            else:
                return self._json(404, {"error": f"unknown verb {route!r}"})
            return self._json(200, {"ok": True, "state": session.state})

    try:
        srv = ThreadingHTTPServer((cfg.host, cfg.port), Handler)
    except OSError as e:
        # Port squatted — say so instead of dying. FRIDAY works fine on hotkeys alone.
        print(f"[friday] control server not started: {e}")
        return None
    threading.Thread(target=srv.serve_forever, name="friday-control", daemon=True).start()
    return srv
