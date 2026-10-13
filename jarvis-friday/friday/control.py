"""Loopback control surface — how the rest of JARVIS fires FRIDAY.

Same posture as the other local panels: 127.0.0.1 only, no auth beyond the
loopback bind. It exposes exactly the verbs a voice router or a cron task
needs, and nothing that could reach outside this box.

    GET  /status              -> session state, audio health, connectors
    POST /arm    {title?}     -> arm a session, or resume a paused one (this is
                                 the "say meeting" path when it comes from
                                 jarvis-voice instead of the mic)
    POST /disarm              -> pause: stop listening, keep the transcript
    POST /ask    {question?, deep?} -> answer now; question optional
    POST /end                 -> close out + write the recap (armed or paused)
    POST /show | /hide        -> HUD visibility

A loopback bind is not a browser boundary. Any web page Kenneth has open can
POST to 127.0.0.1, and a DNS-rebinding page can READ from it. So a request that
carries a non-loopback Origin, or a Host header that is not a loopback name, is
refused. Local tools (curl, python, the voice router) send neither and pass.
"""
from __future__ import annotations

import json
import socket
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from .config import ControlConfig

MAX_BODY = 64 * 1024
_LOOPBACK_NAMES = {"127.0.0.1", "localhost", "::1"}


class _Server(ThreadingHTTPServer):
    """No SO_REUSEADDR. On Windows that flag lets a second process bind a port
    that is already listening — a second FRIDAY bound 8360 alongside the first
    and the two split the traffic. SO_EXCLUSIVEADDRUSE also stops any other
    process from stealing the port out from under a running FRIDAY."""

    allow_reuse_address = False
    daemon_threads = True

    def server_bind(self) -> None:
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def _host_name(value: str) -> str:
    v = (value or "").strip().lower()
    if v.startswith("["):                       # [::1]:8360
        return v[1:v.find("]")] if "]" in v else v
    return v.rsplit(":", 1)[0] if v.count(":") == 1 else v


def request_allowed(headers) -> tuple[bool, str]:
    host = headers.get("Host")
    if host is not None and _host_name(host) not in _LOOPBACK_NAMES:
        return False, "non-loopback Host header (DNS rebinding?)"
    origin = headers.get("Origin")
    if origin is not None:
        try:
            name = (urlsplit(origin).hostname or "").lower()
        except ValueError:
            name = ""
        if name not in _LOOPBACK_NAMES:          # includes "null" (sandboxed frames, file://)
            return False, "cross-origin request from a browser"
    return True, ""


def _coerce_deep(value) -> bool | None:
    if value is None:
        return None
    if isinstance(value, str):
        return value.strip().lower() in ("1", "true", "yes", "on")
    return bool(value)


def _text(value, limit: int) -> str | None:
    if value is None:
        return None
    s = str(value).strip()
    return s[:limit] or None


def friday_running(cfg: ControlConfig, timeout: float = 1.0) -> bool:
    """True when a FRIDAY is already answering on the control port."""
    try:
        with urllib.request.urlopen(f"http://{cfg.host}:{cfg.port}/status", timeout=timeout) as r:
            body = json.loads(r.read() or b"{}")
        return isinstance(body, dict) and "state" in body and "hearing_other_side" in body
    except Exception:
        return False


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

        def _guard(self) -> bool:
            ok, why = request_allowed(self.headers)
            if not ok:
                self.close_connection = True
                self._json(403, {"error": why})
            return ok

        def _body(self) -> dict | None:
            """None means the request was already answered (too large)."""
            try:
                n = int(self.headers.get("Content-Length") or 0)
            except ValueError:
                n = 0
            if n > MAX_BODY or n < 0:
                self.close_connection = True
                self._json(413, {"error": f"body over {MAX_BODY} bytes"})
                return None
            if not n:
                return {}
            try:
                data = json.loads(self.rfile.read(n) or b"{}")
            except Exception:
                return {}
            # A JSON array or string used to reach `.get` and kill the handler.
            return data if isinstance(data, dict) else {}

        def do_GET(self):
            if not self._guard():
                return
            if self.path.rstrip("/") in ("", "/status"):
                return self._json(200, session.status_dict())
            return self._json(404, {"error": "not found"})

        def do_POST(self):
            if not self._guard():
                return
            route = self.path.rstrip("/").lstrip("/")
            body = self._body()
            if body is None:
                return
            if route == "arm":
                session.arm("control", title=_text(body.get("title"), 120))
            elif route == "disarm":
                session.disarm()
            elif route == "ask":
                question = _text(body.get("question"), 2000)
                session.ask("question" if question else "ask", question,
                            deep=_coerce_deep(body.get("deep")))
            elif route == "end":
                session.end()
            elif route == "show":
                hud.show()
            elif route == "hide":
                hud.hide()
            else:
                return self._json(404, {"error": f"unknown verb {route[:40]!r}"})
            return self._json(200, {"ok": True, "state": session.state})

    try:
        srv = _Server((cfg.host, cfg.port), Handler)
    except OSError as e:
        # Port squatted — say so instead of dying. FRIDAY works fine on hotkeys alone.
        print(f"[friday] control server not started: {e}")
        return None
    threading.Thread(target=srv.serve_forever, name="friday-control", daemon=True).start()
    return srv
