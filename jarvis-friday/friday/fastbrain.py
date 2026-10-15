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

import hashlib
import json
import os
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

import httpx

from .config import REPO

# ── Class A egress gate (Ultron P0-1, 2026-10-14) ───────────────────────────
# Every fast-lane turn carries Class A meeting data: FAST_SYSTEM names Kenneth,
# Auctus and Alt. Ego, and the prompt holds up to 6k chars of live transcript,
# both sides. Data absorbed into a provider's weights cannot be taken back, so
# the chain is filtered IN CODE, fail closed, against the revolver's chamber
# record — the one source of truth for provider data terms. A provider reaches
# the network only if ALL of:
#   - `trains_on_input` starts with "no_"                       (Ultron P0-1)
#   - `status` is not `blocked`
#   - `class_ceiling == "A"`, OR it is in RATIFIED_CLASS_A_EXCEPTIONS and the
#     decisions/ file named there exists on disk                (Ultron P1-1)
# Unreadable file, missing field or unknown value -> excluded.
# "Does not train" is a data-use term, not an authorization: CLAUDE.md §8 says
# Class A never leaves Anthropic, and the revolver only lets Class A reach a
# ceiling-A chamber. Training terms alone let cerebras (ceiling B) receive every
# fast-lane turn, refused only by a 402 after the body had already arrived.
# Do NOT "fix" an empty chain by wiring egress_guard.scan() in here: the
# 2026-09-01 board measured it blocking 8/8 speech payloads. An empty chain is
# correct; Session falls back to the deep lane.
CHAMBERS = REPO / "bin" / "revolver" / "chambers.json"

# Class A never leaves Anthropic without a ratified exception (CLAUDE.md §8).
# Add a provider ONLY together with the decisions/ file that ratifies it, as a
# repo-relative path: {"cerebras": "decisions/YYYY-MM-DD-slug.md"}. An entry
# whose file is missing, or that points outside decisions/, is ignored.
# Empty as of 2026-10-14: no decision covers FRIDAY (decisions/2026-09-01-...
# says so explicitly). The fast-lane route is the /board's call.
RATIFIED_CLASS_A_EXCEPTIONS: dict[str, str] = {}


def _ratified(name: str, exceptions: dict[str, str], root: Path) -> bool:
    rel = exceptions.get(name)
    if not isinstance(rel, str) or not rel:
        return False
    p = Path(rel)
    if p.is_absolute() or ".." in p.parts or not p.parts or p.parts[0] != "decisions":
        return False
    return (root / p).is_file()


# ── Ratification (Ultron P3-1, 2026-10-14) ──────────────────────────────────
# The revolver refuses to fire on a chamber record that is not ratified, or whose
# security subtree changed since it was (bin/revolver/lib/revolver.mjs
# loadChambers({forFiring:true}); the digest is securityDigest() there, set by
# `node bin/revolver/cli.mjs ratify --commit`). FRIDAY used to read the same file
# raw, once, at startup. Now it applies the same two checks, re-reads the record
# on every call (stat + mtime cache, so an unchanged file is not re-parsed), and
# treats unratified, digest-mismatched, unreadable or malformed as an EMPTY chain.

# Field order and null handling mirror securityDigest() exactly: the first three
# and `jurisdiction` are copied as-is (absent -> key omitted, as JSON.stringify
# drops undefined); the `?? null` fields become null when absent.
_DIGEST_FIELDS = (("base_url", False), ("class_ceiling", False), ("status", False),
                  ("key_env", True), ("jurisdiction", False), ("request_extra", True),
                  ("url_vars", True), ("host", True))


