#!/usr/bin/env python3
"""Read the mailbox back into the outcome ledger. The `sync` stage of st_line.

Why this exists: `mark_sent.py` records a send only when Kenneth remembers to run
it, and he never did. Gmail on 2026-09-30 held 50 finance first touches, 9
bounces and a reply that the ledger had never seen, so the ledger said "zero
sends" for a year while the evidence sat in the Sent folder.

This reads kenneth.lionel73@gmail.com through the logged-in browser-use profile
over CDP (the claude.ai Gmail connector is bound to a different account), finds
every thread sent to a known contact, and records three facts per contact:

    sent     earliest first touch, with the body AS SENT frozen for the lab
    replied  any human message back, in-thread or in a separate thread
    bounced  a mailer-daemon / postmaster notice in the thread

READ-ONLY on the mailbox. It opens search pages and fetches Gmail's print view
(`?view=pt&th=`) from inside the page. It never clicks, never composes, never
sends. Dry-run by default; `--apply` writes contact files + the ledger.

    py -3 bin/network/mail_sync.py                # report only
    py -3 bin/network/mail_sync.py --apply        # stamp sends / replies / bounces
    py -3 bin/network/mail_sync.py --days 60      # narrow the Sent window

Chrome: attaches to :9222 if it is already up on the kenneth-lionel73 profile,
otherwise launches it and closes it again afterwards. Fails closed if the page
title is not kenneth.lionel73's mailbox.
"""
from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import html as H
import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
CONTACTS = REPO / "areas" / "network" / "contacts"
OUTBOX = REPO / "areas" / "network" / "outbox"
SYNC_LOG = REPO / "areas" / "network" / "learning" / "mail-sync.jsonl"

ME = "kenneth.lionel73@gmail.com"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PROFILE = r"C:\Users\lionelke\browser-use-agent\profiles\kenneth-lionel73"
BASE = "http://127.0.0.1:9222"
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
DAEMON = re.compile(r"mailer-daemon|postmaster|mail delivery", re.I)
DSN_BODY = re.compile(r"Final-Recipient:\s*rfc822;\s*<?([\w.+'-]+@[\w.-]+)", re.I)

sys.path.insert(0, str(HERE))
import mark_sent  # noqa: E402
import mark_reply  # noqa: E402
sys.path.insert(0, str(REPO / "os" / "career" / "outreach"))
import mailroute as mbx  # noqa: E402

# Outlook (SHU) Sent is read through the M365 connector, which is Mail.Read
# only and reachable from a Claude session, not from this script. An OUTCRY
# session writes this export; `--outlook` reads it. Missing = not read, and the
# report says so rather than implying the SHU mailbox is empty.
OUTLOOK_EXPORT = REPO / "areas" / "network" / "learning" / "outlook-sent.json"


# ---------------------------------------------------------------- contacts

def address_book() -> dict[str, str]:
    """lowercased address -> contact id, from contact files and the S&T outbox."""
    book: dict[str, str] = {}
    for p in CONTACTS.glob("*.md"):
        text = p.read_text(encoding="utf-8-sig", errors="replace")
        for key in ("email", "email_pattern"):
            v = mark_sent.get_field(text, key).lower()
            if "@" in v:
                book.setdefault(v, p.stem)
    q = OUTBOX / "st-emails.json"
    if q.exists():
        for it in json.loads(q.read_text(encoding="utf-8-sig")).get("emails", []):
            if "@" in (it.get("to") or ""):
                book.setdefault(it["to"].lower(), it["id"])
    return book


# ---------------------------------------------------------------- browser

def cdp_up() -> bool:
    try:
        OPENER.open(BASE + "/json/version", timeout=3).read()
        return True
    except OSError:
        return False


def launch() -> subprocess.Popen:
    p = subprocess.Popen([CHROME, f"--user-data-dir={PROFILE}",
                          "--remote-debugging-port=9222", "--remote-allow-origins=*",
                          "--no-first-run", "about:blank"])
    for _ in range(30):
        if cdp_up():
            return p
        time.sleep(1)
    raise SystemExit("mail_sync: Chrome did not open :9222")


