#!/usr/bin/env python3
"""Browser half of the two-mailbox S&T line: probe Gmail, draft into SHU Outlook.

    py -3 bin/network/mailbox_cdp.py probe-gmail
    py -3 bin/network/mailbox_cdp.py login-outlook          # prints the Chrome line
    py -3 bin/network/mailbox_cdp.py outlook --emails <queue.json> [--limit N] [--dry-run]

The DECISIONS (lane, failover, cap, verified-only) live in
os/career/outreach/mailroute.py and are tested there. This file only drives a
logged-in Chrome over CDP, and every rule it enforces it gets from there.

IT NEVER SENDS. There is no code path here that clicks, keys or evaluates a
Send. Outlook web autosaves a compose as a draft; this script fills the
compose, waits for "Draft saved", and closes the tab. `_assert_no_send()` runs
at import and refuses to load the module if any script below mentions a send
control.

STATUS (2026-10-05): the Outlook recipe below is UNVERIFIED against a live
mailbox -- no Chrome profile was logged into SHU Outlook when it was written.
The first real run is the test. It fails closed: wrong account, no compose,
short body or no "saved" signal => no receipt, nothing claimed.

Ports: Gmail Chrome = 9222 (existing drafter), SHU Chrome = 9223, so failover
never has to close the Gmail window.
"""
from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
CONTACTS = REPO / "areas" / "network" / "contacts"
sys.path.insert(0, str(REPO / "os" / "career" / "outreach"))
import mailroute as mbx  # noqa: E402

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PROFILES = Path(r"C:\Users\lionelke\browser-use-agent\profiles")
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
OWA = "https://outlook.office.com/mail/"


def base(port: int) -> str:
    return f"http://127.0.0.1:{port}"


def http(port: int, method: str, path: str, timeout: int = 25) -> str:
    req = urllib.request.Request(base(port) + path, method=method)
    return OPENER.open(req, timeout=timeout).read().decode("utf-8", "replace")


def cdp_up(port: int) -> bool:
    try:
        http(port, "GET", "/json/version", timeout=3)
        return True
    except OSError:
        return False


def chrome_line(mailbox: str) -> str:
    m = mbx.MAILBOXES[mailbox]
    return (f'"{CHROME}" --user-data-dir="{PROFILES / m["profile"]}" '
            f'--remote-debugging-port={m["port"]} --remote-allow-origins=*')


class Tab:
    """One page over its own websocket. Mirrors cdp_draft_batch.Page."""

    def __init__(self, ws):
        self.ws, self.i = ws, 0

    async def cmd(self, method, params=None):
        self.i += 1
        mid = self.i
        await self.ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
        while True:
            m = json.loads(await self.ws.recv())
            if m.get("id") == mid:
                return m

    async def ev(self, expr):
        r = await self.cmd("Runtime.evaluate", {"expression": expr,
                                                "returnByValue": True, "awaitPromise": True})
        return r.get("result", {}).get("result", {}).get("value")


async def _with_tab(port: int, url: str, fn):
    import websockets
    r = json.loads(http(port, "PUT", "/json/new?" + urllib.parse.quote(url, safe="")))
    tid = r["id"]
    try:
        http(port, "GET", "/json/activate/" + tid)
    except Exception:
        pass
    try:
        async with websockets.connect(r["webSocketDebuggerUrl"], max_size=None,
                                      open_timeout=30) as ws:
            t = Tab(ws)
            await t.cmd("Runtime.enable")
            return await fn(t)
    finally:
        try:
            http(port, "GET", "/json/close/" + tid)
        except Exception:
            pass


# ------------------------------------------------------------------ gmail probe

async def _probe_gmail(t: Tab) -> dict:
    title = ""
    for _ in range(20):
        await asyncio.sleep(1.5)
        title = await t.ev("document.title") or ""
        if "@" in title:
            break
    text = await t.ev("(document.body&&document.body.innerText||'').slice(0,20000)") or ""
    return {"cdp": True, "title": title, "text": text}


