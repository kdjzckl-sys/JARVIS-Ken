"""Calls a free-tier LLM per agent.

Loads the agent's .claude/agents/<codename>.md as the system prompt, strips
YAML frontmatter, and calls the provider via openai-compatible client.

Each agent has its own provider/key — see config.agents.

Output convention: write to areas/<biz>/<codename>/YYYY-MM-DD-<slug>/brief.md
plus sources.md when applicable. State.md gets an append-only one-liner.
"""
from __future__ import annotations

import datetime as _dt
import logging
import os
import re
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from openai import OpenAI

from .status_bus import get_bus

log = logging.getLogger("jarvis_voice.subagent_client")


# Each agent's business folder under areas/
_BUSINESS_FOR = {
    "mercedes": "auctus",
    "aston": "auctus",
    "bugatti": "alt-ego",
    "ferrari": "alt-ego",
}


@dataclass(frozen=True)
class AgentConfig:
    codename: str          # mercedes / aston / bugatti / ferrari
    provider: str          # groq / google / mistral / cerebras
    model: str             # provider-specific model id
    api_key_env: str       # env var name holding the API key
    base_url: str          # OpenAI-compatible base URL
    multimodal: bool = False


@dataclass(frozen=True)
class AgentResult:
    codename: str
    slug: str
    brief_path: Path
    response_text: str
    elapsed_s: float


_FRONTMATTER_RE = re.compile(r"^---\s*\n.*?\n---\s*\n", re.DOTALL)


def _load_system_prompt(repo_root: Path, codename: str) -> str:
    """Read .claude/agents/<codename>.md and strip the YAML frontmatter."""
    agent_md = repo_root / ".claude" / "agents" / f"{codename}.md"
    if not agent_md.exists():
        raise FileNotFoundError(f"Agent definition missing: {agent_md}")
    text = agent_md.read_text(encoding="utf-8")
    return _FRONTMATTER_RE.sub("", text, count=1).strip()


def _slug(s: str, max_len: int = 48) -> str:
    s = re.sub(r"[^\w\s-]", "", s.lower()).strip()
    s = re.sub(r"[\s_-]+", "-", s)
    return s[:max_len].rstrip("-") or "untitled"


def _client_for(agent_cfg: AgentConfig) -> OpenAI:
    api_key = os.environ.get(agent_cfg.api_key_env)
    if not api_key:
        raise RuntimeError(
            f"Missing API key for {agent_cfg.codename}: env var {agent_cfg.api_key_env} unset. "
            f"Set it in jarvis-voice/.env."
        )
    return OpenAI(api_key=api_key, base_url=agent_cfg.base_url)


class SubagentClient:
    """Synchronous facade. Call .dispatch() to run one agent end-to-end."""

    def __init__(self, repo_root: Path, agents: dict[str, AgentConfig]) -> None:
        self.repo_root = repo_root
        self.agents = agents
        self._bus = get_bus()

    def dispatch(
        self,
        codename: str,
        task: str,
        *,
        image_b64: Optional[str] = None,
    ) -> AgentResult:
        if codename not in self.agents:
            raise KeyError(f"Unknown agent: {codename}")
        cfg = self.agents[codename]
        if image_b64 and not cfg.multimodal:
            raise ValueError(f"{codename} does not accept images.")

        system = _load_system_prompt(self.repo_root, codename)
        client = _client_for(cfg)
        bus = self._bus

        bus.set_agent(codename, state="thinking", last_run=_dt.datetime.now().isoformat())
        t0 = _dt.datetime.now()
        log.info("dispatch %s: %s", codename, task[:80])

        user_content: list[dict] | str = task
        if image_b64:
            user_content = [
                {"type": "text", "text": task},
                {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{image_b64}"}},
            ]

        try:
            resp = client.chat.completions.create(
                model=cfg.model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user_content},
                ],
                temperature=0.7,
                max_tokens=4000,
            )
            text = resp.choices[0].message.content or ""
        except Exception:
            bus.set_agent(codename, state="error")
            log.exception("Subagent %s call failed", codename)
            raise

        elapsed = (_dt.datetime.now() - t0).total_seconds()
        slug = _slug(task)
        brief_path = self._write_brief(codename, slug, task, text)
        self._append_state(codename, task, slug)

        bus.set_agent(
            codename,
            state="idle",
            last_brief=str(brief_path.relative_to(self.repo_root)),
        )
        log.info("dispatch %s done in %.1fs → %s", codename, elapsed, brief_path)

        return AgentResult(
            codename=codename,
            slug=slug,
            brief_path=brief_path,
            response_text=text,
            elapsed_s=elapsed,
        )

    def _write_brief(
        self, codename: str, slug: str, task: str, response_text: str
    ) -> Path:
        biz = _BUSINESS_FOR[codename]
        date = _dt.datetime.now().strftime("%Y-%m-%d")
        run_dir = self.repo_root / "areas" / biz / codename / f"{date}-{slug}"
        run_dir.mkdir(parents=True, exist_ok=True)
        brief = run_dir / "brief.md"
        body = (
            f"# {task}\n\n"
            f"<!-- generated by {codename} at {_dt.datetime.now().isoformat()} -->\n\n"
            f"{response_text}\n"
        )
        brief.write_text(body, encoding="utf-8")
        return brief

    def _append_state(self, codename: str, task: str, slug: str) -> None:
        biz = _BUSINESS_FOR[codename]
        state_file = self.repo_root / "areas" / biz / codename / "state.md"
        ts = _dt.datetime.now().strftime("%Y-%m-%d %H:%M")
        line = f"- {ts} | {task[:80]} | slug: {slug}\n"
        with state_file.open("a", encoding="utf-8") as f:
            f.write(line)


def dispatch_async(
    client: SubagentClient,
    codename: str,
    task: str,
    *,
    on_done: Optional[callable] = None,
    image_b64: Optional[str] = None,
) -> threading.Thread:
    """Fire-and-forget dispatch. on_done(result|None, exception|None)."""

    def run():
        try:
            result = client.dispatch(codename, task, image_b64=image_b64)
            if on_done:
                on_done(result, None)
        except Exception as e:
            log.exception("Async dispatch %s failed", codename)
            if on_done:
                on_done(None, e)

    t = threading.Thread(target=run, daemon=True, name=f"dispatch-{codename}")
    t.start()
    return t
