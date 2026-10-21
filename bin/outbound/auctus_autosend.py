#!/usr/bin/env python3
"""Auctus email auto-send: cruise outbox -> send gate -> Gmail over CDP -> ledger.

Kenneth, 2026-09-28 (decisions/2026-09-28-auctus-email-auto-send.md): auto-send
is acceptable; the only content rule is that it can't read like AI. This runner
is the loop that makes outbound not depend on him. It decides nothing itself:
  * send_gate.py authorizes (provenance, suppression, CAN-SPAM, daily cap, and
    the human-voice rule in human_voice.py),
  * send_cdp.py transmits and reconciles against the Sent folder,
  * this file joins them and writes outcomes back to the append-only ledger
    (areas/auctus/lambo/log.csv), which is the only reason a learning layer
    can ever exist on this lane: before today it held 0 sends.

Subcommands
  run      --outbox <cruise outbox.json> [--live]
           Adds the compliance footer, drops anyone already emailed / replied /
           suppressed, runs the gate, runs the transport, logs `email-sent`.
  replies  [--live]
           Reads the Gmail inbox over CDP for mail FROM anyone we emailed, logs
           a `replied` stage-change once per lead, and suppresses anyone whose
           reply reads as an opt-out.
  status   Sends, replies, reply rate, per-template counts. Class C.

Outbox shape cruise writes (no footer; this file adds it):
  {"batch_id": "...", "messages": [
     {"lead_slug": "...", "to": "...", "subject": "...", "body": "...",
      "template": "<short arm name, for the learning layer>",
      "fact": {"text": "<the exact sentence in the body>", "source_url": "https://...",
               "read_on": "YYYY-MM-DD"}}]}   # OPTIONAL; send_gate.check_fact refuses it unsourced

"""

from __future__ import annotations

import argparse
import asyncio
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

LOG = REPO / "areas" / "auctus" / "lambo" / "log.csv"
AUDIT = HERE / "audit.jsonl"
SUPPRESSION = REPO / "areas" / "auctus" / "cruise" / "suppression.txt"
CONFIG = HERE / "gate.config.json"
VENV_PY = Path(r"C:\Users\lionelke\browser-use-agent\.venv\Scripts\python.exe")
WORK = REPO / "runtime" / "autosend"

# Tuned for recall: a missed opt-out is a CAN-SPAM breach, a false one only
# costs a lead (Ultron P2 2026-09-28 found "please stop", "remove us", "unsub",
# "no thanks" slipping through).
OPT_OUT_RE = re.compile(r"\b(unsub\w*|remove (me|us)|take (me|us) off|stop (emailing|contacting|sending)|"
                        r"please stop|not interested|no thanks|no thank you|do not (contact|email)|"
                        r"don'?t (contact|email)|opt(ed)?[- ]?out|stop)\b", re.I)


def today() -> str:
    return dt.date.today().isoformat()


def cfg() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8-sig"))


def footer(c: dict) -> str:
    return ("\n\nIf you'd rather not hear from me, reply stop and I won't write again."
            f"\n{c['physical_address']}")


def log_rows() -> list[dict]:
    if not LOG.exists():
        return []
    return list(csv.DictReader(LOG.open(encoding="utf-8-sig", newline="")))


def append_log(rows: list[list[str]]) -> None:
    raw = LOG.read_bytes() if LOG.exists() else b""
    nl = "\r\n" if b"\r\n" in raw[:4000] else "\n"
    with LOG.open("a", encoding="utf-8", newline="") as fh:
        if raw and not raw.endswith(nl.encode()):
            fh.write(nl)
        w = csv.writer(fh, lineterminator=nl)
        for r in rows:
            w.writerow(r)


