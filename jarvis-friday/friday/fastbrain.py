"""The fast lane.

`claude -p` is the right engine when an answer depends on a real lookup — it
carries the connectors. It is the wrong engine when someone just asked Kenneth a
question and he is standing there: measured on this box, cold start alone is
~22s bare and ~32s with the calendar server attached. That is not a live
assistant, that is a transcript reader.

So FRIDAY has two lanes:

    fast (default)  OpenAI-compatible chat completion against the same free
                    provider chain jarvis-voice already benchmarked and keys.
                    Sub-second to a couple of seconds. No tools, no lookups.
    deep            claude -p with connectors. Slow, correct, on its own key.

The fast lane has no tools on purpose. A model that cannot look anything up
cannot pretend it did — the system prompt tells it to say "unverified" and hand
off, and the HUD shows which lane answered.

Keys come from jarvis-voice/.env (already on this box) or the environment.
Failover walks the chain: an exhausted free tier must not become silence.
"""
from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass, field
from typing import Callable

import httpx

from .config import REPO

BASE_URLS = {
    "nvidia": "https://integrate.api.nvidia.com/v1",
    "groq": "https://api.groq.com/openai/v1",
    "cerebras": "https://api.cerebras.ai/v1",
    "mistral": "https://api.mistral.ai/v1",
    "openai": "https://api.openai.com/v1",
}

# Order is measured, not assumed. Benchmarked on this box 2026-08-04, same
# prompt, cold, first token to last:
#   cerebras gpt-oss-120b            0.30s   <- primary
#   groq     llama-3.3-70b-versatile 0.30s   <- fallback 1 (rate-limits under load)
#   mistral  mistral-large-latest    0.71s   <- fallback 2
#   nvidia   llama-3.3-70b-instruct  >25s    <- last; its 70B is unusably slow here
#                                               even though its 8B is the fastest
#                                               thing on the box for classification
DEFAULT_CHAIN = [
    ("cerebras", "gpt-oss-120b", "CEREBRAS_API_KEY"),
    # ("groq", "llama-3.3-70b-versatile", "GROQ_API_KEY"),  <- REMOVED 2026-08-23,
    # Ultron P1-4. This chain carries LIVE MEETING TRANSCRIPTS on every fast-lane
    # turn, and it carried them to Groq on a known-compromised, unrotated key.
    # Restore only after rotation, and only if the latency case still holds.
    ("mistral", "mistral-large-latest", "MISTRAL_API_KEY"),
    ("nvidia", "meta/llama-3.1-8b-instruct", "NVIDIA_API_KEY"),
]

FAST_SYSTEM = """You are FRIDAY, Kenneth's live meeting copilot, reading an imperfect \
speech-to-text transcript of a conversation happening right now. "YOU" is Kenneth, \
"THEM" is everyone else.

He is reading you on a heads-up overlay while talking. So:
- Under 50 words. Lead with the answer. No preamble, no restating the question.
- Give him words to say, not a description of what to say.
- The transcript is lossy — if a name or number is garbled, flag it in three words \
rather than guessing silently.
- You have NO tools. Reason freely — arguments, framing, math, what to say next, how \
to handle an objection — that is most of what he needs and you should just answer it.
- But you cannot LOOK ANYTHING UP. If the answer turns on a specific record — his \
calendar, a file, a prior note, what was agreed last time, a number only his data \
holds — reply "unverified — hit deep" on one line and stop. Never fabricate a fact \
about a person, company, price, or commitment.

Kenneth: college freshman, Mathematical Finance, NJ/NY. Founder of Auctus Systems & Ops \
(AI consulting for ops-heavy SMB/mid-market) and Alt. Ego (identity-intelligence \
platform). Career target S&T. Direct and quantitative; answer the same way."""


def _load_env_file() -> None:
    """Pull jarvis-voice/.env into the process env, without overwriting anything
    already set. Same keys, one place, no second copy of a secret."""
    p = REPO / "jarvis-voice" / ".env"
    if not p.exists():
        return
    try:
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k, v = k.strip(), v.strip().strip('"').strip("'")
            if k and v and k not in os.environ:
                os.environ[k] = v
    except Exception:
        pass


@dataclass
class FastAnswer:
    text: str = ""
    provider: str | None = None
    model: str | None = None
    error: str | None = None
    started_at: float = field(default_factory=time.time)
    finished_at: float | None = None

    @property
    def elapsed(self) -> float:
        return (self.finished_at or time.time()) - self.started_at


class FastBrain:
    def __init__(self, chain: list[tuple[str, str, str]] | None = None,
                 timeout: float = 12.0, max_words: int = 60):
        # 12s, not 20: a provider that has not answered in 12 seconds has
        # already lost the meeting. Fail over instead of waiting.
        _load_env_file()
        self.chain = chain or DEFAULT_CHAIN
        self.timeout = timeout
        self.max_words = max_words

    def available(self) -> list[str]:
        return [f"{p}/{m}" for p, m, env in self.chain if os.environ.get(env)]

    def ask(self, user_prompt: str,
            on_delta: Callable[[str], None] | None = None) -> FastAnswer:
        ans = FastAnswer()
        tried: list[str] = []

        for provider, model, key_env in self.chain:
            key = os.environ.get(key_env)
            if not key:
                tried.append(f"{provider}: no {key_env}")
                continue
            base = BASE_URLS.get(provider)
            if not base:
                tried.append(f"{provider}: unknown base url")
                continue
            try:
                text = self._stream(base, key, model, user_prompt, on_delta)
            except Exception as e:
                tried.append(f"{provider}: {type(e).__name__}: {str(e)[:120]}")
                continue
            if text.strip():
                ans.text = text.strip()
                ans.provider, ans.model = provider, model
                ans.finished_at = time.time()
                return ans
            tried.append(f"{provider}: empty response")

        ans.error = "every fast provider failed — " + "; ".join(tried[:4])
        ans.finished_at = time.time()
        return ans

    def _stream(self, base: str, key: str, model: str, user_prompt: str,
                on_delta: Callable[[str], None] | None) -> str:
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": FAST_SYSTEM},
                {"role": "user", "content": user_prompt},
            ],
            "max_tokens": 300,
            "temperature": 0.3,
            "stream": True,
        }
        out = ""
        with httpx.Client(timeout=self.timeout) as client:
            with client.stream("POST", f"{base}/chat/completions", json=payload,
                               headers={"Authorization": f"Bearer {key}"}) as r:
                if r.status_code >= 400:
                    body = b"".join(r.iter_bytes()).decode("utf-8", "replace")[:200]
                    raise RuntimeError(f"HTTP {r.status_code} {body}")
                for line in r.iter_lines():
                    if not line or not line.startswith("data:"):
                        continue
                    data = line[5:].strip()
                    if data == "[DONE]":
                        break
                    try:
                        chunk = json.loads(data)
                    except json.JSONDecodeError:
                        continue
                    for choice in chunk.get("choices", []) or []:
                        piece = (choice.get("delta") or {}).get("content") or ""
                        if piece:
                            out += piece
                            if on_delta:
                                on_delta(out)
        return out


def needs_lookup(question: str | None, transcript_tail: str = "") -> bool:
    """Should this go deep? Cheap keyword check — the fast lane cannot look
    anything up, so anything referencing a real record routes to the slow lane."""
    text = f"{question or ''} {transcript_tail}".lower()
    return any(k in text for k in (
        "calendar", "schedule", "am i free", "are you free", "book ", "next meeting",
        "what time", "availability", "wiki", "notes say", "did we decide", "last time",
        "pipeline", "the deal", "my note", "look up", "check the",
    ))
