"""Voice-loop orchestrator.

Hybrid router:
  Stage 1 — keyword fast-path. Detects agent codenames, "open <url>", explicit
            vault commands (park / decide / area: ...). Fast, free, no LLM.
  Stage 2 — Groq Llama 3.3 intent classifier (cheap, ~200ms) for anything
            ambiguous. Returns one of: self_answer | vault_write | shell |
            dispatch_<codename>.

The orchestrator owns the post-transcription path. Wake-word + STT happen
upstream in main.py / listener.py / transcriber.py.
"""
from __future__ import annotations

import datetime as _dt
import json
import logging
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional

from openai import OpenAI

from .router import RoutingResult, route as vault_route
from .status_bus import get_bus
from .subagent_client import SubagentClient, dispatch_async
from .shell_exec import execute as shell_execute
from .vault import VaultWriteError, append, list_area_slugs

log = logging.getLogger("jarvis_voice.orchestrator")

_AGENT_CODENAMES = ("mercedes", "aston", "bugatti", "ferrari")

# Verbs that strongly suggest the user wants us to do something rather than
# just write a note. These bypass the keyword vault-write fast-path.
_ACTION_VERBS = (
    "open", "launch", "start", "run", "close", "kill",
    "research", "draft", "find", "post", "scan", "analyze", "summarize",
    "what's", "what is", "who is", "tell me", "explain",
)


@dataclass(frozen=True)
class OrchestratorConfig:
    intent_mode: str             # "keyword" | "llm" | "hybrid"
    intent_model: str            # e.g. "llama-3.3-70b-versatile"
    intent_api_key_env: str      # "GROQ_API_KEY"
    intent_base_url: str         # "https://api.groq.com/openai/v1"
    confirm_destructive: bool


@dataclass(frozen=True)
class ShellSettings:
    enabled: bool
    allowlist: list[str]
    confirm_before_run: bool
    timeout_s: int


@dataclass
class OrchestratorResult:
    action: str               # "self_answer" | "vault_write" | "shell" | "dispatch" | "noop"
    spoken: str               # what TTS should say (may be empty for fire-and-forget)
    detail: dict              # action-specific payload


