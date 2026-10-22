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
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional
from urllib.parse import quote_plus, urlsplit

from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    OpenAI,
    RateLimitError,
)

from . import voice_commands as vc
from . import goals_write
from .briefs import (
    build_morning_brief,
    build_resume_brief,
    compose_question,
    finalize_converse,
)
from .config import BriefingConfig, ConverseConfig
from .hybrid_retriever import HybridRetriever
from .obsidian_client import VaultSnippet
from .router import RoutingResult, route as vault_route
from .speaker import Speaker
from .status_bus import get_bus
from .subagent_client import SubagentClient, dispatch_async, parse_handoff
from .events_bridge import emit as emit_event
from .shell_exec import execute as shell_execute
from .actions import open_url
from .app_bridge import query as app_query_run
from .vault import VaultWriteError, append, list_area_slugs

log = logging.getLogger("jarvis_voice.orchestrator")

# Classifier errors worth failing over on. APIStatusError is the catch-all for
# every HTTP status the SDK raises (503, 402, 401, 410) — it MUST be here now
# that max_retries=0: the SDK used to absorb a 503 in its own retry loop, so
# without it a single bad status would escape the chain, skip the remaining
# providers, and land the utterance in inbox.md as if nothing were wrong.
# RateLimitError and the 5xx classes are subclasses; named explicitly because
# _DEGRADED_REASON speaks each one out loud.
_CLASSIFIER_TRANSIENT = (
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
    APIStatusError,
)


def _err_label(e: Exception) -> str:
    """Type name, plus the HTTP status when there is one ('APIStatusError 503')."""
    code = getattr(e, "status_code", None)
    return f"{type(e).__name__} {code}" if code else type(e).__name__


_AGENT_CODENAMES = (
    "mercedes", "aston", "bmw", "lambo", "bugatti", "ferrari", "bolt",
    "midas", "pagani", "extro", "ford", "kenny", "nissan",
    "ultron", "vision", "structuro",
)

# Per-agent readback voice (Piper). Mapped by business so each domain sounds
# distinct from JARVIS (who keeps his configured voice — northern by default).
# Three Piper voices split across the businesses; unmapped agents → default.
#   Auctus + Personal → alan (British male) · Alt. Ego + Network → southern-female
_AGENT_VOICE = {
    # Auctus
    "mercedes": "alan", "aston": "alan", "bmw": "alan", "lambo": "alan",
    # Alt. Ego
    "bugatti": "southern-female", "ferrari": "southern-female",
    "midas": "southern-female", "pagani": "southern-female",
    # Network
    "extro": "southern-female",
    # Personal
    "bolt": "alan", "ford": "alan", "kenny": "alan", "nissan": "alan",
    "ultron": "alan", "vision": "alan", "structuro": "alan",
}

# Max inter-agent handoff hops per chain (original dispatch is hop 0). Caps a
# runaway @handoff loop at 3 total dispatches.
_MAX_HANDOFF_HOPS = 2

# Remote-channel capability floor (Teams P1-1, ultron 2026-10-21). A message that
# arrives from outside the box (Teams via Funnel, SMS, email) is authenticated as
# Kenneth's account, but a phished or admin-reset account must not equal a shell
# on the box. FAIL CLOSED: only these channel names are local; any other name,
# including a typo or a channel nobody classified yet, gets the remote floor.
_LOCAL_CHANNELS = frozenset({"voice", "text"})
# Remote dispatch is an AVAILABILITY allowlist first (--tools + --strict-mcp-config:
# the session holds exactly these built-ins and zero MCP servers, so tools a CLI
# upgrade adds are absent, not merely unapproved), then a permission allowlist,
# then a deny list as a second wall. Verified live by ultron 2026-10-21 (probe D).
_REMOTE_BUILTIN_TOOLS = "Read,Grep,Glob,WebSearch"
_REMOTE_AGENT_TOOLS = "Read Grep Glob WebSearch"
_REMOTE_DENY = (
    "Bash", "PowerShell", "WebFetch", "Write", "Edit", "NotebookEdit", "Agent",
    "SendMessage", "ListAgents", "RemoteTrigger", "CronCreate", "CronDelete",
    "Skill", "Workflow", "Monitor", "PushNotification", "ScheduleWakeup",
    "Read(**/.env)", "Read(**/.env.*)", "Read(**/*.p8)", "Read(**/secrets.toml)",
    "Read(**/*.pem)", "Read(**/*.key)", "Read(**/id_rsa*)", "Read(**/id_ed25519*)",
    "Read(//c/**/.env)", "Read(//c/**/.env.*)",
    "Read(//c/Users/lionelke/AppData/Local/hermes/**)",
    "Read(//c/Users/lionelke/.claude/.credentials.json)",
    "Read(~/.claude/.credentials.json)", "Read(~/.ssh/**)",
    "mcp__playwright", "mcp__claude-in-chrome", "mcp__claude_ai_Gmail",
    "mcp__claude_ai_Microsoft_365", "mcp__claude_ai_Google_Drive",
    "mcp__claude_ai_Google_Calendar", "mcp__calendar", "mcp__linkedin",
    "mcp__instagram", "mcp__vercel", "mcp__neon", "mcp__supabase",
    "mcp__claude_ai_Supabase", "mcp__calendly", "mcp__stripe",
    "mcp__claude_ai_Canva", "mcp__claude_ai_Notion", "mcp__claude_ai_Higgsfield",
    "mcp__jarvis", "mcp__claude_ai_Adobe_for_creativity", "mcp__claude_ai_Claude_Docs",
    "mcp__claude_ai_Spotify",
)
_LOCAL_ONLY_REPLY = "That one is local-only. Do it from the box."
# Remote captures are quarantined: quoted, one line, and in a file that no agent
# processes automatically (inbox.md is read daily by an unattended agent with a
# shell, so remote text there is store-and-forward injection; ultron P1-C).
_REMOTE_CAPTURE_PATH = "inbox/remote-captures.md"


def _is_remote(channel: str) -> bool:
    """True for every channel that is not explicitly local (fail closed)."""
    return channel not in _LOCAL_CHANNELS

