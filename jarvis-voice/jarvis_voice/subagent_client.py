"""Dispatch a task to an agent via the Hermes runtime.

Each agent (Mercedes/Aston/Bugatti/Ferrari/BMW) is a Hermes profile with
its own .env, config.yaml, and SOUL.md under ~/.hermes/profiles/<code>/.
This module shells out to `hermes --profile <code> --ignore-rules -z <task>`
and returns the response text.

Why Hermes instead of direct LLM HTTP:
  - Per-profile config (model, provider, API key) lives in one place.
  - Hermes gives every agent tool access (terminal, browser, file ops, MCP)
    that the old HTTP-only dispatch couldn't provide.
  - BMW (lead-gen) needs real tools — and uniformity across agents matters.

The `--ignore-rules` flag is important: it stops Hermes from auto-injecting
the project's CLAUDE.md / AGENTS.md into the context. Without it, every
agent would think it was JARVIS instead of its own persona.

Output convention is unchanged: write to areas/<biz>/<codename>/YYYY-MM-DD-<slug>/brief.md
plus sources.md when applicable. State.md gets an append-only one-liner.
"""
from __future__ import annotations

import datetime as _dt
import logging
import os
import re
import shutil
import subprocess
import threading
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from .events_bridge import emit as _emit_event
from .hybrid_retriever import HybridRetriever
from .status_bus import get_bus

log = logging.getLogger("jarvis_voice.subagent_client")


# Each agent's business folder under areas/
_BUSINESS_FOR = {
    "mercedes": "auctus",
    "aston": "auctus",
    "bmw": "auctus",
    "lambo": "auctus",
    "bugatti": "alt-ego",
    "ferrari": "alt-ego",
    "midas": "alt-ego",
    "pagani": "alt-ego",
    "extro": "network",
    "bolt": "personal",
    "ford": "personal",
    "kenny": "personal",
    "nissan": "personal",
    "ultron": "personal",
    "vision": "personal",
    "structuro": "personal",
}


# Where Hermes installs on Windows. Used to find the launcher if it's not
# on PATH (PATH inheritance is unreliable from a venv started before
# install) and to set HERMES_HOME for the dispatch subprocess so profiles
# resolve to ~/.hermes/profiles/<name>/ on Win.
_HERMES_DEFAULT_HOME = Path(os.environ.get("LOCALAPPDATA", "")) / "hermes"
_HERMES_DEFAULT_EXE = _HERMES_DEFAULT_HOME / "hermes-agent" / "venv" / "Scripts" / "hermes.exe"


def _resolve_hermes_home() -> str:
    """HERMES_HOME from env if set; otherwise the Windows default."""
    return os.environ.get("HERMES_HOME") or str(_HERMES_DEFAULT_HOME)


# Hard cap per dispatch. Hermes may take a few seconds to boot per call,
# plus the LLM call itself. Most subagent tasks finish in under 2 minutes, but
# a deep ultron audit that actually reads code can run several minutes, so the
# cap has headroom. It is a ceiling, not a wait — fast agents return immediately.
_DISPATCH_TIMEOUT_S = 420


def _kill_proc_tree(pid: int) -> None:
    """Kill a process AND all its descendants.

    On Windows, a timeout kill hits only the immediate child; Hermes spawns
    grandchildren that keep the stdout pipe open, so communicate() can block
    past the timeout (the dispatch then hangs and the agent sticks in
    'thinking' forever). `taskkill /T /F` takes out the whole tree so the pipe
    closes and the dispatch fails cleanly to an error state.
    """
    try:
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(pid)],
                capture_output=True, timeout=15, check=False,
            )
        else:
            import signal
            os.killpg(os.getpgid(pid), signal.SIGKILL)
    except Exception:
        log.exception("failed to kill process tree for pid %s", pid)


@dataclass(frozen=True)
class AgentConfig:
    """Kept for back-compat with main.py's wiring; only `codename` and
    `multimodal` are still meaningful (Hermes owns model/provider/keys now)."""
    codename: str
    provider: str
    model: str
    api_key_env: str
    base_url: str
    multimodal: bool = False


