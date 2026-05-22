"""Mobile text channel — Telegram long-poll bot.

Why this exists: voice only works when Kenneth is at his desk with the
daemon running and someone close enough to hear. The "reach gap" — JARVIS
silent when you're not home — is the single biggest hole in the original
voice-only design. Telegram solves it without new infra: phone-native,
free, async, end-to-end is good enough for ops chatter.

Architecture:
  - One background thread runs the long-poll loop against Telegram's
    getUpdates endpoint (HTTPS, 25-second timeout per poll).
  - Each inbound message is checked against an allowlist of chat IDs.
    Anyone not on the list gets a curt rejection — no fingerprinting.
  - Messages route to `orchestrator.handle(text, channel="text",
    text_responder=...)` which knows not to drive the local speaker
    and returns all output as text the channel can ship back.
  - Dispatched subagents fire async; the orchestrator captures the
    text_responder at dispatch time so completion follow-ups land
    on the right Telegram chat even if the channel state has moved on.

No third-party Telegram lib needed — the Bot API is straight HTTPS+JSON
and we already pull `urllib` from the stdlib. Adding python-telegram-bot
would buy us nothing for read+respond use, and would add a heavy dep.

Limits (v1):
  - Converse mode (decide / coach) refuses cleanly over text — the
    voice loop assumes mic-stays-open semantics. Phase 3 will give it
    a text-friendly equivalent (each user message = one turn answer).
  - No file/voice/photo attachments yet; text in, text out.
  - One bot ⇄ one or more allowed chats; no group support.
"""
from __future__ import annotations

import json
import logging
import os
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Callable, Optional

from .orchestrator import Orchestrator

log = logging.getLogger("jarvis_voice.text_channel")

_TG_API = "https://api.telegram.org/bot{token}/{method}"


