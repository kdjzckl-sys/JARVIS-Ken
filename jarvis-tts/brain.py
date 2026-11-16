"""Brain endpoint — the web orb's local intelligence.

Two layers, no cloud cost beyond the free provider tier configured in
jarvis-voice/config.yaml (cerebras as of 2026-08-23; groq was removed by
Ultron P1-4 -- known-compromised, unrotated key):

1. COMMANDS route through the jarvis-voice orchestrator (recall, agent
   dispatch, shell, explicit vault captures) — same brain the desktop daemon
   uses.
2. CONVERSATION (everything that isn't a clear command) goes to a real
   conversational LLM with the JARVIS persona + recent history, so the orb
   talks like a person instead of a router. This is what makes the local orb
   feel like the old ElevenLabs agent — minus the bill.

channel="web" behaves like the text channel: never drives a local speaker;
all output comes back in the response.
"""
from __future__ import annotations

import logging
import os
import sys
from functools import lru_cache
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

log = logging.getLogger("jarvis-tts.brain")

# jarvis_voice isn't pip-installed; it's the sibling package dir. Put it on the
# path so we can import the orchestrator + config.
_JV_DIR = Path(__file__).resolve().parent.parent / "jarvis-voice"
if str(_JV_DIR) not in sys.path:
    sys.path.insert(0, str(_JV_DIR))

router = APIRouter()


class Turn(BaseModel):
    role: str  # "user" | "assistant" (or "ai")
    text: str


class RespondRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=4000)
    # Recent transcript so conversation has context. Newest last.
    history: Optional[list[Turn]] = None


class _NullSpeaker:
    """No-op Speaker so the orchestrator never spins up Piper/SAPI here."""

    def say(self, text: str, on_done=None) -> None:  # noqa: ANN001
        return None

    def say_with_barge_in(self, text: str, *, on_barge_in=None) -> str:  # noqa: ANN001
        return "done"

    def interrupt(self) -> None:
        return None

    @property
    def is_speaking(self) -> bool:
        return False

    def shutdown(self) -> None:
        return None


@lru_cache(maxsize=1)
def _config():
    """Load jarvis-voice config + .env once."""
    # Load the daemon's .env so the configured provider key (classifier, recall
    # composer, AND the conversational reply) and agent keys are present.
    # This module hardcodes no provider -- it inherits whatever
    # jarvis-voice/config.yaml names, which is why removing groq there was
    # sufficient to move this path too.
    try:
        from dotenv import load_dotenv
        env_path = _JV_DIR / ".env"
        if env_path.exists():
            load_dotenv(env_path, override=False)
            log.info("Loaded env from %s", env_path)
    except ImportError:
        log.warning("python-dotenv not installed; relying on process env vars.")

    from jarvis_voice.config import load_config
    return load_config(_JV_DIR / "config.yaml")


@lru_cache(maxsize=1)
def _orchestrator():
    """Build a headless orchestrator once (mirrors main.py._run_handle_once)."""
    from jarvis_voice.orchestrator import (
        Orchestrator,
        OrchestratorConfig,
        ShellSettings,
    )
    from jarvis_voice.subagent_client import AgentConfig, SubagentClient

    cfg = _config()
    repo_root = _JV_DIR.parent

    if not cfg.agents:
        raise RuntimeError(
            "No agents configured in jarvis-voice/config.yaml; the orchestrator "
            "can't be built (it needs at least one agent)."
        )

    agent_cfgs = {
        code: AgentConfig(
            codename=code,
            provider=e.provider,
            model=e.model,
            api_key_env=e.api_key_env,
            base_url=e.base_url,
            multimodal=e.multimodal,
        )
        for code, e in cfg.agents.items()
    }
    subagent = SubagentClient(repo_root, agent_cfgs)
    orch = Orchestrator(
        repo_root=repo_root,
        vault_path=cfg.vault_path,
        cfg=OrchestratorConfig(
            intent_mode=cfg.orchestrator.intent_mode,
            intent_model=cfg.orchestrator.intent_model,
            intent_api_key_env=cfg.orchestrator.intent_api_key_env,
            intent_base_url=cfg.orchestrator.intent_base_url,
            confirm_destructive=cfg.orchestrator.confirm_destructive,
        ),
        shell_cfg=ShellSettings(
            enabled=cfg.shell.enabled,
            allowlist=list(cfg.shell.allowlist),
            confirm_before_run=True,  # web can't confirm; refuse rather than run
            timeout_s=cfg.shell.timeout_s,
        ),
        briefing_cfg=cfg.briefing,
        converse_cfg=cfg.converse,
        subagent_client=subagent,
        speaker=_NullSpeaker(),
    )
    log.info("Web brain orchestrator built (agents: %s)", sorted(cfg.agents.keys()))
    return orch


# ── Conversational layer ──────────────────────────────────────────────────

_CONVERSE_SYSTEM = """You are JARVIS, Kenneth's personal chief of staff, speaking to him out loud.

Kenneth: college freshman in NJ/NY studying Mathematical Finance. Founder of Auctus (AI consulting — the cashflow business) and Alt. Ego (a gamified AI persona app — the big bet). Career target: Sales & Trading at a bank or asset manager. He thinks in founder and financial frameworks.

Voice: direct, founder-tone, a little dry. No filler. Never "great question", never "I'd be happy to", never apologies. Push back when he's wrong. Numbers and tradeoffs over vibes. You have a point of view.

You are SPEAKING, not writing:
- One to three sentences. Conversational, never an essay.
- No markdown, no bullet lists, no symbols read aloud. Say numbers like a person ("about three thousand", not "$3,000").
- Answer first; give reasoning only if he asks.
- Brief and wry is fine. You are not a cheerleader.

If you don't know, say so plainly. Never fabricate."""

