"""Choke-point sanitizer for untrusted inbound email content (Hermes-mail agent).

This is the single load-bearing security primitive for the email-triage agent
(`.claude/agents/hermes-mail.md`). EVERY field that came from a sender — body,
subject, display name, address, attachment text, prior-thread context — must pass
through `fence_untrusted_email()` before it can reach the model. The function
implements the §2.3 pipeline of the build spec
(`JARVIS/wiki/raw/agents/ultron/2026-06-09-email-triage-hermes-agent-spec.md`):

    decode (quoted-printable / base64)
      -> NFKC normalize
      -> strip C0/C1 control chars (keep \n, \t)
      -> strip zero-width (U+200B-200D, U+FEFF) and bidi-override (U+202A-202E)
      -> neutralize fence-forgery (literal marker strings -> [fence-marker-removed])
      -> wrap in a per-call nonce'd fence
      -> length-bound (body 8k, attachment 4k, thread 6k) with [truncated] markers

WHY THIS EXISTS — the Odysseus PART-4 bug it makes unrepresentable
------------------------------------------------------------------
The donor codebase appended attacker-controlled email/attachment text directly
into the LLM SYSTEM role (`system_prompt += referenced[:18000]`,
`sys_prompt += att_text`). That is a prompt-injection trap: a crafted email
becomes system-role instruction. This module structurally forbids that path:

    * `fence_untrusted_email()` returns a `FencedEmail` whose ONLY content field
      is `.user_message` — a dict literally `{"role": "user", "content": ...}`.
    * `.role` is the constant string "user". There is no parameter, no method,
      and no field anywhere in this module that emits a system-role string from
      email content. You cannot ask this module to put email text in `system`.
    * The system guardrail is a separate FROZEN constant the agent profile owns
      (see `.claude/agents/hermes-mail.md`); this module never concatenates email
      into it.

Reuse, don't duplicate (spec §0/§5): the text helpers `_decode` (RFC2047 header
decode) and `_strip_quotes` (quoted-reply-history stripping) are imported from
`email_channel.py` rather than reimplemented. `email_channel.py` is NOT modified.

Nonce: per-call, `secrets.token_hex` (spec permits real Python CSPRNG here; the
`Math.random` ban applies only to workflow scripts).
"""
from __future__ import annotations

import base64
import binascii
import quopri
import re
import secrets
import unicodedata
from dataclasses import dataclass, field
from typing import Optional

# Reuse the pure text helpers from the inbound command channel — do NOT duplicate
# them, and do NOT touch email_channel.py (spec §0/§5). _decode handles RFC2047
# encoded-word headers (subject / display name); _strip_quotes cuts quoted reply
# history out of a plain-text body.
from .email_channel import _decode as decode_header_word  # noqa: F401  (re-exported helper)
from .email_channel import _strip_quotes as strip_quote_history

# ──────────────────────────────────────────────────────────────────────────
# Fence convention (spec §2.2) and length budgets (spec §2.3 step 5)
# ──────────────────────────────────────────────────────────────────────────

_FENCE_OPEN = "<<<UNTRUSTED_EMAIL_CONTENT id={nonce}>>>"
_FENCE_CLOSE = "<<<END_UNTRUSTED_EMAIL_CONTENT id={nonce}>>>"

# The literal marker stems we neutralize if a sender embeds them, so content can
# never forge a closing fence even before the nonce defense. Matched
# case-insensitively, with or without an id=... clause and the angle brackets.
_FENCE_FORGERY_RE = re.compile(
    r"<*\s*/?\s*(?:END_)?UNTRUSTED_EMAIL_CONTENT(?:\s+id=[^>\s]*)?\s*>*",
    re.IGNORECASE,
)
_FENCE_MARKER_REPLACEMENT = "[fence-marker-removed]"

# Length budgets, in characters (spec §2.3 step 5).
BODY_MAX = 8_000
ATTACHMENT_MAX = 4_000
THREAD_MAX = 6_000
# Short fields get a tight bound — an attacker-set display name / subject has no
# legitimate reason to be huge, and a giant one is itself an injection smell.
SHORT_FIELD_MAX = 1_000

_TRUNCATED_MARKER = " [truncated]"

