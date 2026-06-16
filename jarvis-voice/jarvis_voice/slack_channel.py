"""Slack text channel — Socket Mode (outbound WebSocket, no tunnel).

The primary off-desk text doorway, replacing Telegram. Socket Mode is chosen
deliberately: like Telegram's long-poll, the app dials OUT to Slack over a
WebSocket and nothing has to reach the box — no public webhook, no tunnel, no
inbound exposure. (The Events-API-over-HTTP alternative would need a tunnel
like the SMS channel; Socket Mode avoids that.)

Why slack_sdk here when Telegram/SMS/email are hand-rolled stdlib: the Telegram
Bot API is trivial HTTPS, so an SDK bought nothing. Slack Socket Mode is a
stateful WebSocket protocol with envelope acking and reconnection — exactly the
kind of thing the official SDK gets right and a hand-roll gets subtly wrong. So
this one channel takes a dependency (`slack_sdk`); the calculus differs from the
others on purpose.

Auth model:
  - Bot token (xoxb-…) for the Web API (chat.postMessage).
  - App-level token (xapp-…, scope connections:write) for the Socket Mode
    WebSocket.
  Events arrive over an authenticated connection we opened, so — unlike the SMS
  webhook — there's no signature to verify; Slack itself is the authenticity
  boundary. Authorization is still gated: only allow-listed Slack user IDs are
  processed, everything else is dropped.

Routing mirrors the other channels: ack the envelope immediately, then run the
orchestrator on a worker thread (intents can take ~240s, far past Slack's 3s
ack window) and post the reply back into the same thread via the Web API.

Limits (v1):
  - Read-only by inheritance — account writes stay gated upstream (app_bridge).
  - Converse mode (decide / coach) refuses over text, same as the others.
  - Responds to direct messages and channels it's in; ignores bot/system
    messages and its own posts (no echo loops).
"""
from __future__ import annotations

import logging
import threading
from typing import Optional

from .orchestrator import Orchestrator

log = logging.getLogger("jarvis_voice.slack_channel")