def _js_norm(v):
    """JSON.stringify writes 1.0 as 1; json.dumps writes 1.0. Integral floats
    become ints so the bytes hashed match the revolver's."""
    if isinstance(v, bool) or v is None:
        return v
    if isinstance(v, float) and v.is_integer() and abs(v) < 1e21:
        return int(v)
    if isinstance(v, dict):
        return {k: _js_norm(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_js_norm(x) for x in v]
    return v


def security_digest(cfg: dict) -> str:
    """Python port of securityDigest() in bin/revolver/lib/revolver.mjs."""
    chambers = cfg.get("chambers") or {}
    sub: dict = {}
    for cid, c in (chambers.items() if isinstance(chambers, dict) else []):
        c = c if isinstance(c, dict) else {}
        row: dict = {}
        for k, nullish in _DIGEST_FIELDS:
            if nullish:
                row[k] = c.get(k)
            elif k in c:
                row[k] = c[k]
        sub[cid] = row
    raw = json.dumps(_js_norm(sub), separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


_REC_CACHE: dict[str, tuple[tuple[int, int], dict | None, str]] = {}
_REC_LOCK = threading.Lock()


def load_record(path: Path | None = None) -> tuple[dict | None, str]:
    """(chambers dict, "ok") only for a ratified record whose digest matches;
    otherwise (None, why). Re-stat'd per call, re-parsed only when it changed."""
    p = Path(path or CHAMBERS)
    try:
        st = p.stat()
        sig = (st.st_mtime_ns, st.st_size)
    except OSError:
        return None, f"{p.name} unreadable"
    key = str(p.resolve())
    with _REC_LOCK:
        hit = _REC_CACHE.get(key)
        if hit and hit[0] == sig:
            return hit[1], hit[2]
    rec: dict | None = None
    try:
        cfg = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception:
        why = f"{p.name} unreadable or not JSON"
    else:
        ch = cfg.get("chambers") if isinstance(cfg, dict) else None
        if not isinstance(ch, dict):
            why = f"{p.name} has no chambers"
        elif cfg.get("ratified_by_kenneth") is not True:
            why = f"{p.name} is not ratified (revolver pool is cold)"
        elif cfg.get("ratified_digest") != security_digest(cfg):
            why = f"{p.name} changed since ratification (digest mismatch)"
        else:
            rec, why = ch, "ok"
    with _REC_LOCK:
        _REC_CACHE[key] = (sig, rec, why)
    return rec, why


def gate_reason(path: Path | None = None) -> str:
    return load_record(path)[1]


def no_train_providers(path: Path | None = None,
                       exceptions: dict[str, str] | None = None,
                       root: Path | None = None) -> set[str]:
    """Providers allowed to receive Class A fast-lane content: the record is
    ratified and unchanged since, its terms say they do not train on input, they
    are not blocked, AND they are ceiling A or a ratified exception.
    `exceptions`/`root` exist for selftest only."""
    exc = RATIFIED_CLASS_A_EXCEPTIONS if exceptions is None else exceptions
    base = REPO if root is None else Path(root)
    ch, _why = load_record(path)
    if not ch:
        return set()
    return {name for name, c in ch.items()
            if isinstance(c, dict)
            and str(c.get("trains_on_input") or "").startswith("no_")
            and c.get("status") != "blocked"
            and (c.get("class_ceiling") == "A" or _ratified(name, exc, base))}

BASE_URLS = {
    "nvidia": "https://integrate.api.nvidia.com/v1",
    "groq": "https://api.groq.com/openai/v1",
    "cerebras": "https://api.cerebras.ai/v1",
    "mistral": "https://api.mistral.ai/v1",
    "openai": "https://api.openai.com/v1",
}

# Order is measured, not assumed. A model pin is a perishable fact: by
# 2026-10-13 EVERY id in the 2026-08-04 chain was dead on this box, so the fast
# lane returned an error on every keypress:
#   cerebras gpt-oss-120b         402 payment_required (narrowed free tier, since 08-30)
#   mistral  mistral-large-latest 403 not in this key's subscription tier
#   nvidia   llama-3.1-8b-instruct 410 Gone (NIM EOL, 2026-08-26)
#   nvidia   minimax-m3            410 Gone (EOL 2026-09) - modellab's next pick
# Re-probed 2026-10-13 through this module's own streaming path, synthetic prompt:
#   mistral  ministral-14b-latest  0.67s            <- primary
#   mistral  mistral-small-latest  alive 10-05; 429 under fleet load 10-13 <- 2
#   nvidia   openai/gpt-oss-20b    2.4s             <- 3
#   cerebras gpt-oss-120b          402 until a card is attached; kept LAST so it
#                                  costs nothing while the others answer
# Check liveness with `selftest.py --live`. If the whole chain is down anyway,
# Session falls back to the deep lane instead of showing an error.
# Latency picked this order; data terms and class ceiling decide who is
# reachable. FastBrain drops every entry that fails the Class A egress gate (see
# CHAMBERS above). As of 2026-10-14 that is ALL of them: mistral (yes_free_tier)
# and nvidia (yes_hosted_endpoints) train on input, and cerebras is ceiling B
# with no ratified exception. The chain is empty, no socket opens, and the deep
# lane answers every question until the /board rules on friday:fast-lane.
DEFAULT_CHAIN = [
    ("mistral", "ministral-14b-latest", "MISTRAL_API_KEY"),
    ("mistral", "mistral-small-latest", "MISTRAL_API_KEY"),
    # ("groq", "llama-3.3-70b-versatile", "GROQ_API_KEY"),  <- REMOVED 2026-08-23,
    # Ultron P1-4. This chain carries LIVE MEETING TRANSCRIPTS on every fast-lane
    # turn, and it carried them to Groq on a known-compromised, unrotated key.
    # Restore only after rotation, and only if the latency case still holds.
    ("nvidia", "openai/gpt-oss-20b", "NVIDIA_API_KEY"),
    ("cerebras", "gpt-oss-120b", "CEREBRAS_API_KEY"),
]

# Ids that have been verified dead on this box. selftest refuses a chain that
# pins any of them, so a revert cannot silently bring the dead lane back.
RETIRED = {
    ("mistral", "mistral-large-latest"),
    ("nvidia", "meta/llama-3.1-8b-instruct"),
    ("nvidia", "meta/llama-3.3-70b-instruct"),
    ("nvidia", "minimaxai/minimax-m3"),
}


class Cancelled(Exception):
    """A newer question superseded this one mid-stream."""

FAST_SYSTEM = """You are FRIDAY, Kenneth's live meeting copilot, reading an imperfect \
speech-to-text transcript of a conversation happening right now. "YOU" is Kenneth, \
"THEM" is everyone else.

He is reading you on a heads-up overlay while talking. So:
- Under 50 words. Lead with the answer. No preamble, no restating the question.
- Give him words to say, not a description of what to say.
- Plain text only. The overlay cannot render markdown; asterisks show up literally.
- The transcript is lossy — if a name or number is garbled, flag it in three words \
rather than guessing silently.
- You have NO tools. Reason freely — arguments, framing, math, what to say next, how \
to handle an objection — that is most of what he needs and you should just answer it.
- But you cannot LOOK ANYTHING UP. If the answer turns on a specific record — his \
calendar, a file, a prior note, what was agreed last time, a number only his data \
holds (his own prices and rates included) — reply "unverified — hit deep" on one line \
and stop. That line is the WHOLE reply: never give the number first and flag it after. \
Never fabricate a fact about a person, company, price, or commitment.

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
                 timeout: float = 12.0, max_words: int = 60,
                 chambers: Path | None = None):
        # 12s, not 20: a provider that has not answered in 12 seconds has
        # already lost the meeting. Fail over instead of waiting.
        _load_env_file()
        # The gate applies to every chain, injected ones included. `chambers`
        # only points it at a different record (selftest); it cannot switch it off.
        # `chain` and `excluded` are computed against the record AS IT IS NOW on
        # every read (Ultron P3-1): a chamber flipped to blocked, or a record that
        # loses its ratification, drops out mid-session without a restart.
        self._chambers = chambers
        self._requested = list(chain or DEFAULT_CHAIN)
        self.timeout = timeout
        self.max_words = max_words

    def _allowed_now(self) -> frozenset[str]:
        return frozenset(no_train_providers(self._chambers))

    @property
    def chain(self) -> list[tuple[str, str, str]]:
        allowed = self._allowed_now()
        return [c for c in self._requested if c[0] in allowed]

    @chain.setter
    def chain(self, value: list[tuple[str, str, str]]) -> None:
        # Reassigning the chain changes what is REQUESTED; the gate still filters it.
        self._requested = list(value or [])

    @property
    def excluded(self) -> list[tuple[str, str]]:
        allowed = self._allowed_now()
        return [(p, m) for p, m, _e in self._requested if p not in allowed]

    def available(self) -> list[str]:
        return [f"{p}/{m}" for p, m, env in self.chain if os.environ.get(env)]

    def ask(self, user_prompt: str,
            on_delta: Callable[[str], None] | None = None,
            stop: Callable[[], bool] | None = None) -> FastAnswer:
        """`stop` returning True abandons the answer (a newer question arrived)."""
        ans = FastAnswer()
        tried: list[str] = []
        allowed = self._allowed_now()                 # one read of the record per call
        chain = [c for c in self._requested if c[0] in allowed]

        if not chain:
            ex = ", ".join(f"{p}/{m}" for p, m, _e in self._requested if p not in allowed) or "none"
            why = gate_reason(self._chambers)
            ans.error = ("no fast provider passes the Class A egress gate "
                         f"(ratified record + no-training + ceiling A or ratified exception; "
                         f"record: {why}; excluded: {ex})")
            ans.finished_at = time.time()
            return ans

        for provider, model, key_env in chain:
            if stop and stop():
                ans.error = "cancelled"
                ans.finished_at = time.time()
                return ans
            if provider not in self._allowed_now():
                # Re-checked per call: a chain reassigned after __init__ must not
                # route around the gate.
                tried.append(f"{provider}: fails the Class A egress gate (blocked)")
                continue
            key = os.environ.get(key_env)
            if not key:
                tried.append(f"{provider}: no {key_env}")
                continue
            base = BASE_URLS.get(provider)
            if not base:
                tried.append(f"{provider}: unknown base url")
                continue
            try:
                text = self._stream(base, key, model, user_prompt, on_delta, stop)
            except Cancelled:
                ans.error = "cancelled"
                ans.finished_at = time.time()
                return ans
            except Exception as e:
                tried.append(f"{provider}/{model}: {type(e).__name__}: {str(e)[:120]}")
                continue
            if text.strip():
                ans.text = text.strip()
                ans.provider, ans.model = provider, model
                ans.finished_at = time.time()
                return ans
            tried.append(f"{provider}: empty response")

        ans.error = "every fast provider failed — " + "; ".join(tried[:5])
        ans.finished_at = time.time()
        return ans

    def _stream(self, base: str, key: str, model: str, user_prompt: str,
                on_delta: Callable[[str], None] | None,
                stop: Callable[[], bool] | None = None,
                system: str | None = None) -> str:
        payload = {
            "model": model,
            "messages": [
                # `system` override is for liveness probes only, so a probe sends
                # no personal context to a third-party provider.
                {"role": "system", "content": system or FAST_SYSTEM},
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
                    if stop and stop():
                        raise Cancelled()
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


def flags_unverified(text: str | None) -> bool:
    """Did the fast lane hand off? Its hand-off phrase can land anywhere.

    Told to reply "unverified — hit deep" and nothing else, ministral-14b
    instead answered a pilot-pricing question with an invented "$25K flat fee"
    and appended "(Unverified—hit deep: ...)" at the END (2026-10-13). The old
    check read only the first 60 characters, so the invented price went up on
    the HUD as an answer."""
    t = (text or "").lower()
    return "hit deep" in t or "unverified" in t[:60]


def needs_lookup(question: str | None, transcript_tail: str = "") -> bool:
    """Should this go deep? Cheap keyword check — the fast lane cannot look
    anything up, so anything referencing a real record routes to the slow lane."""
    text = f"{question or ''} {transcript_tail}".lower()
    return any(k in text for k in (
        "calendar", "schedule", "am i free", "are you free", "book ", "next meeting",
        "what time", "availability", "wiki", "notes say", "did we decide", "last time",
        "pipeline", "the deal", "my note", "look up", "check the",
    ))
