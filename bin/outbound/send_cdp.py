#!/usr/bin/env python3
"""Gmail-over-CDP transport: sends gate-authorized Auctus mail from
kenneth.lionel73@gmail.com by driving the logged-in browser-use Chrome profile.

Why this exists: Kenneth, 2026-09-28, ruled that auto-send is acceptable and
that the mailbox is kenneth.lionel73@gmail.com driven through the headless
browser profile, with no app password (decisions/2026-09-28-auctus-email-auto-send.md).
send_gmail.py (SMTP + app password) is therefore not the transport.

This adapter DECIDES NOTHING. send_gate.py authorizes; this transmits exactly
the authorized set or refuses. It shares send_gmail.py's contract and reuses
its checks: only '*.authorized.json', max 30 minutes old, killswitch re-read
before every message, idempotent receipt, every outcome in audit.jsonl.

Checks this transport adds, because a browser is not an SMTP login:
  * ACCOUNT CHECK. Before any send, the Gmail tab must show the configured
    sender_identity. The profile directory could hold another account; a
    mismatch refuses the whole batch.
  * RECIPIENT + SUBJECT CHECK, per message, in the compose window itself: the
    To chip must carry exactly the authorized address and the subject box
    exactly the authorized subject. Otherwise that message is not sent.
  * SENT-FOLDER RECONCILE. A clicked Send button is a proxy (the draft driver
    reported 8/8 ok with 2 landed). Only messages found in the Sent folder
    are receipted as sent; anything else is recorded UNCONFIRMED and stays
    out of the receipt, so a re-run would retry it.
    Double-send risk is the reverse failure, so an UNCONFIRMED message is
    NOT retried automatically: it is written to the receipt's `unconfirmed`
    list, and a re-run skips it until a human clears it.
  * SEND WINDOW + HUMAN PACING. Weekdays 08:30-17:30 America/New_York only,
    45-150s jittered gaps. 25 emails at 3 a.m., four seconds apart, reads as
    a tool, and "can't read like AI" covers timing as much as prose.

Run with the browser-use venv (it has `websockets`):
  C:\\Users\\lionelke\\browser-use-agent\\.venv\\Scripts\\python.exe bin/outbound/send_cdp.py --authorized <f.authorized.json> [--live]

Chrome must be up with the profile and debug port (the script prints the
command if it is not).
"""

from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import json
import os
import random
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import send_gmail as sg  # noqa: E402  (shared contract: config, authorized set, audit, receipt)

try:
    import websockets
except ModuleNotFoundError:
    websockets = None  # dry run still works; live refuses in preflight

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

CDP = "http://127.0.0.1:9222"
# The system proxy intercepts localhost; an explicit empty ProxyHandler is the
# only reliable way to reach the debug port on this box.
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
PROFILE_DIR = Path(r"C:\Users\lionelke\browser-use-agent\profiles\kenneth-lionel73")



def _nth_sunday(year: int, month: int, n: int) -> dt.date:
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def to_eastern(t: dt.datetime) -> dt.datetime:
    """UTC -> US Eastern without tzdata (absent on this box; zoneinfo raises).
    DST: 2nd Sunday of March 07:00 UTC to 1st Sunday of November 06:00 UTC."""
    u = t.astimezone(dt.timezone.utc)
    start = dt.datetime.combine(_nth_sunday(u.year, 3, 2), dt.time(7), dt.timezone.utc)
    end = dt.datetime.combine(_nth_sunday(u.year, 11, 1), dt.time(6), dt.timezone.utc)
    off = -4 if start <= u < end else -5
    return u.astimezone(dt.timezone(dt.timedelta(hours=off)))

WINDOW = (dt.time(8, 30), dt.time(17, 30))
GAP_SEC = (45, 150)


def http(method: str, path: str, timeout: int = 25) -> str:
    req = urllib.request.Request(CDP + path, method=method)
    return OPENER.open(req, timeout=timeout).read().decode("utf-8", "replace")


def in_window(now: dt.datetime | None = None) -> bool:
    t = to_eastern(now or dt.datetime.now(dt.timezone.utc))
    return t.weekday() < 5 and WINDOW[0] <= t.time() <= WINDOW[1]


