#!/usr/bin/env python3
"""The unattended Auctus email day: triage the inbox, then send the next batch.

Kenneth, 2026-10-27: "I want it to be fully autonomous ... where it can send by
itself." Email only (decisions/2026-09-28-auctus-email-auto-send.md; schedule
staged in os/auctus/2026-10-21-autosend-proposal.md). LinkedIn and SMS are NOT
in scope and never will be from this file.

This file decides nothing about a message. Every message still goes through
auctus_autosend.py -> send_gate.py (provenance, suppression, CAN-SPAM, cap,
human voice) -> the CDP transport (per-message reply guard, exact-recipient
check, CLICKING-before-click, Sent-folder reconcile). What this adds is the
part Kenneth was doing by hand, and the stop rules:

  1. Stop, and write the KILLSWITCH, on a 09-28 kill condition:
     hard-bounce rate above 3%, or 0 replies after 200 sends.
  2. Skip quietly: not a weekday send window, KILLSWITCH present, cap spent today.
  3. Triage the inbox FIRST (auctus_mail_triage.py --apply), so a reply that
     came in overnight freezes the lead before anything else goes out. If the
     triage cannot run, nothing sends today.
  4. Send from the first outbox in autosend-queue.json that still has an
     eligible message. A batch folder holding DO-NOT-SEND.md is never sent.

    <venv python> bin/outbound/autosend_daily.py              # what it WOULD do
    <venv python> bin/outbound/autosend_daily.py --live       # do it
    <venv python> bin/outbound/autosend_daily.py --triage-only --live

Installed only by install-autosend-task.ps1, which refuses until Ultron has
pinned the current transport and the schedule ratification is filed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import auctus_autosend as au  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

QUEUE = HERE / "autosend-queue.json"
KILLSWITCH = HERE / "KILLSWITCH"
DAILY_LOG = REPO / "runtime" / "autosend" / "daily.jsonl"
TX_DECISIONS = ("CLICKING", "SENT", "UNCONFIRMED")
BOUNCE_LIMIT = 0.03          # decisions/2026-09-28: hard-bounce rate above 3%
NO_REPLY_SENDS = 200         # decisions/2026-09-28: 0 replies after 200 sends
WINDOW = (dt.time(8, 30), dt.time(17, 30))


# ---------------------------------------------------------------- pure checks

def _nth_sunday(year: int, month: int, n: int) -> dt.date:
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def eastern(now: dt.datetime) -> dt.datetime:
    """Same DST rule as the transport (no tzdata on this box)."""
    u = now.astimezone(dt.timezone.utc)
    start = dt.datetime.combine(_nth_sunday(u.year, 3, 2), dt.time(7), dt.timezone.utc)
    end = dt.datetime.combine(_nth_sunday(u.year, 11, 1), dt.time(6), dt.timezone.utc)
    return u.astimezone(dt.timezone(dt.timedelta(hours=-4 if start <= u < end else -5)))


def in_window(now: dt.datetime) -> bool:
    """Mon-Thu only. Every queued body asks for "Friday at X or Saturday at Y";
    sent on a Friday that offers a same-day slot Calendly's 12 h notice hides.
    Also Kenneth's rule: Mon-Thu marketing, Fri/Sat calls."""
    t = eastern(now)
    return t.weekday() < 4 and WINDOW[0] <= t.time() <= WINDOW[1]


def audit_rows(text: str) -> list[dict]:
    out = []
    for line in text.splitlines():
        try:
            out.append(json.loads(line))
        except Exception:
            pass
    return out


def cap_used_today(rows: list[dict], now: dt.datetime) -> int:
    """Transport records today, by UTC day: the transport's own cap clock."""
    day = now.astimezone(dt.timezone.utc).date().isoformat()
    return len({r.get("to") for r in rows
                if r.get("decision") in TX_DECISIONS and str(r.get("ts", ""))[:10] == day})


def kill_reason(sent_addrs: set[str], suppression_text: str, replied_after_send: int) -> str:
    """The 09-28 kill conditions, computed from the ledgers. '' = keep going."""
    n = len(sent_addrs)
    bounced = {l.split("#")[0].strip().lower() for l in suppression_text.splitlines()
               if "bounce" in l.lower() and l.split("#")[0].strip()}
    hard = len(bounced & sent_addrs)
    if n and hard / n > BOUNCE_LIMIT:
        return f"hard-bounce rate {hard}/{n} = {hard / n:.1%} > {BOUNCE_LIMIT:.0%}"
    if n >= NO_REPLY_SENDS and replied_after_send == 0:
        return f"0 replies after {n} sends"
    return ""


def eligible(messages: list[dict], sent_addrs: set[str], supp: set[str]) -> int:
    return sum(1 for m in messages
               if (to := str(m.get("to", "")).lower()) and to not in sent_addrs and to not in supp)


