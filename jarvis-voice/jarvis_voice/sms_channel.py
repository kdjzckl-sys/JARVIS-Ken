"""SMS text channel — Twilio inbound webhook + REST outbound.

Why this exists: Kenneth's second phone can't run Telegram (no app install),
but every phone has native Messages. SMS reaches it with zero install. The
orchestrator is channel-agnostic (`handle(channel="text", text_responder=...)`),
so this is a second doorway into the exact same brain the Telegram channel uses.

Architecture (mirrors text_channel.py, with one structural inversion):
  - Telegram is OUTBOUND long-poll — the daemon reaches out, nothing reaches in.
  - SMS is INBOUND webhook — Twilio POSTs to a public URL when a text arrives.
    That means a listening HTTP server AND a public tunnel (Cloudflare/ngrok),
    which is a new attack surface. Two gates defend it:

      1. **Twilio signature validation (fail-closed).** Every inbound request
         carries an `X-Twilio-Signature` header — HMAC-SHA1 over the exact
         public URL plus the sorted POST params, keyed by the account auth
         token. We recompute and constant-time compare. No valid signature →
         403, request dropped. Without this, anyone who finds the tunnel URL
         could POST a forged text with From=Kenneth's number and drive JARVIS.
         If we CANNOT validate (no token / no public_url configured), we reject
         everything — fail closed, never open.

      2. **From-number allowlist.** Even a validly-signed request must come
         from one of Kenneth's phone numbers (E.164). Anyone else → dropped.

  - Slow intents (app_query ~15s, agent dispatch up to 240s) exceed Twilio's
    ~15s webhook timeout, so we NEVER run the orchestrator inline. We ack the
    webhook immediately with empty TwiML and run handle() on a worker thread;
    the real answer ships later via the REST API (outbound), exactly like the
    Telegram channel's async text_responder.

No third-party Twilio SDK — the REST API is HTTPS+form-encoded and the webhook
is plain HTTP, both reachable from stdlib (urllib + http.server). Same ethos as
text_channel.py keeping python-telegram-bot out.

Limits (v1):
  - Read-only by inheritance: writes to accounts are still gated upstream
    (app_bridge allow-list). SMS adds no new write capability.
  - Converse mode (decide / coach) refuses over text, same as Telegram.
  - No MMS/photo ingest yet (Telegram owns the field-photo path).
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import logging
import ssl
import threading
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Callable, Optional

from .orchestrator import Orchestrator

log = logging.getLogger("jarvis_voice.sms_channel")

_TWILIO_MSG_URL = "https://api.twilio.com/2010-04-01/Accounts/{sid}/Messages.json"

# Empty TwiML — acks the webhook without sending an inline reply. The real
# answer goes out-of-band via the REST API once handle() finishes.
_EMPTY_TWIML = '<?xml version="1.0" encoding="UTF-8"?><Response></Response>'

# Cap a single outbound SMS. Twilio auto-segments long bodies, but uncapped
# replies can fan into many billed segments. 1500 keeps it bounded; the rest
# lives in the local log.
_SMS_MAX_CHARS = 1500


def _e164(n: str) -> str:
    """Normalize a phone number for comparison: keep leading +, strip spaces,
    dashes, parens. Does not validate — just canonicalizes for allowlisting."""
    n = (n or "").strip()
    keep_plus = n.startswith("+")
    digits = "".join(ch for ch in n if ch.isdigit())
    return ("+" if keep_plus else "") + digits


class SmsChannel:
    """Twilio SMS bridge for the JARVIS orchestrator.

    Parameters
    ----------
    account_sid, auth_token
        Twilio credentials. auth_token doubles as the HMAC key for signature
        validation. Empty token disables the channel (can't validate → unsafe).
    from_number
        The Twilio number JARVIS sends from (E.164, e.g. "+12015550123").
    allowed_numbers
        Allowlist of sender numbers (E.164). Empty = nobody (rejects all).
    public_url
        The exact URL Twilio is configured to POST to (e.g.
        "https://jarvis.example.com/sms"). Signature validation hashes against
        this string, NOT the localhost the request lands on — so it must match
        the Twilio console config character-for-character.
    orchestrator
        The orchestrator to route inbound texts through.
    host, port
        Where the local HTTP server binds. The tunnel forwards here. Default
        binds loopback — the tunnel is the only thing that should reach it.
    """

    def __init__(
        self,
        *,
        account_sid: str,
        auth_token: str,
        from_number: str,
        allowed_numbers: list[str],
        public_url: str,
        orchestrator: Orchestrator,
        host: str = "127.0.0.1",
        port: int = 8770,
    ) -> None:
        self.account_sid = account_sid
        self.auth_token = auth_token
        self.from_number = _e164(from_number)
        self.allowed = {_e164(n) for n in allowed_numbers if n}
        self.public_url = public_url.strip()
        self.orchestrator = orchestrator
        self.host = host
        self.port = int(port)
        self._server: Optional[ThreadingHTTPServer] = None
        self._thread: Optional[threading.Thread] = None
        self._ssl_ctx = ssl.create_default_context()
        # Path Twilio POSTs to, derived from public_url so the server only
        # answers the one route and 404s everything else.
        path = urllib.parse.urlsplit(self.public_url).path or "/sms"
        self._path = path

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def start(self) -> None:
        if not self.account_sid or not self.auth_token:
            log.info("SMS channel disabled (no Twilio sid/token).")
            return
        if not self.public_url:
            log.error(
                "SMS channel NOT starting: no public_url configured, so inbound "
                "signatures can't be validated. Set sms.public_url to the URL "
                "Twilio posts to (the tunnel URL). Refusing to run fail-open."
            )
            return
        if not self.allowed:
            log.warning(
                "SMS channel starting with empty allowlist — every inbound text "
                "will be rejected. Add your numbers to sms.allowed_numbers."
            )
        if self._thread is not None and self._thread.is_alive():
            return
        handler = self._make_handler()
        try:
            self._server = ThreadingHTTPServer((self.host, self.port), handler)
        except OSError:
            log.exception("SMS channel could not bind %s:%d.", self.host, self.port)
            return
        self._thread = threading.Thread(
            target=self._server.serve_forever,
            name="sms-webhook",
            daemon=True,
        )
        self._thread.start()
        log.info(
            "SMS channel listening on %s:%d (path=%s, allowlist=%d, from=%s).",
            self.host, self.port, self._path, len(self.allowed), self.from_number,
        )

    def stop(self) -> None:
        if self._server is not None:
            try:
                self._server.shutdown()
                self._server.server_close()
            except Exception:
                log.exception("SMS channel shutdown failed.")
            self._server = None

    # ------------------------------------------------------------------
    # Signature validation — Twilio's documented HMAC-SHA1 scheme
    # ------------------------------------------------------------------

    def _valid_signature(self, params: dict[str, str], header_sig: str) -> bool:
        """True if X-Twilio-Signature matches. Constant-time compare.

        Algorithm: take the full configured public URL, append each POST param
        as key+value (no separators) in lexicographic key order, HMAC-SHA1 with
        the auth token, base64. Compare to the header.
        """
        if not header_sig:
            return False
        signed = self.public_url
        for key in sorted(params.keys()):
            signed += key + params[key]
        digest = hmac.new(
            self.auth_token.encode("utf-8"),
            signed.encode("utf-8"),
            hashlib.sha1,
        ).digest()
        expected = base64.b64encode(digest).decode("ascii")
        return hmac.compare_digest(expected, header_sig)

    # ------------------------------------------------------------------
    # HTTP handler
    # ------------------------------------------------------------------

    def _make_handler(self):
        channel = self

        class _Handler(BaseHTTPRequestHandler):
            # Quiet the default stderr request logging; we log deliberately.
            def log_message(self, fmt, *args):  # noqa: ANN001
                return

            def _reject(self, code: int, msg: str) -> None:
                self.send_response(code)
                self.send_header("Content-Type", "text/plain")
                self.end_headers()
                try:
                    self.wfile.write(msg.encode("utf-8"))
                except Exception:
                    pass

            def do_GET(self):  # noqa: N802
                # Health check for the tunnel; never exposes anything.
                if self.path.split("?", 1)[0] == channel._path:
                    self._reject(200, "jarvis-sms ok")
                else:
                    self._reject(404, "not found")

            def do_POST(self):  # noqa: N802
                if self.path.split("?", 1)[0] != channel._path:
                    self._reject(404, "not found")
                    return
                try:
                    length = int(self.headers.get("Content-Length", 0))
                except (TypeError, ValueError):
                    length = 0
                raw = self.rfile.read(length) if length > 0 else b""
                params = {
                    k: v[0]
                    for k, v in urllib.parse.parse_qs(
                        raw.decode("utf-8", "replace"), keep_blank_values=True
                    ).items()
                }
                sig = self.headers.get("X-Twilio-Signature", "")

                # Gate 1 — authenticity. Fail closed.
                if not channel._valid_signature(params, sig):
                    log.warning("SMS rejected: bad/absent Twilio signature.")
                    self._reject(403, "forbidden")
                    return

                sender = _e164(params.get("From", ""))
                body = (params.get("Body") or "").strip()

                # Gate 2 — authorization.
                if sender not in channel.allowed:
                    log.warning("SMS rejected: %s not on allowlist.", sender or "?")
                    self._reject(403, "forbidden")
                    return

                # Ack immediately so Twilio doesn't time out / retry; the real
                # answer is sent async via REST from the worker below.
                self.send_response(200)
                self.send_header("Content-Type", "application/xml")
                self.end_headers()
                try:
                    self.wfile.write(_EMPTY_TWIML.encode("utf-8"))
                except Exception:
                    pass

                if body:
                    log.info("sms <- %s: %r", sender, body[:120])
                    channel._dispatch_async(sender, body)

        return _Handler

    # ------------------------------------------------------------------
    # Orchestrator routing (off the request thread)
    # ------------------------------------------------------------------

    def _dispatch_async(self, sender: str, body: str) -> None:
        def responder(reply: str) -> None:
            try:
                self._send(sender, reply)
            except Exception:
                log.exception("SMS responder send failed.")

        def work() -> None:
            try:
                result = self.orchestrator.handle(
                    body, channel="text", text_responder=responder,
                )
            except Exception:
                log.exception("Orchestrator failed on SMS message.")
                self._send(sender, "Tripped on that one. Check the log.")
                return
            reply = _format_reply(result)
            if reply:
                self._send(sender, reply)

        threading.Thread(target=work, name="sms-work", daemon=True).start()

    # ------------------------------------------------------------------
    # Outbound (REST)
    # ------------------------------------------------------------------

    def broadcast(self, text: str) -> None:
        """Send `text` to every allowed number. Used by the outbound notifier."""
        if not text or not self.allowed:
            return
        for number in self.allowed:
            try:
                self._send(number, text)
            except Exception:
                log.exception("SMS broadcast to %s failed.", number)

    def _send(self, to: str, text: str) -> None:
        if not text or not self.account_sid or not self.auth_token:
            return
        body = text if len(text) <= _SMS_MAX_CHARS else text[: _SMS_MAX_CHARS - 6] + " […]"
        payload = urllib.parse.urlencode(
            {"To": to, "From": self.from_number, "Body": body}
        ).encode("utf-8")
        url = _TWILIO_MSG_URL.format(sid=urllib.parse.quote(self.account_sid))
        auth = base64.b64encode(
            f"{self.account_sid}:{self.auth_token}".encode("utf-8")
        ).decode("ascii")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={
                "Authorization": f"Basic {auth}",
                "Content-Type": "application/x-www-form-urlencoded",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=15, context=self._ssl_ctx) as resp:
                resp.read()
        except urllib.error.HTTPError as e:
            detail = ""
            try:
                detail = e.read().decode("utf-8", "replace")[:200]
            except Exception:
                pass
            log.warning("Twilio send HTTP %s: %s %s", e.code, e.reason, detail)
        except Exception:
            log.exception("Twilio send failed.")


def _format_reply(result) -> Optional[str]:
    """Pick the user-visible reply from an OrchestratorResult (spoken first,
    then a voice-out script). Mirrors the Telegram channel's selection."""
    if getattr(result, "spoken", ""):
        return result.spoken
    detail = getattr(result, "detail", None) or {}
    if isinstance(detail.get("script"), str):
        return detail["script"]
    return None


def build_from_env(
    account_sid_env: str,
    auth_token_env: str,
    from_number: str,
    allowed_numbers: list[str],
    public_url: str,
    orchestrator: Orchestrator,
    *,
    host: str = "127.0.0.1",
    port: int = 8770,
) -> Optional[SmsChannel]:
    """Return an SmsChannel if Twilio creds are present in env; else None."""
    import os
    sid = (os.environ.get(account_sid_env) or "").strip()
    token = (os.environ.get(auth_token_env) or "").strip()
    if not sid or not token:
        log.info(
            "SMS disabled — %s / %s not both set in env.",
            account_sid_env, auth_token_env,
        )
        return None
    return SmsChannel(
        account_sid=sid,
        auth_token=token,
        from_number=from_number,
        allowed_numbers=allowed_numbers,
        public_url=public_url,
        orchestrator=orchestrator,
        host=host,
        port=port,
    )
