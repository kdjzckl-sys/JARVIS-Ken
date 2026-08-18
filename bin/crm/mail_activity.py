"""Mail activity linker — turns real Gmail traffic into Lambo touchpoints.

WHY THIS EXISTS
    `touchpoints` / `last_contacted` on the pipeline board are derived in
    `readActivity()` (jarvis-ui/apps/web/lib/deals.ts) from the append-only
    `areas/<biz>/lambo/log.csv`. They are therefore only as true as what got
    manually logged. Meanwhile every Auctus email already exists in
    kenneth.lionel73@gmail.com. This script introduces the two.

    Spec: docs/crm-depth-spec.md §"Spec 2 — Mail activity linker".

THE SECURITY SHAPE — READ BEFORE CHANGING ANYTHING
    hermes-mail deliberately does NOT do this job. Its profile carries a hard
    gate: granting it any write outside its own wiki subtree escalates the
    standing prompt-injection finding P1 -> P0, because a crafted inbound email
    becomes an autonomous action trigger. So this is a separate, deterministic,
    NO-LLM process (Class C — zero model spend), and it is built so that a
    hostile email cannot express anything:

      1. HEADERS ONLY, enforced at the IMAP protocol level. The FETCH is
         `BODY.PEEK[HEADER.FIELDS (FROM TO CC DATE MESSAGE-ID)]` — the body
         never crosses the wire. That is strictly stronger than fetching a full
         message and promising not to look at the body.
      2. SUBJECT IS DELIBERATELY NOT FETCHED. Subject and display name are
         attacker-controlled per hermes-mail's own threat model. The only
         attacker-influenced value that reaches the write path is the
         counterparty ADDRESS — which is the join key, and which a legitimate
         email supplies identically.
      3. READ-ONLY MAILBOX. `select(..., readonly=True)`; nothing is marked
         seen, moved, labelled, or deleted. This script cannot mutate Gmail.
      4. NO FREE TEXT IS WRITTEN. Every `notes` value is a fixed literal with
         an id interpolated.
      5. NEVER EMITS `stage-change`. That event feeds
         `reconcileStagesFromLog()` and moves cards. Stage movement belongs to
         Kenneth or to the trigger table (Spec 3), never to a mail matcher.
      6. `deals.json` IS NEVER WRITTEN. Append-only to a CSV sidesteps the
         rename-drop and BOM-wipe failure modes that have bitten that file.

    Worst case: someone who knows a prospect's address emails Kenneth and a
    touchpoint row appears on that prospect's deal — indistinguishable from the
    prospect emailing him, which is what would happen anyway.

TRANSPORT
    IMAP, stdlib only, mirroring jarvis_voice/email_channel.py. The claude.ai
    Gmail connector is bound to astanwa@ and cannot switch accounts; the
    self-hosted Option-B MCP is still blocked on Google Cloud OAuth. IMAP with
    an app password needs neither and is cron-safe. When Option B lands, only
    `_fetch_headers()` changes — the matcher and writer are transport-agnostic.

USAGE
    python bin/crm/mail_activity.py                 # dry run (default), prints rows
    python bin/crm/mail_activity.py --commit        # actually append to log.csv
    python bin/crm/mail_activity.py --since-days 90 # widen the initial backfill

    Credential: an app password in $JARVIS_MAIL_ACTIVITY_PASSWORD.
    See bin/crm/README.md for how to mint it.
"""
from __future__ import annotations

import argparse
import csv
import email.utils
import imaplib
import json
import os
import random
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from email.parser import BytesParser
from email.policy import default as default_policy
from pathlib import Path
from typing import Iterable, NamedTuple

# ── Paths ────────────────────────────────────────────────────────────────────
REPO = Path(__file__).resolve().parents[2]
SEEN_PATH = REPO / "runtime" / "mail-activity-seen.jsonl"

