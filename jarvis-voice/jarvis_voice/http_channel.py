"""HTTP text channel — a localhost doorway into the running orchestrator.

Why this exists: the two-way "talk to JARVIS" path for the jarvis-ui cockpit
(and, over a Tailscale tailnet, from a phone browser). The cockpit's Next.js
server POSTs a typed utterance here; we run it through the SAME orchestrator the
voice path uses and return the reply synchronously as JSON. The orchestrator is
channel-agnostic (`handle(channel="text", text_responder=...)`), so this is just
another doorway into the exact same brain the other channels use.

Security model (read before changing the bind):
  - Bound to 127.0.0.1 ONLY. The tailnet never reaches this port directly; the
    only thing that should hit it is the cockpit's Next route running ON the box
    (server-side fetch to localhost). Tailscale exposes the cockpit (:3001),
    not this channel. Keep the bind on loopback.
  - This doorway can drive the full orchestrator — including shell (guarded by
    shell_exec's allowlist + hard deny-list) and vault writes. Treat it as a
    privileged surface: an optional bearer token (config `http.token_env`) is
    required when set, as defense-in-depth on top of the loopback bind.
  - No converse mode over text (decide / coach refuse), same as the other
    channels.

Async note: agent dispatches return immediately with a spoken ack; the agent
finishes after this request returns and its completion flows to the events bus +
status.json, which the cockpit already watches. So the chat shows the ack and
the live feed shows the agent finishing. (A one-shot HTTP request can't receive
a late callback, so text_responder is not used here.)

stdlib only (http.server), same no-SDK ethos as the SMS/email channels.
"""
from __future__ import annotations

import json
import logging
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from .orchestrator import Orchestrator

log = logging.getLogger("jarvis_voice.http_channel")

# Cap the request body so a malformed/huge POST can't balloon memory.
_MAX_BODY_BYTES = 16 * 1024


