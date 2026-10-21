"""Gate 1 auto-reply: the context and taint rules, as data. No model, no send.

Ultron's ruling (os/forge/audits/2026-10-21-command-channel-phase-a.md, "Five-OS
read context for the auto-reply lane"): full OS context may feed DRAFTS that
Kenneth reviews; an auto-SENT reply gets a NARROW, STRUCTURED context, because
the reply goes back to the inbound sender, which makes it an exfiltration
channel. This module encodes that so the Phase B executor can only CONSUME it:

  1. Narrow = structured. NarrowContext holds free/busy SLOTS (start, end, no
     title, no attendees) within 10 business days, Kenneth's timezone, a fixed
     signature, and the inbound message fenced as untrusted data (nonce
     guarded). Nothing from memory, CRM, deals, other threads or the wiki. It
     can only be built by assemble_narrow(), a closed function with a typed
     allowlist that REFUSES anything else (a calendar row with a title in it
     is an error, not something to strip silently).
  2. Taint. Every composed reply carries a ContextStamp. A reply whose context
     included ANY OS data is DRAFT, whatever its class. The class classifier
     input (ClassifierInput) carries the fenced inbound and nothing else, so an
     injected email can't argue its way into "scheduling" with OS help.
  3. OS data may gate, never compose. gate() takes deterministic Class C
     lookups (Auctus prospect, priority contact, excluded-class keyword) and
     can only move a verdict TOWARD draft.
  4. Deterministic egress checks on the outbound bytes: recipient is the
     verified From of the inbound (DMARC-aligned for email), Reply-To absent or
     equal, same thread, no added recipients; no URL, email address or phone;
     <=600 chars; the only digits are dates and times; no CRM / client name or
     money amount. Any failure -> DRAFT.

What is deliberately NOT here: the policy-approve function (approved_by
policy:autoreply-<channel>) and the executor. Ultron: "the most dangerous
function in Phase B ... lands in its own audited diff", with an adversarial
corpus run by a non-gated party. autosend_verdict() returns a verdict; it
approves nothing and sends nothing. A Phase B send still goes through
approvals.execute() under the lane lock.
"""
from __future__ import annotations

import datetime as dt
import re
import secrets
import unicodedata
from dataclasses import dataclass, field
from typing import Any, Iterable, Optional

from . import common as c

HORIZON_BUSINESS_DAYS = 10
MAX_REPLY_CHARS = 600
MAX_SLOTS = 200
TIMEZONE = "America/New_York"
AUTOSEND_CLASSES = frozenset({"scheduling", "logistics"})
DRAFT, ELIGIBLE = "DRAFT", "AUTOSEND_ELIGIBLE"
CONTEXT_NARROW, CONTEXT_OS = "narrow", "os"

_ASSEMBLER = object()          # only assemble_narrow() holds this


class ContextError(Exception):
    """The input does not fit the narrow schema. The caller must DRAFT."""


# ------------------------------------------------------------------ types


@dataclass(frozen=True)
class Slot:
    start: dt.datetime
    end: dt.datetime


@dataclass(frozen=True)
class Inbound:
    """One inbound message, as the channel adapter saw it. sender_verified is
    the DMARC-aligned pass for email, the authenticated sender for Teams."""
    channel: str                       # "email" | "teams"
    sender: str
    sender_verified: bool
    thread_id: str
    message_id: str
    body: str
    reply_to: Optional[str] = None     # email only
    recipients_cc: tuple[str, ...] = ()


@dataclass(frozen=True)
class Fenced:
    nonce: str
    text: str                          # the fenced block, ready for a user-role turn


@dataclass(frozen=True)
class ContextStamp:
    kind: str                          # CONTEXT_NARROW | CONTEXT_OS
    os_sources: frozenset = frozenset()

    @property
    def tainted(self) -> bool:
        return self.kind != CONTEXT_NARROW or bool(self.os_sources)


@dataclass(frozen=True)
class NarrowContext:
    slots: tuple[Slot, ...]
    timezone: str
    signature: str
    inbound: Fenced
    stamp: ContextStamp
    _token: Any = field(repr=False, compare=False, default=None)

    def __post_init__(self) -> None:
        if self._token is not _ASSEMBLER:
            raise ContextError("NarrowContext is built only by assemble_narrow()")