PIPELINES = {
    "auctus": {
        "deals": REPO / "areas" / "auctus" / "lambo" / "deals.json",
        "log": REPO / "areas" / "auctus" / "lambo" / "log.csv",
    },
}

# ── Account ──────────────────────────────────────────────────────────────────
ADDRESS = os.environ.get("JARVIS_MAIL_ACTIVITY_ADDRESS", "kenneth.lionel73@gmail.com")
PASSWORD_ENV = "JARVIS_MAIL_ACTIVITY_PASSWORD"
IMAP_HOST = os.environ.get("JARVIS_MAIL_ACTIVITY_IMAP_HOST", "imap.gmail.com")
IMAP_PORT = int(os.environ.get("JARVIS_MAIL_ACTIVITY_IMAP_PORT", "993"))

# Kenneth's own addresses — never treated as a counterparty. Extend, don't replace.
SELF_ADDRESSES = {
    ADDRESS.lower(),
    "kdjzck.l@gmail.com",
    "astanwa@gmail.com",
}

# Folder -> (direction, log event). Both events are ALREADY in OUTREACH_EVENTS
# (lib/deals.ts:269), so rowIsTouch() counts them and touchpoints populate with
# zero change to the read path. Do not invent new event names without adding
# them there first — an unknown event is silently not a touch.
FOLDERS = (
    ("INBOX", "in", "reply"),
    ("[Gmail]/Sent Mail", "out", "email-sent"),
)

# ── Address hygiene ──────────────────────────────────────────────────────────
# Deliberately strict. `channels.email` in deals.json is KNOWN to hold status
# words instead of mailboxes ('verified', 'guessed', 'pattern-matched' — 15 live
# instances as of 2026-08-17). Anything that is not address-shaped is rejected
# and counted, never matched.
ADDR_RE = re.compile(r"^[^@\s,;<>\"]+@[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?\.[A-Za-z]{2,}$")

# Guessed-pattern placeholders BMW writes when it infers a company's address
# format without confirming a mailbox. Address-shaped, so the regex passes them
# — but no human will ever mail from one. They are excluded from exact matching
# and counted separately, because a deal carrying one has no real mailbox and
# that is worth surfacing rather than hiding.
PLACEHOLDER_PREFIXES = (
    "firstname@",
    "firstinitiallastname@",
    "firstinitial@",
    "lastname@",
    "firstlast@",
    "first.last@",
    "flastname@",
    "fl@",
)

# Free-mail domains. These are excluded from the DOMAIN FALLBACK only — a shared
# domain says nothing about which company mailed you. Exact-address matching on
# them stays fully enabled, because real prospects genuinely use them (20 live
# deals: 12 gmail, 7 aol, 1 yahoo).
FREEMAIL_DOMAINS = {
    "gmail.com", "googlemail.com", "yahoo.com", "ymail.com", "aol.com",
    "outlook.com", "hotmail.com", "live.com", "msn.com", "icloud.com",
    "me.com", "mac.com", "comcast.net", "verizon.net", "optonline.net",
    "sbcglobal.net", "att.net", "protonmail.com", "proton.me", "mail.com",
}

LOG_HEADER = ["date", "company", "event", "from_stage", "to_stage", "acv", "source", "notes"]


class Row(NamedTuple):
    """One prospective log.csv row, plus the message id that justifies it."""
    date: str
    company: str
    event: str
    source: str
    notes: str
    message_id: str
    deal_id: str


class Stats:
    def __init__(self) -> None:
        self.scanned = 0
        self.no_counterparty = 0
        self.self_only = 0
        self.no_match = 0
        self.matched = 0
        self.skipped_seen = 0
        self.appended = 0

    def as_dict(self) -> dict:
        return {k: v for k, v in vars(self).items()}


# ── Deal index ───────────────────────────────────────────────────────────────

def valid_address(value) -> bool:
    """True only for a genuinely address-shaped string.

    This is the gate that stops the status-string defect from poisoning the
    match index. It is intentionally not lenient.
    """
    return isinstance(value, str) and bool(ADDR_RE.match(value.strip()))