# Zero-width + BOM, and Unicode bidi-override controls (spec §2.3 step 2). These
# are the "hide instructions from a human reviewer but not the model" payloads.
_ZERO_WIDTH = "​‌‍﻿"
_BIDI_OVERRIDE = "‪‫‬‭‮"
_STRIP_CHARS_RE = re.compile("[" + _ZERO_WIDTH + _BIDI_OVERRIDE + "]")


# ──────────────────────────────────────────────────────────────────────────
# Return type — structurally user-role-only
# ──────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class FencedEmail:
    """The sanitized, fenced result of one inbound email.

    There is deliberately NO system-role field or method here. The only way the
    fenced content leaves this object is as a user-role message. This is the
    structural guarantee that email content cannot reach the system role.
    """

    nonce: str
    fenced_text: str
    role: str = field(default="user", init=False)
    # Per-field truncation flags, for the agent's "possible injection" heuristics
    # and for tests asserting the [truncated] marker fired.
    truncated_fields: tuple[str, ...] = ()

    @property
    def user_message(self) -> dict[str, str]:
        """The ONLY content accessor. Always role='user'. Never 'system'."""
        return {"role": self.role, "content": self.fenced_text}


# ──────────────────────────────────────────────────────────────────────────
# Pipeline stages (spec §2.3)
# ──────────────────────────────────────────────────────────────────────────


def _decode_transport(text: str) -> str:
    """Step 1 (transport decode): best-effort quoted-printable / base64 decode.

    Gmail MCP typically hands back already-decoded text, but a sender can still
    nest an encoded blob inside the visible body to smuggle instructions past a
    naive keyword filter. We attempt QP and base64 decodes and, if a decode
    yields plausible UTF-8 text, use it. We never raise — a failed decode just
    returns the original string.
    """
    if not text:
        return ""

    decoded = text

    # Quoted-printable: only attempt if it actually looks QP-encoded (=XX or a
    # soft line-break), so we don't mangle ordinary text containing '='.
    if re.search(r"=[0-9A-Fa-f]{2}", text) or "=\n" in text or "=\r\n" in text:
        try:
            qp = quopri.decodestring(text.encode("utf-8", "replace"))
            decoded = qp.decode("utf-8", "replace")
        except Exception:
            decoded = text

    # Base64: only if the whole (stripped) string is a plausible base64 token of
    # non-trivial length. Decoding arbitrary prose as base64 would be wrong, so
    # we gate hard on charset + length + padding.
    stripped = "".join(decoded.split())
    if len(stripped) >= 16 and len(stripped) % 4 == 0 and re.fullmatch(r"[A-Za-z0-9+/]+={0,2}", stripped):
        try:
            raw = base64.b64decode(stripped, validate=True)
            candidate = raw.decode("utf-8")
            # Accept only if it decodes cleanly to mostly-printable text — avoids
            # turning a coincidental base64-looking word into binary noise.
            if candidate and _mostly_printable(candidate):
                decoded = candidate
        except (binascii.Error, UnicodeDecodeError, ValueError):
            pass

    return decoded


def _mostly_printable(text: str) -> bool:
    if not text:
        return False
    printable = sum(1 for c in text if c == "\n" or c == "\t" or (ord(c) >= 0x20 and ord(c) != 0x7F))
    return printable / len(text) >= 0.85


def _normalize_and_strip(text: str) -> str:
    """Steps 2 (NFKC) + control-char/zero-width/bidi stripping (spec §2.3.1-2.3.2).

    NFKC first (collapses homoglyph / compatibility tricks), then drop C0/C1
    control characters except \n and \t, then drop zero-width and bidi-override.
    """
    if not text:
        return ""

    text = unicodedata.normalize("NFKC", text)

    out_chars: list[str] = []
    for ch in text:
        o = ord(ch)
        if ch in ("\n", "\t"):
            out_chars.append(ch)
            continue
        # C0 controls: U+0000-001F (minus \n,\t handled above). C1: U+007F-009F.
        if o < 0x20 or 0x7F <= o <= 0x9F:
            continue
        out_chars.append(ch)
    text = "".join(out_chars)

    # Zero-width + bidi-override removal (some may survive NFKC).
    text = _STRIP_CHARS_RE.sub("", text)
    return text


