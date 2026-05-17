"""APScheduler wrapper — fires each subagent on its configured cron.

Reads `refresh_cron` from every agent in config.agents and registers a job
that calls SubagentClient.dispatch with a generic "weekly pulse" task. The
agent's own brief defines what a pulse means.

Cron strings use the standard 5-field crontab syntax. Use a 5- or 6-field
format like "0 7 * * MON,THU" — see APScheduler CronTrigger.from_crontab.
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Optional

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

from .config import AgentEntry
from .subagent_client import SubagentClient

log = logging.getLogger("jarvis_voice.scheduler")


_PULSE_PROMPT = (
    "Weekly pulse. Run your standard method on your coverage area. "
    "Surface the most consequential developments since your last run, "
    "what they imply, and one concrete recommendation. "
    "Use the output format from your brief."
)


@dataclass
class ScheduledAgent:
    codename: str
    cron: str


class AgentScheduler:
    def __init__(self, client: SubagentClient, agents: dict[str, AgentEntry]) -> None:
        self.client = client
        self.agents = agents
        self.scheduler: Optional[BackgroundScheduler] = None

    def start(self) -> list[ScheduledAgent]:
        registered: list[ScheduledAgent] = []
        self.scheduler = BackgroundScheduler()
        for codename, entry in self.agents.items():
            if not entry.refresh_cron:
                continue
            try:
                trigger = CronTrigger.from_crontab(entry.refresh_cron)
            except (ValueError, TypeError):
                log.exception("Bad cron for %s: %r — skipping", codename, entry.refresh_cron)
                continue
            self.scheduler.add_job(
                self._fire,
                trigger=trigger,
                kwargs={"codename": codename},
                id=f"refresh-{codename}",
                name=f"refresh {codename}",
                replace_existing=True,
                misfire_grace_time=60 * 30,  # 30 min grace if PC was asleep
                max_instances=1,
                coalesce=True,
            )
            registered.append(ScheduledAgent(codename, entry.refresh_cron))
            log.info("scheduled %s: %s", codename, entry.refresh_cron)
        if registered:
            self.scheduler.start()
        return registered

    def stop(self) -> None:
        if self.scheduler is not None:
            self.scheduler.shutdown(wait=False)
            self.scheduler = None

    def _fire(self, codename: str) -> None:
        try:
            log.info("scheduled fire: %s", codename)
            self.client.dispatch(codename, _PULSE_PROMPT)
        except Exception:
            log.exception("scheduled run for %s failed", codename)