class TelegramChannel:
    """Telegram bot bridge for the JARVIS orchestrator.

    Parameters
    ----------
    token
        Bot token from @BotFather. None or empty disables the channel.
    allowed_chat_ids
        Allowlist of Telegram chat IDs (integers). Get your own with
        `/start` to @userinfobot. Empty list = nobody allowed; the bot
        will still poll but reject everything.
    orchestrator
        The orchestrator to route inbound messages through.
    poll_timeout_s
        Long-poll timeout. 25s is the Telegram-recommended ceiling that
        still respects most reverse proxies.
    """

    def __init__(
        self,
        *,
        token: str,
        allowed_chat_ids: list[int],
        orchestrator: Orchestrator,
        poll_timeout_s: int = 25,
    ) -> None:
        self.token = token
        self.allowed = set(int(x) for x in allowed_chat_ids)
        self.orchestrator = orchestrator
        self.poll_timeout_s = max(5, int(poll_timeout_s))
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._offset: Optional[int] = None
        # urllib doesn't ship a sane default cert bundle on every Windows
        # Python build; use the system store via ssl.create_default_context.
        self._ssl_ctx = ssl.create_default_context()

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def start(self) -> None:
        if not self.token:
            log.info("Telegram channel disabled (no token).")
            return
        if not self.allowed:
            log.warning(
                "Telegram channel starting with empty allowlist — every "
                "inbound message will be rejected. Add your chat ID to "
                "telegram.allowed_chat_ids in config.yaml."
            )
        if self._thread is not None and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(
            target=self._poll_loop, name="telegram-poll", daemon=True,
        )
        self._thread.start()
        log.info(
            "Telegram channel started (allowlist=%d ids, poll=%ds).",
            len(self.allowed), self.poll_timeout_s,
        )

    def stop(self) -> None:
        self._stop.set()
        # Don't join — the long-poll can block up to poll_timeout_s and
        # we don't want to delay shutdown. The thread is daemon-marked.

    # ------------------------------------------------------------------
    # Polling loop
    # ------------------------------------------------------------------

    def _poll_loop(self) -> None:
        backoff = 1.0
        while not self._stop.is_set():
            try:
                updates = self._get_updates()
            except Exception:
                log.exception("Telegram poll failed; backing off %.1fs.", backoff)
                if self._stop.wait(backoff):
                    return
                backoff = min(backoff * 2, 60.0)
                continue
            backoff = 1.0
            for upd in updates:
                if self._stop.is_set():
                    return
                self._offset = upd.get("update_id", 0) + 1
                try:
                    self._handle_update(upd)
                except Exception:
                    log.exception("Telegram update handler failed.")

    def _get_updates(self) -> list[dict]:
        params: dict[str, object] = {
            "timeout": self.poll_timeout_s,
            "allowed_updates": json.dumps(["message"]),
        }
        if self._offset is not None:
            params["offset"] = self._offset
        url = _TG_API.format(token=self.token, method="getUpdates")
        url = f"{url}?{urllib.parse.urlencode(params)}"
        # Use timeout slightly longer than long-poll so we don't kill our
        # own request before Telegram responds.
        req = urllib.request.Request(url, method="GET")
        try:
            with urllib.request.urlopen(
                req, timeout=self.poll_timeout_s + 5, context=self._ssl_ctx,
            ) as resp:
                body = resp.read()
        except urllib.error.HTTPError as e:
            # 409 = "Conflict: terminated by other getUpdates request" — another
            # client is polling the same bot. Surface clearly.
            if e.code == 409:
                log.error(
                    "Telegram 409 Conflict — another process is polling "
                    "this bot token. Only one poller per bot."
                )
            raise
        data = json.loads(body or b"{}")
        if not data.get("ok"):
            log.warning("Telegram getUpdates not ok: %r", data)
            return []
        return list(data.get("result", []))

    # ------------------------------------------------------------------
    # Inbound handling
    # ------------------------------------------------------------------

    def _handle_update(self, upd: dict) -> None:
        msg = upd.get("message") or {}
        chat = msg.get("chat") or {}
        chat_id = chat.get("id")
        text = (msg.get("text") or "").strip()
        if chat_id is None or not text:
            return

        if int(chat_id) not in self.allowed:
            log.warning(
                "Rejecting Telegram message from chat_id=%s (not on allowlist). "
                "Add this ID to telegram.allowed_chat_ids if it's yours.",
                chat_id,
            )
            self._send(chat_id, "Not authorized.")
            return

        log.info("telegram <- %s: %r", chat_id, text[:120])

        # Bind a responder closure for this chat. Dispatched agents complete
        # async — the orchestrator stashes this closure and fires it when
        # the subagent returns, sending the readback back to Telegram.
        def responder(reply: str) -> None:
            try:
                self._send(chat_id, reply)
            except Exception:
                log.exception("Telegram responder send failed.")

        try:
            result = self.orchestrator.handle(
                text, channel="text", text_responder=responder,
            )
        except Exception:
            log.exception("Orchestrator failed on Telegram message.")
            self._send(chat_id, "Tripped on that one. Check the log.")
            return

        reply = self._format_reply(result)
        if reply:
            self._send(chat_id, reply)

    @staticmethod
    def _format_reply(result) -> Optional[str]:
        """Pick the user-visible reply from an OrchestratorResult.

        Order of preference:
          1. result.spoken      — present for short acks and text-routed flows
          2. result.detail.script — voice-out flows (morning brief / resume)
        """
        if result.spoken:
            return result.spoken
        detail = result.detail or {}
        if isinstance(detail.get("script"), str):
            return detail["script"]
        return None

    # ------------------------------------------------------------------
    # Outbound send
    # ------------------------------------------------------------------

    def broadcast(self, text: str) -> None:
        """Send `text` to every allowed chat. Used by the outbound notifier.

        Failures per-chat are logged but don't stop the broadcast — one
        unreachable chat shouldn't gag the rest.
        """
        if not self.token or not text:
            return
        if not self.allowed:
            log.warning("Telegram broadcast skipped — allowlist is empty.")
            return
        for chat_id in self.allowed:
            try:
                self._send(chat_id, text)
            except Exception:
                log.exception("Telegram broadcast to %s failed.", chat_id)

    def _send(self, chat_id: int, text: str) -> None:
        if not text:
            return
        # Telegram caps messages at 4096 chars. Truncate with a marker so
        # the receiver knows there's more in the local log.
        body = text if len(text) <= 4000 else text[:3996] + " […]"
        payload = json.dumps({
            "chat_id": chat_id,
            "text": body,
            "disable_web_page_preview": True,
        }).encode("utf-8")
        url = _TG_API.format(token=self.token, method="sendMessage")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=15, context=self._ssl_ctx) as resp:
                resp.read()
        except urllib.error.HTTPError as e:
            log.warning("Telegram sendMessage HTTP %s: %s", e.code, e.reason)
        except Exception:
            log.exception("Telegram sendMessage failed.")


def build_from_env(
    cfg_token_env: str,
    allowed_chat_ids: list[int],
    orchestrator: Orchestrator,
    *,
    poll_timeout_s: int = 25,
) -> Optional[TelegramChannel]:
    """Return a TelegramChannel if the token env var is set; else None."""
    token = (os.environ.get(cfg_token_env) or "").strip()
    if not token:
        log.info("Telegram disabled — %s not set in env.", cfg_token_env)
        return None
    return TelegramChannel(
        token=token,
        allowed_chat_ids=allowed_chat_ids,
        orchestrator=orchestrator,
        poll_timeout_s=poll_timeout_s,
    )