def preflight(requested_live: bool, ignore_window: bool = False) -> tuple[bool, list[str]]:
    blockers: list[str] = []
    if not requested_live:
        blockers.append("--live not passed")
    if os.environ.get("AUCTUS_ALLOW_SEND") != "1":
        blockers.append("AUCTUS_ALLOW_SEND != 1")
    if sg.KILLSWITCH.exists():
        blockers.append("killswitch present")
    if websockets is None:
        blockers.append("websockets missing (run with browser-use-agent\\.venv python)")
    if not ignore_window and not in_window():
        blockers.append("outside send window (weekdays 08:30-17:30 ET)")
    return (not blockers), blockers


class Page:
    def __init__(self, ws):
        self.ws, self.i, self.ctx = ws, 0, []

    async def cmd(self, method, params=None):
        self.i += 1
        mid = self.i
        await self.ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
        while True:
            m = json.loads(await self.ws.recv())
            if m.get("method") == "Runtime.executionContextCreated":
                self.ctx.append(m["params"]["context"])
            if m.get("id") == mid:
                return m

    async def ev(self, expr, ctxid=None):
        p = {"expression": expr, "returnByValue": True, "awaitPromise": True}
        if ctxid is not None:
            p["contextId"] = ctxid
        r = await self.cmd("Runtime.evaluate", p)
        return r.get("result", {}).get("result", {}).get("value")


async def open_tab(url: str):
    r = json.loads(http("PUT", "/json/new?" + urllib.parse.quote(url, safe="")))
    try:
        http("GET", "/json/activate/" + r["id"])
    except Exception:
        pass
    return r["id"], r["webSocketDebuggerUrl"]


def close_tab(tid: str) -> None:
    try:
        http("GET", "/json/close/" + tid)
    except Exception:
        pass


async def signed_in_as() -> str:
    """The account Gmail shows in this profile, read from the tab title
    ('Inbox (3) - someone@gmail.com - Gmail')."""
    tid, wsurl = await open_tab("https://mail.google.com/mail/u/0/#inbox")
    try:
        async with websockets.connect(wsurl, max_size=None, open_timeout=30) as ws:
            p = Page(ws)
            for _ in range(20):
                await asyncio.sleep(1.5)
                title = await p.ev("document.title") or ""
                m = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", title)
                if m:
                    return m.group(0).lower()
            return ""
    finally:
        close_tab(tid)


PROBE = ("(function(){try{var ce=document.querySelector("
         "'[contenteditable=\"true\"],[contenteditable=\"plaintext-only\"]');"
         "return (!!ce||document.designMode==='on');}catch(e){return false}})()")


def verify_expr(to: str, subject: str) -> str:
    return ("(function(){var s=document.querySelector('input[name=\"subjectbox\"]');"
            "var chips=[].slice.call(document.querySelectorAll('[data-hovercard-id]'))"
            ".map(function(x){return (x.getAttribute('data-hovercard-id')||'').toLowerCase();});"
            "return {subject:s?s.value:null, chips:chips};})()")


CLICK_SEND = r"""(function(){
  var b=document.querySelector('[role="button"][aria-label^="Send"]');
  if(!b)return'no-send-button';
  b.click();return'clicked';})()"""


