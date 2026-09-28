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
      "template": "<short arm name, for the learning layer>"}]}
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

OPT_OUT_RE = re.compile(r"\b(unsubscribe|remove me|take me off|stop emailing|not interested|"
                        r"do not (contact|email)|don't (contact|email)|^stop\b)", re.I)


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
        if r.get("decision") in ("SENT", "UNCONFIRMED") and r.get("to"):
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
    batch = str(ob.get("batch_id") or src.stem)
    already, supp = sent_addresses(), suppressed()
    replied = replied_companies()
    titles = deal_titles()

    keep, skipped = [], []
    for m in ob.get("messages", []):
        to = str(m.get("to", "")).lower()
        title = titles.get(m.get("lead_slug", ""), "").lower()
        why = ("already emailed" if to in already else
               "suppressed" if to in supp else
               "lead already replied" if title and title in replied else None)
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
    out = WORK / f"{batch}.json"
    out.write_text(json.dumps({"batch_id": batch, "messages": keep}, indent=2, ensure_ascii=False),
                   encoding="utf-8")

    gate = [sys.executable, str(HERE / "send_gate.py"), "authorize", "--outbox", str(out)]
    if a.live:
        gate.append("--live")
    print(subprocess.run(gate, capture_output=True, text=True, encoding="utf-8").stdout)
    auth = out.with_suffix(".authorized.json")
    if not a.live or not auth.exists():
        print("no live authorized set; stopping before transport.")
        return 0

    tx = [str(VENV_PY), str(HERE / "send_cdp.py"), "--authorized", str(auth), "--live"]
    p = subprocess.run(tx, capture_output=True, text=True, encoding="utf-8")
    print(p.stdout, p.stderr)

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
    who = asyncio.run(tx.signed_in_as())
    if who != cfg()["sender_identity"].lower():
        print(f"REFUSED: profile signed in as {who!r}")
        return 2
    rows = asyncio.run(_inbox_senders(sorted(sent)))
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
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--outbox", required=True)
    r.add_argument("--live", action="store_true")
    q = sub.add_parser("replies")
    q.add_argument("--live", action="store_true")
    sub.add_parser("status")
    a = ap.parse_args(argv)
    return {"run": cmd_run, "replies": cmd_replies, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