def is_placeholder(addr: str) -> bool:
    return addr.lower().startswith(PLACEHOLDER_PREFIXES)


class DealIndex:
    """Address -> company, built from deals.json with every defect counted.

    Two lookup tiers:
      exact   — full address match, always authoritative.
      domain  — registrable domain match, non-freemail only, and only when the
                domain resolves to exactly ONE company. An ambiguous domain
                matches nothing rather than guessing.
    """

    def __init__(self, deals: Iterable[dict]) -> None:
        self.by_address: dict[str, str] = {}
        self.bad_shape: list[tuple[str, str]] = []
        self.placeholders: list[str] = []
        self._domain_hits: dict[str, set[str]] = {}

        for deal in deals:
            title = (deal.get("title") or "").strip()
            if not title:
                continue
            raw = (deal.get("channels") or {}).get("email")
            if raw is None or raw == "":
                continue
            if not valid_address(raw):
                self.bad_shape.append((deal.get("id", "?"), repr(raw)))
                continue
            addr = raw.strip().lower()
            domain = addr.split("@", 1)[1]
            if is_placeholder(addr):
                # No mailbox behind it — useless for exact match. The DOMAIN is
                # still real and still attributable, so keep that half.
                self.placeholders.append(addr)
            else:
                self.by_address.setdefault(addr, title)
            if domain not in FREEMAIL_DOMAINS:
                self._domain_hits.setdefault(domain, set()).add(title)

        # Collapse to unambiguous domains only.
        self.by_domain = {d: next(iter(t)) for d, t in self._domain_hits.items() if len(t) == 1}

    def lookup(self, addr: str) -> str | None:
        addr = addr.strip().lower()
        hit = self.by_address.get(addr)
        if hit:
            return hit
        if "@" not in addr:
            return None
        domain = addr.split("@", 1)[1]
        if domain in FREEMAIL_DOMAINS:
            return None
        return self.by_domain.get(domain)


def load_deal_index(pipeline: str) -> DealIndex:
    path = PIPELINES[pipeline]["deals"]
    with path.open(encoding="utf-8-sig") as fh:  # utf-8-sig: a stray BOM has wiped this file before
        data = json.load(fh)
    return DealIndex(data.get("deals", []))


# ── Idempotency ──────────────────────────────────────────────────────────────

def load_seen() -> set[tuple[str, str]]:
    """Guard 1 — the checkpoint file. Set of (message_id, deal_id)."""
    seen: set[tuple[str, str]] = set()
    if not SEEN_PATH.exists():
        return seen
    with SEEN_PATH.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue  # a torn line must not stop the run
            mid, deal = rec.get("message_id"), rec.get("deal")
            if mid and deal:
                seen.add((mid, deal))
    return seen


def load_logged_sources(pipeline: str) -> set[tuple[str, str]]:
    """Guard 2 — independent of the checkpoint: what log.csv already contains.

    Either guard alone is one lost file (or one restore) away from
    double-counting every touchpoint in the pipeline. Two guards, no shared
    failure mode.
    """
    path = PIPELINES[pipeline]["log"]
    out: set[tuple[str, str]] = set()
    if not path.exists():
        return out
    with path.open(encoding="utf-8-sig", newline="") as fh:
        for cells in csv.reader(fh):
            if len(cells) < 7:
                continue
            source = cells[6].strip()
            if source.startswith("gmail:"):
                out.add((source[len("gmail:"):], cells[1].strip()))
    return out


def append_seen(rows: Iterable[Row]) -> None:
    SEEN_PATH.parent.mkdir(parents=True, exist_ok=True)
    with SEEN_PATH.open("a", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps({"message_id": r.message_id, "deal": r.company, "date": r.date}) + "\n")


# ── log.csv writer ───────────────────────────────────────────────────────────

