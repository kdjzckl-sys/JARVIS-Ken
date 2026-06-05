"""Email text channel — IMAP poll inbound + SMTP outbound.

Why this exists: the zero-cost, zero-new-service doorway for a phone that can't
run Telegram. Every iPhone has native Mail; JARVIS watches a dedicated mailbox,
routes each message through the same orchestrator the other channels use, and
replies by email. No Twilio, no per-message cost, and — unlike the SMS webhook —
no inbound exposure of the box: the daemon reaches OUT to IMAP/SMTP, nothing
reaches in. stdlib only (imaplib / smtplib / email), same no-SDK ethos as the
Telegram and SMS channels.

Architecture (mirrors sms_channel.py, poll instead of webhook):
  - A background thread reconnects to IMAP each cycle, searches UNSEEN, and for
    each new message runs two gates before doing anything:

      1. **Sender allowlist.** From-address must be one of Kenneth's. Email From
         is trivially spoofable, so the allowlist alone is NOT trusted —

      2. **DMARC/SPF verification.** The receiving server (Gmail) stamps an
         `Authentication-Results` header with dmarc=/spf=/dkim= verdicts. We
         require a pass (configurable). A forged From that doesn't actually
         originate from the claimed domain fails DMARC and is dropped. If the
         header is absent and verification is required, fail closed.

  - Passing messages are marked read and handed to a per-message worker thread
    (orchestrator intents can take up to ~240s; we don't want one slow message
    stalling the poll loop). Output ships back via SMTP, threaded into the
    original conversation (In-Reply-To / References) so it lands in the same
    Mail thread on the phone.

Limits (v1):
  - Read-only by inheritance — writes to accounts stay gated upstream
    (app_bridge allow-list). Email adds no new write capability.
  - Converse mode (decide / coach) refuses over text, same as the other channels.
  - Plain-text bodies only; quoted reply history is stripped best-effort.
"""
from __future__ import annotations

import email
import email.utils
import imaplib
import logging
import re
import smtplib
import threading
import time
from email.header import decode_header, make_header
from email.message import EmailMessage
from typing import Optional

from .orchestrator import Orchestrator

log = logging.getLogger("jarvis_voice.email_channel")

# Cap a single outbound email body. Replies are terse; this just bounds a
# runaway agent dump. The rest lives in the local log.
_BODY_MAX_CHARS = 6000

# Lines at/after these markers are quoted history — drop them so the orchestrator
# sees only what Kenneth actually typed, not the thread he's replying into.
_QUOTE_MARKERS = (
    re.compile(r"^On .+ wrote:$"),
    re.compile(r"^-{2,}\s*Original Message\s*-{2,}", re.IGNORECASE),
    re.compile(r"^_{5,}$"),
    re.compile(r"^From: ", re.IGNORECASE),
    re.compile(r"^Sent from my "),  # iOS signature — cut it and anything after
)


def _addr(raw: str) -> str:
    """Extract a bare lowercased email address from a header value."""
    return email.utils.parseaddr(raw or "")[1].strip().lower()


def _decode(raw: Optional[str]) -> str:
    """Decode a possibly RFC2047-encoded header to a plain string."""
    if not raw:
        return ""
    try:
        return str(make_header(decode_header(raw)))
    except Exception:
        return raw


