"""followups: every Auctus cold email sent, when its next touch is due, and who is out of the sequence.

The reel's "follow-up tracking" is three facts per prospect: who was sent what, when the next touch is
due, and stop on any reply. JARVIS had every piece and nothing that joined them. The transport audit,
lambo's log.csv, the suppression list, the inbox triage and send_cdp's callback window all exist. But
the two delivered 10-20 emails have been due a second touch since 10-23 with no row saying so, and
the 12 call follow-ups sent from SHU Outlook on 11-13 have no next date anywhere.

Class C. Every source is read-only; it writes only board.md and state.json next to this file. No
model, no network, NO SEND PATH. A follow-up is sent by hand as a reply in the original thread: the
auto-send runner refuses any address it has ever emailed (Ultron P1-1), and that guard stays. This is
the work list for those hand sends.

  py -3 -I os/auctus/outbound/followups/followups.py            # write board.md + state.json
  py -3 -I os/auctus/outbound/followups/followups.py --due      # print only what is due
  py -3 -I os/auctus/outbound/followups/followups.py --today 2026-11-20

Reads
  bin/outbound/audit.jsonl                     transport records (CLICKING/SENT/UNCONFIRMED), INBOUND_HOLD
  areas/auctus/lambo/log.csv                   email-sent rows (every lane), calls/notes, stage changes
  areas/auctus/cruise/suppression.txt          bounces and opt-outs (CAN-SPAM: permanent)
  areas/auctus/lambo/deals.json                stage: only sourced/contacted may get an automated-era touch
  areas/auctus/lambo/inbox-triage/triage.jsonl when the Auctus inbox was last read, bounce/reply buckets
  bin/outbound/gate.config.json                followup_min_business_days (send_cdp's callback window)
  touch2-drafted.json (here)                   touch2_drafts.ps1's ledger: a saved touch-2 draft (DRAFTED) or a found send

Sequence: at most 3 emails. Touch 2 is due 3 business days after touch 1, touch 3 (a short close-out)
5 business days after touch 2, and never sooner than the callback window after the last touch of any
kind (email, call, note). A sequence stops for good on a bounce, an opt-out, any reply or stage move,
or a stage outside sourced/contacted.

"Stop on reply" is only as good as the last read of the mailbox the email went from. The Auctus
Workspace inbox is read by bin/outbound/auctus_mail_triage.py, when someone runs it. SHU Outlook is
read by nothing. A due touch whose reply state can't be shown current is CHECK, not DUE.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
AUDIT = REPO / "bin" / "outbound" / "audit.jsonl"
CONFIG = REPO / "bin" / "outbound" / "gate.config.json"
LOG = REPO / "areas" / "auctus" / "lambo" / "log.csv"
DEALS = REPO / "areas" / "auctus" / "lambo" / "deals.json"
SUPPRESSION = REPO / "areas" / "auctus" / "cruise" / "suppression.txt"
TRIAGE = REPO / "areas" / "auctus" / "lambo" / "inbox-triage" / "triage.jsonl"
SHU_CHECKS = HERE / "shu-inbox-checks.json"   # dated, per-domain SHU Inbox + Junk searches (no reader exists)
TOUCH2 = HERE / "touch2-drafted.json"          # touch2_drafts.ps1: drafted (in SHU Drafts) / sent (found in Sent Items) / gone

MAX_TOUCHES = 3
GAPS = (3, 5)                 # business days: touch 1 -> 2, touch 2 -> 3
WINDOW_DEFAULT = 3            # send_cdp.FOLLOWUP_MIN_BUSINESS_DAYS
FRESH_DAYS = 2                # a mailbox read this recently (and after the last send) counts as current
OPEN_STAGES = ("sourced", "contacted")
TX = ("CLICKING", "SENT", "UNCONFIRMED")
TOUCH_EVENTS = ("email-sent", "call", "note")
STOP_BUCKETS = {"bounce": "bounced", "opt_out": "opted out", "lead_reply": "replied", "lead_meeting": "replied (meeting)",
                "booking": "booked a call", "unknown_human": "a person wrote back"}
BOUNCE_NOTE = re.compile(r"bounce|address not found|not delivered|undeliverable", re.I)
ORDER = {"DUE": 0, "DRAFTED": 1, "CHECK": 2, "WAITING": 3, "HOLD": 4, "DONE": 5, "STOPPED": 6}


def _key(s: object) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(s or "").lower())


def _nth_sunday(year: int, month: int, n: int) -> dt.date:
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def et_date(ts: str) -> str:
    """UTC ISO timestamp -> the US Eastern calendar date (no tz database on this box)."""
    try:
        t = dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except ValueError:
        return str(ts)[:10]
    if t.tzinfo is None:
        return t.date().isoformat()
    t = t.astimezone(dt.timezone.utc).replace(tzinfo=None)
    start = dt.datetime.combine(_nth_sunday(t.year, 3, 2), dt.time(7))   # 2:00 EST = 07:00 UTC
    end = dt.datetime.combine(_nth_sunday(t.year, 11, 1), dt.time(6))   # 2:00 EDT = 06:00 UTC
    return (t - dt.timedelta(hours=4 if start <= t < end else 5)).date().isoformat()


def add_bd(day: str, n: int) -> str:
    d = dt.date.fromisoformat(day)
    while n > 0:
        d += dt.timedelta(days=1)
        n -= d.weekday() < 5
    return d.isoformat()


def read_jsonl(p: Path) -> list[dict]:
    out = []
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(line))
            except Exception:
                continue
    return out


def note_field(notes: str, name: str) -> str:
    m = re.search(rf"\b{name}=([^;]+)", notes or "")
    return m.group(1).strip() if m else ""


def mailbox_of(source: str, notes: str) -> str:
    if "SHU Outlook" in (notes or ""):
        return "SHU Outlook"
    if source.startswith("cruise:autosend"):
        return "Workspace (auto lane)"
    if source.startswith("kenneth:manual"):
        return "Workspace (by hand)"
    return f"unknown ({source or 'no source'})"


def collect(today: str) -> dict:
    cfg = json.loads(CONFIG.read_text(encoding="utf-8-sig")) if CONFIG.exists() else {}
    window = int(cfg.get("followup_min_business_days") or WINDOW_DEFAULT)
    deals = json.loads(DEALS.read_text(encoding="utf-8-sig")) if DEALS.exists() else {"deals": []}
    deals = deals.get("deals", []) if isinstance(deals, dict) else deals
    by_id = {str(d.get("id")): d for d in deals if isinstance(d, dict)}
    by_title = {_key(d.get("title")): d for d in deals if isinstance(d, dict)}
    with LOG.open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))

    seqs: dict[str, dict] = {}

    def seq(to: str, company: str, lead: str) -> dict:
        s = seqs.setdefault(to, {"to": to, "company": company, "lead": lead, "touches": []})
        s["company"] = s["company"] or company
        s["lead"] = s["lead"] or lead
        return s

    def add(s: dict, t: dict) -> None:
        if not any(x["date"] == t["date"] and (x["batch"] == t["batch"] or x["subject"] == t["subject"]) for x in s["touches"]):
            s["touches"].append(t)

    holds: dict[str, str] = {}
    for r in read_jsonl(AUDIT):
        to = str(r.get("to") or "").strip().lower()
        if not to:
            continue
        if r.get("decision") in TX:
            lead = str(r.get("lead") or "")
            s = seq(to, (by_id.get(lead) or {}).get("title", ""), lead)
            add(s, {"date": et_date(r.get("ts", "")), "subject": r.get("subject", ""), "batch": r.get("batch", ""),
                    "template": "", "via": "Workspace (auto lane)"})
        elif r.get("decision") == "INBOUND_HOLD":
            holds[to] = f"inbound mail held {et_date(r.get('ts', ''))}: read the mailbox before any touch"

    last_any: dict[str, str] = {}
    responded: dict[str, str] = {}
    bounced_note: dict[str, str] = {}
    untracked = 0
    for r in rows:
        ev, company, notes = (r.get("event") or "").strip(), r.get("company") or "", r.get("notes") or ""
        day, ck = (r.get("date") or "")[:10], _key(company)
        to_stage = (r.get("to_stage") or "").strip().lower()
        if ev in TOUCH_EVENTS or (ev == "stage-change" and to_stage == "contacted"):
            last_any[ck] = max(last_any.get(ck, ""), day)
        if ev == "stage-change" and to_stage and to_stage not in OPEN_STAGES:
            responded[ck] = f"{to_stage} on {day}"
        if ev == "note" and BOUNCE_NOTE.search(notes):
            bounced_note[ck] = day
        if ev != "email-sent":
            continue
        to = note_field(notes, "to").lower()
        if not to:
            untracked += 1
            continue
        lead = str((by_title.get(ck) or {}).get("id") or "")
        s = seq(to, company, lead)
        t = {"date": day, "subject": note_field(notes, "subject"), "batch": note_field(notes, "batch"),
             "template": note_field(notes, "template"), "via": mailbox_of(r.get("source") or "", notes)}
        match = [x for x in s["touches"] if x["date"] == day and (not t["batch"] or x["batch"] == t["batch"])]
        if match:  # the ledger row for a send the audit already holds: keep the audit's subject, add the arm
            match[0]["template"] = match[0]["template"] or t["template"]
            continue
        add(s, t)

    drafts = touch2_ledger(TOUCH2)
    for to, d in drafts.items():   # a touch 2 sent by hand from SHU Outlook, found in Sent Items by touch2_drafts.ps1 -Check
        if d["status"] == "sent" and d["sent"] and to in seqs:
            add(seqs[to], {"date": d["sent"], "subject": d["subject"], "batch": "touch2", "template": "", "via": "SHU Outlook"})

    suppressed: dict[str, str] = {}
    if SUPPRESSION.exists():
        for line in SUPPRESSION.read_text(encoding="utf-8-sig").splitlines():
            addr, _, why = line.partition("#")
            if addr.strip():
                suppressed[addr.strip().lower()] = why.strip()

    triage = read_jsonl(TRIAGE)
    last_read = max((str(r.get("at") or "")[:10] for r in triage), default="")
    buckets: dict[str, str] = {}
    for r in triage:
        b = r.get("bucket")
        if b in STOP_BUCKETS:
            for f in ("address", "from"):
                a = str(r.get(f) or "").strip().lower()
                if a:
                    buckets.setdefault(a, f"{STOP_BUCKETS[b]} ({r.get('date', '')}, inbox triage)")

    shu_clean = shu_checks(SHU_CHECKS)

    out = []
    for to, s in seqs.items():
        s["touches"].sort(key=lambda t: t["date"])
        deal = by_id.get(s["lead"]) or by_title.get(_key(s["company"]))
        ck = _key((deal or {}).get("title") or s["company"])
        last = s["touches"][-1]
        n = len(s["touches"])
        row = {"to": to, "company": (deal or {}).get("title") or s["company"], "lead": (deal or {}).get("id", s["lead"]),
               "stage": (deal or {}).get("stage", ""), "touches": s["touches"], "n": n, "last_sent": last["date"],
               "last_subject": last["subject"], "via": last["via"], "template": next((t["template"] for t in s["touches"] if t["template"]), ""),
               "next_touch": "", "due": "", "status": "", "why": ""}
        stage = str(row["stage"]).strip().lower()
        if to in suppressed:
            why = suppressed[to]
            row.update(status="STOPPED", why=("bounced" if "bounce" in why.lower() else "opted out" if "opt" in why.lower()
                                               else "suppressed") + (f" ({why})" if why else ""))
        elif to in buckets:
            row.update(status="STOPPED", why=buckets[to] + ": lambo owns it")
        elif ck in responded:
            row.update(status="STOPPED", why=f"stage moved to {responded[ck]}: lambo owns it")
        elif ck in bounced_note and bounced_note[ck] >= last["date"]:
            row.update(status="STOPPED", why=f"bounce noted {bounced_note[ck]}")
        elif not deal:
            row.update(status="HOLD", why="no deals.json record, so the stage can't be checked")
        elif stage not in OPEN_STAGES:
            row.update(status="STOPPED", why=f"stage {stage or 'blank'}: lambo owns it")
        elif to in holds:
            row.update(status="HOLD", why=holds[to])
        elif n >= MAX_TOUCHES:
            row.update(status="DONE", why=f"{n} emails sent; the sequence is complete")
        else:
            due = add_bd(last["date"], GAPS[min(n, len(GAPS)) - 1])
            if last_any.get(ck):
                due = max(due, add_bd(last_any[ck], window))
            row.update(next_touch=str(n + 1), due=due)
            if due > today:
                row.update(status="WAITING", why=f"touch {n + 1} due {due}")
            else:
                fresh, how = reply_coverage(last["via"], last["date"], last_read, today,
                                            shu_clean.get(to.rpartition("@")[2], ""))
                d2 = drafts.get(to) or {}
                if d2.get("status") == "drafted" and row["next_touch"] == "2" and d2["at"] >= last["date"]:
                    row.update(status="DRAFTED", why=f"touch 2 saved in SHU Outlook Drafts {d2['at']} (category "
                               "'Follow-up touch 2'): read it and send by hand"
                               + ("" if fresh else f"; reply state is not current, so check the inbox first ({how})"))
                else:
                    if d2.get("status") == "gone":
                        how += f"; the touch-2 draft saved {d2['at']} was deleted unsent"
                    row.update(status="DUE" if fresh else "CHECK", why=how)
            row["hint"] = hint(row)
        out.append(row)
    out.sort(key=lambda r: (ORDER[r["status"]], r["due"] or "9999", r["company"].lower()))
    return {"built": dt.datetime.now().isoformat(timespec="seconds"), "today": today, "window_business_days": window,
            "cadence": {"max_touches": MAX_TOUCHES, "gaps_business_days": list(GAPS)},
            "workspace_inbox_last_read": last_read, "untracked_sends": untracked, "rows": out}


def shu_checks(path: Path = SHU_CHECKS) -> dict[str, str]:
    """domain -> latest date its SHU Inbox + Junk search came back with no reply. Any other result is not clean."""
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {}
    clean: dict[str, str] = {}
    for c in data.get("checks") or []:
        d = str(c.get("date") or "")[:10]
        for dom, res in (c.get("domains") or {}).items():
            if d and str(res).strip().lower() == "no reply" and d > clean.get(dom.lower(), ""):
                clean[dom.lower()] = d
    return clean


def touch2_ledger(path: Path = TOUCH2) -> dict[str, dict]:
    """address -> its touch-2 draft record (status drafted / sent / gone, dates as YYYY-MM-DD)."""
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict):
        return {}
    out: dict[str, dict] = {}
    for addr, e in data.items():
        if isinstance(e, dict) and e.get("status"):
            out[str(addr).strip().lower()] = {"status": str(e["status"]).strip().lower(), "at": str(e.get("at") or "")[:10],
                                              "sent": str(e.get("sent") or "")[:10], "subject": str(e.get("subject") or "")}
    return out


def reply_coverage(via: str, last_sent: str, last_read: str, today: str, shu_seen: str = "") -> tuple[bool, str]:
    if via.startswith("Workspace"):
        if not last_read:
            return False, "the Auctus inbox has never been read: run auctus_mail_triage.py, then send"
        age = (dt.date.fromisoformat(today) - dt.date.fromisoformat(last_read)).days
        if last_read > last_sent and age <= FRESH_DAYS:
            return True, f"no reply on record (Auctus inbox read {last_read})"
        return False, f"Auctus inbox last read {last_read}: run auctus_mail_triage.py (or search Gmail) before sending"
    if via == "SHU Outlook":
        if shu_seen and shu_seen > last_sent and (dt.date.fromisoformat(today) - dt.date.fromisoformat(shu_seen)).days <= FRESH_DAYS:
            return True, f"no reply on record (SHU Inbox + Junk searched {shu_seen}, shu-inbox-checks.json)"
        return False, "sent from SHU Outlook, which nothing reads: search that inbox for their domain before sending"
    return False, f"sent from {via}: check that mailbox for a reply before sending"


def hint(row: dict) -> str:
    t, n = row.get("template") or "", row.get("next_touch")
    if n == "3":
        return "short close-out in the same thread: one line, a yes or no is enough"
    if t.startswith("diag-"):
        return f"touch 1 asked the {t[5:]} question: one line back to it, then a specific day and time"
    return "reply in the same thread: one new fact about them or a specific day and time"


def board(state: dict) -> str:
    rows = state["rows"]
    by = {k: [r for r in rows if r["status"] == k] for k in ORDER}
    L = [f"# Auctus email follow-ups ({state['today']})", "",
         f"Built {state['built']} by os/auctus/outbound/followups/followups.py. Class C, read-only on every source. "
         "Nothing here sends. Follow-ups go out by hand as a reply in the original thread "
         "(the auto-send runner refuses any address it ever emailed).", "",
         f"**{len(rows)} address(es) emailed.** DUE {len(by['DUE'])} · DRAFTED {len(by['DRAFTED'])} · CHECK {len(by['CHECK'])} · WAITING {len(by['WAITING'])} "
         f"· HOLD {len(by['HOLD'])} · DONE {len(by['DONE'])} · STOPPED {len(by['STOPPED'])}. "
         f"Cadence: touch 2 at +{GAPS[0]} business days, touch 3 at +{GAPS[1]}, max {MAX_TOUCHES}, never inside the "
         f"{state['window_business_days']}-business-day callback window. Auctus inbox last read: "
         f"{state['workspace_inbox_last_read'] or 'never'}.", ""]
    if state["untracked_sends"]:
        L += [f"{state['untracked_sends']} email-sent row(s) in log.csv carry no `to=` and can't be tracked by address.", ""]

    def table(title: str, rs: list[dict], cols: list[tuple[str, str]]) -> None:
        if not rs:
            return
        L.extend([f"## {title}", "", "| " + " | ".join(c for c, _ in cols) + " |", "|" + "---|" * len(cols)])
        for r in rs:
            L.append("| " + " | ".join(str(r.get(k, "")).replace("|", "/") for _, k in cols) + " |")
        L.append("")

    for r in rows:
        r["sent"] = ", ".join(f"{t['date']}" for t in r["touches"])
    due_cols = [("Company", "company"), ("To", "to"), ("Sent", "sent"), ("Thread (last subject)", "last_subject"),
                ("From", "via"), ("Touch", "next_touch"), ("Due", "due"), ("Before you send", "why"), ("Write", "hint")]
    table("DUE: reply state current, write the follow-up", by["DUE"], due_cols)
    table("DRAFTED: the reply is in SHU Outlook Drafts, read it and send by hand", by["DRAFTED"], due_cols)
    table("CHECK: due, but no mailbox read proves there was no reply", by["CHECK"], due_cols)
    table("WAITING", by["WAITING"], [("Company", "company"), ("To", "to"), ("Sent", "sent"), ("Touch", "next_touch"),
                                     ("Due", "due"), ("From", "via")])
    rest = [("Company", "company"), ("To", "to"), ("Sent", "sent"), ("Why", "why")]
    table("HOLD", by["HOLD"], rest)
    table("DONE", by["DONE"], rest)
    table("STOPPED (out of the sequence for good)", by["STOPPED"], rest)
    for r in rows:
        r.pop("sent", None)
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
        except Exception:
            pass
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], allow_abbrev=False)
    ap.add_argument("--today", default=dt.date.today().isoformat())
    ap.add_argument("--due", action="store_true", help="print DUE and CHECK rows only; write nothing")
    ap.add_argument("--out-dir", default=str(HERE))
    a = ap.parse_args(argv)
    if not LOG.exists():
        print(f"REFUSED: {LOG} missing; nothing to track.", file=sys.stderr)
        return 1
    st = collect(a.today)
    due = [r for r in st["rows"] if r["status"] in ("DUE", "DRAFTED", "CHECK")]
    print(f"{len(st['rows'])} emailed · {len(due)} due ({sum(r['status'] == 'DUE' for r in due)} clear, "
          f"{sum(r['status'] == 'DRAFTED' for r in due)} drafted, {sum(r['status'] == 'CHECK' for r in due)} need an inbox check) · "
          + " · ".join(f"{k} {sum(r['status'] == k for r in st['rows'])}" for k in ("WAITING", "HOLD", "DONE", "STOPPED")))
    for r in due:
        print(f"  {r['status']:<7} {r['company'][:38]:38} {r['to']:38} touch {r['next_touch']} due {r['due']}  {r['why']}")
    if a.due:
        return 0
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "state.json").write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    (out / "board.md").write_text(board(st), encoding="utf-8")
    print(f"wrote {out / 'board.md'} and state.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