class Page:
    def __init__(self, ws, sess):
        self.ws, self.sess, self.n = ws, sess, 100

    async def rpc(self, method, params=None, sess=True):
        self.n += 1
        msg = {"id": self.n, "method": method, "params": params or {}}
        if sess:
            msg["sessionId"] = self.sess
        await self.ws.send(json.dumps(msg))
        while True:
            m = json.loads(await self.ws.recv())
            if m.get("id") == self.n:
                return m

    async def ev(self, expr):
        r = await self.rpc("Runtime.evaluate", {"expression": expr,
                           "returnByValue": True, "awaitPromise": True})
        return r.get("result", {}).get("result", {}).get("value")


ROWS_JS = r"""JSON.stringify(Array.from(document.querySelectorAll('div[role=main] tr.zA'))
 .map(r=>{const s=r.querySelector('[data-legacy-thread-id]');return s?s.getAttribute('data-legacy-thread-id'):null})
 .filter(Boolean))"""
PT_JS = r"""(async (th,box)=>{const r=await fetch('/mail/u/0/?ui=2&view=pt&search='+box+'&th='+th,{credentials:'include'});return await r.text()})"""
# Bounce notices often land in Spam, and the print view with search=all skips
# Spam entirely: micheal.brown@jpmorgan.com read as "delivered, silent" until
# the notice was found there ("550 User unknown"). Swept separately.
DSN_QUERY = ('in:spam (from:mailer-daemon OR from:postmaster OR "Final-Recipient" '
             'OR "User unknown" OR "Delivery Status Notification" OR undeliverable)')


async def search(page: Page, query: str, max_pages: int = 30) -> list[str]:
    q = urllib.parse.quote(query)
    seen: list[str] = []
    for n in range(1, max_pages + 1):
        await page.ev(f"location.hash='#search/{q}" + (f"/p{n}'" if n > 1 else "'"))
        ids: list[str] = []
        for _ in range(12):
            await asyncio.sleep(2)
            v = await page.ev(ROWS_JS)
            ids = json.loads(v) if isinstance(v, str) else []
            if ids and (n == 1 or any(i not in seen for i in ids)):
                break
            empty = await page.ev("!!document.querySelector('div[role=main] td.TC')")
            if empty:
                break
        new = [i for i in ids if i not in seen]
        if not new:
            break
        seen += new
    return seen


# ---------------------------------------------------------------- parsing

class _Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.out = []; self.skip = 0
    def handle_starttag(self, t, a):
        if t in ("br", "div", "p", "tr"): self.out.append("\n")
        if t in ("style", "script"): self.skip += 1
    def handle_endtag(self, t):
        if t in ("style", "script"): self.skip -= 1
    def handle_data(self, d):
        if not self.skip: self.out.append(d)


def to_text(h: str) -> str:
    p = _Text(); p.feed(h)
    t = "".join(p.out).replace("\xa0", " ")
    t = re.sub(r"[ \t]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n\n", t).strip()


def parse_thread(th: str, h: str) -> dict:
    m = re.search(r"<font size=\+1><b>(.*?)</b>", h, re.S)
    msgs = []
    for part in h.split('class="message"')[1:]:
        fm = re.search(r"<b>(.*?)</b>(?:&lt;)?([^<&]*@[^&>]*)", part)
        dm = re.search(r"<td align=right><font size=-1>(.*?)</font>", part)
        rc = re.search(r'class="recipient">(.*?)</font>', part, re.S)
        bm = re.search(r'<div style="overflow: hidden;">(.*)', part, re.S)
        body = to_text(bm.group(1)) if bm else ""
        body = re.split(r"\nOn .{5,80}wrote:|\n-{2,}\s*Original Message|\nFrom: .*\n(?:Sent|Date):",
                        body)[0].strip()
        rcpt = to_text(rc.group(1)) if rc else ""
        msgs.append({
            "from": H.unescape(fm.group(2)).strip().lower() if fm else "",
            "name": H.unescape(fm.group(1)).strip() if fm else "",
            "date": day(H.unescape(dm.group(1)) if dm else ""),
            "to": [a.lower() for a in re.findall(r"[\w.+'-]+@[\w-]+(?:\.[\w-]+)+", rcpt)],
            "body": body,
        })
    return {"th": th, "subject": H.unescape(m.group(1)) if m else "", "msgs": msgs}


def day(s: str) -> str:
    m = re.search(r"([A-Z][a-z]{2}) (\d{1,2}), (\d{4})", s)
    if not m:
        return ""
    return dt.datetime.strptime(" ".join(m.groups()), "%b %d %Y").date().isoformat()


def is_bounce(msg: dict) -> bool:
    return bool(DAEMON.search(msg["from"]) or DAEMON.search(msg["name"]))


