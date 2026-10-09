#!/usr/bin/env python3
"""Which mailbox a first touch goes out of -- the pure logic, so it can be tested.

Two mailboxes can hold S&T drafts:

    gmail    kenneth.lionel73@gmail.com        every lane that drafts email
    outlook  kenneth.lionel@student.shu.edu    S&T ONLY (UPN lionelke@shu.edu)

The CDP code that actually touches a browser lives in bin/network/mailbox_cdp.py
and runs only against a logged-in Chrome. Everything that DECIDES -- which lane
may use which mailbox, when Gmail has failed hard enough to fail over, how two
mailboxes' Sent folders merge into one send ledger -- lives here, with no
network and no browser, because a decision that cannot be tested is a guess.

THREE RULES THIS FILE EXISTS TO HOLD

  1. The SHU mailbox is S&T-only. A university account never carries Auctus
     mail. `assert_lane` fails CLOSED: an unknown lane is refused, not allowed.
  2. One contact, one first touch, whichever mailbox it came out of. The ledger
     is keyed on the contact slug, never on the address, so a banker cannot get
     a first touch from both addresses and count as two sends.
  3. Failover only on a TRANSPORT fault (CDP down, wrong account signed in,
     the compose breaking). A "not present in Drafts after run" receipt is the
     drafter's known false negative (Gmail's list lags the save); failing those
     over would put the same draft in both mailboxes. They retry in Gmail.
  4. A sending-limit / abuse error HALTS; it never fails over. (2026-10-05:
     ~60 S&T mails scheduled in one day, mostly to guessed addresses, tripped
     Google's abuse throttle.) That error means the content or the addresses
     were flagged. Moving the same batch to the SHU account moves the flag onto
     a university mailbox that recruiters and career services write to, and
     Exchange Online restricts outbound-spam senders. So both mailboxes stop.
  5. Outlook takes VERIFIED addresses only -- never an `email_pattern` guess --
     and each mailbox is capped at DAILY_CAP drafts a day.

Nothing here sends. Nothing anywhere in this lane sends.
"""
from __future__ import annotations

import datetime as dt
import re

MAILBOXES = {
    "gmail": {
        "address": "kenneth.lionel73@gmail.com",
        "aliases": (),
        "lanes": ("s-and-t", "*"),
        "profile": "kenneth-lionel73",
        "port": 9222,
    },
    "outlook": {
        "address": "kenneth.lionel@student.shu.edu",
        "aliases": ("lionelke@shu.edu",),
        # S&T only. Not "*". Adding a lane here is a decision for Kenneth,
        # not an edit -- see the routed brief of 2026-10-05.
        "lanes": ("s-and-t",),
        "profile": "shu",
        "port": 9223,
        "verified_only": True,
    },
}

# Drafts per mailbox per day. Kenneth sends by hand, so a draft is the closest
# thing to a send this lane controls: 20 drafts cannot become a 60-send day.
DAILY_CAP = 20

LANE_ST = "s-and-t"


class LaneRefused(Exception):
    """A lane tried to use a mailbox it may not use."""


def addresses(mailbox: str) -> set[str]:
    m = MAILBOXES[mailbox]
    return {m["address"].lower(), *(a.lower() for a in m["aliases"])}


def all_mine() -> dict[str, str]:
    """lowercased own address -> mailbox name, across both mailboxes."""
    return {a: name for name in MAILBOXES for a in addresses(name)}


def assert_lane(mailbox: str, lane: str) -> None:
    """Fail closed. Unknown mailbox, unknown lane, or a lane not on the list."""
    if mailbox not in MAILBOXES:
        raise LaneRefused(f"unknown mailbox {mailbox!r}")
    allowed = MAILBOXES[mailbox]["lanes"]
    if not lane:
        raise LaneRefused(f"{mailbox}: no lane given -- refusing")
    if lane in allowed or "*" in allowed:
        return
    raise LaneRefused(f"{mailbox} is {'/'.join(a for a in allowed if a != '*')}-only; "
                      f"lane {lane!r} refused")


def assert_queue_lane(mailbox: str, items, lane_of) -> None:
    """Every item in a batch must belong to an allowed lane, or the batch is refused.

    `lane_of(id)` returns the contact's `network:` value ('' if no file). One
    stray Auctus contact refuses the WHOLE batch rather than being dropped
    quietly: a mixed queue means something upstream is wrong.
    """
    bad = []
    for it in items:
        lane = lane_of(it["id"]) or ""
        try:
            assert_lane(mailbox, lane)
        except LaneRefused:
            bad.append(f"{it['id']} ({lane or 'no contact file'})")
    if bad:
        raise LaneRefused(f"{mailbox}: batch refused, not S&T: {', '.join(bad)}")


# ------------------------------------------------------------------ failover