class EmailChannel:
    """Email bridge for the JARVIS orchestrator (IMAP in, SMTP out).

    Parameters
    ----------
    address
        The mailbox JARVIS owns and replies from (e.g. "jarvis.k@gmail.com").
    password
        App password for that mailbox (Gmail: account → app passwords; needs
        2FA on). Empty disables the channel.
    imap_host, imap_port, smtp_host, smtp_port
        Default to Gmail (IMAP SSL 993, SMTP STARTTLS 587).
    allowed_senders
        Allowlist of From addresses. Empty = process nothing.
    require_verified_sender
        When True, a message must pass DMARC or SPF (per the server's
        Authentication-Results header) or it's dropped. Defends against From
        spoofing. Leave on unless a legit sender's domain lacks SPF/DMARC.
    poll_interval_s
        Seconds between IMAP polls.
    mailbox
        IMAP folder to watch (default INBOX).
    """

    def __init__(
        self,
        *,
        address: str,
        password: str,
        orchestrator: Orchestrator,
        allowed_senders: list[str],
        imap_host: str = "imap.gmail.com",
        imap_port: int = 993,
        smtp_host: str = "smtp.gmail.com",
        smtp_port: int = 587,
        require_verified_sender: bool = True,
        poll_interval_s: int = 20,
        mailbox: str = "INBOX",
    ) -> None:
        self.address = address.strip()
        self.password = password
        self.orchestrator = orchestrator
        self.allowed = {_addr(a) for a in allowed_senders if a}
        self.imap_host = imap_host
        self.imap_port = int(imap_port)
        self.smtp_host = smtp_host
        self.smtp_port = int(smtp_port)
        self.require_verified_sender = bool(require_verified_sender)
        self.poll_interval_s = max(5, int(poll_interval_s))
        self.mailbox = mailbox
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def start(self) -> None:
        if not self.address or not self.password:
            log.info("Email channel disabled (no address/password).")
            return
        if not self.allowed:
            log.warning(
                "Email channel starting with empty allowlist — every inbound "
                "message will be dropped. Add addresses to email.allowed_senders."
            )
        if self._thread is not None and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(
            target=self._poll_loop, name="email-poll", daemon=True,
        )
        self._thread.start()
        log.info(
            "Email channel started (%s, poll=%ds, allowlist=%d, verify=%s).",
            self.address, self.poll_interval_s, len(self.allowed),
            self.require_verified_sender,
        )

    def stop(self) -> None:
        self._stop.set()

    # ------------------------------------------------------------------
    # Poll loop
    # ------------------------------------------------------------------

    def _poll_loop(self) -> None:
        backoff = self.poll_interval_s
        while not self._stop.is_set():
            try:
                self._poll_once()
                backoff = self.poll_interval_s
            except Exception:
                log.exception("Email poll failed; backing off %ds.", backoff)
                if self._stop.wait(backoff):
                    return
                backoff = min(backoff * 2, 300)
                continue
            if self._stop.wait(self.poll_interval_s):
                return

    def _poll_once(self) -> None:
        imap = imaplib.IMAP4_SSL(self.imap_host, self.imap_port)
        try:
            imap.login(self.address, self.password)
            imap.select(self.mailbox)
            typ, data = imap.search(None, "UNSEEN")
            if typ != "OK":
                return
            ids = (data[0] or b"").split()
            for mid in ids:
                if self._stop.is_set():
                    return
                try:
                    self._process_message(imap, mid)
                except Exception:
                    log.exception("Failed processing email id=%s.", mid)
        finally:
            try:
                imap.logout()
            except Exception:
                pass

    def _process_message(self, imap: imaplib.IMAP4_SSL, mid: bytes) -> None:
        # PEEK so the fetch itself doesn't set \Seen — we mark it deliberately
        # after deciding, so a crash mid-process leaves it to retry next cycle.
        typ, msg_data = imap.fetch(mid, "(BODY.PEEK[])")
        if typ != "OK" or not msg_data or not isinstance(msg_data[0], tuple):
            return
        msg = email.message_from_bytes(msg_data[0][1])
        sender = _addr(msg.get("From", ""))
        subject = _decode(msg.get("Subject", "")) or "(no subject)"

        # Gate 1 — allowlist.
        if sender not in self.allowed:
            log.warning("Email dropped: %s not on allowlist.", sender or "?")
            self._mark_seen(imap, mid)
            return

        # Gate 2 — sender verification (DMARC/SPF), defends against spoofed From.
        if self.require_verified_sender and not _passes_auth(msg):
            log.warning("Email dropped: %s failed DMARC/SPF verification.", sender)
            self._mark_seen(imap, mid)
            return

        body = _extract_body(msg)
        self._mark_seen(imap, mid)
        if not body:
            return

        log.info("email <- %s: %r", sender, body[:120])
        in_reply_to = msg.get("Message-ID")
        references = msg.get("References") or in_reply_to
        reply_subject = subject if subject.lower().startswith("re:") else f"Re: {subject}"
        self._dispatch_async(sender, body, reply_subject, in_reply_to, references)

    @staticmethod
    def _mark_seen(imap: imaplib.IMAP4_SSL, mid: bytes) -> None:
        try:
            imap.store(mid, "+FLAGS", "\\Seen")
        except Exception:
            log.exception("Could not mark email id=%s seen.", mid)

    # ------------------------------------------------------------------
    # Orchestrator routing (off the poll thread)
    # ------------------------------------------------------------------

    def _dispatch_async(
        self,
        sender: str,
        body: str,
        subject: str,
        in_reply_to: Optional[str],
        references: Optional[str],
    ) -> None:
        def responder(reply: str) -> None:
            try:
                self._send(sender, reply, subject=subject,
                           in_reply_to=in_reply_to, references=references)
            except Exception:
                log.exception("Email responder send failed.")

        def work() -> None:
            try:
                result = self.orchestrator.handle(
                    body, channel="text", text_responder=responder,
                )
            except Exception:
                log.exception("Orchestrator failed on email message.")
                responder("Tripped on that one. Check the log.")
                return
            reply = _format_reply(result)
            if reply:
                responder(reply)

        threading.Thread(target=work, name="email-work", daemon=True).start()

    # ------------------------------------------------------------------
    # Outbound (SMTP)
    # ------------------------------------------------------------------

    def broadcast(self, text: str) -> None:
        """Send `text` to every allowed sender. Used by the outbound notifier."""
        if not text or not self.allowed:
            return
        for addr in self.allowed:
            try:
                self._send(addr, text, subject="JARVIS")
            except Exception:
                log.exception("Email broadcast to %s failed.", addr)

    def _send(
        self,
        to: str,
        text: str,
        *,
        subject: str = "JARVIS",
        in_reply_to: Optional[str] = None,
        references: Optional[str] = None,
    ) -> None:
        if not text or not self.address or not self.password:
            return
        body = text if len(text) <= _BODY_MAX_CHARS else text[: _BODY_MAX_CHARS - 6] + " […]"
        msg = EmailMessage()
        msg["From"] = self.address
        msg["To"] = to
        msg["Subject"] = subject
        if in_reply_to:
            msg["In-Reply-To"] = in_reply_to
        if references:
            msg["References"] = references
        msg.set_content(body)
        try:
            with smtplib.SMTP(self.smtp_host, self.smtp_port, timeout=20) as s:
                s.starttls()
                s.login(self.address, self.password)
                s.send_message(msg)
        except Exception:
            log.exception("SMTP send to %s failed.", to)