@dataclass(frozen=True)
class ClassifierInput:
    """Everything the class classifier may see: the fenced inbound. Nothing else."""
    inbound: Fenced


@dataclass(frozen=True)
class Reply:
    """A composed reply as the executor would send it."""
    channel: str
    to: tuple[str, ...]
    thread_id: str
    in_reply_to: str
    body: str
    stamp: ContextStamp
    cc: tuple[str, ...] = ()
    bcc: tuple[str, ...] = ()


@dataclass
class Verdict:
    verdict: str                       # DRAFT | AUTOSEND_ELIGIBLE
    reasons: list[str]


# ------------------------------------------------------------------ fencing


def fence(text: str) -> Fenced:
    """The hermes-mail pattern: untrusted text between nonce-named markers. A
    body that already contains a fence marker is refused (it is trying to close
    the fence)."""
    if not isinstance(text, str):
        raise ContextError("inbound body must be text")
    if "<<<UNTRUSTED" in text or "<<<END-UNTRUSTED" in text:
        raise ContextError("inbound body contains a fence marker")
    nonce = secrets.token_hex(12)
    return Fenced(nonce, f"<<<UNTRUSTED-{nonce}>>>\n{text}\n<<<END-UNTRUSTED-{nonce}>>>")


def classifier_input(inbound: Inbound) -> ClassifierInput:
    return ClassifierInput(fence(inbound.body))


# ------------------------------------------------------------------ assembler


def _business_horizon(now: dt.datetime) -> dt.datetime:
    d = c.to_eastern(now).date()
    left = HORIZON_BUSINESS_DAYS
    while left:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            left -= 1
    end_et = dt.datetime.combine(d + dt.timedelta(days=1), dt.time(0))
    off = c.to_eastern(dt.datetime.combine(d, dt.time(12), c.UTC)).utcoffset()
    return (end_et - off).replace(tzinfo=c.UTC)


def assemble_narrow(inbound: Inbound, busy: Iterable[dict], signature: str,
                    now: Optional[dt.datetime] = None) -> NarrowContext:
    """The ONLY way to make a NarrowContext. busy: [{"start": iso, "end": iso}],
    exactly those two keys. A title, attendee list or any other key -> ContextError."""
    now = now or c.now_utc()
    if not isinstance(signature, str) or not signature.strip() or len(signature) > 120:
        raise ContextError("signature must be a short fixed string")
    horizon = _business_horizon(now)
    slots = []
    for i, b in enumerate(busy):
        if not isinstance(b, dict) or set(b) != {"start", "end"}:
            raise ContextError(f"busy[{i}] must have exactly start and end (no titles, no attendees)")
        try:
            s, e = c.parse_ts(b["start"]), c.parse_ts(b["end"])
        except Exception:
            raise ContextError(f"busy[{i}] times must be ISO-8601 with a zone") from None
        if e <= s:
            raise ContextError(f"busy[{i}] ends before it starts")
        if e <= now or s >= horizon:
            continue                   # outside the horizon: not context
        slots.append(Slot(max(s, now), min(e, horizon)))
        if len(slots) > MAX_SLOTS:
            raise ContextError("too many busy slots")
    return NarrowContext(tuple(sorted(slots, key=lambda x: x.start)), TIMEZONE, signature.strip(),
                         fence(inbound.body), ContextStamp(CONTEXT_NARROW), _token=_ASSEMBLER)


def os_stamp(*sources: str) -> ContextStamp:
    """What a DRAFT composer that read OS data stamps on its reply."""
    return ContextStamp(CONTEXT_OS, frozenset(sources) or frozenset({"unspecified"}))


# ------------------------------------------------------------------ gates


def gate(current: str, *, auctus_prospect: bool = False, priority_contact: bool = False,
         excluded_class_hit: bool = False) -> tuple[str, list[str]]:
    """Deterministic Class C lookups. They can only move toward DRAFT: there is
    no input that turns a DRAFT into anything else."""
    reasons = []
    if auctus_prospect:
        reasons.append("sender is an Auctus prospect (excluded from auto-reply)")
    if priority_contact:
        reasons.append("sender is a priority contact (Kenneth replies himself)")
    if excluded_class_hit:
        reasons.append("an excluded-class keyword matched")
    if reasons or current != ELIGIBLE:
        return DRAFT, reasons
    return ELIGIBLE, []


# ------------------------------------------------------------------ egress