# Natural-language wrappers around an agent codename, e.g.
#   "ask mercedes to research X"     -> dispatch(mercedes, "research X")
#   "have aston draft a LinkedIn ..." -> dispatch(aston, "draft a LinkedIn ...")
#   "get bugatti on funding rounds"  -> dispatch(bugatti, "funding rounds")
#   "tell ferrari to critique ..."   -> dispatch(ferrari, "critique ...")
#   "mercedes, can you research X"   -> dispatch(mercedes, "research X")
_AGENT_WRAPPER_RE = re.compile(
    r"^\s*"
    r"(?:(?:hey|yo|ok|okay)\s+)?"            # direct address: "hey bolt, ..."
    r"(?:(?:can\s+you\s+)?(?:please\s+)?"
    r"(?:ask|have|tell|get|let)\s+)?"
    r"(?P<code>mercedes|aston|bmw|lambo|bugatti|ferrari|bolt|midas|pagani"
    r"|extro|ford|kenny|nissan|ultron|vision|structuro)"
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

# ── "pull up X [on <site>]" → open a browser tab ──────────────────────────
# Frictionless media/launch intent: "pull up Bloomberg radio on YouTube",
# "pull up the S&P chart on Google", "pull up Spotify". Resolves to a URL and
# opens it in Chrome via actions.open_url — the same path on_launch/on_wake
# use — rather than the confirm-gated shell, so it fires in one breath.
_PULL_UP_RE = re.compile(
    r"^\s*(?:pull|bring)\s+up\s+(?P<thing>.+?)"
    r"(?:\s+(?:on|in|via|using)\s+(?P<site>[A-Za-z][\w .&-]*?))?\s*[.!?]*\s*$",
    re.IGNORECASE,
)

# site keyword (spaces stripped, lowercased) → search-URL template.
_SITE_SEARCH = {
    "youtube": "https://www.youtube.com/results?search_query={q}",
    "youtubemusic": "https://music.youtube.com/search?q={q}",
    "google": "https://www.google.com/search?q={q}",
    "googlemaps": "https://www.google.com/maps/search/{q}",
    "maps": "https://www.google.com/maps/search/{q}",
    "spotify": "https://open.spotify.com/search/{q}",
    "wikipedia": "https://en.wikipedia.org/w/index.php?search={q}",
    "amazon": "https://www.amazon.com/s?k={q}",
    "twitter": "https://x.com/search?q={q}&f=live",
    "x": "https://x.com/search?q={q}&f=live",
    "reddit": "https://www.reddit.com/search/?q={q}",
    "linkedin": "https://www.linkedin.com/search/results/all/?keywords={q}",
    "github": "https://github.com/search?q={q}",
}

# High-precision account-query cues. When one matches we route straight to
# app_query (read Kenneth's live Gmail/Calendar/Drive) without paying the LLM
# classifier round-trip. Tight by design — anchored on possessives ("my
# calendar", "email me") so a passing mention of "calendar" in a note doesn't
# trip it. Ambiguous phrasings still fall through to the LLM classifier, which
# also knows app_query. Order matters: this runs after the agent-wrapper check
# so "ask mercedes about my calendar" still dispatches to Mercedes.
_APP_QUERY_RE = re.compile(
    r"(?:"
    r"\bon\s+my\s+(?:calendar|schedule|agenda)\b"
    r"|\bmy\s+(?:calendar|schedule|agenda)\b"
    r"|\bam\s+i\s+free\b"
    r"|\b(?:next|upcoming)\s+(?:meeting|event|appointment)\b"
    r"|\bwhat(?:'?s| is| does)?\s+my\s+(?:day|week|schedule)\b"
    r"|\b(?:check|read)\s+my\s+(?:e-?mail|inbox|mail)\b"
    r"|\b(?:any|new|unread)\s+(?:e-?mails?|inbox|messages?)\b"
    r"|\bmy\s+(?:e-?mail|inbox)\b"
    r"|\be-?mail(?:ed)?\s+me\b"
    r"|\be-?mails?\s+from\b"
    r"|\b(?:what'?s|currently)\s+playing\b"
    r"|\bin\s+my\s+(?:google\s+)?drive\b"
    r"|\bmy\s+(?:google\s+)?drive\b"
    r")",
    re.IGNORECASE,
)

# Interrogative openers — "pull up what I decided about X" is a recall, not a
# web search. When `thing` starts with one of these and no site was named,
# bail out of the browser path and let the recall/LLM classifier own it.
_INTERROGATIVES = (
    "what", "whats", "who", "whos", "how", "why", "when", "where",
    "wheres", "whether", "if", "did", "do", "does", "is", "are",
)

# ── Goal / loop management by voice ───────────────────────────────────────────
# "create a goal for stark to ship the onboarding flow", "assign the reels goal
# to ferrari", "run the auctus pipeline goal", "remove the rev engine loop",
# "what goals are active". A goal IS a loop here (the nightly goal-runner turns
# each goals/<slug>.md into a loop), so "goal" and "loop" are interchangeable.
_GOAL_KW = r"(?:goal|loop)"
_GOAL_CREATE_RE = re.compile(
    r"^\s*(?:create|add|make|set\s+up)\s+(?:a\s+|an\s+|the\s+)?(?:new\s+)?" + _GOAL_KW
    + r"(?:\s+for\s+(?P<agent>[a-z][a-z-]+))?"
    + r"(?:\s+(?:to|that|:)\s+|\s+)(?P<outcome>.+?)\s*[.!?]*\s*$",
    re.IGNORECASE,
)
_GOAL_ASSIGN_RE = re.compile(
    r"^\s*(?:assign|reassign|move|hand)\s+(?:the\s+)?(?P<ref>.+?)\s+" + _GOAL_KW
    + r"\s+(?:over\s+)?to\s+(?P<agent>[a-z][a-z-]+)\s*[.!?]*\s*$",
    re.IGNORECASE,
)
_GOAL_PUTON_RE = re.compile(
    r"^\s*(?:put|get)\s+(?P<agent>[a-z][a-z-]+)\s+on\s+(?:the\s+)?(?P<ref>.+?)\s+" + _GOAL_KW
    + r"\s*[.!?]*\s*$",
    re.IGNORECASE,
)
_GOAL_REMOVE_RE = re.compile(
    r"^\s*(?:remove|delete|archive|retire|drop|kill)\s+(?:the\s+)?(?P<ref>.+?)\s+" + _GOAL_KW
    + r"\s*[.!?]*\s*$",
    re.IGNORECASE,
)
_GOAL_RUN_RE = re.compile(
    r"^\s*(?:run|start|kick\s+off|trigger|fire)\s+(?:the\s+)?(?P<ref>.+?)\s+" + _GOAL_KW
    + r"(?:\s+now)?\s*[.!?]*\s*$",
    re.IGNORECASE,
)
_GOAL_LIST_RE = re.compile(
    r"^\s*(?:list|show(?:\s+me)?|what(?:'?s| is| are)?|how\s+many)\s+"
    r"(?:my\s+|the\s+|are\s+(?:my|the)\s+)?(?:active\s+|current\s+)?(?:goals|loops)\b.*$",
    re.IGNORECASE,
)
# Cheap gate: only run the goal regexes when "goal"/"loop" is actually present.
_GOAL_KW_HINT = re.compile(r"\b(?:goals?|loops?)\b", re.IGNORECASE)


@dataclass(frozen=True)
class OrchestratorConfig:
    intent_mode: str             # "keyword" | "llm" | "hybrid"
    intent_model: str            # e.g. "llama-3.3-70b-versatile"
    intent_api_key_env: str      # "GROQ_API_KEY"
    intent_base_url: str         # "https://api.groq.com/openai/v1"
    confirm_destructive: bool
    # Ordered failover chain tried when the primary is rate-limited or
    # unreachable: ((model, base_url, api_key_env), ...). Defaults to empty so a
    # caller that doesn't thread it through degrades to single-provider, not a
    # TypeError. A single free tier WILL run out — 2026-07-31 the Groq TPD cap
    # silently turned every utterance into an inbox note for a full day.
    intent_fallbacks: tuple[tuple[str, str, str], ...] = ()


@dataclass(frozen=True)
class ShellSettings:
    enabled: bool
    allowlist: list[str]
    confirm_before_run: bool
    timeout_s: int


@dataclass
class OrchestratorResult:
    action: str               # "self_answer" | "vault_write" | "shell" | "dispatch" | "recall" | "noop" |
                              # "goal_write" | "goal_list" | "speak_brief" | "speak_resume" |
                              # "converse_start" | "converse_continue" | "converse_end" | "interrupt"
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
        # instead of from the model's head. Hybrid: keyword (ripgrep) fused
        # with semantic (embeddings) so paraphrase queries hit. Soft-fails to
        # keyword-only if the semantic index is unbuilt, and to "nothing found"
        # if ripgrep or the vault is missing too.
        self._obsidian = HybridRetriever(repo_root / "JARVIS")
        # Back-compat shim — _dispatch's on_done speaks subagent completion summaries.
        self.on_speak = lambda text: speaker.say(text)
        self.on_confirm = on_confirm
        self._bus = get_bus()
        self._converse: Optional[_ConverseSession] = None
        # Transient: which channel is the in-flight handle() call from.
        # Set at handle() entry, reset in the finally block. Lets internal
        # helpers decide whether to drive the local speaker or stay quiet.
        #
        # NOT a security boundary. This is shared mutable state across every
        # channel's worker thread, so it is unsafe for any authorization
        # decision (it can be clobbered between check and use — TOCTOU). The
        # shell privilege gate reads the per-request `channel` ARGUMENT threaded
        # through handle()->_llm_path()->_shell() instead. Uses here are limited
        # to benign speaker routing where a stale read is at worst cosmetic.
        # [Ultron P0, 2026-06-30]
        self._current_channel: str = "voice"
        # When a text channel dispatches an agent, completion comes back
        # async — store the channel's responder keyed by dispatch task so
        # the on_done callback can route back to the text channel instead of TTS.
        self._text_responders: dict[str, Callable[[str], None]] = {}
        # First-JARVIS-of-the-day morning brief. On the first user turn of a new
        # calendar day the brief is spoken/prepended ahead of the normal answer,
        # so Kenneth hears the day's steer the moment he fires JARVIS without
        # having to ask. Fires exactly once/day, persisted across daemon
        # restarts by a marker file; the lock keeps concurrent channel worker
        # threads from double-firing. Fully soft — any failure just skips it.
        self._brief_marker = repo_root / "runtime" / "last-brief-served.txt"
        self._brief_lock = threading.Lock()
        self._pending_auto_brief: Optional[str] = None

    def prewarm_recall(self) -> dict:
        """Build + warm the recall index on the orchestrator's OWN retriever
        instance, so the first `recall` intent pays ~0 model-load latency.
        Doubles as the boot reindex — one fastembed instance, not two."""
        return self._obsidian.prewarm()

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
        remote = _is_remote(channel)
        # The unrequested first-of-day brief never rides a remote reply (it would
        # paste the whole brief into a third party's retention; ultron P2-2).
        if not remote:
            self._maybe_prime_auto_brief()
        if remote:
            # Remote message text never lands in the status bus or jarvis.log.
            self._bus.update(main="thinking", last_utterance=f"[{channel}: {len(utterance)} chars]")
            log.info("orchestrator <- (%d chars) (channel=%s)", len(utterance), channel)
        else:
            self._bus.update(main="thinking", last_utterance=utterance)
            log.info("orchestrator <- %r (channel=%s)", utterance[:120], channel)

        try:
            # In converse mode every utterance is a turn answer, not a fresh intent.
            if self._converse is not None:
                if remote:
                    # An open voice session must not swallow a remote message.
                    return self._finalize(OrchestratorResult(
                        "noop", "A voice session is open on the box. Try again after it ends.", {},
                    ))
                return self._finalize(self._handle_converse_turn(utterance))

            # Voice-out intents (morning brief / resume / decide / coach / stop)
            # win over any other classification.
            vo = self._voice_out_path(utterance)
            if vo is not None:
                return self._finalize(vo)

            # Stage 1 — keyword fast-path
            fast = self._keyword_path(
                utterance, channel=channel, text_responder=text_responder,
            )
            if fast is not None:
                return self._finalize(fast)

            # Stage 2 — LLM intent classifier
            if self.cfg.intent_mode in ("llm", "hybrid"):
                try:
                    # Thread the request's channel down the privileged path as
                    # an explicit argument bound to THIS call's stack frame — not
                    # via self._current_channel, which a concurrent handle() on
                    # another channel's worker thread can overwrite between the
                    # auth check and the shell exec (TOCTOU). [Ultron P0, 2026-06-30]
                    slow = self._llm_path(
                        utterance, channel=channel, text_responder=text_responder,
                    )
                    if slow is not None:
                        return self._finalize(slow)
                except _CLASSIFIER_TRANSIENT as e:
                    # The classifier is DOWN, not silent. Filing the utterance as
                    # a note and acking "Got it." makes an outage indistinguishable
                    # from a successful capture — Kenneth can talk for an hour and
                    # every sentence lands in inbox.md as if he'd asked for it.
                    # Still capture (lose nothing), but say what actually happened.
                    log.warning(
                        "Intent classifier unavailable (%s); capturing without routing.",
                        type(e).__name__,
                    )
                    return self._finalize(self._degraded_capture(utterance, e, channel=channel))
                except Exception:
                    log.exception("LLM intent classification failed; falling back to vault write.")

            # Fallback — write to inbox.
            return self._finalize(self._vault_write(utterance, mode="quick", channel=channel))
        finally:
            self._current_channel = "voice"

    def _maybe_prime_auto_brief(self) -> None:
        """First user turn of a new calendar day → build the morning brief and
        stash it so _finalize prepends it to whatever we answer. Fires once/day
        (persisted via the marker file), soft-fails to nothing on any error, and
        never fires mid-converse (that's a locked turn-taking session)."""
        if self._converse is not None:
            return
        try:
            today = _dt.date.today().isoformat()
            with self._brief_lock:
                try:
                    served = self._brief_marker.read_text(encoding="utf-8").strip()
                except Exception:
                    served = ""
                if served == today:
                    return
                # Claim the day BEFORE the (slow) build so a concurrent worker
                # thread on another channel can't also fire the brief.
                self._brief_marker.parent.mkdir(parents=True, exist_ok=True)
                self._brief_marker.write_text(today, encoding="utf-8")
            script = build_morning_brief(self.vault_path, self.briefing_cfg)
            if script and script.strip():
                self._pending_auto_brief = script.strip()
        except Exception:
            log.exception("auto morning-brief prime failed; skipping.")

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

    # ────────────────────────────────────────────────────────────────────
    # Goal / loop management
    # ────────────────────────────────────────────────────────────────────

    def _goal_command(self, utterance: str, *, channel: str) -> Optional[OrchestratorResult]:
        """Create / assign / run / remove / list goals by voice. Writes goal files
        directly (goals_write) — the same shape the cockpit and goal-runner use.
        Returns None if the utterance isn't a goal command (fall through)."""
        repo = self.repo_root

        # LIST — "what goals are active", "list my loops"
        if _GOAL_LIST_RE.match(utterance):
            try:
                goals = [g for g in goals_write.list_goals(repo) if g["status"] != "done"]
            except Exception:
                return OrchestratorResult("goal_list", "I couldn't read the goals, sir.", {})
            if not goals:
                return OrchestratorResult("goal_list", "No active goals right now, sir.", {})
            parts = [
                f"{g['title']} — {g['owner'] or 'unassigned'}, {g['done']} of {g['total']} done"
                for g in goals[:6]
            ]
            more = "" if len(goals) <= 6 else f", and {len(goals) - 6} more"
            spoken = f"{len(goals)} active " + ("goal" if len(goals) == 1 else "goals") + ": " + "; ".join(parts) + more + "."
            return OrchestratorResult("goal_list", spoken, {"goals": goals})

        # Remote floor: listing is fine, but create/assign/run/remove change what
        # the fleet does (run starts a loop now), so they are local-only.
        if _is_remote(channel) and (
            _GOAL_CREATE_RE.match(utterance) or _GOAL_ASSIGN_RE.match(utterance)
            or _GOAL_PUTON_RE.match(utterance) or _GOAL_RUN_RE.match(utterance)
            or _GOAL_REMOVE_RE.match(utterance)
        ):
            return OrchestratorResult(
                "noop", _LOCAL_ONLY_REPLY, {"remote_refused": "goal_write"},
            )

        # CREATE — "create a goal for <agent> to <outcome>"
        m = _GOAL_CREATE_RE.match(utterance)
        if m:
            agent = (m.group("agent") or "").lower().strip()
            outcome = (m.group("outcome") or "").strip().strip(" .,!?:;")
            if not agent:
                return OrchestratorResult(
                    "goal_write",
                    "Which agent should own it, sir? Say, for example, 'create a goal for stark to…'.",
                    {},
                )
            if not outcome:
                return OrchestratorResult("goal_write", "What's the goal, sir?", {})
            try:
                slug = goals_write.create_goal(repo, title=outcome, owner=agent)
            except goals_write.GoalError as e:
                return OrchestratorResult("goal_write", str(e), {})
            except Exception:
                return OrchestratorResult("goal_write", "I couldn't create that goal, sir.", {})
            return OrchestratorResult(
                "goal_write",
                f"Done, sir. New goal for {agent}: {outcome}.",
                {"op": "create", "slug": slug, "owner": agent},
            )

        # ASSIGN — "assign the <ref> goal to <agent>" / "put <agent> on the <ref> goal"
        m = _GOAL_ASSIGN_RE.match(utterance) or _GOAL_PUTON_RE.match(utterance)
        if m:
            agent = (m.group("agent") or "").lower().strip()
            ref = (m.group("ref") or "").strip()
            slug, cands = goals_write.find_goal(repo, ref)
            if slug is None:
                return OrchestratorResult("goal_write", self._goal_not_found(ref, cands), {})
            try:
                goals_write.assign_goal(repo, slug, agent)
            except goals_write.GoalError as e:
                return OrchestratorResult("goal_write", str(e), {})
            except Exception:
                return OrchestratorResult("goal_write", "I couldn't reassign that goal, sir.", {})
            return OrchestratorResult(
                "goal_write", f"Reassigned {slug} to {agent}, sir.",
                {"op": "assign", "slug": slug, "owner": agent},
            )

        # RUN — "run the <ref> goal now"
        m = _GOAL_RUN_RE.match(utterance)
        if m:
            ref = (m.group("ref") or "").strip()
            slug, cands = goals_write.find_goal(repo, ref)
            if slug is None:
                return OrchestratorResult("goal_write", self._goal_not_found(ref, cands), {})
            try:
                goals_write.run_goal(repo, slug)
            except goals_write.GoalError as e:
                return OrchestratorResult("goal_write", str(e), {})
            except Exception:
                return OrchestratorResult("goal_write", "I couldn't start that loop, sir.", {})
            return OrchestratorResult(
                "goal_write", f"Running the {slug} loop now, sir.",
                {"op": "run", "slug": slug},
            )

        # REMOVE — "remove the <ref> goal"
        m = _GOAL_REMOVE_RE.match(utterance)
        if m:
            ref = (m.group("ref") or "").strip()
            slug, cands = goals_write.find_goal(repo, ref)
            if slug is None:
                return OrchestratorResult("goal_write", self._goal_not_found(ref, cands), {})
            try:
                goals_write.remove_goal(repo, slug)
            except goals_write.GoalError as e:
                return OrchestratorResult("goal_write", str(e), {})
            except Exception:
                return OrchestratorResult("goal_write", "I couldn't remove that goal, sir.", {})
            return OrchestratorResult(
                "goal_write", f"Archived the {slug} goal, sir. It's in goals/done if you want it back.",
                {"op": "remove", "slug": slug},
            )

        return None

    @staticmethod
    def _goal_not_found(ref: str, candidates: list[str]) -> str:
        if candidates:
            names = ", ".join(candidates[:4])
            return f"Which one, sir — {names}?"
        return f"I couldn't find a goal matching {ref}, sir."

    def _keyword_path(
        self,
        utterance: str,
        *,
        channel: str,
        text_responder: Optional[Callable[[str], None]] = None,
    ) -> Optional[OrchestratorResult]:
        lower = utterance.lower()
        first = lower.split(" ", 1)[0] if lower else ""

        # Goal / loop management — create, assign, run, remove, list. Runs FIRST
        # so "create a goal for stark…" is never misread as a note or a dispatch.
        if _GOAL_KW_HINT.search(lower):
            goal = self._goal_command(utterance, channel=channel)
            if goal is not None:
                return goal

        # "pull up <thing> [on <site>]" → open a browser tab. Deterministic,
        # before the agent/vault paths so it never gets misrouted to a note.
        pu = _PULL_UP_RE.match(utterance)
        if pu:
            thing = pu.group("thing").strip().strip(" .,!?:;")
            site = (pu.group("site") or "").strip().strip(" .,!?:;")
            first_word = re.sub(r"[^a-z]", "", thing.lower().split(" ", 1)[0])
            # "pull up what I decided…" is recall, not a search — only bail when
            # no explicit site was named (with a site, it's clearly a web open).
            if thing and not (not site and first_word in _INTERROGATIVES):
                if _is_remote(channel):
                    # Opens a URL in Chrome on the box: local-only.
                    return OrchestratorResult(
                        "noop", _LOCAL_ONLY_REPLY, {"remote_refused": "pull_up"},
                    )
                return self._pull_up(thing, site)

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
                return self._dispatch(
                    code, task, channel=channel, text_responder=text_responder,
                )

        # Explicit vault verbs route to inbox/area state.
        if first in ("park", "decide", "decision", "capture") or ":" in utterance.split(" ", 1)[0]:
            return self._vault_write(utterance, mode="directed", channel=channel)

        # High-confidence account queries → read live Gmail/Calendar/Drive.
        # Deterministic, skips the LLM classifier. Runs after vault verbs so an
        # explicit "decide: …" or "park …" still wins.
        if _APP_QUERY_RE.search(utterance):
            return self._app_query(utterance, channel=channel)

        # Strong action verbs — don't write to vault, route to LLM classifier.
        if first in _ACTION_VERBS:
            return None  # let stage 2 handle

        return None

    # ────────────────────────────────────────────────────────────────────
    # Stage 2 — LLM
    # ────────────────────────────────────────────────────────────────────

    _CLASSIFIER_PROMPT = """You are JARVIS's intent classifier. The user just spoke. Decide what action to take.

Return ONLY a JSON object, no prose, with these fields:
  "action":  one of "self_answer" | "vault_write" | "shell" | "dispatch" | "recall" | "app_query"
  "agent":   when action=dispatch, one of the codenames listed below; else null
  "task":    when action=dispatch, the cleaned task (drop the codename); when action=app_query, the cleaned question (strip "hey jarvis", "can you"); else null
  "command": when action=shell, the exact Windows command to run; else null
  "answer":  when action=self_answer, a short spoken reply (<=2 sentences); else null
  "query":   when action=recall, a cleaned keyword vault query (strip "hey jarvis", "what did I", "remind me" - keep the nouns that matter); else null

Agents - return dispatch even when NO codename was said. Match on the triggers:
- mercedes  Auctus research: research, market, industry, gap, opportunity, competitor, vendor, RFP, deal flow, market sizing, SEC filings, regulatory
- aston     Auctus marketing/copy: draft, post, tweet, email, pitch, subject line, hook, caption, LinkedIn, outreach, cold email, B2B sales copy
- bmw       Auctus lead-gen: leads, lead list, prospects, cold call, Excel, spreadsheet, find companies, find businesses, ICP
- lambo     Sales pipeline + KPI scoreboard, read-only: pipeline, funnel, conversion rate, close rate, KPI, board, what's converting, deals, scoreboard, stalled. NOT lead-finding (that's bmw).
- bugatti   Alt. Ego research: round, valuation, VC, startup, App Store, DAU, MAU, Character.ai, Replika, consumer AI, retention, cap table
- ferrari   Alt. Ego marketing, can see images: reel, instagram, IG, TikTok, caption, hook, thumbnail, video, go-to-market, GTM, PLG, growth loop
- midas     Alt. Ego content execution: post this, content calendar, platform cut, launch sequence, schedule the post, ship the content
- pagani    Alt. Ego video edit: edit the video, retarget, captions, export, shot list, 9:16, reel edit, cut the clip
- bolt      Athletic coach: workout, training, lift, split, sprint, macros, calories, protein, recovery, deload, mobility, program, cut, bulk
- extro     1:1 networking: connection request, follow up with, DM, reach out to, who should I message, relationship, reconnect. NOT content (aston), NOT lead lists (bmw).
- ford      Personal research: explain, what is, dossier on, literature on, book on, concept of, philosophy, psychology, framework
- kenny     Quant finance: DCF, WACC, comps, CAPM, LBO, accretion, cap rate, price this, model this, Greeks, yield, duration, FX
- nissan    Writer: write this, draft an email, clean this up, rewrite, polish, turn this into, make this sound
- ultron    Security audit/build: audit, security review, is this safe, RLS, vulnerability, secure, review the code, before I deploy
- vision    Security/eng learning: teach me, learn about, explain the CVE, framework internals, system design, how does X work
- structuro Habits: build a habit, habit stack, routine, break a habit, atomic habits, identity, system for

Other actions:
- recall      already stored in his second brain - past decisions, notes, area state, prior agent briefs, people, concepts: "what did I decide about...", "what do I know about...", "what's the state of...", "did I write anything on...", "remind me what X said". Prefer recall over self_answer whenever the answer would plausibly live in his vault.
- app_query   his LIVE connected accounts (Gmail, Google Calendar, Drive, M365/Outlook, Spotify), read-only: "what's on my calendar", "am I free Thursday", "did X email me back", "any unread", "find my doc in Drive", "next meeting", "what's playing". His accounts - NOT his vault (recall), NOT general knowledge (self_answer).
- shell       launching apps, opening URLs/files, simple Windows commands.
- vault_write capture a thought, log a status, park work.
- self_answer a short factual question answerable from general knowledge in one line.

Distinguish carefully: "what did I decide about pricing" = recall. "what's on my calendar tomorrow" = app_query. "what's the capital of France" = self_answer.

If the task obviously belongs to an agent above, return dispatch even when the user said "find me ..." or "draft a ...". Do NOT default to vault_write when an agent is the natural owner.

Return JSON only."""

    # ── Classifier call budget ──────────────────────────────────────────
    # Measured 2026-09-01 across the 19 voice turns still in runtime/jarvis.log*:
    # median 1.42s, p90 13.40s, max 78.12s, 8/19 over 5s. The tail was never
    # model speed. Two causes, both fixed here:
    #
    #   1. This call set timeout=20.0 and never set max_retries, so it inherited
    #      the OpenAI SDK default of 2 retries — a 20s timeout is really a ~60s
    #      retry ladder PER PROVIDER, and there are three. The 63.06s (mistral,
    #      08-19) and 78.12s (nvidia, 08-20) turns are exactly that shape.
    #   2. Free-tier queueing: the same model, same prompt, same box answered in
    #      0.93s and in 13.40s 66 minutes apart. Unfixable from here — but it is
    #      a per-request tail, so racing a second provider erases it.
    #
    # So: a deadline near the median instead of 14x it, no retry ladder, and a
    # staggered hedge. Worst case is now ~2 * HEDGE + TIMEOUT ~= 6s before the
    # degraded path, against ~180s before.
    _CLASSIFIER_TIMEOUT_S = 3.5     # ~2.5x the measured median; slower has already lost
    _CLASSIFIER_HEDGE_S = 1.2       # stagger between providers in the race
    _CLASSIFIER_MAX_TOKENS = 200    # was 400. A full self_answer JSON is ~60.

    def _classify_once(
        self, model: str, base_url: str, key: str, utterance: str,
    ) -> str:
        """One classifier request. No retries — the chain is the retry."""
        resp = OpenAI(
            api_key=key,
            base_url=base_url,
            timeout=self._CLASSIFIER_TIMEOUT_S,
            # Do NOT drop this. The SDK default is 2, which multiplies the
            # timeout above by 3 and hides the stall inside one call.
            max_retries=0,
        ).chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": self._CLASSIFIER_PROMPT},
                {"role": "user", "content": utterance},
            ],
            temperature=0.1,
            max_tokens=self._CLASSIFIER_MAX_TOKENS,
            response_format={"type": "json_object"},
        )
        return resp.choices[0].message.content or "{}"

    def _classify_with_failover(self, utterance: str) -> Optional[str]:
        """Race the classifier chain, hedged, and take the first valid answer.

        Providers start `_CLASSIFIER_HEDGE_S` apart and run concurrently. A
        provider whose turn has not come when the winner lands never opens a
        socket, so the hedge costs a second request ONLY when the primary is
        actually slow — which on a free tier is the whole problem.

        Returns the raw JSON string, or None when no provider has a key set.
        Re-raises the LAST error only if EVERY provider fails — so the caller's
        degraded-capture path still fires when the whole chain is down.
        """
        chain = [
            (
                self.cfg.intent_model,
                self.cfg.intent_base_url,
                self.cfg.intent_api_key_env,
            ),
            *self.cfg.intent_fallbacks,
        ]

        live: list[tuple[str, str, str]] = []
        for model, base_url, key_env in chain:
            key = os.environ.get(key_env)
            if not key:
                log.debug("No %s; skipping %s in classifier chain.", key_env, model)
                continue
            live.append((model, base_url, key))

        if not live:
            log.warning("No key set for any classifier provider; skipping stage 2.")
            return None

        settled = threading.Event()
        errors: dict[str, Exception] = {}
        t0 = _dt.datetime.now()

        def _attempt(idx: int, model: str, base_url: str, key: str) -> Optional[str]:
            # Staggered start. Returns without spending a call if someone
            # already won during the wait.
            if settled.wait(idx * self._CLASSIFIER_HEDGE_S):
                return None
            try:
                return self._classify_once(model, base_url, key, utterance)
            except _CLASSIFIER_TRANSIENT as e:
                errors[model] = e
                log.warning("Classifier %s unavailable (%s).", model, _err_label(e))
                return None

        pool = ThreadPoolExecutor(
            max_workers=len(live), thread_name_prefix="classify",
        )
        futures = {
            pool.submit(_attempt, i, m, b, k): m
            for i, (m, b, k) in enumerate(live)
        }
        winner: Optional[str] = None
        winning_model: Optional[str] = None
        try:
            for fut in as_completed(futures):
                model = futures[fut]
                try:
                    raw = fut.result()
                except Exception as e:  # noqa: BLE001 - a losing provider's bug
                    # must not kill a winning one. Recorded, and re-raised below
                    # only if nothing else answered.
                    errors[model] = e
                    log.warning("Classifier %s raised %s.", model, _err_label(e))
                    continue
                if raw is not None:
                    winner, winning_model = raw, model
                    break
        finally:
            # Releases every provider still parked in its stagger, then returns
            # immediately — an in-flight loser is capped by its own timeout and
            # must never hold up the turn.
            settled.set()
            pool.shutdown(wait=False)

        if winner is not None:
            elapsed = (_dt.datetime.now() - t0).total_seconds()
            if winning_model != live[0][0] or errors or elapsed > 2.0:
                log.info(
                    "Classifier answered on %s in %.2fs (%d live, %d failed).",
                    winning_model, elapsed, len(live), len(errors),
                )
            return winner

        if errors:
            raise list(errors.values())[-1]
        raise RuntimeError("classifier chain exhausted")

    def _llm_path(
        self,
        utterance: str,
        *,
        channel: str,
        text_responder: Optional[Callable[[str], None]] = None,
    ) -> Optional[OrchestratorResult]:
        raw = self._classify_with_failover(utterance)
        if raw is None:
            return None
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
                return self._dispatch(
                    code, task, channel=channel, text_responder=text_responder,
                )

        if action == "shell":
            cmd = (data.get("command") or "").strip()
            if cmd:
                return self._shell(cmd, channel=channel)

        if action == "recall":
            query = (data.get("query") or utterance).strip()
            return self._recall(query)

        if action == "app_query":
            task = (data.get("task") or utterance).strip()
            return self._app_query(task, channel=channel)

        if action == "self_answer":
            answer = (data.get("answer") or "").strip()
            if answer:
                return OrchestratorResult("self_answer", answer, {"reply": answer})

        if action == "vault_write":
            return self._vault_write(utterance, mode="quick", channel=channel)

        return None

    # ────────────────────────────────────────────────────────────────────
    # Action handlers
    # ────────────────────────────────────────────────────────────────────

    _DEGRADED_REASON = {
        "RateLimitError": "the intent model is rate-limited",
        "APITimeoutError": "the intent model timed out",
        "APIConnectionError": "I can't reach the intent model",
        # Status errors reach here now that max_retries=0 stopped the SDK from
        # quietly absorbing them. Observed on this box: mistral 503 (08-31),
        # nvidia 410 on an EOL'd pin (08-27..08-30), cerebras 402.
        "InternalServerError": "the intent model is erroring",
        "AuthenticationError": "the intent model rejected my key",
        "NotFoundError": "the intent model is gone",
        "APIStatusError": "the intent model refused the request",
    }

    def _degraded_capture(
        self, utterance: str, err: Exception, *, channel: str,
    ) -> OrchestratorResult:
        """Classifier outage — capture the utterance, never pretend we understood it.

        Returns action="degraded" (not "vault_write") so the cockpit and the voice
        layer can surface this as a fault instead of a normal ack.
        """
        reason = self._DEGRADED_REASON.get(
            type(err).__name__, "the intent model is unavailable",
        )
        res = self._vault_write(utterance, mode="quick", channel=channel)
        if res.detail.get("error"):
            # Classifier down AND the vault write failed — say both, lose nothing.
            return OrchestratorResult(
                "degraded",
                f"Sir, {reason}, and I couldn't save that either.",
                {**res.detail, "reason": type(err).__name__},
            )
        return OrchestratorResult(
            "degraded",
            f"Sir, {reason} — saved to your inbox, but I haven't acted on it.",
            {**res.detail, "reason": type(err).__name__},
        )

    def _vault_write(self, utterance: str, mode: str, *, channel: str) -> OrchestratorResult:
        if _is_remote(channel):
            # Quarantine: one line, JSON-quoted (so it cannot forge list items or
            # headings), labelled untrusted, never routed. Kenneth moves it by hand.
            entry = (
                f"- {_dt.datetime.now():%Y-%m-%d %H:%M} [remote:{json.dumps(channel)}] "
                f"untrusted, not auto-routed: {json.dumps(utterance[:500])}\n"
            )
            try:
                append(self.repo_root, _REMOTE_CAPTURE_PATH, entry)
            except VaultWriteError as e:
                log.error("Remote capture write failed: %s", e)
                return OrchestratorResult(
                    "vault_write", "Couldn't write that, sir.", {"error": str(e)},
                )
            return OrchestratorResult(
                "vault_write", "Captured to the remote inbox. Triage it on the box.",
                {"path": _REMOTE_CAPTURE_PATH, "remote": True},
            )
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
        snippets = self._obsidian.search(query, top_k=10)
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
        """Turn ripgrep hits into one spoken, grounded line — deterministically.

        No LLM, no network, no key. Ratified 2026-09-01, see
        `decisions/2026-09-01-voice-lane-egress-and-guard-reach.md`.

        What used to be here shipped the top vault hits — `path:line | raw text`
        — to `intent_provider` (mistral, which trains on free-tier input) on
        every recall. `_recall` searches from `vault_path`, which points at the
        repo ROOT, so compass.md, memory.md, decisions/ and areas/ were all in
        scope. It was unguarded, and it could not be guarded: `egress_guard`'s
        `identity.term` rule is non-allowlistable by construction
        (`bin/revolver/lib/guard.mjs:95`) and contains Kenneth's own vocabulary,
        so scanning blocks 8/8 real payloads. A guard here would have been a
        silent permanent deletion wearing a security label.

        Deterministic is not a downgrade on this path. The model was only ever
        rewording text we can read out directly; this version cannot fabricate,
        cannot leak, and adds no latency to a voice loop. `query` is retained in
        the signature for the call site and is deliberately unused — ranking
        already happened upstream in the retriever.
        """
        return _compose_from_snippets(snippets)

    def _app_query(self, task: str, *, channel: str) -> OrchestratorResult:
        """Read Kenneth's live accounts (Gmail/Calendar/Drive/M365/Spotify).

        Delegates to the app_bridge, which shells out to the local `claude` CLI
        with a read-only connector allow-list. Soft-fails to a spoken error line —
        never raises — so any channel can ship the result uniformly.
        """
        self._bus.update(main="thinking")
        res = app_query_run(task, remote=_is_remote(channel))
        return OrchestratorResult(
            "app_query", res.answer,
            {"task": task, "ok": res.ok, "reason": res.reason},
        )

    def _pull_up(self, thing: str, site: str) -> OrchestratorResult:
        """Resolve 'pull up <thing> [on <site>]' to a URL and open it.

        Resolution order:
          1. Explicit site ("on YouTube") → that site's search for <thing>.
          2. No site, <thing> is itself a known site ("pull up Spotify") →
             that site's home page.
          3. No site, <thing> looks like a domain ("pull up bloomberg.com",
             "pull up notion dot so") → open it directly.
          4. Otherwise → a Google search for <thing> (a harmless results page).
        """
        q = quote_plus(thing)
        site_key = re.sub(r"[^a-z0-9]", "", site.lower()) if site else ""
        thing_key = re.sub(r"[^a-z0-9]", "", thing.lower())

        url: Optional[str] = None
        spoken_site = ""
        if site_key and site_key in _SITE_SEARCH:
            url = _SITE_SEARCH[site_key].format(q=q)
            spoken_site = f" on {site}"
        elif site_key:
            # Named a site we don't have a search template for — search Google
            # scoped to that site so "pull up X on <whatever>" still does something.
            url = _SITE_SEARCH["google"].format(q=quote_plus(f"{thing} {site}"))
            spoken_site = f" on {site}"
        elif thing_key in _SITE_SEARCH:
            # "pull up YouTube" → that site's home page (search-template origin).
            url = f"{urlsplit(_SITE_SEARCH[thing_key].format(q='')).scheme}://" \
                  f"{urlsplit(_SITE_SEARCH[thing_key].format(q='')).netloc}"
        elif _looks_like_domain(thing):
            url = "https://" + _normalize_domain(thing)
        else:
            url = _SITE_SEARCH["google"].format(q=q)

        ok = False
        try:
            ok = open_url(url, "chrome")
        except Exception:
            log.exception("pull-up open_url failed for %s", url)
        spoken = (
            f"Pulling up {thing}{spoken_site}, sir."
            if ok else f"Couldn't open that one, sir."
        )
        return OrchestratorResult(
            "browser", spoken, {"thing": thing, "site": site, "url": url, "opened": ok},
        )

    def _shell(self, cmd: str, *, channel: str) -> OrchestratorResult:
        if not self.shell_cfg.enabled:
            return OrchestratorResult("noop", "Shell is disabled, sir.", {})
        # Shell is VOICE-ONLY. The text channels (HTTP cockpit, SMS, email) have
        # no confirmation analog, so they must never reach the shell — regardless
        # of whether voice confirmation (on_confirm) is wired. This pins the
        # previously-accidental safety (confirm_fn=None → denied) into an explicit
        # invariant, so wiring voice confirm later can't silently open the text
        # path. [Ultron audit P1-3, 2026-06-22]
        #
        # The authority is the `channel` ARGUMENT — bound to the originating
        # handle() call's stack frame and passed down the chain — NOT
        # self._current_channel. That instance var is shared across every
        # channel's worker thread; reading it here re-opened a TOCTOU window
        # where a concurrent voice handle() (or the finally-block reset to
        # "voice") could flip it to "voice" between a text request entering and
        # this gate firing, letting the text channel borrow shell authority.
        # Reading the per-request arg makes the gate evaluate the SAME channel
        # that initiated the command. Fail-closed: anything not exactly "voice"
        # (unknown/empty/text/sms/email) is denied. [Ultron P0, 2026-06-30]
        if channel != "voice":
            log.warning("Refusing shell on channel=%s (%d chars)", channel, len(cmd))
            return OrchestratorResult(
                "noop",
                "Shell commands are voice-only — I won't run that from a text channel.",
                {},
            )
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

    def _voice_for(self, codename: str) -> Optional[str]:
        """Piper voice key for an agent's readback, or None for the default."""
        return _AGENT_VOICE.get(codename)

    def _dispatch(
        self,
        codename: str,
        task: str,
        *,
        channel: str,
        text_responder: Optional[Callable[[str], None]] = None,
        hop: int = 0,
    ) -> OrchestratorResult:
        if not task:
            return OrchestratorResult(
                "noop", f"{codename.title()} is standing by — give me a task.", {}
            )
        # Capture how to respond when the agent finishes. Voice channel speaks
        # in the agent's own (per-business) voice; text channel routes to
        # whatever responder the channel handed us. Capture matters because
        # dispatch_async fires on_done from a worker thread later — by then
        # self._current_channel may have moved on.
        is_voice = text_responder is None
        voice = self._voice_for(codename)
        responder = text_responder if text_responder is not None else self.on_speak

        def speak_back(msg: str) -> None:
            try:
                if is_voice:
                    self.speaker.say(msg, voice=voice)
                else:
                    responder(msg)
            except Exception:
                log.exception("Dispatch responder failed.")

        def on_done(result, err):
            if err is not None:
                speak_back(f"{codename.title()} hit an error.")
                # set_agent_error, NOT set_agent(state="error"). The latter turns
                # the /dash badge red and leaves last_error None, so the cockpit
                # reports a failure with nothing behind it — no message, no way to
                # tell a timeout from a missing key. Observed 2026-07-31 on extro.
                # status_bus.set_agent_error writes both fields under one lock and
                # is the only path that can be cleanly un-flagged later.
                self._bus.set_agent_error(codename, f"{type(err).__name__}: {err}")
                return
            # Short readback — first ~2 sentences of the response.
            text = (result.response_text or "").strip()
            head = re.split(r"(?<=[.!?])\s+", text, maxsplit=2)
            readback = " ".join(head[:2])[:400] if head else "Done."
            speak_back(f"{codename.title()} is done. {readback}")

            # Inter-agent handoff: one bounded follow-up if the reply ends with
            # an `@handoff <code>: <task>` line — capped hops, no self-loop, and
            # only to an agent that's actually wired.
            if hop < _MAX_HANDOFF_HOPS:
                ho = parse_handoff(text, _AGENT_CODENAMES)
                if ho and ho[0] != codename and ho[0] in self.subagent.agents:
                    next_code, next_task = ho
                    emit_event({
                        "type": "agent.handoff",
                        "from": codename,
                        "agent": next_code,
                        "task": (next_task[:200] if not _is_remote(channel)
                                 else f"[{len(next_task)} chars]"),
                        "ts": int(_dt.datetime.now().timestamp() * 1000),
                    })
                    speak_back(f"Handing off to {next_code.title()}.")
                    # The handoff inherits the ORIGINAL channel, so a 2-hop
                    # chain started remotely keeps the remote floor.
                    self._dispatch(
                        next_code, next_task, channel=channel,
                        text_responder=text_responder, hop=hop + 1,
                    )

        if _is_remote(channel):
            dispatch_async(
                self.subagent, codename, task, on_done=on_done,
                engine="claude", allowed_tools=_REMOTE_AGENT_TOOLS,
                extra_disallowed=_REMOTE_DENY, builtin_tools=_REMOTE_BUILTIN_TOOLS,
            )
        else:
            dispatch_async(self.subagent, codename, task, on_done=on_done)
        return OrchestratorResult(
            "dispatch",
            f"On it, sir. {codename.title()} is on the case.",
            {"agent": codename, "task": task, "hop": hop},
        )

    # ────────────────────────────────────────────────────────────────────
    # Tail
    # ────────────────────────────────────────────────────────────────────

    def _finalize(self, result: OrchestratorResult) -> OrchestratorResult:
        # First-of-day: front-load the morning brief onto this turn's answer.
        # If Kenneth's very first utterance WAS "give me the brief" we'd double
        # it, so consume-and-skip when the action is already speak_brief. Never
        # attach to a bare interrupt/stop.
        if self._pending_auto_brief is not None:
            brief = self._pending_auto_brief
            self._pending_auto_brief = None
            if result.action not in ("speak_brief", "interrupt"):
                preface = "Good morning, sir. Today's brief.\n\n" + brief
                if self._current_channel == "voice":
                    # Speak the brief first; the normal ack still speaks below.
                    self.speaker.say_with_barge_in(preface)
                else:
                    combined = (preface + "\n\n" + result.spoken).strip() if result.spoken else preface
                    result = OrchestratorResult(
                        result.action, combined, {**result.detail, "auto_brief": brief},
                    )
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
            result.action, self._current_channel,
            (result.spoken[:80] if not _is_remote(self._current_channel)
             else f"({len(result.spoken)} chars)"),
        )
        return result