# 2026-10-08: the inbox probe matched 31 limit notices from 10-05 and halted every
# run two days later. Gmail's sending limit is a rolling 24 h, so the question is
# whether a limit notice arrived in the last 24 h. Gmail's own `newer_than:1d`
# answers that. If this search cannot be read, recent_limit stays None and
# preflight falls back to the old fail-closed inbox-text check.
RECENT_LIMIT_URL = ("https://mail.google.com/mail/u/0/#search/"
                    + urllib.parse.quote('"reached a limit for sending mail" newer_than:1d'))
_RECENT_JS = r"""(function(){
  var main=document.querySelector('div[role="main"]'); if(!main) return null;
  var rows=main.querySelectorAll('tr.zA').length;
  var none=/No messages matched your search/i.test(main.innerText||'');
  if(rows>0) return rows; if(none) return 0; return null;})()"""


async def _probe_recent_limit(t: Tab):
    for _ in range(20):
        await asyncio.sleep(1.5)
        v = await t.ev(_RECENT_JS)
        if v is not None:
            return v
    return None


def probe_gmail() -> dict:
    """Read-only look at the Gmail Chrome on 9222: which account, any limit banner,
    and how many limit notices arrived in the last 24 h (recent_limit)."""
    port = mbx.MAILBOXES["gmail"]["port"]
    if not cdp_up(port):
        return {"cdp": False, "title": "", "text": ""}
    try:
        out = asyncio.run(_with_tab(port, "https://mail.google.com/mail/u/0/#inbox", _probe_gmail))
    except Exception as exc:  # noqa: BLE001
        return {"cdp": False, "title": "", "text": "", "error": repr(exc)}
    try:
        out["recent_limit"] = asyncio.run(_with_tab(port, RECENT_LIMIT_URL, _probe_recent_limit))
    except Exception:  # noqa: BLE001
        out["recent_limit"] = None
    return out


# ------------------------------------------------------------------ outlook

ACCOUNT_JS = """(function(){
  var h=(document.documentElement.outerHTML||'').toLowerCase();
  var ls='';try{for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);ls+=k+' '+(localStorage.getItem(k)||'').slice(0,400)+' ';}}catch(e){}
  return h.slice(0,3000000)+' '+ls.toLowerCase();})()"""

BODY_SEL = ('[aria-label="Message body"][contenteditable="true"],'
            '[aria-label="Message body, press Alt+F10 to exit"][contenteditable="true"],'
            'div[role="textbox"][contenteditable="true"]')
SUBJ_SEL = 'input[aria-label="Add a subject"],input[placeholder="Add a subject"]'

# Ctrl+S is Outlook web's "Save draft". Sent as raw key events, never as a click
# on anything, so no selector in this file ever resolves to a send control.
CTRL_S = [("rawKeyDown", 2, "s", "KeyS", 83), ("keyUp", 2, "s", "KeyS", 83)]


def _assert_no_send() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    js = re.findall(r'"""(.*?)"""', src, re.S)
    for block in js:
        if re.search(r"aria-label\^?=\\?\"Send|\.click\(\)", block):
            raise SystemExit("mailbox_cdp: a script block references a send/click -- refusing to load")


_assert_no_send()


async def _signed_in_as(t: Tab, mailbox: str) -> bool:
    for _ in range(25):
        await asyncio.sleep(2)
        blob = await t.ev(ACCOUNT_JS) or ""
        if any(a in blob for a in mbx.addresses(mailbox)):
            return True
    return False