# ─────────────────────────────────────────────────────────────────────────
# Module helpers
# ─────────────────────────────────────────────────────────────────────────


def _passes_auth(msg: email.message.Message) -> bool:
    """True if the message passed DMARC or SPF per the receiver's stamp.

    Reads `Authentication-Results` headers (the receiving server, e.g. Gmail,
    adds these — a client cannot forge them because they're prepended on
    delivery). We accept dmarc=pass OR spf=pass. No such header → not verified.
    """
    results = msg.get_all("Authentication-Results") or []
    blob = " ".join(results).lower()
    if not blob:
        return False
    return "dmarc=pass" in blob or "spf=pass" in blob


def _extract_body(msg: email.message.Message) -> str:
    """Pull the plain-text body, decoded, with quoted history stripped."""
    raw = ""
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain" and \
                    "attachment" not in str(part.get("Content-Disposition", "")):
                raw = _decode_payload(part)
                if raw:
                    break
    else:
        raw = _decode_payload(msg)
    return _strip_quotes(raw).strip()


def _decode_payload(part: email.message.Message) -> str:
    try:
        payload = part.get_payload(decode=True)
        if payload is None:
            return ""
        charset = part.get_content_charset() or "utf-8"
        return payload.decode(charset, errors="replace")
    except Exception:
        return ""


def _strip_quotes(text: str) -> str:
    """Cut everything from the first quoted-reply marker onward."""
    out: list[str] = []
    for line in text.splitlines():
        if any(m.match(line.strip()) for m in _QUOTE_MARKERS):
            break
        if line.lstrip().startswith(">"):
            break
        out.append(line)
    return "\n".join(out)


def _format_reply(result) -> Optional[str]:
    """Pick the user-visible reply from an OrchestratorResult (spoken first,
    then a voice-out script). Mirrors the other channels' selection."""
    if getattr(result, "spoken", ""):
        return result.spoken
    detail = getattr(result, "detail", None) or {}
    if isinstance(detail.get("script"), str):
        return detail["script"]
    return None


def build_from_env(
    address: str,
    password_env: str,
    allowed_senders: list[str],
    orchestrator: Orchestrator,
    *,
    imap_host: str = "imap.gmail.com",
    imap_port: int = 993,
    smtp_host: str = "smtp.gmail.com",
    smtp_port: int = 587,
    require_verified_sender: bool = True,
    poll_interval_s: int = 20,
    mailbox: str = "INBOX",
) -> Optional[EmailChannel]:
    """Return an EmailChannel if the app-password env var is set; else None."""
    import os
    password = (os.environ.get(password_env) or "").strip()
    if not address or not password:
        log.info("Email disabled — address or %s not set.", password_env)
        return None
    return EmailChannel(
        address=address,
        password=password,
        orchestrator=orchestrator,
        allowed_senders=allowed_senders,
        imap_host=imap_host,
        imap_port=imap_port,
        smtp_host=smtp_host,
        smtp_port=smtp_port,
        require_verified_sender=require_verified_sender,
        poll_interval_s=poll_interval_s,
        mailbox=mailbox,
    )
