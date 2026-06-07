"""Outbound nudges — JARVIS proactively pings Kenneth when something drifts.

The original voice-only JARVIS was strictly reactive: wake word in, response
out. Nothing reached him when he wasn't at his desk, and nothing reached him
when *he* didn't initiate. This module closes that loop.

Checks ride a single cron job (daily at 09:00 by default). Each check
reads vault state and returns either None (nothing to say) or a one-line
nudge. Triggered nudges are concatenated and shipped out via whichever
channels are wired — Telegram by default for off-desk reach, with an
optional voice ping when Kenneth is at the desk.

"Stay quiet when there's nothing to say" is a hard rule. If every check
returns None, the cron tick sends nothing — no "all good" message, no
heartbeat. The point of an outbound nudge is signal; an empty channel is
the strongest baseline state.

Wiring:
  - main.py builds a `Notifier` after the orchestrator and Telegram are up
  - Notifier owns its own BackgroundScheduler instance (one cron, one job)
  - Stop is idempotent so quit_app can call it unconditionally
"""
from __future__ import annotations

import datetime as _dt
import logging
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

from .briefing import (
    get_compass_days_until_refresh,
    get_focus_contract,
    get_inbox_count,
)

log = logging.getLogger("jarvis_voice.notifier")


@dataclass(frozen=True)
class NotifierSettings:
    enabled: bool
    cron: str                          # crontab string, e.g. "0 9 * * *"
    channels: list[str]                # subset of {"telegram", "voice"}
    stale_park_days: int               # 0 disables the stale-park check
    inbox_threshold: int               # 0 disables; trigger when count >= this
    contract_required_by_hour: int     # 0–23; hour past which a missing contract triggers


# Type alias for a check function: takes the vault path, returns a one-line
# nudge or None if everything is fine.
Check = Callable[[Path], Optional[str]]


# ─────────────────────────────────────────────────────────────────────────
# Individual checks — each is pure(ish): vault in, optional nudge out.
# ─────────────────────────────────────────────────────────────────────────


def check_missing_focus_contract(vault: Path, required_by_hour: int) -> Optional[str]:
    """If it's past the cutoff hour and today.md still has no contract."""
    if required_by_hour <= 0:
        return None
    now = _dt.datetime.now()
    if now.hour < required_by_hour:
        return None
    on, _off = get_focus_contract(vault)
    if on:
        return None
    return (
        f"No focus contract yet today — it's past {required_by_hour:02d}:00. "
        f"Run /focus or /morning."
    )


def check_compass_refresh_overdue(vault: Path) -> Optional[str]:
    days = get_compass_days_until_refresh(vault)
    if days is None:
        return None
    if days >= 0:
        return None
    return (
        f"Compass refresh is {abs(days)} days overdue. "
        f"Sacred ritual — run /compass refresh."
    )


def check_inbox_overflow(vault: Path, threshold: int) -> Optional[str]:
    if threshold <= 0:
        return None
    n = get_inbox_count(vault)
    if n < threshold:
        return None
    return f"Inbox has {n} items waiting to be routed. Consider /morning."


# Match the "Last parked:" line in `areas/<slug>/parked.md`. Tolerates
# trailing markdown (em-dash, em-dash unicode, plain dash, or nothing).
_LAST_PARKED_RE = re.compile(
    r"^Last parked:\s*(\d{4}-\d{2}-\d{2})",
    re.MULTILINE,
)


def check_stale_parks(vault: Path, max_days: int) -> Optional[str]:
    if max_days <= 0:
        return None
    areas_root = vault / "areas"
    if not areas_root.is_dir():
        return None
    today = _dt.date.today()
    stale: list[tuple[str, int]] = []
    for area_dir in areas_root.iterdir():
        if not area_dir.is_dir():
            continue
        parked = area_dir / "parked.md"
        if not parked.is_file():
            continue
        try:
            md = parked.read_text(encoding="utf-8")
        except OSError:
            continue
        m = _LAST_PARKED_RE.search(md)
        if not m:
            continue
        try:
            d = _dt.date.fromisoformat(m.group(1))
        except ValueError:
            continue
        delta = (today - d).days
        if delta >= max_days:
            stale.append((area_dir.name, delta))
    if not stale:
        return None
    stale.sort(key=lambda t: -t[1])
    head = ", ".join(f"{name} ({days}d)" for name, days in stale[:4])
    extra = "" if len(stale) <= 4 else f" + {len(stale) - 4} more"
    return f"Stale parks: {head}{extra}. Resume or drop."