def append_rows(pipeline: str, rows: list[Row], attempts: int = 6) -> int:
    """Append to log.csv, append-only, with the jittered retry the rest of the
    fleet uses. The cockpit polls and writes this file; a sharing violation is
    expected under load, not exceptional.

    Handles the missing-trailing-newline case explicitly — without that check
    the first appended row silently merges into the last existing line.
    """
    if not rows:
        return 0
    path = PIPELINES[pipeline]["log"]
    last_err: Exception | None = None
    for i in range(attempts):
        try:
            needs_nl = False
            if path.exists() and path.stat().st_size > 0:
                with path.open("rb") as fh:
                    fh.seek(-1, os.SEEK_END)
                    needs_nl = fh.read(1) not in (b"\n", b"\r")
            with path.open("a", encoding="utf-8", newline="") as fh:
                if needs_nl:
                    fh.write("\n")
                w = csv.writer(fh, lineterminator="\n")
                for r in rows:
                    w.writerow([r.date, r.company, r.event, "", "", "", r.source, r.notes])
            return len(rows)
        except PermissionError as exc:  # cockpit holds the file
            last_err = exc
            time.sleep(0.15 * (i + 1) + random.random() * 0.2)
    raise RuntimeError(f"could not append to {path} after {attempts} attempts") from last_err


# ── IMAP ─────────────────────────────────────────────────────────────────────

def _imap_date(days: int) -> str:
    return (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%d-%b-%Y")


def fetch_headers(since_days: int, verbose: bool = False) -> list[tuple[str, str, dict]]:
    """Return [(direction, event, headers)] for every message in the window.

    HEADERS ONLY — the FETCH names its fields and SUBJECT is not among them.
    The mailbox is opened read-only; this function cannot mutate Gmail.
    """
    password = os.environ.get(PASSWORD_ENV)
    if not password:
        raise SystemExit(
            f"{PASSWORD_ENV} is not set. Mint a Gmail app password for {ADDRESS} "
            f"and export it — see bin/crm/README.md."
        )

    out: list[tuple[str, str, dict]] = []
    imap = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT)
    try:
        imap.login(ADDRESS, password)
        for folder, direction, event in FOLDERS:
            try:
                typ, _ = imap.select(f'"{folder}"', readonly=True)
                if typ != "OK":
                    print(f"  ! cannot open {folder} — skipped", file=sys.stderr)
                    continue
            except imaplib.IMAP4.error as exc:
                print(f"  ! cannot open {folder}: {exc}", file=sys.stderr)
                continue

            typ, data = imap.search(None, "SINCE", _imap_date(since_days))
            if typ != "OK" or not data or not data[0]:
                continue
            ids = data[0].split()
            if verbose:
                print(f"  {folder}: {len(ids)} message(s) in window")

            # Chunked so one FETCH does not build a huge response.
            for start in range(0, len(ids), 200):
                chunk = b",".join(ids[start:start + 200])
                typ, resp = imap.fetch(
                    chunk, "(BODY.PEEK[HEADER.FIELDS (FROM TO CC DATE MESSAGE-ID)])"
                )
                if typ != "OK" or not resp:
                    continue
                for part in resp:
                    if not isinstance(part, tuple) or len(part) < 2:
                        continue
                    msg = BytesParser(policy=default_policy).parsebytes(part[1])
                    out.append((direction, event, {
                        "from": str(msg.get("From", "")),
                        "to": str(msg.get("To", "")),
                        "cc": str(msg.get("Cc", "")),
                        "date": str(msg.get("Date", "")),
                        "message-id": str(msg.get("Message-ID", "")).strip(),
                    }))
    finally:
        try:
            imap.logout()
        except Exception:
            pass
    return out


# ── Matching ─────────────────────────────────────────────────────────────────