# ---------------------------------------------------------------- read

async def read_mailbox(days: int, book: dict[str, str]) -> dict[str, dict]:
    import websockets
    ver = json.loads(OPENER.open(BASE + "/json/version", timeout=10).read())
    async with websockets.connect(ver["webSocketDebuggerUrl"], max_size=None,
                                  open_timeout=30) as ws:
        boot = Page(ws, None)
        r = await boot.rpc("Target.createTarget", {"url": "https://mail.google.com/mail/u/0/#inbox"}, sess=False)
        tgt = r["result"]["targetId"]
        r = await boot.rpc("Target.attachToTarget", {"targetId": tgt, "flatten": True}, sess=False)
        page = Page(ws, r["result"]["sessionId"])
        page.n = boot.n
        await page.rpc("Runtime.enable")
        await page.rpc("Target.activateTarget", {"targetId": tgt}, sess=False)
        try:
            for _ in range(20):
                await asyncio.sleep(1.5)
                title = await page.ev("document.title") or ""
                if "@" in title:
                    break
            if ME not in title:
                raise SystemExit(f"mail_sync: refusing — mailbox is {title!r}, not {ME}")

            hits: dict[str, dict] = {}
            fetched: set[str] = set()

            async def pull(ids, box="all"):
                for th in ids:
                    if (th, box) in fetched:
                        continue
                    fetched.add((th, box))
                    raw = await page.ev(f"({PT_JS})('{th}','{box}')")
                    if isinstance(raw, str):
                        absorb(parse_thread(th, raw), book, hits)

            await pull(await search(page, f"in:sent newer_than:{days}d"))

            # Replies that arrive as a NEW thread (e.g. a firm's reply tool rewrites
            # the subject) never show up in the Sent thread. Ask for them directly.
            sent_to = sorted({a for c in hits.values() for a in c["addresses"]})
            for i in range(0, len(sent_to), 20):
                chunk = sent_to[i:i + 20]
                await pull(await search(page, "-in:sent -in:drafts from:(" + " OR ".join(chunk) + ")", 5))
            await pull(await search(page, f"{DSN_QUERY} newer_than:{days}d", 5), "spam")
        finally:
            await boot.rpc("Target.closeTarget", {"targetId": tgt}, sess=False)
    return hits


def absorb(t: dict, book: dict[str, str], hits: dict[str, dict],
           mailbox: str = "gmail") -> None:
    mine = mbx.addresses(mailbox)
    for i, m in enumerate(t["msgs"]):
        if m["from"] in mine:
            for a in m["to"]:
                cid = book.get(a)
                if not cid:
                    continue
                c = hits.setdefault(cid, {"addresses": set(), "sent": [], "replies": [], "bounces": []})
                c["addresses"].add(a)
                c["sent"].append({"date": m["date"], "th": t["th"], "subject": t["subject"],
                                  "body": m["body"] if m.get("full_body", True) else "",
                                  "to": a, "mailbox": mailbox})
        elif is_bounce(m) or DSN_BODY.search(m["body"]):
            failed = [x.lower() for x in DSN_BODY.findall(m["body"])]
            prior = [p for p in t["msgs"][:i] if p["from"] in mine]
            for a in (failed or (prior[-1]["to"] if prior else [])):
                if a in book:
                    hits.setdefault(book[a], {"addresses": {a}, "sent": [], "replies": [], "bounces": []}) \
                        ["bounces"].append({"date": m["date"], "th": t["th"]})
        elif m["from"] in book:
            cid = book[m["from"]]
            c = hits.setdefault(cid, {"addresses": {m["from"]}, "sent": [], "replies": [], "bounces": []})
            invite = bool(re.search(r"^(Invitation|Accepted|Updated invitation):", t["subject"])
                          or re.search(r"meet\.google\.com|zoom\.us/j|teams\.microsoft\.com/l/meetup|calendly\.com",
                                       m["body"]))
            c["replies"].append({"date": m["date"], "th": t["th"], "invite": invite,
                                 "snippet": m["body"][:160], "mailbox": mailbox})


# ---------------------------------------------------------------- apply