# ─────────────────────────────────────────────────────────────────────────
# Notifier
# ─────────────────────────────────────────────────────────────────────────


class Notifier:
    """Runs all enabled checks on a cron, broadcasts non-empty nudges.

    Channels are dependency-injected as `send_*` callables so this module
    stays decoupled from speaker/Telegram concretely — handy for tests
    and for adding new channels later (push, email, etc.).
    """

    def __init__(
        self,
        *,
        vault_path: Path,
        settings: NotifierSettings,
        send_telegram: Optional[Callable[[str], None]] = None,
        send_slack: Optional[Callable[[str], None]] = None,
        send_sms: Optional[Callable[[str], None]] = None,
        send_email: Optional[Callable[[str], None]] = None,
        send_voice: Optional[Callable[[str], None]] = None,
    ) -> None:
        self.vault = vault_path
        self.settings = settings
        self.send_telegram = send_telegram
        self.send_slack = send_slack
        self.send_sms = send_sms
        self.send_email = send_email
        self.send_voice = send_voice
        self.scheduler: Optional[BackgroundScheduler] = None

    def start(self) -> bool:
        """Start the cron. Returns True if anything was scheduled."""
        if not self.settings.enabled:
            log.info("Notifier disabled in config.")
            return False
        try:
            trigger = CronTrigger.from_crontab(self.settings.cron)
        except (ValueError, TypeError):
            log.exception(
                "Bad notifier cron %r — disabling.", self.settings.cron,
            )
            return False
        sch = BackgroundScheduler()
        sch.add_job(
            self.tick,
            trigger=trigger,
            id="notifier-tick",
            name="JARVIS outbound nudges",
            replace_existing=True,
            misfire_grace_time=60 * 30,
            max_instances=1,
            coalesce=True,
        )
        sch.start()
        self.scheduler = sch
        log.info("Notifier scheduled: %s", self.settings.cron)
        return True

    def stop(self) -> None:
        if self.scheduler is not None:
            try:
                self.scheduler.shutdown(wait=False)
            except Exception:
                log.exception("Notifier scheduler shutdown failed.")
            self.scheduler = None

    # ------------------------------------------------------------------
    # Tick — runs checks, dispatches if anything fires
    # ------------------------------------------------------------------

    def tick(self) -> Optional[str]:
        """Run every check, ship a consolidated nudge if any fired.

        Returns the composed message (for tests / manual debugging) or None
        if nothing triggered.
        """
        try:
            nudges = self._collect()
        except Exception:
            log.exception("Notifier checks raised.")
            return None
        if not nudges:
            log.debug("Notifier tick: all clear.")
            return None
        body = self._compose(nudges)
        self._broadcast(body)
        return body

    def _collect(self) -> list[str]:
        s = self.settings
        candidates: list[Optional[str]] = [
            check_missing_focus_contract(self.vault, s.contract_required_by_hour),
            check_compass_refresh_overdue(self.vault),
            check_inbox_overflow(self.vault, s.inbox_threshold),
            check_stale_parks(self.vault, s.stale_park_days),
        ]
        return [c for c in candidates if c]

    @staticmethod
    def _compose(nudges: list[str]) -> str:
        if len(nudges) == 1:
            return nudges[0]
        header = f"JARVIS — {len(nudges)} nudge{'s' if len(nudges) != 1 else ''}:"
        return header + "\n• " + "\n• ".join(nudges)

    def _broadcast(self, body: str) -> None:
        channels = set(self.settings.channels or [])
        sent_anywhere = False
        if "telegram" in channels and self.send_telegram is not None:
            try:
                self.send_telegram(body)
                sent_anywhere = True
            except Exception:
                log.exception("Notifier telegram broadcast failed.")
        if "slack" in channels and self.send_slack is not None:
            try:
                self.send_slack(body)
                sent_anywhere = True
            except Exception:
                log.exception("Notifier slack broadcast failed.")
        if "sms" in channels and self.send_sms is not None:
            try:
                self.send_sms(body)
                sent_anywhere = True
            except Exception:
                log.exception("Notifier sms broadcast failed.")
        if "email" in channels and self.send_email is not None:
            try:
                self.send_email(body)
                sent_anywhere = True
            except Exception:
                log.exception("Notifier email broadcast failed.")
        if "voice" in channels and self.send_voice is not None:
            try:
                self.send_voice(body)
                sent_anywhere = True
            except Exception:
                log.exception("Notifier voice broadcast failed.")
        if not sent_anywhere:
            log.warning(
                "Notifier had nudges but no channel wired/enabled: %r", body[:200],
            )