class SlackChannel:
    """Slack Socket Mode bridge for the JARVIS orchestrator.

    Parameters
    ----------
    bot_token
        xoxb- token. Empty disables the channel.
    app_token
        xapp- app-level token with connections:write. Empty disables.
    allowed_user_ids
        Allowlist of Slack user IDs (e.g. "U0123ABCD"). Empty = nobody; every
        inbound message is dropped.
    orchestrator
        The orchestrator to route inbound messages through.
    """

    def __init__(
        self,
        *,
        bot_token: str,
        app_token: str,
        allowed_user_ids: list[str],
        orchestrator: Orchestrator,
    ) -> None:
        self.bot_token = bot_token
        self.app_token = app_token
        self.allowed = {str(u).strip() for u in allowed_user_ids if str(u).strip()}
        self.orchestrator = orchestrator
        self._web = None          # slack_sdk.WebClient, built on start
        self._sm = None           # SocketModeClient, built on start
        self._bot_user_id: Optional[str] = None
        # Set by main.py after construction so question replies route to the bus.
        self._agent_bus_watcher = None

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def start(self) -> None:
        if not self.bot_token or not self.app_token:
            log.info("Slack channel disabled (no bot/app token).")
            return
        try:
            from slack_sdk import WebClient
            from slack_sdk.socket_mode import SocketModeClient
        except ImportError:
            log.error(
                "Slack channel enabled but slack_sdk isn't installed. "
                "Run: pip install slack_sdk"
            )
            return
        if not self.allowed:
            log.warning(
                "Slack channel starting with empty allowlist — every inbound "
                "message will be dropped. Add your Slack user ID to "
                "slack.allowed_user_ids."
            )
        self._web = WebClient(token=self.bot_token)
        # Resolve our own bot user id so we never act on our own messages.
        try:
            self._bot_user_id = self._web.auth_test().get("user_id")
        except Exception:
            log.exception("Slack auth_test failed — check the bot token.")
            return
        self._sm = SocketModeClient(
            app_token=self.app_token,
            web_client=self._web,
        )
        self._sm.socket_mode_request_listeners.append(self._on_request)
        try:
            self._sm.connect()
        except Exception:
            log.exception("Slack Socket Mode connect failed.")
            return
        log.info(
            "Slack channel connected (bot=%s, allowlist=%d).",
            self._bot_user_id, len(self.allowed),
        )

    def stop(self) -> None:
        if self._sm is not None:
            try:
                self._sm.disconnect()
                self._sm.close()
            except Exception:
                log.exception("Slack channel shutdown failed.")
            self._sm = None

    # ------------------------------------------------------------------
    # Inbound (Socket Mode listener)
    # ------------------------------------------------------------------

    def _on_request(self, client, req) -> None:  # noqa: ANN001
        """SocketModeClient listener. Ack first, then route off-thread."""
        from slack_sdk.socket_mode.response import SocketModeResponse

        # Ack immediately so Slack doesn't retry the envelope (3s window).
        try:
            client.send_socket_mode_response(
                SocketModeResponse(envelope_id=req.envelope_id)
            )
        except Exception:
            log.exception("Slack envelope ack failed.")

        if req.type != "events_api":
            return
        event = (req.payload or {}).get("event") or {}
        if event.get("type") != "message":
            return
        # Drop bot/system/edited messages and our own posts — no echo loops.
        if event.get("bot_id") or event.get("subtype"):
            return
        user = event.get("user")
        if not user or user == self._bot_user_id:
            return

        if user not in self.allowed:
            log.warning("Slack message dropped: user %s not on allowlist.", user)
            return

        text = (event.get("text") or "").strip()
        if not text:
            return
        channel = event.get("channel")
        thread_ts = event.get("thread_ts") or event.get("ts")
        log.info("slack <- %s: %r", user, text[:120])

        # If this is a thread reply and a pending agent question matches, route
        # the reply to the agent bus watcher instead of the orchestrator.
        is_thread_reply = bool(event.get("thread_ts"))
        if is_thread_reply and self._agent_bus_watcher is not None:
            try:
                routed = self._agent_bus_watcher.handle_slack_reply(thread_ts, text)
                if routed:
                    return  # consumed by the bus watcher; don't send to orchestrator
            except Exception:
                log.exception("agent-bus slack reply routing failed; falling through to orchestrator.")

        self._dispatch_async(channel, thread_ts, text)

    def _dispatch_async(self, channel: str, thread_ts: Optional[str], text: str) -> None:
        def responder(reply: str) -> None:
            try:
                self._post(channel, reply, thread_ts=thread_ts)
            except Exception:
                log.exception("Slack responder post failed.")

        def work() -> None:
            try:
                result = self.orchestrator.handle(
                    text, channel="text", text_responder=responder,
                )
            except Exception:
                log.exception("Orchestrator failed on Slack message.")
                self._post(channel, "Tripped on that one. Check the log.", thread_ts=thread_ts)
                return
            reply = _format_reply(result)
            if reply:
                self._post(channel, reply, thread_ts=thread_ts)

        threading.Thread(target=work, name="slack-work", daemon=True).start()

    # ------------------------------------------------------------------
    # Outbound (Web API)
    # ------------------------------------------------------------------

    def _post(self, channel: str, text: str, *, thread_ts: Optional[str] = None) -> None:
        if not text or self._web is None or not channel:
            return
        try:
            self._web.chat_postMessage(
                channel=channel, text=text, thread_ts=thread_ts,
            )
        except Exception:
            log.exception("Slack chat_postMessage failed.")

    def broadcast(self, text: str) -> None:
        """DM `text` to every allowed user. Used by the outbound notifier."""
        if not text or self._web is None or not self.allowed:
            return
        for user in self.allowed:
            try:
                # Open (or reuse) the DM channel with this user, then post.
                resp = self._web.conversations_open(users=user)
                dm = (resp.get("channel") or {}).get("id")
                if dm:
                    self._post(dm, text)
            except Exception:
                log.exception("Slack broadcast to %s failed.", user)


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
    bot_token_env: str,
    app_token_env: str,
    allowed_user_ids: list[str],
    orchestrator: Orchestrator,
) -> Optional[SlackChannel]:
    """Return a SlackChannel if both Slack tokens are in env; else None."""
    import os
    bot = (os.environ.get(bot_token_env) or "").strip()
    app = (os.environ.get(app_token_env) or "").strip()
    if not bot or not app:
        log.info(
            "Slack disabled — %s / %s not both set in env.",
            bot_token_env, app_token_env,
        )
        return None
    return SlackChannel(
        bot_token=bot,
        app_token=app,
        allowed_user_ids=allowed_user_ids,
        orchestrator=orchestrator,
    )