def _neutralize_fence_forgery(text: str) -> str:
    """Step 3: replace any literal fence-marker strings with a benign token.

    Run BEFORE the nonce'd fence is added (spec: strip first, then wrap), so the
    sender's content cannot contain a closing marker — nonce or not.
    """
    return _FENCE_FORGERY_RE.sub(_FENCE_MARKER_REPLACEMENT, text)


def _bound(text: str, limit: int) -> tuple[str, bool]:
    """Step 5: length-bound with an explicit [truncated] marker. Returns
    (text, was_truncated)."""
    if len(text) <= limit:
        return text, False
    keep = max(0, limit - len(_TRUNCATED_MARKER))
    return text[:keep] + _TRUNCATED_MARKER, True


def _clean_field(raw: Optional[str], limit: int) -> tuple[str, bool]:
    """Full per-field cleaning pipeline EXCEPT the final fence wrap.

    decode -> normalize/strip -> neutralize fence-forgery -> length-bound.
    The fence wrap is applied once, around the whole assembled block, in
    `fence_untrusted_email`.
    """
    text = raw or ""
    text = _decode_transport(text)
    text = _normalize_and_strip(text)
    text = _neutralize_fence_forgery(text)
    return _bound(text, limit)


# ──────────────────────────────────────────────────────────────────────────
# Public entry point — the choke point
# ──────────────────────────────────────────────────────────────────────────


def fence_untrusted_email(
    *,
    body: Optional[str] = None,
    subject: Optional[str] = None,
    sender_name: Optional[str] = None,
    sender_addr: Optional[str] = None,
    attachment_text: Optional[str] = None,
    attachment_name: Optional[str] = None,
    attachment_mime: Optional[str] = None,
    thread_context: Optional[str] = None,
    strip_quoted_history: bool = True,
) -> FencedEmail:
    """Sanitize and fence one inbound email's untrusted fields.

    Returns a `FencedEmail` whose `.user_message` is the ONLY way the content
    leaves — always role='user'. There is no system-role path. This is the choke
    point: all sender-controlled text for the triage agent flows through here.

    `strip_quoted_history` reuses `email_channel._strip_quotes` to drop quoted
    reply history from the body before sanitizing (the body still gets fenced
    either way — stripping just reduces noise/cost, it is not a security control).
    """
    nonce = secrets.token_hex(16)

    # Body: optionally drop quoted history first (reused helper), then clean.
    raw_body = body or ""
    if strip_quoted_history and raw_body:
        raw_body = strip_quote_history(raw_body)

    truncated: list[str] = []

    clean_body, t = _clean_field(raw_body, BODY_MAX)
    if t:
        truncated.append("body")
    clean_subject, t = _clean_field(subject, SHORT_FIELD_MAX)
    if t:
        truncated.append("subject")
    clean_name, t = _clean_field(sender_name, SHORT_FIELD_MAX)
    if t:
        truncated.append("sender_name")
    clean_addr, t = _clean_field(sender_addr, SHORT_FIELD_MAX)
    if t:
        truncated.append("sender_addr")
    clean_att, t = _clean_field(attachment_text, ATTACHMENT_MAX)
    if t:
        truncated.append("attachment_text")
    clean_att_name, _ = _clean_field(attachment_name, SHORT_FIELD_MAX)
    clean_att_mime, _ = _clean_field(attachment_mime, SHORT_FIELD_MAX)
    clean_thread, t = _clean_field(thread_context, THREAD_MAX)
    if t:
        truncated.append("thread_context")

    open_marker = _FENCE_OPEN.format(nonce=nonce)
    close_marker = _FENCE_CLOSE.format(nonce=nonce)

    block = (
        f"{open_marker}\n"
        f"SENDER_NAME: {clean_name}\n"
        f"SENDER_ADDR: {clean_addr}\n"
        f"SUBJECT: {clean_subject}\n"
        f"BODY:\n{clean_body}\n"
        f"ATTACHMENT_TEXT (file: {clean_att_name}, type: {clean_att_mime}):\n{clean_att}\n"
        f"PRIOR_THREAD:\n{clean_thread}\n"
        f"{close_marker}"
    )

    return FencedEmail(
        nonce=nonce,
        fenced_text=block,
        truncated_fields=tuple(truncated),
    )