def pick_outbox(queue: list[str], sent_addrs: set[str], supp: set[str]) -> tuple[Path | None, list[str]]:
    """First queued outbox with an eligible message. Returns (path, notes)."""
    notes = []
    for rel in queue:
        p = (REPO / rel).resolve()
        if REPO.resolve() not in p.parents or not p.exists():
            notes.append(f"skip {rel}: missing or outside the repo")
            continue
        if (p.parent / "DO-NOT-SEND.md").exists():
            notes.append(f"skip {rel}: DO-NOT-SEND.md in the batch folder")
            continue
        try:
            d = json.loads(p.read_text(encoding="utf-8-sig"))
        except Exception as e:
            notes.append(f"skip {rel}: unreadable ({e})")
            continue
        n = eligible(d.get("messages", []) if isinstance(d, dict) else [], sent_addrs, supp)
        if n:
            notes.append(f"pick {rel}: {n} eligible")
            return p, notes
        notes.append(f"skip {rel}: exhausted")
    return None, notes


# ---------------------------------------------------------------- the day

def replies_after_sends() -> int:
    rows = au.log_rows()
    sent_cos = {r["company"].strip().lower() for r in rows
                if r.get("event") == "email-sent" and "autosend" in (r.get("source") or "")}
    return len(sent_cos & au.replied_companies())


def record(entry: dict) -> None:
    DAILY_LOG.parent.mkdir(parents=True, exist_ok=True)
    entry = {"at": dt.datetime.now().isoformat(timespec="seconds"), **entry}
    with DAILY_LOG.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print(json.dumps(entry, ensure_ascii=False))


def run(live: bool, triage_only: bool) -> int:
    now = dt.datetime.now(dt.timezone.utc)
    if KILLSWITCH.exists():
        record({"result": "skip", "why": "KILLSWITCH present"})
        return 0
    rows = audit_rows(au.AUDIT.read_text(encoding="utf-8")) if au.AUDIT.exists() else []
    sent = set(au.sent_addresses())
    supp_text = au.SUPPRESSION.read_text(encoding="utf-8") if au.SUPPRESSION.exists() else ""
    why = kill_reason(sent, supp_text, replies_after_sends())
    if why:
        if live:
            KILLSWITCH.write_text(f"{now.isoformat()} autosend_daily kill condition: {why}. "
                                  "decisions/2026-09-28. Lane back to drafts until Kenneth clears it.\n",
                                  encoding="utf-8")
        record({"result": "KILLED" if live else "would-kill", "why": why})
        return 3

    # Triage first, every time. A failed read means nothing is proven: no send.
    tri = [str(au.VENV_PY), str(HERE / "auctus_mail_triage.py")] + (["--apply"] if live else [])
    t = subprocess.run(tri, capture_output=True, text=True, encoding="utf-8", timeout=1800)
    print(t.stdout[-2000:], t.stderr[-1000:])
    if t.returncode != 0:
        record({"result": "stop", "why": f"triage failed (exit {t.returncode}); nothing sent",
                "triage": t.stdout.strip().splitlines()[-1:] })
        return 2
    if triage_only:
        record({"result": "triaged", "triage": t.stdout.strip().splitlines()[-2:]})
        return 0

    if not in_window(now):
        record({"result": "skip", "why": "outside Mon-Thu 08:30-17:30 ET"})
        return 0
    cap = int(au.cfg().get("daily_cap", 0))
    used = cap_used_today(rows, now)
    if used >= cap:
        record({"result": "skip", "why": f"cap spent today ({used}/{cap})"})
        return 0

    queue = json.loads(QUEUE.read_text(encoding="utf-8-sig")).get("outboxes", []) if QUEUE.exists() else []
    path, notes = pick_outbox(queue, set(au.sent_addresses()), au.suppressed())
    if not path:
        record({"result": "idle", "why": "no queued outbox has an eligible message", "notes": notes})
        return 0
    cmd = [str(au.VENV_PY), str(HERE / "auctus_autosend.py"), "run", "--outbox", str(path)]
    env = dict(os.environ)
    if live:
        cmd.append("--live")
        env["AUCTUS_ALLOW_SEND"] = "1"    # child only; never set at user scope
    s = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env, timeout=6 * 3600)
    print(s.stdout[-4000:], s.stderr[-2000:])
    after = cap_used_today(audit_rows(au.AUDIT.read_text(encoding="utf-8")), dt.datetime.now(dt.timezone.utc))
    record({"result": "sent" if live else "dry-run", "outbox": str(path.relative_to(REPO)),
            "exit": s.returncode, "cap_before": used, "cap_after": after, "notes": notes})
    return s.returncode


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], allow_abbrev=False)
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--triage-only", action="store_true")
    a = ap.parse_args(argv)
    return run(a.live, a.triage_only)


if __name__ == "__main__":
    sys.exit(main())