# ─────────────────────────────────────────────────────────────────────────
# Module helpers
# ─────────────────────────────────────────────────────────────────────────


_DOMAIN_RE = re.compile(r"^[a-z0-9-]+(?:\.[a-z0-9-]+)+$", re.IGNORECASE)


def _normalize_domain(thing: str) -> str:
    """Turn a spoken/typed domain into a bare host: 'notion dot so' → 'notion.so'."""
    s = re.sub(r"\s+dot\s+", ".", thing.strip(), flags=re.IGNORECASE)
    s = re.sub(r"\s+", "", s)
    return s.lower().rstrip("/")


def _looks_like_domain(thing: str) -> bool:
    """True if <thing> is a single bare domain (written 'x.com' or spoken 'x dot com')."""
    return bool(_DOMAIN_RE.match(_normalize_domain(thing)))


_MD_LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")
_WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")
_MD_NOISE = re.compile(r"[*_`>#]+")


def _clean_snippet_text(text: str) -> str:
    """Strip markdown furniture so a vault line reads cleanly aloud."""
    t = _MD_LINK.sub(r"\1", text.strip())
    t = _WIKILINK.sub(r"\1", t)
    t = t.lstrip("-*#> \t")
    t = _MD_NOISE.sub("", t)
    return " ".join(t.split())