class Orchestrator:
    def __init__(
        self,
        *,
        repo_root: Path,
        cfg: OrchestratorConfig,
        shell_cfg: ShellSettings,
        subagent_client: SubagentClient,
        on_speak: Callable[[str], None],
        on_confirm: Optional[Callable[[str], bool]] = None,
    ) -> None:
        self.repo_root = repo_root
        self.cfg = cfg
        self.shell_cfg = shell_cfg
        self.subagent = subagent_client
        self.on_speak = on_speak
        self.on_confirm = on_confirm
        self._bus = get_bus()

    # ────────────────────────────────────────────────────────────────────
    # Entry
    # ────────────────────────────────────────────────────────────────────

    def handle(self, utterance: str) -> OrchestratorResult:
        utterance = utterance.strip()
        self._bus.update(main="thinking", last_utterance=utterance)
        log.info("orchestrator <- %r", utterance[:120])

        # Stage 1 — keyword fast-path
        fast = self._keyword_path(utterance)
        if fast is not None:
            return self._finalize(fast)

        # Stage 2 — LLM intent classifier
        if self.cfg.intent_mode in ("llm", "hybrid"):
            try:
                slow = self._llm_path(utterance)
                if slow is not None:
                    return self._finalize(slow)
            except Exception:
                log.exception("LLM intent classification failed; falling back to vault write.")

        # Fallback — write to inbox.
        return self._finalize(self._vault_write(utterance, mode="quick"))

    # ────────────────────────────────────────────────────────────────────
    # Stage 1 — keyword
    # ────────────────────────────────────────────────────────────────────

    def _keyword_path(self, utterance: str) -> Optional[OrchestratorResult]:
        lower = utterance.lower()
        first = lower.split(" ", 1)[0] if lower else ""

        # Agent codename as first word: "mercedes, find me..."
        for code in _AGENT_CODENAMES:
            if re.match(rf"^{code}[,:\s]", lower):
                task = re.sub(rf"^{code}[,:\s]+", "", utterance, count=1).strip()
                return self._dispatch(code, task)

        # Explicit vault verbs route to inbox/area state.
        if first in ("park", "decide", "decision", "capture") or ":" in utterance.split(" ", 1)[0]:
            return self._vault_write(utterance, mode="directed")

        # Strong action verbs — don't write to vault, route to LLM classifier.
        if first in _ACTION_VERBS:
            return None  # let stage 2 handle

        return None

    # ────────────────────────────────────────────────────────────────────
    # Stage 2 — LLM
    # ────────────────────────────────────────────────────────────────────

    _CLASSIFIER_PROMPT = """You are JARVIS's intent classifier. The user just spoke. Decide what action to take.

Return ONLY a JSON object, no prose, with these fields:
  "action":  one of "self_answer" | "vault_write" | "shell" | "dispatch"
  "agent":   when action=dispatch, one of "mercedes" | "aston" | "bugatti" | "ferrari"; else null
  "task":    when action=dispatch, the cleaned task for the agent; else null
  "command": when action=shell, the exact Windows command to run; else null
  "answer":  when action=self_answer, a short spoken reply (<=2 sentences); else null

Routing rules:
- mercedes = Auctus research (Real Estate, Investment Banking, Construction, Energy).
- aston    = Auctus marketing (LinkedIn, social, B2B persuasion).
- bugatti  = Alt. Ego research (startups, VCs, funding).
- ferrari  = Alt. Ego marketing (Instagram, consumer GTM, multimodal).
- shell    = launching apps, opening URLs/files, simple Windows commands.
- vault_write = the user wants to capture a thought, log a status, park work.
- self_answer = a short factual question JARVIS can answer in one line.

Return JSON only."""

    def _llm_path(self, utterance: str) -> Optional[OrchestratorResult]:
        key = os.environ.get(self.cfg.intent_api_key_env)
        if not key:
            log.warning("No %s; skipping LLM intent classifier.", self.cfg.intent_api_key_env)
            return None
        client = OpenAI(api_key=key, base_url=self.cfg.intent_base_url)
        resp = client.chat.completions.create(
            model=self.cfg.intent_model,
            messages=[
                {"role": "system", "content": self._CLASSIFIER_PROMPT},
                {"role": "user", "content": utterance},
            ],
            temperature=0.1,
            max_tokens=400,
            response_format={"type": "json_object"},
        )
        raw = resp.choices[0].message.content or "{}"
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            log.warning("Classifier returned non-JSON: %r", raw[:200])
            return None
        action = data.get("action")

        if action == "dispatch":
            code = data.get("agent")
            task = (data.get("task") or utterance).strip()
            if code in _AGENT_CODENAMES:
                return self._dispatch(code, task)

        if action == "shell":
            cmd = (data.get("command") or "").strip()
            if cmd:
                return self._shell(cmd)

        if action == "self_answer":
            answer = (data.get("answer") or "").strip()
            if answer:
                return OrchestratorResult("self_answer", answer, {"reply": answer})

        if action == "vault_write":
            return self._vault_write(utterance, mode="quick")

        return None

    # ────────────────────────────────────────────────────────────────────
    # Action handlers
    # ────────────────────────────────────────────────────────────────────

    def _vault_write(self, utterance: str, mode: str) -> OrchestratorResult:
        slugs = list_area_slugs(self.repo_root)
        rr: RoutingResult = vault_route(utterance, mode=mode, area_slugs=slugs)
        try:
            append(self.repo_root, rr.relative_path, rr.entry)
            spoken = "Got it." if rr.confidence == "high" else "Logged to inbox."
            return OrchestratorResult(
                "vault_write", spoken,
                {"path": rr.relative_path, "note": rr.note},
            )
        except VaultWriteError as e:
            log.error("Vault write failed: %s", e)
            return OrchestratorResult(
                "vault_write", "Couldn't write that, sir.",
                {"error": str(e)},
            )

    def _shell(self, cmd: str) -> OrchestratorResult:
        if not self.shell_cfg.enabled:
            return OrchestratorResult("noop", "Shell is disabled, sir.", {})
        confirm_fn = None
        if self.shell_cfg.confirm_before_run and self.on_confirm is not None:
            confirm_fn = lambda: self.on_confirm(cmd)  # noqa: E731
        result = shell_execute(
            cmd,
            vault_root=self.repo_root,
            allowlist=self.shell_cfg.allowlist,
            confirm_before_run=self.shell_cfg.confirm_before_run,
            confirm_fn=confirm_fn,
            timeout_s=self.shell_cfg.timeout_s,
        )
        return OrchestratorResult("shell", result.summary, {"result": result})

    def _dispatch(self, codename: str, task: str) -> OrchestratorResult:
        if not task:
            return OrchestratorResult(
                "noop", f"{codename.title()} is standing by — give me a task.", {}
            )
        # Ack immediately; run async; the on_done callback can speak on completion.
        def on_done(result, err):
            if err is not None:
                self.on_speak(f"{codename.title()} hit an error.")
                self._bus.set_agent(codename, state="error")
                return
            # Speak a short readback. The first ~2 sentences of the response.
            text = (result.response_text or "").strip()
            head = re.split(r"(?<=[.!?])\s+", text, maxsplit=2)
            readback = " ".join(head[:2])[:400] if head else "Done."
            self.on_speak(f"{codename.title()} is done. {readback}")

        dispatch_async(self.subagent, codename, task, on_done=on_done)
        return OrchestratorResult(
            "dispatch",
            f"On it, sir. {codename.title()} is on the case.",
            {"agent": codename, "task": task},
        )

    # ────────────────────────────────────────────────────────────────────
    # Tail
    # ────────────────────────────────────────────────────────────────────

    def _finalize(self, result: OrchestratorResult) -> OrchestratorResult:
        self._bus.update(
            main="idle",
            last_response=result.spoken,
        )
        if result.spoken:
            self.on_speak(result.spoken)
        log.info("orchestrator -> %s | spoken=%r", result.action, result.spoken[:80])
        return result
