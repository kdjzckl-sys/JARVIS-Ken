#!/usr/bin/env python3
"""Auctus outbound send gate — the ONLY sanctioned path to an outbound send.

Fail-closed authorization layer. It does not send; it AUTHORIZES, and writes an
append-only audit record for every decision. A transport adapter may only
transmit messages this gate returned as ALLOW.

Design rules (all deliberate):
  * Fail-closed everywhere. A missing config, an unreadable suppression list, an
    unparseable record, an unknown recipient -> DENY. Never "assume fine".
  * Dry-run by default. A live authorization needs ALL of: --live, the env var
    AUCTUS_ALLOW_SEND=1, and no killswitch file. Any one missing -> dry run.
  * Provenance, not free text. A recipient must resolve to a verified lead in the
    lead store. Agents cannot authorize an address they typed themselves.
  * CAN-SPAM is enforced in code, not in a prompt. Unsubscribe mechanism and a
    physical postal address must be present in the body or the message is denied.

Usage:
  python bin/outbound/send_gate.py status
  python bin/outbound/send_gate.py check <email>
  python bin/outbound/send_gate.py suppress <email> --reason "unsubscribed"
  python bin/outbound/send_gate.py authorize --outbox <file.json> [--live]

Exit codes: 0 = ran (see report), 2 = denied-all / hard stop, 3 = bad invocation.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

# Windows consoles default to cp1252 and mangle non-ASCII in reports.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

sys.path.insert(0, str(HERE))
from human_voice import MAX_BATCH_SHARE, batch_boilerplate, check_voice  # noqa: E402

# Self-test mode lets the suite point at a fixture config. It is deliberately
# NOT a general config override: it requires its own env var AND it forces
# dry-run, so it can never become a path to authorizing a real send.
SELFTEST = os.environ.get("AUCTUS_GATE_SELFTEST") == "1"
CONFIG_PATH = (
    Path(os.environ["AUCTUS_GATE_CONFIG"])
    if SELFTEST and os.environ.get("AUCTUS_GATE_CONFIG")
    else HERE / "gate.config.json"
)
KILLSWITCH = HERE / "KILLSWITCH"
AUDIT_LOG = (
    Path(os.environ["AUCTUS_GATE_AUDIT"])
    if SELFTEST and os.environ.get("AUCTUS_GATE_AUDIT")
    else HERE / "audit.jsonl"
)
SUPPRESSION = REPO / "areas" / "auctus" / "cruise" / "suppression.txt"
LEAD_STORE = REPO / "areas" / "auctus" / "lambo" / "deals.json"
WARM_LIST = REPO / "areas" / "primerica" / "warm-list.json"
# Auctus provenance is no longer "any email-shaped string in deals.json" (ANVIL
# finding 2026-10-17: a guessed first.last@ in a deal passed the final gate). An
# address is sendable only with POSITIVE verification from one of:
ROUTING = REPO / "areas" / "auctus" / "bmw" / "outbound.json"       # dyno: lead routed to cruise, email check pass
SIDECAR = REPO / "areas" / "auctus" / "enrich" / "channels.json"    # bosch: email entry confidence == "verified"
# Run-together placeholders ("firstinitiallastname@", "firstname.last@") have no
# word boundary inside them, so the \b list alone let 6 of them into the verified
# set (TORQUE, 2026-10-19). Match the concatenated forms as substrings too.
_TEMPLATE_MARKERS = re.compile(
    r"[{}\[\]<>]|\b(?:first|last|firstname|lastname|fname|lname|name)\b"
    r"|first_?(?:initial|name)|last_?(?:initial|name)|first[._-]?last", re.I)

# Provenance is PER LANE, and the lanes read different stores.
#
#   auctus     areas/auctus/lambo/deals.json   verified business leads
#   primerica  areas/primerica/warm-list.json  people Kenneth actually knows
#
# They are never unioned. `import_warm_list.py` firewalls OUT every address in
# the deal store precisely so a Primerica message can never land on a live Auctus
# prospect -- so a single-store gate made the Primerica lane structurally
# unsendable: every recipient the importer is willing to produce is one this gate
# would have denied for "no provenance". Reading both stores here would fix that
# by undoing the firewall, which is the wrong half to give up.
LANES = ("auctus", "primerica")

# Strict on purpose: one plain address, no commas, spaces or display names. A
# looser pattern let "x@y.com,z" through, and Gmail's To field reads a comma
# as a second recipient (Ultron P2 2026-09-28).
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$")

# A body must contain an opt-out mechanism. These are the accepted signals.
UNSUB_SIGNALS = ("unsubscribe", "opt out", "opt-out", "reply stop", "reply 'stop'")

# Guessed-pattern local parts. The lead store holds enrichment PATTERNS
# ("firstname.lastname@acme.com") alongside real mailboxes; as of 2026-08-23 that
# was 69 of 245 addresses. Sending to one is a guaranteed hard bounce, and a
# batch of them puts the bounce rate an order of magnitude past cruise's own
# 3%-at-risk gate. These are denied at the gate, not left to an agent's judgment.
PLACEHOLDER_TOKENS = (
    "firstname", "lastname", "firstinitial", "first.last", "first_last",
    "fname", "lname", "yourname", "name@", "example.com", "email@",
)

# Generic role mailboxes. Deliverable, but they are gatekeeper addresses: low
# reply rate and a higher spam-complaint risk. Warned, not denied.
ROLE_LOCALPARTS = {
    "info", "contact", "sales", "admin", "office", "hello", "support",
    "enquiries", "inquiries", "team", "mail", "help",
}


class Denied(Exception):
    """A hard stop that denies the entire batch."""


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def today() -> str:
    return dt.datetime.now(dt.timezone.utc).date().isoformat()


# ---------------------------------------------------------------- loading


def load_config() -> dict:
    if not CONFIG_PATH.exists():
        raise Denied(f"config missing: {CONFIG_PATH}")
    try:
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise Denied(f"config unreadable: {exc}")

    for field in ("daily_cap", "sender_identity", "physical_address"):
        if field not in cfg:
            raise Denied(f"config missing required field: {field}")
    if not cfg.get("sender_identity"):
        raise Denied(
            "sender_identity is unset. No verified sending identity is configured, "
            "so nothing may be authorized. See bin/outbound/README.md."
        )
    if not cfg.get("physical_address"):
        raise Denied(
            "physical_address is unset. CAN-SPAM requires a valid physical postal "
            "address in every commercial email. Set it in gate.config.json."
        )
    cap = cfg["daily_cap"]
    if not isinstance(cap, int) or cap < 1:
        raise Denied(f"daily_cap must be a positive integer, got {cap!r}")
    return cfg


def load_suppression() -> set[str]:
    """Suppression list is mandatory. Missing file = cannot prove not-suppressed."""
    if not SUPPRESSION.exists():
        raise Denied(
            f"suppression list missing: {SUPPRESSION}. Cannot prove a recipient has "
            "not opted out, so the batch is denied. Create the file (may be empty)."
        )
    out: set[str] = set()
    for line in SUPPRESSION.read_text(encoding="utf-8-sig").splitlines():
        line = line.split("#", 1)[0].strip().lower()
        if line:
            out.add(line)
    return out


def load_verified_recipients(lane: str = "auctus") -> dict[str, str]:
    """Map lowercase email -> provenance label, for the named lane's store.

    Provenance check: an agent may only authorize an address that already exists
    in that lane's source of truth. A free-typed recipient is denied.
    """
    if lane not in LANES:
        raise Denied(f"unknown lane: {lane!r} (expected one of {', '.join(LANES)})")
    if lane == "primerica":
        return load_warm_recipients()
    if not LEAD_STORE.exists():
        raise Denied(f"lead store missing: {LEAD_STORE}")
    try:
        raw = json.loads(LEAD_STORE.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise Denied(f"lead store unreadable: {exc}")

    leads = raw.get("deals") if isinstance(raw, dict) else raw
    if not isinstance(leads, list):
        raise Denied("lead store has unexpected shape; expected a list of leads")

    # Positive verification only. Before 2026-10-17 this walked every string in a
    # lead (notes included, depth 6) and accepted anything email-shaped, so a
    # guessed or pattern-built address passed provenance. Now an address counts
    # only when (a) dyno routed that lead to cruise with its email check passing
    # AND the address is the lead's own channels.email field, or (b) bosch's
    # sidecar holds it with confidence "verified". Notes are never read.
    routed_email: set[str] = set()
    try:
        routing = json.loads(ROUTING.read_text(encoding="utf-8-sig")) if ROUTING.exists() else {}
        for rec in routing.get("per_lead") or []:
            if (isinstance(rec, dict) and rec.get("verified") is True
                    and "cruise" in (rec.get("channels") or [])
                    and (rec.get("checks") or {}).get("email") == "pass"):
                routed_email.add(str(rec.get("lead_id")))
    except Exception as exc:
        raise Denied(f"dyno routing record unreadable: {exc}")

    found: dict[str, str] = {}
    for lead in leads:
        if not isinstance(lead, dict):
            continue
        slug = str(lead.get("slug") or lead.get("id") or lead.get("company") or "?")
        if slug not in routed_email:
            continue
        addr = str((lead.get("channels") or {}).get("email") or "").strip().lower()
        if EMAIL_RE.match(addr) and not _TEMPLATE_MARKERS.search(addr.split("@")[0]):
            found.setdefault(addr, slug)

    try:
        side = json.loads(SIDECAR.read_text(encoding="utf-8-sig")) if SIDECAR.exists() else {}
        for lid, rec in (side.get("leads") or {}).items():
            em = ((rec or {}).get("channels") or {}).get("email") or {}
            addr = str(em.get("value") or "").strip().lower()
            if (em.get("confidence") == "verified" and EMAIL_RE.match(addr)
                    and not _TEMPLATE_MARKERS.search(addr.split("@")[0])):
                found.setdefault(addr, str(lid))
    except Exception as exc:
        raise Denied(f"enrichment sidecar unreadable: {exc}")
    return found


def load_warm_recipients() -> dict[str, str]:
    """Map lowercase email -> name, for the Primerica warm list's `contacts` bucket.

    ONLY `contacts`. The importer sorts into four mutually exclusive buckets and
    three of them are not sendable here:

      contacts       safe, has an email        -> the only bucket this returns
      linkedin_only  no email; pasted by hand  -> CLAUDE.md section 6 forbids automating it
      review         career-adjacent           -> Kenneth's call, one row at a time
      prior_contact  already touched off-system -> a second touch one reads as a tool

    A row reaches `contacts` from `review` by being MOVED, not copied. So an
    address that appears in both is a hand-edit that half-happened, and it is
    denied rather than resolved -- the whole point of the review bucket is that
    nothing crosses it by default.
    """
    if not WARM_LIST.exists():
        raise Denied(
            f"warm list missing: {WARM_LIST}. Build it first: "
            "python bin/sop/import_warm_list.py <Connections.csv> "
            "--already-contacted <sheet.csv>"
        )
    try:
        raw = json.loads(WARM_LIST.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise Denied(f"warm list unreadable: {exc}")
    if not isinstance(raw, dict):
        raise Denied("warm list has unexpected shape; expected an object with a 'contacts' list")

    contacts = raw.get("contacts")
    if not isinstance(contacts, list):
        raise Denied("warm list has no 'contacts' list")

    # Addresses that must never be sendable, whatever else they appear in.
    withheld: dict[str, str] = {}
    for bucket in ("review", "linkedin_only", "prior_contact"):
        for row in raw.get(bucket) or []:
            if isinstance(row, dict):
                addr = str(row.get("email", "")).strip().lower()
                if addr:
                    withheld[addr] = bucket

    found: dict[str, str] = {}
    for row in contacts:
        if not isinstance(row, dict):
            continue
        addr = str(row.get("email", "")).strip().lower()
        if not EMAIL_RE.match(addr):
            continue
        if str(row.get("channel", "email")).strip().lower() != "email":
            continue
        if addr in withheld:
            # Do not silently prefer the permissive bucket.
            continue
        found[addr] = str(row.get("name") or "?")
    return found


def _emails_in(node, depth: int = 0):
    """Yield every syntactically valid email found anywhere in a lead record.

    Guards against the known `channels.email` shape bug where the field holds a
    status word ("verified") rather than a mailbox — a non-matching string is
    simply not yielded.
    """
    if depth > 6:
        return
    if isinstance(node, str):
        cand = node.strip().lower()
        if EMAIL_RE.match(cand):
            yield cand
    elif isinstance(node, dict):
        for value in node.values():
            yield from _emails_in(value, depth + 1)
    elif isinstance(node, list):
        for value in node:
            yield from _emails_in(value, depth + 1)


def sent_today() -> int:
    """Count ALLOW decisions that were actually transmitted live today."""
    if not AUDIT_LOG.exists():
        return 0
    stamp = today()
    count = 0
    for line in AUDIT_LOG.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except Exception:
            # An unparseable audit line is itself a red flag; count it against the
            # cap rather than ignoring it.
            count += 1
            continue
        if rec.get("decision") == "ALLOW" and rec.get("live") and str(rec.get("ts", "")).startswith(stamp):
            count += 1
    return count


def audit(records: list[dict]) -> None:
    AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)
    with AUDIT_LOG.open("a", encoding="utf-8", newline="\n") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- checks


def live_mode(requested_live: bool) -> tuple[bool, list[str]]:
    """Three independent conditions must all hold for a live send."""
    blockers: list[str] = []
    if SELFTEST:
        blockers.append("self-test mode forces dry-run")
    if not requested_live:
        blockers.append("--live not passed")
    if os.environ.get("AUCTUS_ALLOW_SEND") != "1":
        blockers.append("AUCTUS_ALLOW_SEND != 1")
    if KILLSWITCH.exists():
        blockers.append(f"killswitch present ({KILLSWITCH.name})")
    return (not blockers), blockers


def check_message(msg: dict, idx: int, cfg: dict, suppressed: set[str],
                  verified: dict[str, str]) -> tuple[bool, list[str], list[str]]:
    """Return (allowed, reasons, warnings).

    Every failed check is reported, not just the first — a partial report invites
    fix-one-resend-loop churn against a live sending domain.
    """
    reasons: list[str] = []
    warnings: list[str] = []

    to = str(msg.get("to", "")).strip().lower()
    if not to:
        reasons.append("missing 'to'")
    elif not EMAIL_RE.match(to):
        reasons.append(f"malformed recipient: {to!r}")

    subject = str(msg.get("subject", "")).strip()
    if not subject:
        reasons.append("missing 'subject'")

    body = str(msg.get("body", ""))
    if not body.strip():
        reasons.append("missing 'body'")

    if to and to in suppressed:
        reasons.append("recipient is on the suppression list")

    if to and EMAIL_RE.match(to) and to not in verified:
        reasons.append("recipient not found in the verified lead store (no provenance)")

    if to and any(tok in to for tok in PLACEHOLDER_TOKENS):
        reasons.append(
            "recipient is a guessed enrichment PATTERN, not a real mailbox "
            "(guaranteed hard bounce — enrich to a confirmed address first)"
        )

    low = body.lower()
    if not any(sig in low for sig in UNSUB_SIGNALS):
        reasons.append("body has no opt-out mechanism (CAN-SPAM)")

    addr = str(cfg.get("physical_address", "")).strip()
    if addr and addr.lower() not in low:
        reasons.append("body does not contain the configured physical postal address (CAN-SPAM)")

    if to and "@" in to and to.split("@")[0] in ROLE_LOCALPARTS:
        warnings.append("generic role mailbox (gatekeeper) — low reply rate, higher complaint risk")

    reasons.extend(check_fact(msg.get("fact"), body))

    return (not reasons), reasons, warnings


def check_fact(fact, body: str) -> list[str]:
    """The optional "one checkable fact" line (2026-10-16, APPLY-TO-AUCTUS §2).

    A first touch MAY open with one fact about the prospect's own business. When
    it does, the message carries {"fact": {"text", "source_url", "read_on"}} and
    this refuses it unless the fact is sourced, dated, and actually the line in
    the body -- so the gate vouches for the sentence the prospect reads, not a
    different one. No `fact` key = no change: this can only add denials.
    """
    if fact is None:
        return []
    if not isinstance(fact, dict):
        return ["'fact' must be an object {text, source_url, read_on}"]
    out = []
    text = str(fact.get("text") or "").strip()
    url = str(fact.get("source_url") or "").strip()
    if not text:
        out.append("fact has no 'text'")
    elif text not in body:
        out.append("fact 'text' is not in the body verbatim (the gate vouches for the line the prospect reads)")
    if not re.match(r"^https?://[^\s/]+\.[^\s]+", url):
        out.append("fact has no http(s) 'source_url' -- an unsourced fact never goes in a first touch")
    raw = str(fact.get("read_on") or "").strip()
    try:
        if dt.date.fromisoformat(raw) > dt.date.today():
            out.append(f"fact 'read_on' {raw} is in the future")
    except ValueError:
        out.append("fact has no valid 'read_on' date (YYYY-MM-DD)")
    return out


# ---------------------------------------------------------------- commands


AUTOSEND_DIR = REPO / "runtime" / "autosend"


def recent_bodies(days: int = 30, exclude: Path | None = None) -> list[str]:
    """Bodies authorized in earlier Auctus batches, so a batch of one is still
    compared against what already went out."""
    out: list[str] = []
    if not AUTOSEND_DIR.exists():
        return out
    cutoff = dt.datetime.now().timestamp() - days * 86400
    for f in AUTOSEND_DIR.glob("*.authorized.json"):
        if f.stat().st_mtime < cutoff or (exclude and f.resolve() == Path(exclude).resolve()):
            continue
        try:
            out += [str(m.get("body", "")) for m in json.loads(f.read_text(encoding="utf-8")).get("messages", [])]
        except Exception:
            continue
    return out


def cmd_authorize(args) -> int:
    lane = getattr(args, "lane", "auctus")
    cfg = load_config()
    suppressed = load_suppression()
    verified = load_verified_recipients(lane)

    outbox_path = Path(args.outbox)
    if not outbox_path.is_absolute():
        outbox_path = REPO / outbox_path
    if not outbox_path.exists():
        raise Denied(f"outbox not found: {outbox_path}")
    try:
        outbox = json.loads(outbox_path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise Denied(f"outbox unreadable: {exc}")

    messages = outbox.get("messages")
    if not isinstance(messages, list) or not messages:
        raise Denied("outbox has no 'messages' list")

    batch_id = str(outbox.get("batch_id") or outbox_path.stem)
    is_live, blockers = live_mode(args.live)

    cap = cfg["daily_cap"]
    already = sent_today()
    remaining = max(0, cap - already)

    records: list[dict] = []
    allowed: list[dict] = []
    denied: list[tuple[int, list[str]]] = []
    warned: list[tuple[int, list[str]]] = []

    # The human-voice rule (Kenneth 2026-09-28, decisions/2026-09-28-auctus-email-auto-send.md):
    # auto-send is allowed, reading like AI is not. Auctus lane only; the
    # Primerica lane sends compliance-cleared templates by design.
    voice_on = lane == "auctus"
    addr = str(cfg.get("physical_address") or "")
    shares = (batch_boilerplate([str(m.get("body", "")) if isinstance(m, dict) else ""
                                 for m in messages], addr, history=recent_bodies())
              if voice_on else [0.0] * len(messages))

    for idx, msg in enumerate(messages):
        if not isinstance(msg, dict):
            ok, reasons, warnings = False, ["message is not an object"], []
        else:
            ok, reasons, warnings = check_message(msg, idx, cfg, suppressed, verified)
            if voice_on:
                voice = check_voice(str(msg.get("subject", "")), str(msg.get("body", "")), addr)
                if shares[idx] > MAX_BATCH_SHARE:
                    voice.append(f"{shares[idx]:.0%} of this message is shared with others in "
                                 f"the batch (max {MAX_BATCH_SHARE:.0%}): reads as a template")
                if voice:
                    ok = False
                    reasons = reasons + [f"reads like AI: {v}" for v in voice]

        if ok and is_live and len(allowed) >= remaining:
            ok = False
            reasons = [f"daily cap reached ({already} sent today, cap {cap})"]

        rec = {
            "ts": now_iso(),
            "batch": batch_id,
            "index": idx,
            "to": (msg.get("to") if isinstance(msg, dict) else None),
            "lead": (msg.get("lead_slug") if isinstance(msg, dict) else None),
            # The audit log is shared across lanes, and so is the daily cap it
            # feeds. Without this field a later read cannot tell which list a row
            # came from.
            "lane": lane,
            "decision": "ALLOW" if ok else "DENY",
            "live": bool(is_live and ok),
            "reasons": reasons,
            "warnings": warnings,
            "gate_version": 1,
        }
        records.append(rec)
        if ok:
            allowed.append(msg)
            if warnings:
                warned.append((idx, warnings))
        else:
            denied.append((idx, reasons))

    audit(records)

    print(f"batch        : {batch_id}")
    print(f"lane         : {lane}  (provenance: {'warm-list.json contacts[]' if lane == 'primerica' else 'deals.json'}, {len(verified)} addresses)")
    print(f"messages     : {len(messages)}")
    print(f"mode         : {'LIVE' if is_live else 'DRY RUN'}")
    if not is_live:
        for b in blockers:
            print(f"  dry-run because: {b}")
    print(f"daily cap    : {already}/{cap} used today, {remaining} remaining")
    print(f"authorized   : {len(allowed)}")
    print(f"denied       : {len(denied)}")
    for idx, reasons in denied:
        to = messages[idx].get("to", "?") if isinstance(messages[idx], dict) else "?"
        print(f"  [{idx}] {to}")
        for r in reasons:
            print(f"        - {r}")
    if warned:
        print(f"warnings     : {len(warned)} (authorized, but read these)")
        for idx, warns in warned:
            to = messages[idx].get("to", "?") if isinstance(messages[idx], dict) else "?"
            print(f"  [{idx}] {to}")
            for w in warns:
                print(f"        ! {w}")
    print(f"audit        : {AUDIT_LOG}")

    if is_live and allowed:
        out = outbox_path.with_suffix(".authorized.json")
        out.write_text(
            json.dumps({"batch_id": batch_id, "authorized_at": now_iso(),
                        "messages": allowed}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"authorized set written: {out}")
    elif not is_live:
        print("nothing transmitted — dry run produced no authorized set.")

    return 0 if allowed or not messages else 2


def cmd_status(args) -> int:
    print(f"repo         : {REPO}")
    print(f"killswitch   : {'PRESENT (all sends blocked)' if KILLSWITCH.exists() else 'absent'}")
    print(f"AUCTUS_ALLOW_SEND : {os.environ.get('AUCTUS_ALLOW_SEND') or '(unset)'}")
    try:
        cfg = load_config()
        print(f"sender       : {cfg['sender_identity']}")
        print(f"daily cap    : {sent_today()}/{cfg['daily_cap']} used today")
    except Denied as exc:
        print(f"config       : DENY — {exc}")
    try:
        print(f"suppression  : {len(load_suppression())} addresses")
    except Denied as exc:
        print(f"suppression  : DENY — {exc}")
    for lane in LANES:
        try:
            print(f"provenance/{lane:<9}: {len(load_verified_recipients(lane))} addresses")
        except Denied as exc:
            print(f"provenance/{lane:<9}: DENY — {exc}")
    print(f"audit log    : {AUDIT_LOG} ({'exists' if AUDIT_LOG.exists() else 'not yet created'})")
    return 0


def cmd_check(args) -> int:
    lane = getattr(args, "lane", "auctus")
    addr = args.email.strip().lower()
    suppressed = load_suppression()
    verified = load_verified_recipients(lane)
    print(f"address    : {addr}")
    print(f"lane       : {lane}")
    print(f"well-formed: {bool(EMAIL_RE.match(addr))}")
    print(f"suppressed : {addr in suppressed}")
    slug = verified.get(addr)
    store = "warm-list contacts[]" if lane == "primerica" else "lead store"
    print(f"provenance : {slug if slug else f'NOT FOUND in {store} (would be denied)'}")
    return 0


def cmd_suppress(args) -> int:
    addr = args.email.strip().lower()
    if not EMAIL_RE.match(addr):
        print(f"refusing to suppress a malformed address: {addr!r}", file=sys.stderr)
        return 3
    SUPPRESSION.parent.mkdir(parents=True, exist_ok=True)
    existing = load_suppression() if SUPPRESSION.exists() else set()
    if addr in existing:
        print(f"already suppressed: {addr}")
        return 0
    with SUPPRESSION.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(f"{addr}  # {today()} {args.reason}\n")
    audit([{ "ts": now_iso(), "decision": "SUPPRESS", "to": addr,
             "reasons": [args.reason], "live": False, "gate_version": 1 }])
    print(f"suppressed: {addr}")
    return 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Auctus outbound send gate (fail-closed).")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("authorize", help="authorize an outbox batch")
    p.add_argument("--outbox", required=True)
    p.add_argument("--lane", choices=LANES, default="auctus",
                   help="which store proves provenance for these recipients "
                        "(auctus=deals.json, primerica=warm-list.json contacts[])")
    p.add_argument("--live", action="store_true",
                   help="request live mode (still requires AUCTUS_ALLOW_SEND=1 and no killswitch)")
    p.set_defaults(fn=cmd_authorize)

    p = sub.add_parser("status", help="show gate state")
    p.set_defaults(fn=cmd_status)

    p = sub.add_parser("check", help="check one address")
    p.add_argument("email")
    p.add_argument("--lane", choices=LANES, default="auctus")
    p.set_defaults(fn=cmd_check)

    p = sub.add_parser("suppress", help="add an address to the suppression list")
    p.add_argument("email")
    p.add_argument("--reason", default="manual")
    p.set_defaults(fn=cmd_suppress)

    args = ap.parse_args(argv)
    try:
        return args.fn(args)
    except Denied as exc:
        print(f"DENIED: {exc}", file=sys.stderr)
        audit([{ "ts": now_iso(), "decision": "DENY_ALL", "reasons": [str(exc)],
                 "live": False, "gate_version": 1 }])
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