def _source_name(path: str) -> str:
    """Speakable name for a vault file: basename, no extension, dashes to spaces."""
    base = os.path.basename(path)
    stem = base[:-3] if base.endswith(".md") else base
    return stem.replace("-", " ").replace("_", " ").strip() or base


def _compose_from_snippets(
    snippets: list[VaultSnippet], *, limit: int = 3, budget: int = 420
) -> str:
    """Build a spoken recall answer from vault hits. Deterministic, zero egress.

    Reads the top snippets in the retriever's rank order and names the file the
    first one came from, so the answer is auditable by ear. Deduplicates,
    because ripgrep will happily return the same sentence from a note and from
    an index that quotes it.
    """
    if not snippets:
        return "Nothing in the vault on that, sir."

    seen: set[str] = set()
    parts: list[str] = []
    for s in snippets:
        cleaned = _clean_snippet_text(s.text)
        if len(cleaned) < 3 or cleaned.lower() in seen:
            continue
        seen.add(cleaned.lower())
        parts.append(cleaned)
        if len(parts) >= limit:
            break

    if not parts:
        return "Found a match but couldn't read it cleanly. Check the vault, sir."

    out = f"From {_source_name(snippets[0].path)}: {parts[0]}"
    for extra in parts[1:]:
        if len(out) + len(extra) + 2 > budget:
            break
        out = f"{out} {extra.rstrip('.')}."
    return out[:budget]


def _snippet_fallback(snippets: list[VaultSnippet]) -> str:
    """Single-snippet form of `_compose_from_snippets`, kept for other callers."""
    return _compose_from_snippets(snippets, limit=1)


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
