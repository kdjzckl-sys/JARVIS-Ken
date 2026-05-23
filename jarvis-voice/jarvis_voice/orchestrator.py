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

from . import voice_commands as vc
from .briefs import (
    build_morning_brief,
    build_resume_brief,
    compose_question,
    finalize_converse,
)
from .config import BriefingConfig, ConverseConfig
from .obsidian_client import ObsidianClient, VaultSnippet
from .router import RoutingResult, route as vault_route
from .speaker import Speaker
from .status_bus import get_bus
from .subagent_client import SubagentClient, dispatch_async
from .shell_exec import execute as shell_execute
from .vault import VaultWriteError, append, list_area_slugs

log = logging.getLogger("jarvis_voice.orchestrator")

_AGENT_CODENAMES = ("mercedes", "aston", "bugatti", "ferrari", "bmw")

# Natural-language wrappers around an agent codename, e.g.
#   "ask mercedes to research X"     -> dispatch(mercedes, "research X")
#   "have aston draft a LinkedIn ..." -> dispatch(aston, "draft a LinkedIn ...")
#   "get bugatti on funding rounds"  -> dispatch(bugatti, "funding rounds")
#   "tell ferrari to critique ..."   -> dispatch(ferrari, "critique ...")
#   "mercedes, can you research X"   -> dispatch(mercedes, "research X")
_AGENT_WRAPPER_RE = re.compile(
    r"^\s*"
    r"(?:(?:can\s+you\s+)?(?:please\s+)?"
    r"(?:ask|have|tell|get|let)\s+)?"
    r"(?P<code>mercedes|aston|bugatti|ferrari|bmw)"
    r"\s*[,:]?\s*"
    r"(?:can\s+you\s+|please\s+|(?:to|on|about|with|for)\s+)?"
    r"(?P<task>.+?)\s*[.!?]*\s*$",
    re.IGNORECASE,
)