def sent_addresses() -> dict[str, dict]:
    """Every address a live transport confirmed, from the audit log."""
    out: dict[str, dict] = {}
    if not AUDIT.exists():
        return out
    for line in AUDIT.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except Exception:
            continue
        # CLICKING = a Send click may have happened. Treat it as emailed, forever:
        # the double-send is the worse failure (Ultron P1-1 2026-09-28).
        if r.get("decision") in ("CLICKING", "SENT", "UNCONFIRMED") and r.get("to"):
            out[str(r["to"]).lower()] = r
    return out


def replied_companies() -> set[str]:
    return {r["company"].strip().lower() for r in log_rows()
            if r.get("event") == "stage-change" and (r.get("to_stage") or "").strip() == "replied"}


def suppressed() -> set[str]:
    if not SUPPRESSION.exists():
        return set()
    return {l.split("#")[0].strip().lower() for l in SUPPRESSION.read_text(encoding="utf-8").splitlines()
            if l.split("#")[0].strip()}


def deal_titles() -> dict[str, str]:
    d = json.loads((REPO / "areas/auctus/lambo/deals.json").read_text(encoding="utf-8-sig"))
    deals = d if isinstance(d, list) else d.get("deals", [])
    return {x["id"]: x.get("title", x["id"]) for x in deals}


# ------------------------------------------------------------------ run

def cmd_run(a) -> int:
    c = cfg()
    if not c.get("physical_address"):
        print("REFUSED: physical_address is unset in bin/outbound/gate.config.json (CAN-SPAM).")
        return 2
    src = Path(a.outbox)
    ob = json.loads(src.read_text(encoding="utf-8-sig"))
    # batch_id becomes a filename: a '../' in it could overwrite any .json in the
    # repo (Ultron P2 2026-09-28). Keep it to a plain slug.
    batch = re.sub(r"[^A-Za-z0-9._-]+", "-", str(ob.get("batch_id") or src.stem)).strip(".-")[:80] or "batch"
    already, supp = sent_addresses(), suppressed()
    titles = deal_titles()
    # Ultron 2026-10-21 P1-2: reply state is matched by lead SLUG against
    # deals.json stage + every log.csv stage-change, not by exact title text.
    # send_cdp re-runs the same check and adds a live inbox search per message.
    import send_cdp as tx
    book = tx.lead_book()
    hist = tx.lead_history(book)

    keep, skipped = [], []
    for m in ob.get("messages", []):
        to = str(m.get("to", "")).lower()
        why = ("already emailed" if to in already else
               "suppressed" if to in supp else
               tx.reply_state_problem(m, book, hist))
        if why:
            skipped.append((to, why))
            continue
        m = dict(m)
        m["body"] = m["body"].rstrip() + footer(c)
        keep.append(m)
    for to, why in skipped:
        print(f"  skip {to}: {why}")
    if not keep:
        print("nothing to send after de-duplication.")
        return 0

    WORK.mkdir(parents=True, exist_ok=True)
    out = (WORK / f"{batch}.json").resolve()
    if out.parent != WORK.resolve():
        print("REFUSED: batch path escapes runtime/autosend.")
        return 2

    # One run at a time (Ultron P1-2). A lock older than any possible run is a crash.
    lock = WORK / ".lock"
    try:
        if lock.exists() and dt.datetime.now().timestamp() - lock.stat().st_mtime > 5 * 3600:
            lock.unlink()
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
    except FileExistsError:
        print(f"REFUSED: another auto-send run holds {lock}.")
        return 2
    try:
        return _transmit(a, batch, out, keep, titles)
    finally:
        lock.unlink(missing_ok=True)