def apply(hits: dict[str, dict], write: bool) -> dict:
    rep = {"stamped": [], "already": [], "replied": [], "bounced": [], "booked_hint": [],
           "missing": [], "double": []}
    ledger = mark_reply.load()
    by_id = {r["id"]: r for r in ledger}

    for cid, c in sorted(hits.items()):
        path = CONTACTS / f"{cid}.md"
        sends = sorted((s for s in c["sent"] if s["date"]),
                       key=lambda s: (s["date"], s.get("mailbox", "")))
        bounced = sorted(b["date"] for b in c["bounces"] if b["date"])
        dbl = mbx.double_first_touch(c)
        if dbl:
            rep["double"].append((cid, dbl))
        if sends:
            first = sends[0]
            if not path.exists():
                rep["missing"].append(cid)
            else:
                text, bom = mark_sent.read(path)
                if mark_sent.get_field(text, "first_touch"):
                    rep["already"].append(cid)
                else:
                    rep["stamped"].append((cid, first["date"], first["subject"]))
                    first_mb = first.get("mailbox", "gmail")
                    if write:
                        text, _ = mark_sent.set_field(text, "first_touch", first["date"])
                        text, _ = mark_sent.set_field(text, "last_touch", sends[-1]["date"])
                        text, _ = mark_sent.set_field(text, "first_touch_mailbox", first_mb)
                        text = add_touch(text, first["date"], first["subject"], first_mb)
                        mark_sent.write(path, text, bom)
                        mark_sent.register_outcome(
                            cid, path, text, first["date"], body=first["body"] or None,
                            # headline/template on the contact describe whatever is
                            # queued NOW; this row must describe what went out.
                            extra={"source": "mail_sync", "subject": first["subject"],
                                   "headline": first["subject"], "template": "manual-unqueued",
                                   "sent_to": first["to"], "touches": len(sends),
                                   "mailbox": first_mb,
                                   "bounced_at": bounced[0] if bounced else None})
        if bounced:
            rep["bounced"].append((cid, bounced[0]))
            if write and path.exists():
                text, bom = mark_sent.read(path)
                if not mark_sent.get_field(text, "email_bounced"):
                    dead = next(iter(sorted(c["addresses"])), "")
                    text, _ = mark_sent.set_field(text, "email_bounced", f'"{dead} {bounced[0]}"')
                    mark_sent.write(path, text, bom)
        replies = sorted((r for r in c["replies"] if r["date"]), key=lambda r: r["date"])
        if replies:
            rep["replied"].append((cid, replies[0]["date"], replies[0]["snippet"]))
            if any(r["invite"] for r in replies):
                rep["booked_hint"].append(cid)

    if write:
        ledger = mark_reply.load()
        by_id = {r["id"]: r for r in ledger}
        changed = False
        for cid, when in rep["bounced"]:
            r = by_id.get(cid)
            if r and not r.get("bounced_at"):
                r["bounced_at"] = when; changed = True
        for cid, when, _ in rep["replied"]:
            r = by_id.get(cid)
            if r and not r.get("replied_at"):
                r["replied_at"] = when; changed = True
        if changed:
            mark_reply.save(ledger)
        SYNC_LOG.parent.mkdir(parents=True, exist_ok=True)
        with SYNC_LOG.open("a", encoding="utf-8") as f:
            for cid, c in sorted(hits.items()):
                f.write(json.dumps({
                    "at": dt.datetime.now().isoformat(timespec="seconds"), "id": cid,
                    "sent": [s["date"] for s in c["sent"]],
                    "mailboxes": sorted({s.get("mailbox", "gmail") for s in c["sent"]}),
                    "replied": [r["date"] for r in c["replies"]],
                    "bounced": [b["date"] for b in c["bounces"]],
                    "threads": sorted({x["th"] for k in ("sent", "replies", "bounces") for x in c[k]}),
                }) + "\n")
    return rep


def add_touch(text: str, date: str, subject: str, mailbox: str = "gmail") -> str:
    where = "SHU Outlook" if mailbox == "outlook" else "Gmail"
    line = (f"- {date} - **First touch SENT** by Kenneth (email, \"{subject}\"). "
            f"Read back from {where} Sent by `bin/network/mail_sync.py`.")
    m = re.search(r"^## Touchpoints\s*$", text, re.M)
    if not m:
        return text.rstrip("\n") + "\n\n## Touchpoints\n\n" + line + "\n"
    return text[: m.end()] + "\n\n" + line + "\n" + text[m.end():].lstrip("\n")