@dataclass(frozen=True)
class AgentResult:
    codename: str
    slug: str
    brief_path: Path
    response_text: str
    elapsed_s: float


def _slug(s: str, max_len: int = 48) -> str:
    s = re.sub(r"[^\w\s-]", "", s.lower()).strip()
    s = re.sub(r"[\s_-]+", "-", s)
    return s[:max_len].rstrip("-") or "untitled"


def _resolve_hermes_exe() -> str:
    """Find the Hermes launcher. Prefer PATH, fall back to default install dir."""
    on_path = shutil.which("hermes")
    if on_path:
        return on_path
    if _HERMES_DEFAULT_EXE.exists():
        return str(_HERMES_DEFAULT_EXE)
    raise RuntimeError(
        "hermes CLI not found. Install Hermes via "
        "`irm https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.ps1 | iex` "
        "(see README)."
    )


class SubagentClient:
    """Synchronous facade. Call .dispatch() to run one agent end-to-end.

    Each dispatch shells out to Hermes:
      hermes --profile <codename> --ignore-rules -z "<task>"

    Before the dispatch, the task is enriched with top-K snippets from the
    inner Obsidian vault (obsidian-mind + obsidian-second-brain + Kenneth's
    notes). This grounds Hermes's response in actual project context.

    Hermes loads ~/.hermes/profiles/<codename>/{config.yaml,.env,SOUL.md}
    and returns the agent's final response on stdout. We treat that response
    as the agent's brief and write it to the vault using the same layout as
    the previous direct-HTTP dispatch.
    """

    # Number of vault snippets prepended to each dispatch. Higher = better
    # grounding but a longer prompt. 5 is a sane default; raise if Hermes
    # is missing relevant context, lower if its responses get diluted.
    _CONTEXT_TOP_K = 5

    def __init__(self, repo_root: Path, agents: dict[str, AgentConfig]) -> None:
        self.repo_root = repo_root
        self.agents = agents
        self._bus = get_bus()
        self._hermes_exe: Optional[str] = None  # resolved lazily on first dispatch
        # Inner JARVIS vault — where obsidian-mind + obsidian-second-brain live.
        # Hybrid keyword+semantic grounding. If the semantic index is unbuilt it
        # degrades to keyword-only; if the vault/ripgrep are absent it soft-fails
        # to no-op (dispatch still runs, just without vault grounding).
        self._obsidian = HybridRetriever(repo_root / "JARVIS")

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
        if image_b64:
            # Hermes -z is text-in/text-out. Image piping needs `--image <path>`
            # which we'd need to stage to a tempfile. Skip for now — ferrari's
            # multimodal use is for /dispatch ferrari workflows, not voice.
            log.warning(
                "Image input to %s not yet supported via Hermes dispatch; "
                "ignoring image.", codename,
            )

        if self._hermes_exe is None:
            self._hermes_exe = _resolve_hermes_exe()

        bus = self._bus
        # Clear any stale error from a previous dispatch so the UI banner
        # doesn't stick across runs.
        bus.set_agent(
            codename,
            state="thinking",
            last_run=_dt.datetime.now().isoformat(),
            last_error=None,
        )
        # Light the orb: signal the web event bus that this agent is working.
        cid = uuid.uuid4().hex[:12]

        def _ms() -> int:
            return int(_dt.datetime.now().timestamp() * 1000)

        _emit_event({
            "type": "agent.dispatched",
            "agent": codename,
            "correlationId": cid,
            "task": task[:200],
            "ts": _ms(),
        })
        t0 = _dt.datetime.now()
        log.info("dispatch %s -> hermes: %s", codename, task[:80])

        # Enrich the task with vault context before handing off to Hermes.
        # The agent stays free to ignore the context; including it costs a
        # small prompt tax and gives a big lift when the answer lives in the
        # vault already (past briefs, decisions, area state, ICP docs).
        context_block = self._obsidian.context_block(task, top_k=self._CONTEXT_TOP_K)
        if context_block:
            enriched_task = f"{context_block}\n\n---\n\nUser task:\n{task}"
            log.info("vault context: %d chars", len(context_block))
        else:
            enriched_task = task

        # cwd matters: Hermes auto-injects CLAUDE.md/AGENTS.md from cwd unless
        # --ignore-rules is passed. We pass it AND launch from a neutral dir
        # so even if the flag is forgotten in a future change, no leak.
        # HERMES_HOME must be passed explicitly — the user-level env var
        # the installer set isn't inherited by this Python process if the
        # venv shell started before the installer ran.
        sub_env = dict(os.environ)
        sub_env["HERMES_HOME"] = _resolve_hermes_home()
        # Popen + communicate (not subprocess.run) so a timeout can kill the
        # whole process tree. subprocess.run's internal kill only reaps the
        # immediate child; a Hermes grandchild holding the stdout pipe would
        # otherwise block the post-timeout read and hang the dispatch forever.
        proc = subprocess.Popen(
            [self._hermes_exe, "--profile", codename, "--ignore-rules", "-z", enriched_task],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            cwd=str(Path(os.environ.get("TEMP", "."))),
            env=sub_env,
        )
        try:
            stdout, stderr = proc.communicate(timeout=_DISPATCH_TIMEOUT_S)
        except subprocess.TimeoutExpired:
            _kill_proc_tree(proc.pid)
            try:
                stdout, stderr = proc.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                stdout, stderr = "", ""
            msg = f"timed out after {_DISPATCH_TIMEOUT_S}s"
            bus.set_agent_error(codename, msg)
            _emit_event({"type": "agent.error", "agent": codename, "correlationId": cid, "error": msg, "ts": _ms()})
            log.error("Subagent %s %s", codename, msg)
            raise RuntimeError(f"{codename} {msg}")

        if proc.returncode != 0:
            # Hermes -z prints errors to stderr and exits non-zero.
            err = (stderr or "").strip()[:500]
            bus.set_agent_error(codename, err or f"exit {proc.returncode}")
            _emit_event({"type": "agent.error", "agent": codename, "correlationId": cid, "error": err or f"exit {proc.returncode}", "ts": _ms()})
            log.error("Subagent %s exit %d: %s", codename, proc.returncode, err)
            raise RuntimeError(f"{codename} dispatch failed: {err or 'unknown error'}")

        text = (stdout or "").strip()
        if not text:
            err = (stderr or "").strip()[:500]
            bus.set_agent_error(codename, "empty response")
            _emit_event({"type": "agent.error", "agent": codename, "correlationId": cid, "error": "empty response", "ts": _ms()})
            raise RuntimeError(f"{codename} returned empty response. stderr: {err}")

        elapsed = (_dt.datetime.now() - t0).total_seconds()
        slug = _slug(task)
        brief_path = self._write_brief(codename, slug, task, text)
        self._append_state(codename, task, slug)

        bus.set_agent(
            codename,
            state="idle",
            last_brief=str(brief_path.relative_to(self.repo_root)),
        )
        _emit_event({"type": "agent.complete", "agent": codename, "correlationId": cid, "ts": _ms()})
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


# Inter-agent handoff: an agent may end its reply with a line like
#   @handoff bolt: build the 8-week sprint block
# which enqueues exactly one bounded follow-up dispatch. Hop cap + no
# immediate self-loop are enforced by the orchestrator that calls this.
_HANDOFF_RE = re.compile(
    r"^@handoff\s+(?P<code>[a-z]+)\s*:\s*(?P<task>.+)$",
    re.IGNORECASE | re.MULTILINE,
)


def parse_handoff(
    text: str, known: "frozenset[str] | set[str] | tuple[str, ...]"
) -> Optional[tuple[str, str]]:
    """First valid `@handoff <codename>: <task>` line as (codename, task), else None."""
    if not text:
        return None
    for m in _HANDOFF_RE.finditer(text):
        code = m.group("code").lower()
        task = m.group("task").strip().strip(" .!?")
        if code in known and task:
            return code, task
    return None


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