def _transmit(a, batch: str, out: Path, keep: list[dict], titles: dict) -> int:
    out.write_text(json.dumps({"batch_id": batch, "messages": keep}, indent=2, ensure_ascii=False),
                   encoding="utf-8")
    auth = out.with_suffix(".authorized.json")
    # A denied run must never fall through to the PREVIOUS approval (Ultron P1-2).
    auth.unlink(missing_ok=True)
    started = dt.datetime.now(dt.timezone.utc)

    gate = [sys.executable, str(HERE / "send_gate.py"), "authorize", "--outbox", str(out)]
    if a.live:
        gate.append("--live")
    g = subprocess.run(gate, capture_output=True, text=True, encoding="utf-8", timeout=300)
    print(g.stdout, g.stderr)
    if not a.live:
        print("dry run: stopping before transport.")
        return 0
    if g.returncode != 0 or not auth.exists():
        print(f"gate did not authorize (exit {g.returncode}); stopping before transport.")
        return 2
    stamp = json.loads(auth.read_text(encoding="utf-8")).get("authorized_at", "")
    if not stamp or dt.datetime.fromisoformat(stamp) < started:
        print("authorized set predates this run; refusing it.")
        return 2

    tx = [str(VENV_PY), str(HERE / "send_cdp.py"), "--authorized", str(auth), "--live"]
    # Re-audit N-2: subprocess.run's timeout kills only the python child and
    # orphans the headless Chrome it launched (debug port still open). Kill the
    # whole tree instead.
    proc = subprocess.Popen(tx, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8")
    try:
        out_s, err_s = proc.communicate(timeout=5 * 3600)
    except subprocess.TimeoutExpired:
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True, timeout=30)
        out_s, err_s = proc.communicate()
        err_s += "\ntransport killed after 5h timeout (process tree)."
    print(out_s, err_s)
    p = subprocess.CompletedProcess(tx, proc.returncode, out_s, err_s)
    hold_for_lambo(batch, started, titles)

    receipt = auth.with_name(auth.name.replace(".authorized.json", ".sent.json"))
    if not receipt.exists():
        return p.returncode
    sent = json.loads(receipt.read_text(encoding="utf-8")).get("sent", [])
    logged = {(r.get("company"), r.get("notes")) for r in log_rows() if r.get("event") == "email-sent"}
    arm = {str(m["to"]).lower(): m.get("template", "") for m in keep}
    rows = []
    for s in sent:
        company = titles.get(s.get("lead") or "", s.get("lead") or s["to"])
        note = f"auto-send cdp; to={s['to']}; template={arm.get(s['to'].lower(), '')}; batch={batch}"
        if (company, note) in logged:
            continue
        rows.append([s["ts"][:10], company, "email-sent", "", "contacted", "", "cruise:autosend", note])
    if rows:
        append_log(rows)
        print(f"ledger: {len(rows)} email-sent row(s) appended to {LOG.relative_to(REPO)}")
    return p.returncode


def hold_for_lambo(batch: str, since: dt.datetime, titles: dict) -> int:
    """Every INBOUND_HOLD the transport wrote in this run becomes one `note` row
    in lambo's ledger, so the person who wrote back reaches a human. The stage
    is not changed here: the mail may be an auto-reply, and reading it is lambo's."""
    if not AUDIT.exists():
        return 0
    logged = {r.get("notes") for r in log_rows() if r.get("event") == "note"}
    rows = []
    for line in AUDIT.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except Exception:
            continue
        if r.get("decision") != "INBOUND_HOLD" or r.get("batch") != batch:
            continue
        try:
            if dt.datetime.fromisoformat(str(r.get("ts"))) < since:
                continue
        except (ValueError, TypeError):
            pass
        lead = r.get("lead") or ""
        why = (r.get("reasons") or ["held"])[0]
        note = f"autosend HELD {r.get('to')}: {why}. Read the mailbox before any touch. batch={batch}"
        if note in logged:
            continue
        logged.add(note)
        rows.append([str(r.get("ts", ""))[:10] or today(), titles.get(lead, lead or r.get("to")),
                     "note", "", "", "", "cruise:autosend", note])
    if rows:
        append_log(rows)
        print(f"ledger: {len(rows)} hold note(s) for lambo appended to {LOG.relative_to(REPO)}")
    return len(rows)