async def _draft_one(t: Tab, e: dict, signature: str) -> dict:
    if not await _signed_in_as(t, "outlook"):
        return {"id": e["id"], "ok": False, "save": "wrong-account",
                "error": "SHU address not found in the Outlook page -- not signed in as SHU"}
    for _ in range(30):
        if await t.ev(f"!!document.querySelector({json.dumps(SUBJ_SEL)})") is True:
            break
        await asyncio.sleep(1)
    else:
        return {"id": e["id"], "ok": False, "save": "no-compose"}
    await asyncio.sleep(2)
    body = e["body"] + ("\n\n" + signature if signature.strip() else "")
    need = int(len(body) * 0.95)
    measure = f"(function(){{var b=document.querySelector({json.dumps(BODY_SEL)});return b?(b.innerText||'').length:0}})()"
    blen = await t.ev(measure) or 0
    if blen < need:
        # Deeplink body did not land (or landed short): replace it in the editor.
        inj = (f"(function(){{var b=document.querySelector({json.dumps(BODY_SEL)});if(!b)return 0;b.focus();"
               "document.execCommand('selectAll',false,null);"
               f"document.execCommand('insertText',false,{json.dumps(body)});"
               "return (b.innerText||'').length;})()")
        for _ in range(3):
            await t.ev(inj)
            await asyncio.sleep(1.5)
            blen = await t.ev(measure) or 0
            if blen >= need:
                break
    if blen < need:
        return {"id": e["id"], "ok": False, "save": "short-body", "bodylen": blen,
                "expected": len(body)}
    saved = False
    for attempt in range(2):
        if attempt:
            for typ, mod, key, code, vk in CTRL_S:
                await t.cmd("Input.dispatchKeyEvent", {"type": typ, "modifiers": mod, "key": key,
                                                       "code": code, "windowsVirtualKeyCode": vk})
        for _ in range(20):
            await asyncio.sleep(1.5)
            txt = await t.ev("(document.body&&document.body.innerText||'')") or ""
            if re.search(r"Draft saved", txt):
                saved = True
                break
        if saved:
            break
    await asyncio.sleep(3)
    return {"id": e["id"], "to": e["to"], "bodylen": blen, "expected": len(body),
            "save": "ok" if saved else "no-saved-signal", "ok": saved}


async def _draft_subjects(t: Tab) -> list[str]:
    out: list[str] = []
    for _ in range(15):
        await asyncio.sleep(2)
        v = await t.ev("JSON.stringify(Array.from(document.querySelectorAll('[role=option]'))"
                       ".map(function(r){return (r.getAttribute('aria-label')||'')+' '+(r.innerText||'')}))")
        out = json.loads(v) if isinstance(v, str) else []
        if out:
            break
    return out


def _norm(s: str) -> str:
    return re.sub(r"\W+", " ", s or "").strip().lower()


def lane_of(cid: str) -> str:
    p = CONTACTS / f"{cid}.md"
    if not p.exists():
        return ""
    head = p.read_text(encoding="utf-8-sig", errors="replace").split("\n---", 1)[0]
    m = re.search(r"(?m)^network:\s*\"?([^\"\n]*)", head)
    return m.group(1).strip() if m else ""