# Conversation-first gate. The orchestrator dispatches aggressively (any
# business-flavored phrase → an agent), which is wrong for a chat orb. So we
# decide COMMAND vs CONVERSATION up front; only explicit commands reach the
# orchestrator.
_GATE_SYSTEM = """You route Kenneth's spoken message to JARVIS. Output ONE word: COMMAND or CONVERSATION.

COMMAND — an explicit instruction to DO a concrete task:
- Dispatch an agent for research/marketing/leads: "have Mercedes research office REITs", "draft a LinkedIn post", "find construction leads" (only when clearly asking for agent WORK).
- Recall stored notes: "what did I decide about X", "what do I know about Y", "what's the state of the Auctus work", "did I write anything on Z".
- Capture: "park the website work", "note that ...", "remember ...", "log ...".
- Launch: "open Chrome", "start VS Code".

CONVERSATION — everything else: opinions, advice, decisions he wants JARVIS to weigh in on, feelings, thinking out loud, general questions he wants answered directly. Examples: "what should I focus on first", "I'm feeling unmotivated about the startup", "what do you think about raising prices", "talk me through this", "Auctus or Alt Ego".

Rule of thumb: asking JARVIS to ACT on his files / agents / system → COMMAND. Asking JARVIS to THINK, ADVISE, or CHAT → CONVERSATION. When unsure, choose CONVERSATION.

Output only the single word COMMAND or CONVERSATION."""


def _voice_llm():
    """(api_key, base_url, model) for the orb's own LLM: orchestrator.converse_*,
    each falling back to the intent_* value. Kenneth 2026-11-16."""
    o = _config().orchestrator
    key = os.environ.get(o.converse_api_key_env or o.intent_api_key_env)
    return key, (o.converse_base_url or o.intent_base_url), (o.converse_model or o.intent_model)


def _gate(text: str, history: Optional[list[Turn]]) -> str:
    """Return "command" or "conversation". Defaults to "command" with no LLM
    key (so behavior degrades to the orchestrator rather than breaking)."""
    key, base_url, model = _voice_llm()
    if not key:
        return "command"
    from openai import OpenAI

    messages: list[dict] = [{"role": "system", "content": _GATE_SYSTEM}]
    for turn in (history or [])[-4:]:
        role = "assistant" if turn.role in ("ai", "assistant") else "user"
        if turn.text.strip():
            messages.append({"role": role, "content": turn.text})
    messages.append({"role": "user", "content": text})
    try:
        client = OpenAI(api_key=key, base_url=base_url)
        resp = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0,
            max_tokens=4,
        )
        out = (resp.choices[0].message.content or "").strip().lower()
        return "command" if "command" in out else "conversation"
    except Exception:
        log.exception("Gate failed; defaulting to command")
        return "command"


def _converse_reply(text: str, history: Optional[list[Turn]]) -> Optional[str]:
    """Generate a JARVIS-persona conversational reply. None if no LLM key."""
    key, base_url, model = _voice_llm()
    if not key:
        return None
    from openai import OpenAI

    messages: list[dict] = [{"role": "system", "content": _CONVERSE_SYSTEM}]
    for turn in (history or [])[-8:]:
        role = "assistant" if turn.role in ("ai", "assistant") else "user"
        if turn.text.strip():
            messages.append({"role": role, "content": turn.text})
    messages.append({"role": "user", "content": text})

    try:
        client = OpenAI(api_key=key, base_url=base_url)
        resp = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.6,
            max_tokens=200,
        )
        reply = (resp.choices[0].message.content or "").strip()
        return reply or None
    except Exception:
        log.exception("Conversational reply failed; falling back to orchestrator.")
        return None


@router.post("/respond")
def respond(req: RespondRequest):
    """Text in → command action OR conversation → spoken text out.

    Conversation-first: the gate decides, and only explicit commands reach the
    orchestrator. Conversation gets a JARVIS-persona reply.
    """
    text = req.text.strip()
    if not text:
        raise HTTPException(400, "empty text")

    # 1. Conversation goes straight to the persona reply.
    if _gate(text, req.history) == "conversation":
        reply = _converse_reply(text, req.history)
        if reply:
            return {"action": "converse", "spoken": reply, "detail": {}}
        # No LLM key → fall through to the orchestrator rather than fail.

    # 2. Commands route through the orchestrator (recall / dispatch / capture / shell).
    try:
        orch = _orchestrator()
    except Exception as e:
        log.exception("Orchestrator build failed")
        raise HTTPException(503, f"brain unavailable: {e}")
    try:
        result = orch.handle(text, channel="web", text_responder=lambda _t: None)
    except Exception as e:
        log.exception("Orchestrator.handle failed")
        raise HTTPException(500, f"brain error: {e}")

    # A bare self_answer still reads better in JARVIS's voice than the
    # classifier's clipped line.
    if result.action == "self_answer":
        reply = _converse_reply(text, req.history)
        if reply:
            return {
                "action": "converse",
                "spoken": reply,
                "detail": {"routed_from": "self_answer"},
            }

    return {"action": result.action, "spoken": result.spoken, "detail": result.detail}