# Verbs that strongly suggest the user wants us to do something rather than
# just write a note. These bypass the keyword vault-write fast-path.
_ACTION_VERBS = (
    "open", "launch", "start", "run", "close", "kill",
    "research", "draft", "find", "post", "scan", "analyze", "summarize",
    "search", "look", "check", "compose", "write", "review",
    "what's", "what is", "who is", "tell me", "explain", "show",
    "where's", "where is", "how", "list",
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
    action: str               # "self_answer" | "vault_write" | "shell" | "dispatch" | "recall" | "noop" |
                              # "speak_brief" | "speak_resume" | "converse_start" |
                              # "converse_continue" | "converse_end" | "interrupt"
    spoken: str               # what TTS should say (may be empty for fire-and-forget)
    detail: dict              # action-specific payload


@dataclass
class _ConverseSession:
    mode: str                       # "decide" | "coach"
    topic: Optional[str]
    history: list[dict]             # [{"role": "jarvis"|"user", "text": str}, ...]
    title: Optional[str] = None
    summary: Optional[str] = None


class Orchestrator:
    def __init__(
        self,
        *,
        repo_root: Path,
        vault_path: Path,
        cfg: OrchestratorConfig,
        shell_cfg: ShellSettings,
        briefing_cfg: BriefingConfig,
        converse_cfg: ConverseConfig,
        subagent_client: SubagentClient,
        speaker: Speaker,
        on_confirm: Optional[Callable[[str], bool]] = None,
    ) -> None:
        self.repo_root = repo_root
        self.vault_path = vault_path
        self.cfg = cfg
        self.shell_cfg = shell_cfg
        self.briefing_cfg = briefing_cfg
        self.converse_cfg = converse_cfg
        self.subagent = subagent_client
        self.speaker = speaker
        # Read-only retriever over the inner Obsidian brain (JARVIS/). Powers
        # the `recall` intent — answering from what's already in the vault
        # instead of from the model's head. Soft-fails to no-op if ripgrep or
        # the vault is missing, so recall degrades to "nothing found."
        self._obsidian = ObsidianClient(repo_root / "JARVIS")
        # Back-compat shim — _dispatch's on_done speaks subagent completion summaries.
        self.on_speak = lambda text: speaker.say(text)
        self.on_confirm = on_confirm
        self._bus = get_bus()
        self._converse: Optional[_ConverseSession] = None
        # Transient: which channel is the in-flight handle() call from.
        # Set at handle() entry, reset in _finalize. Lets internal helpers
        # decide whether to drive the local speaker or stay quiet.
        self._current_channel: str = "voice"
        # When a text channel dispatches an agent, completion comes back
        # async — store the channel's responder keyed by dispatch task so
        # the on_done callback can route back to Telegram instead of TTS.
        self._text_responders: dict[str, Callable[[str], None]] = {}

    @property
    def in_converse(self) -> bool:
        return self._converse is not None

    @property
    def converse_mode(self) -> Optional[str]:
        return self._converse.mode if self._converse else None

    # ────────────────────────────────────────────────────────────────────
    # Entry
    # ────────────────────────────────────────────────────────────────────

    def handle(
        self,
        utterance: str,
        *,
        channel: str = "voice",
        text_responder: Optional[Callable[[str], None]] = None,
    ) -> OrchestratorResult:
        """Process one utterance. `channel` selects voice vs text behavior.

        For `channel="text"` the orchestrator does not drive the local
        speaker; all output is returned in `result.spoken` and `result.detail`
        for the caller to ship out-of-band. `text_responder`, if given, is
        called with any async follow-up text (dispatch completions).
        """
        utterance = utterance.strip()
        self._current_channel = channel
        self._bus.update(main="thinking", last_utterance=utterance)
        log.info("orchestrator <- %r (channel=%s)", utterance[:120], channel)

        try:
            # In converse mode every utterance is a turn answer, not a fresh intent.
            if self._converse is not None:
                return self._finalize(self._handle_converse_turn(utterance))

            # Voice-out intents (morning brief / resume / decide / coach / stop)
            # win over any other classification.
            vo = self._voice_out_path(utterance)
            if vo is not None:
                return self._finalize(vo)

            # Stage 1 — keyword fast-path
            fast = self._keyword_path(utterance, text_responder=text_responder)
            if fast is not None:
                return self._finalize(fast)

            # Stage 2 — LLM intent classifier
            if self.cfg.intent_mode in ("llm", "hybrid"):
                try:
                    slow = self._llm_path(utterance, text_responder=text_responder)
                    if slow is not None:
                        return self._finalize(slow)
                except Exception:
                    log.exception("LLM intent classification failed; falling back to vault write.")

            # Fallback — write to inbox.
            return self._finalize(self._vault_write(utterance, mode="quick"))
        finally:
            self._current_channel = "voice"

    # ────────────────────────────────────────────────────────────────────
    # Voice-out path
    # ────────────────────────────────────────────────────────────────────

    def _voice_out_path(self, utterance: str) -> Optional[OrchestratorResult]:
        slugs = list_area_slugs(self.vault_path)
        intent = vc.match(utterance, area_slugs=slugs)
        is_voice = self._current_channel == "voice"

        if intent.kind == vc.KIND_STOP:
            if is_voice:
                self.speaker.interrupt()
            return OrchestratorResult("interrupt", "", {})

        if intent.kind == vc.KIND_MORNING_BRIEF:
            try:
                script = build_morning_brief(self.vault_path, self.briefing_cfg)
            except Exception:
                log.exception("Morning brief composition failed.")
                return OrchestratorResult("noop", "Couldn't read the vault, sir.", {})
            if is_voice:
                self.speaker.say_with_barge_in(script)
            # Text channel reads the script from result.detail and ships it.
            return OrchestratorResult(
                "speak_brief", "" if is_voice else script, {"script": script},
            )

        if intent.kind == vc.KIND_RESUME:
            slug = intent.area_slug
            if not slug:
                # Soft-fail per the operating rule: don't fabricate an area.
                return OrchestratorResult(
                    "noop", "Which area, sir?", {"requested": intent.topic},
                )
            script = build_resume_brief(self.vault_path, slug)
            if not script:
                return OrchestratorResult(
                    "noop", f"No notes for {slug.replace('-', ' ')}.", {},
                )
            if is_voice:
                self.speaker.say_with_barge_in(script)
            return OrchestratorResult(
                "speak_resume",
                "" if is_voice else script,
                {"area": slug, "script": script},
            )

        if intent.kind in (vc.KIND_DECIDE, vc.KIND_COACH):
            mode = "decide" if intent.kind == vc.KIND_DECIDE else "coach"
            if not is_voice:
                # Converse is a voice-loop primitive (mic stays open between
                # turns). Phase 3 will give it a text equivalent; for now,
                # refuse cleanly so the caller can suggest the voice channel.
                return OrchestratorResult(
                    "noop",
                    "Converse mode (decide / coach) is voice-only for now. "
                    "Open jarvis-voice on your desktop and say it there.",
                    {"mode": mode, "topic": intent.topic},
                )
            return self._start_converse(mode, topic=intent.topic)

        return None

    # ────────────────────────────────────────────────────────────────────
    # Converse mode
    # ────────────────────────────────────────────────────────────────────

    def _start_converse(self, mode: str, *, topic: Optional[str]) -> OrchestratorResult:
        if not self.converse_cfg.enabled:
            return OrchestratorResult("noop", "Converse mode is disabled.", {})
        session = _ConverseSession(mode=mode, topic=topic, history=[])
        result = compose_question([], mode, self.converse_cfg, initial_topic=topic)
        if result["kind"] != "question":
            log.warning("Converse composer didn't return a question: %r", result)
            return OrchestratorResult("noop", "Composer offline. Try again later.", {})
        question = result["text"]
        session.history.append({"role": "jarvis", "text": question})
        self._converse = session
        self.speaker.say_with_barge_in(question)
        return OrchestratorResult(
            "converse_start", "", {"mode": mode, "topic": topic},
        )

    def _handle_converse_turn(self, utterance: str) -> OrchestratorResult:
        sess = self._converse
        if sess is None:
            return OrchestratorResult("noop", "", {})

        # Treat stop-words as session end before sending to composer.
        if vc.match(utterance).kind == vc.KIND_STOP:
            return self._end_converse(reason="user_stop")

        sess.history.append({"role": "user", "text": utterance})

        if _user_turns(sess.history) >= self.converse_cfg.max_turns:
            return self._end_converse(reason="max_turns")

        result = compose_question(
            sess.history, sess.mode, self.converse_cfg, initial_topic=sess.topic,
        )
        if result["kind"] == "question":
            sess.history.append({"role": "jarvis", "text": result["text"]})
            self.speaker.say_with_barge_in(result["text"])
            return OrchestratorResult("converse_continue", "", {})
        if result["kind"] == "done":
            sess.title = result.get("title")
            sess.summary = result.get("summary")
            return self._end_converse(reason="composer_done")
        return self._end_converse(reason="composer_error")

    def end_converse(self, reason: str = "external") -> Optional[OrchestratorResult]:
        """External signal (e.g. silence timeout from caller). Idempotent."""
        if self._converse is None:
            return None
        return self._end_converse(reason=reason)

    def _end_converse(self, *, reason: str) -> OrchestratorResult:
        sess = self._converse
        self._converse = None
        if sess is None:
            return OrchestratorResult("converse_end", "", {"reason": reason})
        title = (sess.title or sess.topic or sess.mode).strip()[:60] or sess.mode
        summary = sess.summary or _stitch_summary(sess.history)
        path_str = ""
        try:
            written = finalize_converse(
                self.vault_path,
                mode=sess.mode,
                title=title,
                summary=summary,
                history=sess.history,
            )
            path_str = str(written)
            log.info("Converse saved → %s (reason=%s)", written, reason)
        except Exception:
            log.exception("Failed to write converse outcome.")
        close = "Logged." if sess.mode == "decide" else "Closed."
        self.speaker.say(close)
        return OrchestratorResult(
            "converse_end", close,
            {"mode": sess.mode, "reason": reason, "path": path_str, "title": title},
        )

    # ────────────────────────────────────────────────────────────────────
    # Stage 1 — keyword
    # ────────────────────────────────────────────────────────────────────

    def _keyword_path(
        self,
        utterance: str,
        *,
        text_responder: Optional[Callable[[str], None]] = None,
    ) -> Optional[OrchestratorResult]:
        lower = utterance.lower()
        first = lower.split(" ", 1)[0] if lower else ""

        # Natural-language agent dispatch — handles "ask mercedes to ...",
        # "have aston draft ...", "tell ferrari to critique ...", as well as
        # the original "mercedes, <task>" form. The unified regex extracts
        # the trailing task and strips the wrapper preamble.
        m = _AGENT_WRAPPER_RE.match(utterance)
        if m:
            code = m.group("code").lower()
            # Strip leading/trailing whitespace AND punctuation so "mercedes."
            # captures as task='.', then '' after this strip, and falls through.
            task = m.group("task").strip().strip(" .,!?:;")
            if task and task.lower() != code:
                return self._dispatch(code, task, text_responder=text_responder)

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
  "action":  one of "self_answer" | "vault_write" | "shell" | "dispatch" | "recall"
  "agent":   when action=dispatch, one of "mercedes" | "aston" | "bugatti" | "ferrari" | "bmw"; else null
  "task":    when action=dispatch, the cleaned task for the agent (drop the codename); else null
  "command": when action=shell, the exact Windows command to run; else null
  "answer":  when action=self_answer, a short spoken reply (<=2 sentences); else null
  "query":   when action=recall, a cleaned keyword search query for the vault (strip "hey jarvis", "what did I", "remind me", etc. — keep the nouns that matter); else null

Agent routing — pick dispatch even when the user did NOT name a codename:
- mercedes = Auctus RESEARCH. Real Estate, Investment Banking, M&A, Construction, Energy. Industry analysis, market sizing, competitor scans, SEC filings, regulatory landscape, AI infra gap analysis. Trigger words: "research", "market", "industry", "gap", "opportunity", "competitor", "vendor", "RFP", "deal flow".
- aston    = Auctus MARKETING. LinkedIn posts, X/Twitter, cold email, B2B sales copy, persuasion psychology, founder content for ops-buyer audience. Trigger words: "draft", "post", "tweet", "email", "pitch", "subject line", "hook", "caption", "LinkedIn", "outreach".
- bugatti  = Alt. Ego RESEARCH. Consumer AI apps, persona/character platforms, VC funds, funding rounds, cap tables, App Store charts, retention benchmarks. Trigger words: "round", "valuation", "VC", "startup", "App Store", "DAU", "MAU", "Character.ai", "Replika", "consumer AI".
- ferrari  = Alt. Ego MARKETING. Instagram/Reels, multimodal (can see images), founder content for consumer AI audience, hook taxonomy, growth loops, GTM theory. Trigger words: "reel", "instagram", "IG", "TikTok", "caption", "hook", "thumbnail", "video", "go-to-market", "GTM", "PLG".
- bmw      = Auctus LEAD GENERATION. Cold-call lead lists, ICP-driven prospecting, Google Maps / Places, Excel sheets of prospects. Trigger words: "leads", "lead list", "prospects", "cold call", "Excel", "spreadsheet", "find companies", "find businesses".

Other actions:
- recall      = the answer is something Kenneth ALREADY stored in his second brain: past decisions, notes, area state, prior agent briefs, people, concepts. Triggers: "what did I decide about…", "what do I know about…", "what's the state of…", "did I write anything on…", "remind me what X said…". Prefer recall over self_answer whenever the answer would plausibly live in his vault.
- shell       = launching apps, opening URLs/files, simple Windows commands.
- vault_write = the user wants to capture a thought, log a status, park work.
- self_answer = a short factual question answerable from general knowledge in one line — NOT something stored in his vault (that's recall).

If the task obviously belongs to an agent above, return dispatch even when the user said "find me ..." or "draft a ...". Do NOT default to vault_write when an agent is the natural owner.

Return JSON only."""

    def _llm_path(
        self,
        utterance: str,
        *,
        text_responder: Optional[Callable[[str], None]] = None,
    ) -> Optional[OrchestratorResult]:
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
                return self._dispatch(code, task, text_responder=text_responder)

        if action == "shell":
            cmd = (data.get("command") or "").strip()
            if cmd:
                return self._shell(cmd)

        if action == "recall":
            query = (data.get("query") or utterance).strip()
            return self._recall(query)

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

    # ─── recall ──────────────────────────────────────────────────────────

    _RECALL_SYSTEM = """You are JARVIS answering Kenneth out loud from his own notes.

You are given snippets retrieved from his second brain by KEYWORD search. A snippet matching the keyword does NOT mean it answers his question — the search is dumb, the docs may be unrelated. Your job is to tell signal from noise.

Rules:
- Spoken aloud. One or two sentences. No filler, no "according to your notes," no preamble.
- Never read file paths, timestamps, or markdown — convert to natural speech.
- Answer using ONLY what's in the snippets. Do NOT guess or fill gaps with outside knowledge.
- Do NOT blend unrelated snippets into one answer. If they're about different topics (e.g. app pricing in one, rent caps in another), say what you actually found and that none is clearly what he asked for — do not stitch them into a false single answer.
- Distinguish a real answer from an incidental keyword match. If nothing genuinely answers the question, say so plainly: "Nothing in your notes covers that," optionally naming where the term showed up.
- When the snippets DO converge on a real answer, give it cleanly and confidently, the way you'd brief him in passing. Assume context."""

    def _recall(self, query: str) -> OrchestratorResult:
        """Answer from the Obsidian brain. Retrieve, then compose a spoken reply.

        Soft-fails to "nothing found" when the vault is empty / ripgrep is
        missing (ObsidianClient.search returns []) so recall never fabricates.
        """
        snippets = self._obsidian.search(query, top_k=6)
        if not snippets:
            return OrchestratorResult(
                "recall", "Nothing in the vault on that, sir.",
                {"query": query, "sources": []},
            )
        sources = [f"{s.path}:{s.line}" for s in snippets]
        answer = self._compose_grounded_answer(query, snippets)
        return OrchestratorResult(
            "recall", answer, {"query": query, "sources": sources},
        )

    def _compose_grounded_answer(self, query: str, snippets: list[VaultSnippet]) -> str:
        """Turn ripgrep hits into one spoken, grounded sentence via the LLM.

        Reuses the intent classifier's provider/key. Degrades to reading the
        top snippet verbatim when no key is set or the call fails — better to
        surface the raw note than to fabricate or go silent.
        """
        key = os.environ.get(self.cfg.intent_api_key_env)
        if not key:
            log.info("No %s; recall reads the top snippet directly.", self.cfg.intent_api_key_env)
            return _snippet_fallback(snippets)
        context = "\n".join(f"- {s.path}:{s.line} | {s.text}" for s in snippets)
        try:
            client = OpenAI(api_key=key, base_url=self.cfg.intent_base_url)
            resp = client.chat.completions.create(
                model=self.cfg.intent_model,
                messages=[
                    {"role": "system", "content": self._RECALL_SYSTEM},
                    {"role": "user", "content": f"Question: {query}\n\nSnippets from the vault:\n{context}"},
                ],
                temperature=0.2,
                max_tokens=160,
            )
            answer = (resp.choices[0].message.content or "").strip()
        except Exception:
            log.exception("Recall answer composition failed; falling back to top snippet.")
            return _snippet_fallback(snippets)
        return answer or _snippet_fallback(snippets)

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

    def _dispatch(
        self,
        codename: str,
        task: str,
        *,
        text_responder: Optional[Callable[[str], None]] = None,
    ) -> OrchestratorResult:
        if not task:
            return OrchestratorResult(
                "noop", f"{codename.title()} is standing by — give me a task.", {}
            )
        # Capture how to respond when the agent finishes. Voice channel speaks;
        # text channel routes to whatever responder the channel handed us.
        # Capture matters because dispatch_async fires on_done from a worker
        # thread later — by then self._current_channel may have moved on.
        responder = text_responder if text_responder is not None else self.on_speak

        def on_done(result, err):
            if err is not None:
                try:
                    responder(f"{codename.title()} hit an error.")
                except Exception:
                    log.exception("Dispatch error responder failed.")
                self._bus.set_agent(codename, state="error")
                return
            # Short readback — first ~2 sentences of the response.
            text = (result.response_text or "").strip()
            head = re.split(r"(?<=[.!?])\s+", text, maxsplit=2)
            readback = " ".join(head[:2])[:400] if head else "Done."
            try:
                responder(f"{codename.title()} is done. {readback}")
            except Exception:
                log.exception("Dispatch completion responder failed.")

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
        bus_state = "listening" if self._converse is not None else "idle"
        self._bus.update(
            main=bus_state,
            last_response=result.spoken,
        )
        # Voice-out actions speak directly through self.speaker so .spoken is
        # left empty — finalize only speaks the short text-only acks (noop,
        # vault_write, dispatch, shell). Text channels get the spoken field
        # in the returned result and ship it themselves.
        if result.spoken and self._current_channel == "voice":
            self.on_speak(result.spoken)
        log.info(
            "orchestrator -> %s | channel=%s | spoken=%r",
            result.action, self._current_channel, result.spoken[:80],
        )
        return result


# ─────────────────────────────────────────────────────────────────────────
# Module helpers
# ─────────────────────────────────────────────────────────────────────────


def _snippet_fallback(snippets: list[VaultSnippet]) -> str:
    """Spoken-ish fallback when the recall composer LLM is unavailable.

    Reads the single highest-ranked snippet, stripped of markdown bullets.
    Surfacing the raw note beats fabricating an answer or going silent.
    """
    if not snippets:
        return "Nothing in the vault on that, sir."
    text = snippets[0].text.strip().lstrip("-*#> ").strip()
    if not text:
        return "Found a match but couldn't read it cleanly. Check the vault, sir."
    return text[:240]


def _user_turns(history: list[dict]) -> int:
    return sum(1 for h in history if h.get("role") == "user")


def _stitch_summary(history: list[dict]) -> str:
    """Fallback summary when the composer didn't return one."""
    user_turns = [h["text"] for h in history if h.get("role") == "user"]
    if not user_turns:
        return "(no answers recorded)"
    if len(user_turns) == 1:
        return user_turns[0]
    return user_turns[0] + " … " + user_turns[-1]