async def send_one(m: dict) -> dict:
    url = "https://mail.google.com/mail/u/0/?" + urllib.parse.urlencode(
        {"view": "cm", "tf": "1", "to": m["to"], "su": m["subject"]})
    tid, wsurl = await open_tab(url)
    try:
        async with websockets.connect(wsurl, max_size=None, open_timeout=30) as ws:
            p = Page(ws)
            await p.cmd("Runtime.enable")
            for _ in range(30):
                if await p.ev("!!document.querySelector('input[name=\"subjectbox\"]')") is True:
                    break
                await asyncio.sleep(1)
            await asyncio.sleep(2)

            v = await p.ev(verify_expr(m["to"], m["subject"])) or {}
            if (v.get("subject") or "").strip() != m["subject"].strip():
                return {"status": "not-sent", "why": f"subject box mismatch: {v.get('subject')!r}"}
            chips = [c for c in (v.get("chips") or []) if c]
            if m["to"].lower() not in chips:
                return {"status": "not-sent", "why": f"To chip mismatch: {chips}"}

            target = None
            for c in p.ctx:
                try:
                    if await p.ev(PROBE, c["id"]) is True:
                        target = c["id"]
                        break
                except Exception:
                    pass
            inj = ("(function(){var ce=document.querySelector("
                   "'[contenteditable=\"true\"],[contenteditable=\"plaintext-only\"]')"
                   "||document.body;ce.focus();"
                   "document.execCommand('insertText',false,%s);"
                   "return (ce.innerText||'');})()" % json.dumps(m["body"]))
            filled = await p.ev(inj, target) or ""
            # The body must be in the editor before Send. Compare on a prefix of
            # words so Gmail's own whitespace handling does not fail a real fill.
            want = " ".join(m["body"].split())[:60]
            if want not in " ".join(filled.split()):
                return {"status": "not-sent", "why": "body did not land in the editor"}

            await asyncio.sleep(random.uniform(2, 5))
            if sg.KILLSWITCH.exists():
                return {"status": "not-sent", "why": "killswitch appeared before Send"}
            clicked = await p.ev(CLICK_SEND)
            if clicked != "clicked":
                return {"status": "not-sent", "why": clicked}
            for _ in range(20):
                await asyncio.sleep(1)
                if await p.ev("!!document.querySelector('input[name=\"subjectbox\"]')") is False:
                    return {"status": "clicked"}
            return {"status": "clicked", "why": "compose still open after 20s"}
    finally:
        await asyncio.sleep(2)
        close_tab(tid)


async def sent_folder_subjects() -> list[str]:
    tid, wsurl = await open_tab("https://mail.google.com/mail/u/0/#sent")
    try:
        async with websockets.connect(wsurl, max_size=None, open_timeout=30) as ws:
            p = Page(ws)
            expr = ("(function(){return [].slice.call(document.querySelectorAll('tr.zA'))"
                    ".map(function(x){var s=x.querySelector('.bog');return s?s.innerText:'';});})()")
            for _ in range(10):
                await asyncio.sleep(3)
                subs = await p.ev(expr)
                if subs:
                    return list(subs)
            return []
    finally:
        close_tab(tid)


def norm(s: str) -> str:
    return re.sub(r"\W+", " ", s).strip().lower()


def load_receipt(path: Path) -> dict:
    rp = sg.receipt_path(path)
    if not rp.exists():
        return {"sent": [], "unconfirmed": []}
    try:
        data = json.loads(rp.read_text(encoding="utf-8-sig"))
    except Exception:
        raise sg.Refused(f"receipt exists but is unreadable: {rp}. Refusing to re-send.")
    data.setdefault("sent", [])
    data.setdefault("unconfirmed", [])
    return data


def write_receipt(path: Path, batch_id: str, data: dict) -> Path:
    rp = sg.receipt_path(path)
    rp.write_text(json.dumps({"batch_id": batch_id, "transport": "cdp", **data},
                             indent=2, ensure_ascii=False), encoding="utf-8")
    return rp


