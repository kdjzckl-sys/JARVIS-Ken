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
  - No voice attachments yet. Photos ARE handled: an inbound photo (or
    image document) is downloaded into the Lambo field-capture inbox
    (areas/<pipeline>/lambo/inbox/) for later `/dispatch lambo ingest`.
    Capture is decoupled from OCR — the dispatch path stays text-only.
  - One bot ⇄ one or more allowed chats; no group support.
"""
from __future__ import annotations

import datetime as _dt
import json
import logging
import os
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Callable, Optional

from .orchestrator import Orchestrator

log = logging.getLogger("jarvis_voice.text_channel")

_TG_API = "https://api.telegram.org/bot{token}/{method}"
# Telegram file downloads live on a different path than the Bot API methods.
_TG_FILE = "https://api.telegram.org/file/bot{token}/{file_path}"

# Caption keywords that route a field photo to the Auctus (B2B) pipeline.
# Everything else defaults to the internship (D2D field-capture) inbox —
# that's the whole reason this path exists: snap a tally sheet on the doors.
_AUCTUS_HINTS = ("auctus", "b2b")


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
        if chat_id is None:
            return

        # Allowlist gate is shared by both the photo and text paths.
        if int(chat_id) not in self.allowed:
            log.warning(
                "Rejecting Telegram message from chat_id=%s (not on allowlist). "
                "Add this ID to telegram.allowed_chat_ids if it's yours.",
                chat_id,
            )
            self._send(chat_id, "Not authorized.")
            return

        # Photo / image-document → Lambo field-capture inbox. This decouples
        # capture (instant, phone-native) from OCR (happens in Claude Code via
        # `/dispatch lambo ingest`). We do NOT OCR here — the Hermes dispatch
        # path is text-only; this just lands the file where the ingest looks.
        image = _pick_image(msg)
        if image is not None:
            self._handle_photo(chat_id, msg, image)
            return

        text = (msg.get("text") or "").strip()
        if not text:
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

    # ------------------------------------------------------------------
    # Photo / field-capture handling (Lambo inbox)
    # ------------------------------------------------------------------

    def _handle_photo(self, chat_id: int, msg: dict, image: "tuple[str, str]") -> None:
        """Download a Telegram photo into the right Lambo inbox folder.

        `image` is (file_id, suggested_ext). The caption (if any) routes the
        pipeline and is saved as a sidecar `.txt` so Lambo's ingest picks up
        the field context ("Maple St, 45 doors") alongside the image.
        """
        file_id, ext = image
        caption = (msg.get("caption") or "").strip()
        pipeline = _route_pipeline(caption)

        try:
            data = self._download_telegram_file(file_id)
        except Exception:
            log.exception("Telegram photo download failed (file_id=%s).", file_id)
            self._send(chat_id, "Couldn't pull that photo off Telegram. Try again?")
            return

        inbox = (
            Path(self.orchestrator.repo_root)
            / "areas" / pipeline / "lambo" / "inbox"
        )
        try:
            inbox.mkdir(parents=True, exist_ok=True)
        except Exception:
            log.exception("Could not create Lambo inbox at %s.", inbox)
            self._send(chat_id, "Saved-folder isn't reachable. Check the daemon's repo path.")
            return

        stamp = _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        base = f"tg-{stamp}-{chat_id}"
        img_path = inbox / f"{base}{ext}"
        # Avoid clobbering when two photos land in the same second (Telegram
        # albums arrive as separate messages with identical timestamps).
        n = 1
        while img_path.exists():
            img_path = inbox / f"{base}-{n}{ext}"
            n += 1
        try:
            img_path.write_bytes(data)
            if caption:
                img_path.with_suffix(".txt").write_text(caption, encoding="utf-8")
        except Exception:
            log.exception("Could not write photo to %s.", img_path)
            self._send(chat_id, "Got the photo but couldn't save it. Check disk/permissions.")
            return

        queued = _count_inbox(inbox)
        log.info("telegram photo -> %s (queued=%d, pipeline=%s)", img_path, queued, pipeline)

        heic_warn = (
            "\n⚠️ That's a HEIC — OCR may fail. Send as a *photo* (compressed), "
            "not a file, so Telegram converts it to JPEG."
            if ext.lower() in (".heic", ".heif") else ""
        )
        cap_note = f"\nCaption saved: \"{caption}\"" if caption else ""
        self._send(
            chat_id,
            f"📸 Saved to {pipeline} inbox ({queued} queued).{cap_note}"
            f"\nRun `/dispatch lambo ingest` in Claude Code to log it.{heic_warn}",
        )

    def _download_telegram_file(self, file_id: str) -> bytes:
        """Two-step Telegram download: getFile → fetch from the file CDN."""
        # 1) getFile resolves the file_id to a server-side relative path.
        meta_url = _TG_API.format(token=self.token, method="getFile")
        meta_url = f"{meta_url}?{urllib.parse.urlencode({'file_id': file_id})}"
        req = urllib.request.Request(meta_url, method="GET")
        with urllib.request.urlopen(req, timeout=15, context=self._ssl_ctx) as resp:
            meta = json.loads(resp.read() or b"{}")
        if not meta.get("ok"):
            raise RuntimeError(f"getFile not ok: {meta!r}")
        file_path = meta["result"]["file_path"]
        # 2) Download the bytes from the file endpoint (note: NOT the API path).
        dl_url = _TG_FILE.format(token=self.token, file_path=file_path)
        req = urllib.request.Request(dl_url, method="GET")
        with urllib.request.urlopen(req, timeout=30, context=self._ssl_ctx) as resp:
            return resp.read()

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


def _pick_image(msg: dict) -> "Optional[tuple[str, str]]":
    """Return (file_id, ext) for an inbound image, else None.

    Telegram sends a compressed image two ways:
      - `photo`: a list of PhotoSize, ascending; the last is largest and is
        always JPEG (Telegram transcodes) — preferred, dodges HEIC entirely.
      - `document`: an uncompressed file. Only treat it as an image when its
        mime_type is image/*; keep the original extension (may be HEIC).
    """
    photos = msg.get("photo")
    if isinstance(photos, list) and photos:
        largest = photos[-1]
        fid = largest.get("file_id")
        if fid:
            return (fid, ".jpg")
    doc = msg.get("document") or {}
    mime = (doc.get("mime_type") or "").lower()
    if mime.startswith("image/") and doc.get("file_id"):
        name = doc.get("file_name") or ""
        ext = os.path.splitext(name)[1] or ("." + mime.split("/", 1)[1].split(";")[0])
        return (doc["file_id"], ext)
    return None


def _route_pipeline(caption: str) -> str:
    """internships (default, D2D field capture) unless the caption says auctus."""
    low = (caption or "").lower()
    if any(h in low for h in _AUCTUS_HINTS):
        return "auctus"
    return "internships"


def _count_inbox(inbox: Path) -> int:
    """Count capture files queued in an inbox (skip README.md + processed/)."""
    try:
        return sum(
            1 for p in inbox.iterdir()
            if p.is_file() and p.name.lower() != "readme.md"
        )
    except Exception:
        return 0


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