class HttpChannel:
    """Loopback HTTP bridge into the JARVIS orchestrator.

    Parameters
    ----------
    orchestrator
        The orchestrator to route inbound text through.
    token
        Optional bearer token. When non-empty, every request must carry
        `Authorization: Bearer <token>`; otherwise it's rejected 401. Empty
        disables the check (relies on the loopback bind alone).
    host, port
        Bind address. Defaults to loopback — do NOT bind a routable interface;
        the cockpit reaches this server-side from the same box.
    """

    def __init__(
        self,
        *,
        orchestrator: Orchestrator,
        token: str = "",
        host: str = "127.0.0.1",
        port: int = 8765,
        allow_insecure_no_token: bool = False,
    ) -> None:
        self.orchestrator = orchestrator
        self.token = (token or "").strip()
        self.host = host
        self.port = int(port)
        self.allow_insecure_no_token = bool(allow_insecure_no_token)
        self._server: Optional[ThreadingHTTPServer] = None
        self._thread: Optional[threading.Thread] = None

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def start(self) -> None:
        if self._thread is not None and self._thread.is_alive():
            return
        if self.host not in ("127.0.0.1", "localhost", "::1"):
            # Hard guard: this is a shell/vault-capable surface. Refuse to bind
            # a routable interface — the cockpit reaches it from localhost and
            # Tailscale exposes the cockpit, not this port.
            log.error(
                "HTTP channel NOT starting: refusing non-loopback bind %r. "
                "Keep http.host on 127.0.0.1.", self.host,
            )
            return
        # Fail CLOSED when tokenless. The token gate fail-opens on an empty
        # token (a localhost-dev convenience), but this surface drives shell +
        # vault — and the loopback bind is no defense against the on-box cockpit
        # proxy (the intended caller) or any co-resident process. So refuse to
        # start with no token unless an operator explicitly opts into insecure
        # mode. Converts "forgot the token" from silent-wide-open to won't-run.
        # [Ultron audit P0-1, 2026-06-22]
        if not self.token and not self.allow_insecure_no_token:
            log.error(
                "HTTP channel NOT starting: no token set and this surface drives "
                "shell + vault. Set JARVIS_HTTP_TOKEN (and the matching value in "
                "the cockpit env), or set http.allow_insecure_no_token: true for "
                "localhost-only dev."
            )
            return
        handler = self._make_handler()
        try:
            self._server = ThreadingHTTPServer((self.host, self.port), handler)
        except OSError:
            log.exception("HTTP channel could not bind %s:%d.", self.host, self.port)
            return
        self._thread = threading.Thread(
            target=self._server.serve_forever,
            name="http-channel",
            daemon=True,
        )
        self._thread.start()
        log.info(
            "HTTP channel listening on %s:%d (token=%s).",
            self.host, self.port, "set" if self.token else "none",
        )

    def stop(self) -> None:
        if self._server is not None:
            try:
                self._server.shutdown()
                self._server.server_close()
            except Exception:
                log.exception("HTTP channel shutdown failed.")
            self._server = None

    # ------------------------------------------------------------------
    # HTTP handler
    # ------------------------------------------------------------------

    def _make_handler(self):
        channel = self

        class _Handler(BaseHTTPRequestHandler):
            # Quiet the default stderr request logging; we log deliberately.
            def log_message(self, fmt, *args):  # noqa: ANN001
                return

            def _json(self, code: int, obj: dict) -> None:
                payload = json.dumps(obj).encode("utf-8")
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                try:
                    self.wfile.write(payload)
                except Exception:
                    pass

            def _authorized(self) -> bool:
                if not channel.token:
                    return True
                header = self.headers.get("Authorization", "")
                prefix = "Bearer "
                if not header.startswith(prefix):
                    return False
                import hmac
                return hmac.compare_digest(header[len(prefix):].strip(), channel.token)

            def do_GET(self):  # noqa: N802
                if self.path.split("?", 1)[0] == "/healthz":
                    self._json(200, {"ok": True})
                else:
                    self._json(404, {"ok": False, "error": "not found"})

            def do_POST(self):  # noqa: N802
                if self.path.split("?", 1)[0] != "/handle":
                    self._json(404, {"ok": False, "error": "not found"})
                    return
                if not self._authorized():
                    log.warning("HTTP channel rejected: bad/absent bearer token.")
                    self._json(401, {"ok": False, "error": "unauthorized"})
                    return
                # Require JSON content-type — rejects text/plain "simple requests"
                # and trims the attack surface. [Ultron P2-2]
                ctype = (self.headers.get("Content-Type") or "").split(";", 1)[0].strip().lower()
                if ctype != "application/json":
                    self._json(415, {"ok": False, "error": "content-type must be application/json"})
                    return
                try:
                    length = int(self.headers.get("Content-Length", 0))
                except (TypeError, ValueError):
                    length = 0
                if length > _MAX_BODY_BYTES:
                    self._json(413, {"ok": False, "error": "body too large"})
                    return
                raw = self.rfile.read(length) if length > 0 else b""
                try:
                    body = json.loads(raw.decode("utf-8", "replace")) if raw else {}
                except json.JSONDecodeError:
                    self._json(400, {"ok": False, "error": "invalid JSON"})
                    return
                text = (body.get("text") or "").strip() if isinstance(body, dict) else ""
                if not text:
                    self._json(400, {"ok": False, "error": "text is required"})
                    return

                # Log length only — the utterance can carry vault-grade content
                # (private notes, client info). Don't write it to disk. [Ultron P2-3]
                log.info("http <- (%d chars)", len(text))
                try:
                    result = channel.orchestrator.handle(text, channel="text")
                except Exception:
                    log.exception("Orchestrator failed on HTTP message.")
                    self._json(
                        500,
                        {"ok": False, "error": "orchestrator error — check the log"},
                    )
                    return

                self._json(
                    200,
                    {
                        "ok": True,
                        "action": getattr(result, "action", ""),
                        "spoken": getattr(result, "spoken", "") or "",
                        "detail": getattr(result, "detail", {}) or {},
                    },
                )

        return _Handler


def build_from_config(
    *,
    enabled: bool,
    token: str,
    host: str,
    port: int,
    orchestrator: Orchestrator,
    allow_insecure_no_token: bool = False,
) -> Optional[HttpChannel]:
    """Return an HttpChannel if enabled, else None."""
    if not enabled:
        log.info("HTTP channel disabled (http.enabled: false).")
        return None
    return HttpChannel(
        orchestrator=orchestrator,
        token=token,
        host=host,
        port=port,
        allow_insecure_no_token=allow_insecure_no_token,
    )