# ------------------------------------------------------------------ replies

async def _inbox_senders(addresses: list[str]) -> list[dict]:
    import send_cdp as tx
    import urllib.parse
    import websockets
    out = []
    for i in range(0, len(addresses), 20):   # Gmail search length stays sane
        q = "in:inbox from:(" + " OR ".join(addresses[i:i + 20]) + ") newer_than:60d"
        tid, wsurl = await tx.open_tab("https://mail.google.com/mail/u/0/#search/" + urllib.parse.quote(q))
        try:
            async with websockets.connect(wsurl, max_size=None, open_timeout=30) as ws:
                p = tx.Page(ws)
                expr = ("(function(){return [].slice.call(document.querySelectorAll('tr.zA')).map("
                        "function(x){var e=x.querySelector('span[email]');var s=x.querySelector('.y2');"
                        "return {from:e?e.getAttribute('email'):'',snippet:s?s.innerText:''};});})()")
                rows = []
                for _ in range(6):
                    await asyncio.sleep(3)
                    rows = await p.ev(expr) or []
                    if rows:
                        break
                out += rows
        finally:
            tx.close_tab(tid)
    return out


def cmd_replies(a) -> int:
    sent = sent_addresses()
    if not sent:
        print("no live sends in audit.jsonl yet; nothing can have replied.")
        return 0
    if not a.live:
        print(f"dry run: would search the inbox for replies from {len(sent)} emailed address(es).")
        return 0
    import send_cdp as tx
    # Re-audit N-3: this path never launched Chrome, so CDP was "" and reply
    # capture (the kill-condition metric) was dead. Own Chrome, same as sends.
    chrome = tx.launch_chrome()
    try:
        who = asyncio.run(tx.signed_in_as())
        if who != cfg()["sender_identity"].lower():
            print(f"REFUSED: profile signed in as {who!r}")
            return 2
        rows = asyncio.run(_inbox_senders(sorted(sent)))
    finally:
        tx.stop_chrome(chrome)
    titles = deal_titles()
    have = replied_companies()
    supp = suppressed()
    new_log, new_supp = [], []
    for r in rows:
        frm = (r.get("from") or "").lower()
        if frm not in sent:
            continue
        lead = sent[frm].get("lead") or ""
        company = titles.get(lead, lead or frm)
        if company.lower() not in have:
            new_log.append([today(), company, "stage-change", "contacted", "replied", "",
                            "cruise:autosend", f"reply captured over CDP from {frm}"])
            have.add(company.lower())
        if OPT_OUT_RE.search(r.get("snippet") or "") and frm not in supp:
            new_supp.append(frm)
            supp.add(frm)
    if new_log:
        append_log(new_log)
    if new_supp:
        with SUPPRESSION.open("a", encoding="utf-8") as fh:
            for e in new_supp:
                fh.write(f"{e}  # opt-out reply {today()}\n")
    print(f"replies logged: {len(new_log)}   opt-outs suppressed: {len(new_supp)}")
    return 0


# ------------------------------------------------------------------ watch

async def _sent_rows() -> list[dict]:
    import send_cdp as tx
    import urllib.parse
    import websockets
    q = "in:sent newer_than:3d"
    tid, wsurl = await tx.open_tab("https://mail.google.com/mail/u/0/#search/" + urllib.parse.quote(q))
    try:
        async with websockets.connect(wsurl, max_size=None, open_timeout=30) as ws:
            p = tx.Page(ws)
            expr = ("(function(){return [].slice.call(document.querySelectorAll('tr.zA')).map("
                    "function(x){var s=x.querySelector('.bog');"
                    "var to=[].slice.call(x.querySelectorAll('span[email]')).map(function(e){"
                    "return (e.getAttribute('email')||'').toLowerCase();});"
                    "return {subject:s?s.innerText:'',to:to};});})()")
            for _ in range(8):
                await asyncio.sleep(3)
                rows = await p.ev(expr) or []
                if rows:
                    return rows
            return []
    finally:
        tx.close_tab(tid)