# Phrases Gmail shows when the account cannot send. Drafting still works under
# a send limit, but a draft Kenneth cannot send from that mailbox today is a
# draft in the wrong mailbox, so the batch moves.
LIMIT_PATTERNS = re.compile(
    r"reached a limit for sending|sending limit|you have reached a limit|"
    r"temporarily (?:blocked|suspended) from sending|account (?:has been )?(?:suspended|disabled)",
    re.I)

# Per-message receipts that are real failures (the compose broke) versus the
# reconcile false negative, which is retried in Gmail and never failed over.
HARD_RECEIPT = ("discarded-short-body", "no-send", "no-close")
SOFT_REASON = "not present in Drafts folder"


OK, FAILOVER, HALT = "ok", "failover", "halt"


def preflight(probe: dict | None) -> tuple[str, str]:
    """(action, reason) from a Gmail probe.

    probe = {"cdp": bool, "title": str, "text": str} from mailbox_cdp.probe.
    Limit is checked FIRST: a throttled account that is also mid-login must
    halt, not fail over on the login fault.
    """
    if probe:
        recent = probe.get("recent_limit")
        if recent is None:
            # No dated read: fail closed on any limit text anywhere in the inbox.
            hay = (probe.get("text") or "") + " " + (probe.get("title") or "")
        else:
            # Dated read worked. Inbox notices older than 24 h are history, not a
            # live limit (2026-10-08, Kenneth). The title still counts.
            if recent:
                return HALT, (f"gmail-sending-limit: {recent} limit notice(s) in the last 24h; "
                              "halt both mailboxes, do not fail over")
            hay = probe.get("title") or ""
        if LIMIT_PATTERNS.search(hay):
            return HALT, "gmail-sending-limit: halt both mailboxes, do not fail over"
    if not probe or not probe.get("cdp"):
        return FAILOVER, "gmail-cdp-unreachable"
    title = (probe.get("title") or "").lower()
    if MAILBOXES["gmail"]["address"] not in title:
        return FAILOVER, f"gmail-wrong-account ({probe.get('title') or 'no title'})"
    return OK, ""


def is_limit(text: str) -> bool:
    return bool(LIMIT_PATTERNS.search(text or ""))


def message_failures(receipt_rows: list[dict], ids: list[str], rc: int) -> dict[str, str]:
    """Per-message failover reasons after a Gmail run. {id: reason}.

    LAST receipt row per id wins (same rule as the drafter's own resume). An id
    the drafter never wrote a row for, on a run that exited non-zero with no
    landed draft at all, is a whole-run failure.
    """
    last: dict[str, dict] = {}
    for r in receipt_rows:
        if r.get("id") in ids:
            last[r["id"]] = r
    landed = [i for i in ids if last.get(i, {}).get("ok")]
    out: dict[str, str] = {}
    for i in ids:
        r = last.get(i)
        if r is None:
            if rc != 0 and not landed:
                out[i] = f"gmail-drafter-failed rc={rc}"
            continue
        if r.get("ok"):
            continue
        reason = str(r.get("reason") or "")
        if SOFT_REASON in reason:
            continue                       # retry in Gmail, never fail over
        if is_limit(str(r.get("error") or "") + " " + reason):
            continue                       # a limit halts; it never fails over
        if r.get("error"):
            out[i] = "gmail-cdp-error: " + str(r["error"])[:120]
        elif r.get("save") in HARD_RECEIPT:
            out[i] = "gmail-compose-" + str(r["save"])
        elif reason:
            out[i] = "gmail-" + reason[:120]
    return out


def run_hit_limit(receipt_rows: list[dict], output: str = "") -> bool:
    """Did a Gmail run surface a sending limit anywhere? Then nothing fails over."""
    blob = output + " " + " ".join(str(r.get("error") or "") + " " + str(r.get("reason") or "")
                                   for r in receipt_rows)
    return is_limit(blob)


def verified_only(items: list[dict]) -> tuple[list, list]:
    """Outlook rule: a guessed address never leaves the SHU account."""
    keep = [e for e in items if e.get("email_status") == "verified"]
    drop = [e["id"] for e in items if e.get("email_status") != "verified"]
    return keep, drop


def drafted_today(receipt_rows: list[dict], today: str) -> int:
    """Distinct ids whose ok receipt is stamped today (one mailbox's receipt)."""
    return len({r["id"] for r in receipt_rows
                if r.get("ok") and str(r.get("ts", "")).startswith(today) and "id" in r
                and r.get("reason") not in ("already present in Drafts folder", ELSEWHERE_REASON)})


def cap_remaining(receipt_rows: list[dict], today: str, cap: int = DAILY_CAP) -> int:
    return max(0, cap - drafted_today(receipt_rows, today))