def read_receipt(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    return rows


def outlook_receipt(queue: Path) -> Path:
    return queue.with_name(queue.stem + ".outlook.receipt.jsonl")


def gmail_receipt(queue: Path) -> Path:
    return queue.with_suffix(".receipt.jsonl")


def draft_outlook(queue: Path, limit: int, dry: bool, lane: str = mbx.LANE_ST,
                  only: list[str] | None = None) -> dict:
    """Draft a gated queue into SHU Outlook. Returns {"landed": [...], "failed": [...], ...}."""
    mbx.assert_lane("outlook", lane)                     # fail closed before anything
    payload = json.loads(queue.read_text(encoding="utf-8-sig"))
    if payload.get("lane", mbx.LANE_ST) != mbx.LANE_ST:
        raise mbx.LaneRefused(f"queue lane is {payload.get('lane')!r}")
    items = payload.get("emails", [])
    if only is not None:
        items = [e for e in items if e["id"] in set(only)]
    mbx.assert_queue_lane("outlook", items, lane_of)
    items, unverified = mbx.verified_only(items)
    items, elsewhere = mbx.exclude_drafted_elsewhere(items, mbx.landed_ids(read_receipt(gmail_receipt(queue)), "gmail"))
    rpath = outlook_receipt(queue)
    rows = read_receipt(rpath)
    done = mbx.landed_ids(rows)
    items = [e for e in items if e["id"] not in done]
    room = mbx.cap_remaining(rows, dt.date.today().isoformat())
    todo = items[: max(0, min(limit, room))]
    rep = {"todo": [e["id"] for e in todo], "unverified": unverified, "in_gmail": elsewhere,
           "already": sorted(done), "cap_room": room, "landed": [], "failed": []}
    if dry or not todo:
        return rep
    port = mbx.MAILBOXES["outlook"]["port"]
    if not cdp_up(port):
        rep["error"] = "cdp-unreachable"
        return rep
    sig = payload.get("signature", "")
    with rpath.open("a", encoding="utf-8") as rf:
        for e in todo:
            url = OWA + "deeplink/compose?" + urllib.parse.urlencode(
                {"to": e["to"], "subject": e["subject"], "body": e["body"] + ("\n\n" + sig if sig.strip() else "")},
                quote_via=urllib.parse.quote)
            try:
                res = asyncio.run(_with_tab(port, url, lambda t, e=e: _draft_one(t, e, sig)))
            except Exception as exc:  # noqa: BLE001
                res = {"id": e["id"], "ok": False, "error": repr(exc)}
            res["mailbox"] = "outlook"
            res["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S")
            rf.write(json.dumps(res) + "\n")
            rf.flush()
            (rep["landed"] if res.get("ok") else rep["failed"]).append(res)
            if res.get("save") == "wrong-account":
                break                                    # every later one would fail the same way
    # Reconcile: the "Draft saved" text is a proxy; the Drafts folder is the fact.
    if rep["landed"]:
        subs = asyncio.run(_with_tab(port, OWA + "drafts", _draft_subjects))
        seen = " | ".join(_norm(s) for s in subs)
        lost = [r for r in rep["landed"] if _norm(next(e["subject"] for e in todo if e["id"] == r["id"])) not in seen]
        if subs and lost:
            with rpath.open("a", encoding="utf-8") as rf:
                for r in lost:
                    rf.write(json.dumps({"id": r["id"], "ok": False, "mailbox": "outlook",
                                         "reason": "not present in Outlook Drafts after run",
                                         "ts": time.strftime("%Y-%m-%dT%H:%M:%S")}) + "\n")
            rep["landed"] = [r for r in rep["landed"] if r not in lost]
            rep["failed"] += lost
        rep["reconciled"] = bool(subs)
    return rep


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["probe-gmail", "login-outlook", "outlook"])
    ap.add_argument("--emails")
    ap.add_argument("--limit", type=int, default=mbx.DAILY_CAP)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.cmd == "probe-gmail":
        p = probe_gmail()
        print(json.dumps({**{k: v for k, v in p.items() if k != "text"},
                          "decision": mbx.preflight(p)}, indent=1))
        return 0
    if a.cmd == "login-outlook":
        print("One-time, by hand (SHU SSO + MFA is yours, never automated):\n")
        print("  " + chrome_line("outlook"))
        print(f"\nThen open {OWA}, sign in as {mbx.MAILBOXES['outlook']['address']}, "
              "finish MFA, tick 'stay signed in', and leave the window open for drafting.")
        return 0
    if not a.emails:
        print("--emails is required")
        return 2
    rep = draft_outlook(Path(a.emails), a.limit, a.dry_run)
    print(json.dumps({k: v for k, v in rep.items()}, indent=1, default=str)[:4000])
    return 0 if (a.dry_run or rep["landed"] or not rep["todo"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