def cmd_watch(a) -> int:
    """Ultron re-audit R-1 mitigation: the logged-in profile can be driven by any
    local process, so detect what the gate cannot prevent. Any mail in the Sent
    folder to an Auctus lead address that has no CLICKING row in audit.jsonl
    was sent OUTSIDE the transport: drop the KILLSWITCH and escalate.
    Kenneth's personal mail (recipients not in the lead store) is ignored."""
    import send_cdp as tx
    import send_gate as gate
    leads = set(gate.load_verified_recipients("auctus"))
    known: set[str] = set()
    for line in AUDIT.read_text(encoding="utf-8").splitlines() if AUDIT.exists() else []:
        try:
            r = json.loads(line)
        except Exception:
            continue
        if r.get("decision") == "CLICKING" and r.get("subject"):
            known.add(re.sub(r"\W+", " ", r["subject"]).strip().lower())
    chrome = tx.launch_chrome()
    try:
        who = asyncio.run(tx.signed_in_as())
        if who != cfg()["sender_identity"].lower():
            print(f"REFUSED: profile signed in as {who!r}")
            return 2
        rows = asyncio.run(_sent_rows())
    finally:
        tx.stop_chrome(chrome)
    rogue = [r for r in rows
             if set(r.get("to") or []) & leads
             and re.sub(r"\W+", " ", r.get("subject") or "").strip().lower() not in known]
    print(f"sent rows checked: {len(rows)}   to Auctus leads without a transport record: {len(rogue)}")
    if rogue:
        (HERE / "KILLSWITCH").write_text(
            f"{dt.datetime.now().isoformat()} watch: {len(rogue)} sent message(s) to Auctus leads "
            "with no CLICKING record. Mail left this account outside the transport.\n", encoding="utf-8")
        for r in rogue:
            print(f"  P0 ROGUE SEND -> {', '.join(r['to'])} | {r['subject']}")
        print("KILLSWITCH written. Investigate before removing it.")
        return 3
    return 0


# ------------------------------------------------------------------ status

def cmd_status(a) -> int:
    rows = log_rows()
    sends = [r for r in rows if r.get("event") == "email-sent" and "autosend" in (r.get("source") or "")]
    replies = [r for r in rows if r.get("to_stage") == "replied" and "autosend" in (r.get("source") or "")]
    by_arm: dict[str, list[int]] = {}
    replied = {r["company"] for r in replies}
    for s in sends:
        m = re.search(r"template=([^;]*)", s.get("notes") or "")
        arm = (m.group(1) if m else "") or "(none)"
        v = by_arm.setdefault(arm, [0, 0])
        v[0] += 1
        v[1] += s["company"] in replied
    print(f"auto-sent: {len(sends)}   replies: {len(replies)}   "
          f"reply rate: {len(replies) / len(sends):.1%}" if sends else "auto-sent: 0")
    for arm, (n, r) in sorted(by_arm.items(), key=lambda kv: -kv[1][0]):
        flag = "" if n >= 40 else "  (under 40 sends: no conclusion)"
        print(f"  {arm:<30} {n:>4} sent  {r:>3} replied{flag}")
    return 0


def main(argv: list[str]) -> int:
    # allow_abbrev=False everywhere (re-audit N-4): '--liv' must not mean '--live'.
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", allow_abbrev=False)
    r.add_argument("--outbox", required=True)
    r.add_argument("--live", action="store_true")
    q = sub.add_parser("replies", allow_abbrev=False)
    q.add_argument("--live", action="store_true")
    sub.add_parser("watch", allow_abbrev=False)
    sub.add_parser("status", allow_abbrev=False)
    a = ap.parse_args(argv)
    return {"run": cmd_run, "replies": cmd_replies, "watch": cmd_watch,
            "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
