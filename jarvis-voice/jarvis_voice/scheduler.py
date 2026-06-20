"""APScheduler wrapper — fires each subagent on its configured cron.

Reads `refresh_cron` from every agent in config.agents and registers a job that
ENQUEUES an agent.dispatch on runtime/agent-bus.jsonl (it does NOT call
SubagentClient directly). Routing through the bus means a scheduled run flows
through the exact same watcher path as a manual dispatch: the daemon picks it up,
drives status.json idle→thinking→idle (so the /dash cockpit shows it running),
and — crucially — the on-complete pipeline cascade in agent_bus._CHAINS fires the
downstream agents. A direct client.dispatch() would update status.json but skip
the cascade, breaking the pipeline.

Each agent's task is `refresh_task` from config, falling back to a generic pulse.
The engine is auto-selected by the watcher (claude for profile-less chiefs/
outbound, hermes otherwise).

History: the in-process APScheduler was retired 2026-06-12 because it fired a
GENERIC pulse via cheap Hermes and double-ran with the bin/agents Windows-task
cron. This bus-routed version fixes both: it fires SPECIFIC pipeline tasks and is
the single recurrence path for the pipeline ROOT agents only (downstream agents
arrive via _CHAINS, never their own cron) — so do NOT also register these roots
in bin/agents/registry.ps1, or they double-run again.

Cron strings use standard 5-field crontab syntax, e.g. "0 7 * * MON,THU".
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

from .agent_bus import append_dispatch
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
    def __init__(
        self,
        client: SubagentClient,
        agents: dict[str, AgentEntry],
        repo_root: Optional[Path] = None,
    ) -> None:
        self.client = client
        self.agents = agents
        # Bus file the daemon's AgentBusWatcher tails (repo-root/runtime).
        # client.repo_root is the same root main.py passes the watcher.
        root = repo_root if repo_root is not None else getattr(client, "repo_root", Path("."))
        self._bus_file = Path(root) / "runtime" / "agent-bus.jsonl"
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
        """Enqueue the agent on the bus. The watcher runs it (status.json) and
        fires its _CHAINS downstream on completion."""
        try:
            entry = self.agents.get(codename)
            task = (entry.refresh_task if entry and entry.refresh_task else _PULSE_PROMPT)
            ok = append_dispatch(
                self._bus_file, to=codename, task=task, from_="scheduler",
            )
            log.info("scheduled fire: %s (enqueued=%s)", codename, ok)
        except Exception:
            log.exception("scheduled run for %s failed", codename)