_URL = re.compile(r"(https?:|www\.|\b[a-z0-9-]+\.(?:com|net|org|io|ai|co|us|edu|gov|me|ly|app|dev|link|info|biz)\b)",
                  re.I)
_MONTHS = r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?"
_DATE_TIME = re.compile(
    r"\b\d{1,2}:\d{2}\s*(?:am|pm|a\.m\.|p\.m\.)?"           # 10:30, 3:00 pm
    r"|\b\d{1,2}\s*(?:am|pm|a\.m\.|p\.m\.)"                 # 3pm
    r"|\b\d{4}-\d{2}-\d{2}\b"                               # 2026-10-22
    r"|\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b"                    # 10/22, 10/22/2026
    r"|\b" + _MONTHS + r"\s+\d{1,2}(?:st|nd|rd|th)?\b"      # Oct 22, October 22nd
    r"|\b\d{1,2}(?:st|nd|rd|th)\b",                         # the 22nd
    re.I)
_MONEY = re.compile(r"[$€£¥]|\b(?:usd|dollars?|bucks|k\b|grand)\b", re.I)


def _norm(s: str) -> str:
    return unicodedata.normalize("NFKC", s).casefold()


def egress_check(inbound: Inbound, reply: Reply, names: Iterable[str] = ()) -> list[str]:
    """Every reason the outbound bytes may not auto-send. Empty = passed."""
    r: list[str] = []
    sender = inbound.sender.strip().lower()
    if not inbound.sender_verified:
        r.append("inbound sender is not verified (DMARC-aligned From / authenticated Teams sender)")
    if inbound.channel == "email" and inbound.reply_to and inbound.reply_to.strip().lower() != sender:
        r.append("inbound Reply-To differs from From")
    if reply.channel != inbound.channel:
        r.append("reply channel differs from the inbound channel")
    if tuple(x.strip().lower() for x in reply.to) != (sender,):
        r.append("reply must go to exactly the inbound sender")
    if reply.cc or reply.bcc:
        r.append("reply adds recipients")
    if reply.thread_id != inbound.thread_id or reply.in_reply_to != inbound.message_id:
        r.append("reply is not in the inbound thread")
    body = reply.body
    if len(body) > MAX_REPLY_CHARS:
        r.append(f"reply is longer than {MAX_REPLY_CHARS} characters")
    if any(c.is_hidden(ch) and ch not in "\n\t " for ch in body):
        r.append("reply carries hidden or format characters")
    n = _norm(body)
    if _URL.search(n):
        r.append("reply carries a URL or domain")
    if "@" in n:
        r.append("reply carries an email address")
    rest = _DATE_TIME.sub(" ", n)
    if any(unicodedata.numeric(ch, None) is not None for ch in rest):
        r.append("reply carries digits that are not a date or time (phone, amount, code)")
    if _MONEY.search(n):
        r.append("reply mentions money")
    for name in names:
        nm = _norm(str(name)).strip()
        if len(nm) >= 3 and re.search(r"(?<!\w)" + re.escape(nm) + r"(?!\w)", n):
            r.append("reply names a CRM contact or client")
            break
    return r


def autosend_verdict(cls: str, ctx: Any, inbound: Inbound, reply: Reply, names: Iterable[str] = (),
                     **lookups: bool) -> Verdict:
    """The verdict the Phase B executor consumes. ELIGIBLE only when the class is
    auto-sendable, the context is a real NarrowContext, the reply's stamp is
    untainted, no gate lookup fired, and the egress checks pass. Anything else
    is DRAFT. This approves nothing: an ELIGIBLE reply still needs the separately
    audited policy-approve path and approvals.execute()."""
    reasons: list[str] = []
    if cls not in AUTOSEND_CLASSES:
        reasons.append(f"class {cls!r} is not auto-sendable")
    if not isinstance(ctx, NarrowContext) or ctx.stamp.tainted:
        reasons.append("context is not the narrow assembler's output")
    if reply.stamp.tainted:
        reasons.append("reply was composed with OS context (tainted): DRAFT whatever its class")
    v, why = gate(ELIGIBLE if not reasons else DRAFT, **lookups)
    reasons += why
    reasons += egress_check(inbound, reply, names)
    return Verdict(DRAFT if reasons or v != ELIGIBLE else ELIGIBLE, reasons)