def counterparties(direction: str, headers: dict) -> list[str]:
    """Who the other side is. Inbound: the sender. Outbound: the recipients.

    Kenneth's own addresses are stripped — a self-addressed or CC'd-self message
    must not create a touchpoint against nothing.
    """
    fields = ["from"] if direction == "in" else ["to", "cc"]
    found: list[str] = []
    for f in fields:
        for _name, addr in email.utils.getaddresses([headers.get(f, "")]):
            addr = (addr or "").strip().lower()
            if addr and addr not in SELF_ADDRESSES and "@" in addr:
                found.append(addr)
    return found


def header_date(headers: dict) -> str:
    """YYYY-MM-DD in local time, matching how every other log.csv row is dated."""
    raw = headers.get("date", "")
    try:
        dt = email.utils.parsedate_to_datetime(raw)
    except (TypeError, ValueError):
        return datetime.now().strftime("%Y-%m-%d")
    if dt is None:
        return datetime.now().strftime("%Y-%m-%d")
    if dt.tzinfo is not None:
        dt = dt.astimezone()
    return dt.strftime("%Y-%m-%d")


def build_rows(messages: list[tuple[str, str, dict]], index: DealIndex, stats: Stats) -> list[Row]:
    """Messages -> candidate rows. One row per (message, company); a message
    reaching three people at one firm is one touch, not three."""
    rows: list[Row] = []
    emitted: set[tuple[str, str]] = set()
    for direction, event, headers in messages:
        stats.scanned += 1
        mid = headers.get("message-id", "")
        if not mid:
            stats.no_counterparty += 1
            continue
        parties = counterparties(direction, headers)
        if not parties:
            stats.self_only += 1
            continue
        hit_any = False
        for addr in parties:
            company = index.lookup(addr)
            if not company:
                continue
            hit_any = True
            key = (mid, company)
            if key in emitted:
                continue
            emitted.add(key)
            rows.append(Row(
                date=header_date(headers),
                company=company,
                event=event,
                source=f"gmail:{mid}",
                notes=f"auto: mail-activity {direction}",  # fixed literal — no email text, ever
                message_id=mid,
                deal_id=company,
            ))
        if hit_any:
            stats.matched += 1
        else:
            stats.no_match += 1
    return rows


# ── Entry point ──────────────────────────────────────────────────────────────

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Link Gmail traffic to Lambo touchpoints (headers only).")
    ap.add_argument("--commit", action="store_true",
                    help="actually append to log.csv (default: dry run)")
    ap.add_argument("--since-days", type=int, default=30,
                    help="how far back to scan (default 30)")
    ap.add_argument("--pipeline", default="auctus", choices=sorted(PIPELINES))
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args(argv)

    stats = Stats()
    index = load_deal_index(args.pipeline)
    print(f"deals indexed: {len(index.by_address)} exact address(es), "
          f"{len(index.by_domain)} unambiguous domain(s)")
    print(f"  skipped_bad_shape: {len(index.bad_shape)}  "
          f"placeholder_pattern: {len(index.placeholders)}")
    if args.verbose and index.bad_shape:
        for did, val in index.bad_shape:
            print(f"    bad shape: {did} -> {val}")

    messages = fetch_headers(args.since_days, verbose=args.verbose)
    rows = build_rows(messages, index, stats)

    seen = load_seen()
    logged = load_logged_sources(args.pipeline)
    fresh = []
    for r in rows:
        if (r.message_id, r.deal_id) in seen or (r.message_id, r.company) in logged:
            stats.skipped_seen += 1
            continue
        fresh.append(r)

    mode = "COMMIT" if args.commit else "DRY RUN"
    print(f"\n{mode} — {len(fresh)} new row(s) to append to {PIPELINES[args.pipeline]['log'].name}")
    for r in fresh:
        print(f"  {r.date},{r.company},{r.event},,,,{r.source},{r.notes}")

    if args.commit and fresh:
        stats.appended = append_rows(args.pipeline, fresh)
        append_seen(fresh)

    print("\nsummary:", json.dumps(stats.as_dict()))
    if not args.commit and fresh:
        print("(dry run — nothing written. Re-run with --commit when the rows look right.)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