def failover_row(cid: str, reason: str, frm: str = "gmail", to: str = "outlook") -> dict:
    return {"at": dt.datetime.now().isoformat(timespec="seconds"), "id": cid,
            "from": frm, "to": to, "reason": reason}


def landed_ids(receipt_rows: list[dict], mailbox: str | None = None) -> set[str]:
    """Ids whose LAST receipt row is ok. With `mailbox`, only rows drafted there
    count (a row without a `mailbox` field is the Gmail drafter's own)."""
    last: dict[str, bool] = {}
    for r in receipt_rows:
        if "id" not in r:
            continue
        if mailbox and r.get("mailbox", "gmail") != mailbox:
            continue
        last[r["id"]] = bool(r.get("ok"))
    return {i for i, ok in last.items() if ok}


ELSEWHERE_REASON = "drafted in SHU Outlook -- never re-draft in Gmail"


def skip_rows_for_gmail(outlook_landed: set[str], gmail_rows: list[dict], ts: str) -> list[dict]:
    """Rows to append to the GMAIL receipt so its drafter skips ids already in
    Outlook. The drafter resumes on `ok`, so ok=True is what makes it skip; the
    `mailbox: outlook` field is what keeps anything from counting it as a Gmail
    draft (stamping, the daily cap, landed_ids(..., 'gmail'))."""
    have = landed_ids(gmail_rows)
    return [{"id": i, "ok": True, "mailbox": "outlook", "reason": ELSEWHERE_REASON, "ts": ts}
            for i in sorted(outlook_landed - have)]


def exclude_drafted_elsewhere(items: list[dict], other_landed: set[str]) -> tuple[list, list]:
    """Never draft a first touch into mailbox B when mailbox A already holds it."""
    keep = [e for e in items if e["id"] not in other_landed]
    skip = [e["id"] for e in items if e["id"] in other_landed]
    return keep, skip


# ------------------------------------------------------------------ one ledger

def new_hit(addr: str | None = None) -> dict:
    return {"addresses": {addr} if addr else set(), "sent": [], "replies": [], "bounces": []}


def merge_hits(*per_mailbox: dict[str, dict]) -> dict[str, dict]:
    """Merge mail_sync hits from several mailboxes, keyed on the contact SLUG.

    Each sent row must already carry `mailbox`. The result has one entry per
    contact; its earliest send is the first touch whichever mailbox it left.
    """
    out: dict[str, dict] = {}
    for hits in per_mailbox:
        for cid, c in hits.items():
            m = out.setdefault(cid, new_hit())
            m["addresses"] |= set(c.get("addresses") or ())
            for k in ("sent", "replies", "bounces"):
                m[k] += list(c.get(k) or [])
    return out


def first_touch(c: dict) -> dict | None:
    sends = sorted((s for s in c.get("sent", []) if s.get("date")),
                   key=lambda s: (s["date"], s.get("mailbox", "")))
    return sends[0] if sends else None


def double_first_touch(c: dict) -> list[str]:
    """Mailboxes that each sent this contact a NEW-thread message. >1 is the
    failure rule 2 exists to prevent; mail_sync reports it loudly."""
    threads: dict[str, set] = {}
    for s in c.get("sent", []):
        threads.setdefault(s.get("mailbox", "gmail"), set()).add(s.get("th"))
    return sorted(threads) if len(threads) > 1 else []


# ------------------------------------------------------------------ outlook export

def _day(s: str) -> str:
    return (s or "")[:10] if re.match(r"\d{4}-\d{2}-\d{2}", s or "") else ""


def outlook_threads(export: dict) -> list[dict]:
    """Turn an Outlook export (M365 connector rows) into mail_sync thread dicts.

    Export shape (written by an OUTCRY session, read-only connector, Mail.Read):
        {"mailbox": "outlook", "exported_at": ..., "messages": [
            {"id", "conversation"?, "subject", "sender", "recipients": [...],
             "sentDateTime" | "receivedDateTime", "body"? , "summary"?}]}

    One thread per message: the connector has no thread view, and mail_sync only
    needs (from, to, date, subject) per message. `body` is passed only when the
    export holds the full body; the 255-char summary is NOT a body and is never
    frozen as one.
    """
    out = []
    for m in export.get("messages", []):
        date = _day(m.get("sentDateTime") or m.get("receivedDateTime") or "")
        out.append({
            "th": m.get("conversation") or m.get("id") or "",
            "subject": m.get("subject") or "",
            "msgs": [{
                "from": (m.get("sender") or "").lower(),
                "name": m.get("senderName") or "",
                "date": date,
                "to": [a.lower() for a in (m.get("recipients") or [])],
                "body": m.get("body") or "",
                "full_body": bool(m.get("body")),
            }],
        })
    return out