def queue_collisions(hits: dict[str, dict]) -> list[tuple[str, str, str]]:
    """Queued first touches to people the mailbox says were already emailed."""
    q = OUTBOX / "st-emails.json"
    if not q.exists():
        return []
    out = []
    for it in json.loads(q.read_text(encoding="utf-8-sig")).get("emails", []):
        c = hits.get(it["id"])
        if c and c["sent"]:
            first = min((s["date"] for s in c["sent"] if s["date"]), default="?")
            out.append((it["id"], first, it.get("planned", "")))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--apply", action="store_true", help="write contact files + ledger")
    ap.add_argument("--days", type=int, default=400, help="Sent window (default 400)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--outlook", action="store_true",
                    help=f"also read SHU Outlook from {OUTLOOK_EXPORT.name} (connector export)")
    ap.add_argument("--outlook-only", action="store_true",
                    help="read only the Outlook export; do not open Gmail")
    a = ap.parse_args()

    book = address_book()
    g_hits: dict[str, dict] = {}
    if not a.outlook_only:
        launched = None if cdp_up() else launch()
        try:
            g_hits = asyncio.run(read_mailbox(a.days, book))
        finally:
            if launched:
                launched.terminate()
    o_hits, o_note = {}, ""
    if a.outlook or a.outlook_only:
        o_hits, o_note = read_outlook_export(book)
    # ONE ledger: merged on the contact slug, so a banker emailed from both
    # addresses is one contact with one first touch (the earliest).
    hits = mbx.merge_hits(g_hits, o_hits)

    rep = apply(hits, a.apply)
    coll = queue_collisions(hits)
    if a.json:
        print(json.dumps({**rep, "collisions": coll}, ensure_ascii=False, indent=1))
        return 0

    verb = "STAMPED" if a.apply else "WOULD STAMP"
    print(f"MAIL SYNC  {ME}  window {a.days}d  |  {len(book)} known addresses, "
          f"{len(hits)} contacts found in the mailbox" + ("" if a.apply else "  (dry run)"))
    print(f"\n{verb} FIRST TOUCH: {len(rep['stamped'])}")
    for cid, d, s in rep["stamped"]:
        print(f"  {d}  {cid:<28} {s[:60]}")
    print(f"\nALREADY STAMPED: {len(rep['already'])}")
    print(f"\nREPLIED: {len(rep['replied'])}")
    for cid, d, snip in rep["replied"]:
        tag = "  [invite/meeting link]" if cid in rep["booked_hint"] else ""
        print(f"  {d}  {cid:<28} {snip[:70]!r}{tag}")
    print(f"\nBOUNCED: {len(rep['bounced'])}")
    for cid, d in rep["bounced"]:
        print(f"  {d}  {cid}")
    if coll:
        print(f"\nQUEUED BUT ALREADY EMAILED: {len(coll)}  — make these follow-ups, not new first touches")
        for cid, first, planned in coll:
            print(f"  {cid:<28} first sent {first}, queued for {planned}")
    if rep["booked_hint"]:
        print("\nA meeting link is a hint, not a booking. Confirm, then:"
              "  py -3 bin/network/mark_reply.py <id> --booked")
    if rep["missing"]:
        print(f"\nIN BOOK BUT NO CONTACT FILE: {', '.join(rep['missing'])}")
    if o_note:
        print(f"\nSHU OUTLOOK: {o_note}")
    if rep["double"]:
        print(f"\nFIRST TOUCH FROM BOTH MAILBOXES: {len(rep['double'])}  -- the one thing this "
              "ledger exists to prevent. One first touch recorded (earliest); fix the habit.")
        for cid, boxes in rep["double"]:
            print(f"  {cid:<28} {' + '.join(boxes)}")
    return 0


def read_outlook_export(book: dict[str, str]) -> tuple[dict, str]:
    """SHU Outlook hits from the connector export. ({}, why) when it cannot be read."""
    if not OUTLOOK_EXPORT.exists():
        return {}, (f"NOT READ -- no {OUTLOOK_EXPORT.name}. In an outcry session: "
                    "'export SHU Outlook sent for the S&T ledger'.")
    try:
        export = json.loads(OUTLOOK_EXPORT.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        return {}, f"NOT READ -- export unreadable ({exc})"
    hits: dict[str, dict] = {}
    for t in mbx.outlook_threads(export):
        absorb(t, book, hits, mailbox="outlook")
    age = export.get("exported_at", "?")
    return hits, (f"{len(export.get('messages', []))} messages from export of {age}; "
                  f"{len(hits)} known contact(s) found")


if __name__ == "__main__":
    sys.exit(main())