async def run(args) -> int:
    cfg = sg.load_config()
    path = Path(args.authorized)
    if not path.is_absolute():
        path = sg.REPO / path
    batch_id, messages = sg.load_authorized(path)
    rec = load_receipt(path)
    skip = {str(r["to"]).lower() for r in rec["sent"] + rec["unconfirmed"]}
    is_live, blockers = preflight(args.live, args.ignore_window)

    print(f"batch     : {batch_id}")
    print(f"sender    : {cfg['sender_identity']}  (Gmail over CDP)")
    print(f"messages  : {len(messages)}  (skipping {len(skip)} already sent/unconfirmed)")
    print(f"mode      : {'LIVE' if is_live else 'DRY RUN'}")
    for b in blockers:
        print(f"  dry-run because: {b}")

    todo = [m for m in messages if str(m.get("to", "")).lower() not in skip]
    if not todo:
        print("nothing left to send.")
        return 0
    if not is_live:
        for m in todo:
            print(f"  WOULD SEND -> {m['to']}  |  {m['subject']}")
        print("\ndry run: no browser touched, nothing transmitted.")
        return 0

    try:
        json.loads(http("GET", "/json/version", timeout=6))
    except Exception:
        raise sg.Refused(
            "CDP not reachable on 127.0.0.1:9222. Start Chrome with:\n"
            f'  chrome.exe --user-data-dir="{PROFILE_DIR}" --remote-debugging-port=9222 '
            "--remote-allow-origins=*")

    who = await signed_in_as()
    if who != cfg["sender_identity"].lower():
        raise sg.Refused(f"profile is signed in as {who or 'nobody'!r}, not "
                         f"{cfg['sender_identity']!r}. Refusing the batch.")
    print(f"account   : {who} (verified)")

    clicked: list[dict] = []
    for i, m in enumerate(todo):
        if sg.KILLSWITCH.exists() or not in_window() and not args.ignore_window:
            why = "killswitch" if sg.KILLSWITCH.exists() else "send window closed"
            print(f"stopping mid-batch: {why}")
            sg.audit({"batch": batch_id, "decision": "ABORT", "live": True, "reasons": [why]})
            break
        try:
            res = await send_one(m)
        except Exception as exc:
            res = {"status": "not-sent", "why": repr(exc)}
        if res["status"] == "clicked":
            clicked.append({**m, "_clicked_at": sg.now().isoformat()})
            print(f"  clicked send -> {m['to']}")
        else:
            sg.audit({"batch": batch_id, "decision": "SEND_FAILED", "to": m["to"],
                      "lead": m.get("lead_slug"), "live": True, "reasons": [res.get("why", "")],
                      "transport": "cdp"})
            print(f"  NOT SENT -> {m['to']}: {res.get('why')}", file=sys.stderr)
        if i < len(todo) - 1:
            await asyncio.sleep(random.uniform(*GAP_SEC))

    if not clicked:
        print("\nnothing was clicked; receipt unchanged.")
        return 1

    # Reconcile against the Sent folder. The folder is the fact.
    await asyncio.sleep(5)
    sent_subjects = {norm(s) for s in await sent_folder_subjects()}
    confirmed, unconfirmed = [], []
    for m in clicked:
        row = {"to": m["to"], "subject": m["subject"], "lead": m.get("lead_slug"),
               "ts": m["_clicked_at"]}
        (confirmed if norm(m["subject"]) in sent_subjects else unconfirmed).append(row)
    for r in confirmed:
        sg.audit({"batch": batch_id, "decision": "SENT", "to": r["to"], "lead": r["lead"],
                  "live": True, "reasons": [], "transport": "cdp"})
    for r in unconfirmed:
        sg.audit({"batch": batch_id, "decision": "UNCONFIRMED", "to": r["to"], "lead": r["lead"],
                  "live": True, "transport": "cdp",
                  "reasons": ["Send clicked but subject not found in Sent folder; not retried "
                              "automatically (double-send risk). Check Gmail, then clear."]})
    rec["sent"] += confirmed
    rec["unconfirmed"] += unconfirmed
    rp = write_receipt(path, batch_id, rec)
    print(f"\nSent folder confirms {len(confirmed)} of {len(clicked)} clicked.")
    if unconfirmed:
        print(f"UNCONFIRMED ({len(unconfirmed)}): {', '.join(r['to'] for r in unconfirmed)}")
    print(f"receipt: {rp}")
    return 0 if confirmed else 1


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Gmail-over-CDP transport for gate-authorized mail.")
    ap.add_argument("--authorized", required=True)
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--ignore-window", action="store_true",
                    help="send outside weekdays 08:30-17:30 ET (manual runs only)")
    return asyncio.run(run(ap.parse_args(argv)))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except sg.Refused as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        sg.audit({"decision": "REFUSED", "reasons": [str(exc)], "live": False, "transport": "cdp"})
        sys.exit(2)
