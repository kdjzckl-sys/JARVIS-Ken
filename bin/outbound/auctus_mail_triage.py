#!/usr/bin/env python3
"""Triage the Auctus mailbox (kenneth@auctussystemsops.com) back into lambo's ledger.

The Auctus twin of bin/network/mail_sync.py, which does this for
kenneth.lionel73@gmail.com on the S&T lane. Same shape: read the logged-in
browser profile over CDP, fetch every thread through Gmail's print view, and turn
the mailbox into facts the ledger can count.

Why this exists (TORQUE, 2026-10-27): 7 Auctus emails went out 10-20 and the
ledger has logged 0 replies since, because nothing reads the inbox. The older
`auctus_autosend.py replies` reads search-list snippets only: it cannot see
bounces, it cannot tell an out-of-office from a human, so it would write
`replied` for an auto-reply, and it ignores replies that land in Spam, Calendly
bookings, and mail Kenneth sends by hand.

What it does, per thread in the window:
  inbox + spam   every inbound thread is put in ONE bucket:
                   booking       Calendly "New Event" (the north-star event)
                   lead_reply    a human at a lead address or lead domain
                   lead_meeting  ... whose reply carries an invite / meeting link
                   opt_out       ... whose reply reads as stop / not interested
                   auto_reply    out-of-office / autoresponder (NOT a reply)
                   bounce        mailer-daemon / DSN for an address we emailed
                   unknown_human a person we have no lead record for (Kenneth reads)
                   system        vendors, notifications, no-reply senders
  sent           hand-sent mail to a lead address (e.g. the 10-27 second
                 touches) that the ledger has no email-sent row for.

READ-ONLY ON THE MAILBOX. It never clicks, composes, drafts, labels, archives or
sends. Classification is triage, not truth: keyword rules, wrong sometimes. The
failure worth avoiding is a confident wrong stage on a real person, so only
lead_reply / lead_meeting / opt_out move a stage (to `replied`, which is lambo
claiming the lead and the channel agents going silent). Everything else is a
`note` row. lambo owns every reply from there.

Chrome: launches its OWN headless Chrome on the sender profile
(`sender_profile` in gate.config.json) on a Chrome-chosen random port, extensions
off, and kills it afterwards: the same trust model as the transport (Ultron
P1-3). If the profile is already open (a live send is running, or Kenneth has it
open), Chrome exits and this refuses. Fails closed unless the mailbox title is
`sender_identity`.

    <venv python> bin/outbound/auctus_mail_triage.py              # report + triage sheet
    <venv python> bin/outbound/auctus_mail_triage.py --apply      # also write log.csv + suppression
    <venv python> bin/outbound/auctus_mail_triage.py --days 30

<venv python> = C:\\Users\\lionelke\\browser-use-agent\\.venv\\Scripts\\python.exe (has websockets).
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
sys.path.insert(0, str(HERE))
import auctus_autosend as au  # noqa: E402  (ledger, suppression, opt-out regex, config)

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
PROFILES = Path(r"C:\Users\lionelke\browser-use-agent\profiles")
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
SHEETS = REPO / "areas" / "auctus" / "lambo" / "inbox-triage"
TRIAGE_LOG = SHEETS / "triage.jsonl"   # no message bodies, ever
SOURCE = "torque:mail-triage"

EMAIL = re.compile(r"[\w.+'-]+@[\w-]+(?:\.[\w-]+)+")
DAEMON = re.compile(r"mailer-daemon|postmaster|mail delivery", re.I)
DSN_BODY = re.compile(r"Final-Recipient:\s*rfc822;\s*<?([\w.+'-]+@[\w.-]+)", re.I)
DSN_HINT = re.compile(r"address not found|wasn't delivered|could not be delivered|undeliverable|"
                      r"user unknown|mailbox unavailable|recipient address rejected|550[ -]5\.1\.1", re.I)
AUTO = re.compile(r"automatic reply|auto[- ]?reply|autoreply|out of (the )?office|\booo\b|"
                  r"away from (the|my) (office|desk)|currently (out|away|traveling|on vacation)|"
                  r"i am (out|away)|i'?m (out|away) (of|from|until)|limited access to (my )?e-?mail|"
                  r"will (respond|reply|return).{0,40}(when|upon|on) (i|my) return|"
                  r"this (is an )?automated (response|message)|do not reply to this", re.I)
MEETING = re.compile(r"^(Invitation|Accepted|Updated invitation):|meet\.google\.com|zoom\.us/j|"
                     r"teams\.microsoft\.com/l/meetup|calendly\.com", re.I)
SYSTEM_FROM = re.compile(r"no-?reply|noreply|donotreply|notifications?@|notify@|mailer@|bounce|"
                         r"@(google|accounts\.google|calendly|linkedin|vercel|cloudflare|github|stripe|"
                         r"canva|notion|slack|zoom|microsoft|apple|linktr\.ee|hubspot|mailchimp)\.", re.I)
# Our own CAN-SPAM footer, quoted back inside a reply, must never read as an opt-out.
OWN_FOOTER = re.compile(r"if you'?d rather not hear from me,?\s*reply stop and i won'?t write again\.?", re.I)
FREEMAIL = {"gmail.com", "yahoo.com", "aol.com", "outlook.com", "hotmail.com", "icloud.com",
            "msn.com", "live.com", "comcast.net", "verizon.net", "optonline.net", "me.com",
            "protonmail.com", "att.net", "ymail.com"}

ORDER = ["booking", "lead_meeting", "lead_reply", "opt_out", "bounce", "unknown_human",
         "auto_reply", "system"]
LABEL = {"booking": "CALENDLY BOOKINGS", "lead_meeting": "LEAD REPLIES WITH A MEETING LINK",
         "lead_reply": "LEAD REPLIES (human)", "opt_out": "OPT-OUTS (suppress)",
         "bounce": "BOUNCES (suppress)", "unknown_human": "PEOPLE WITH NO LEAD RECORD (read these)",
         "auto_reply": "AUTO-REPLIES / OUT OF OFFICE (not a reply)", "system": "SYSTEM / VENDOR"}


# ---------------------------------------------------------------- address book

def _walk_emails(x, out: set[str]) -> None:
    if isinstance(x, str):
        out.update(e.lower() for e in EMAIL.findall(x))
    elif isinstance(x, dict):
        for v in x.values():
            _walk_emails(v, out)
    elif isinstance(x, list):
        for v in x:
            _walk_emails(v, out)


def address_book() -> dict[str, str]:
    """lowercased address -> lead id. Sources, most authoritative first: what the
    transport sent (audit.jsonl), what cruise staged (every outbox), deals.json."""
    book: dict[str, str] = {}
    if au.AUDIT.exists():
        for line in au.AUDIT.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("to") and r.get("lead"):
                book.setdefault(str(r["to"]).lower(), r["lead"])
    for ob in sorted((REPO / "areas" / "auctus" / "cruise").glob("*/outbox.json")):
        try:
            d = json.loads(ob.read_text(encoding="utf-8-sig"))
        except Exception:
            continue
        for m in (d.get("messages", []) if isinstance(d, dict) else d):
            if isinstance(m, dict) and "@" in str(m.get("to")) and m.get("lead_slug"):
                book.setdefault(str(m["to"]).lower(), m["lead_slug"])
    try:
        d = json.loads((REPO / "areas/auctus/lambo/deals.json").read_text(encoding="utf-8-sig"))
        for deal in (d if isinstance(d, list) else d.get("deals", [])):
            found: set[str] = set()
            _walk_emails(deal, found)
            for e in found:
                book.setdefault(e, deal.get("id", ""))
    except Exception:
        pass
    me = au.cfg().get("sender_identity", "").lower()
    book.pop(me, None)
    return {k: v for k, v in book.items() if v}


def domain_book(book: dict[str, str]) -> dict[str, str]:
    """Business domain -> lead, only when exactly one lead uses that domain."""
    seen: dict[str, set[str]] = {}
    for addr, lead in book.items():
        dom = addr.rsplit("@", 1)[-1]
        if dom not in FREEMAIL:
            seen.setdefault(dom, set()).add(lead)
    return {d: next(iter(v)) for d, v in seen.items() if len(v) == 1}


# ---------------------------------------------------------------- parsing (as mail_sync)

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


def day(s: str) -> str:
    m = re.search(r"([A-Z][a-z]{2}) (\d{1,2}), (\d{4})", s)
    if not m:
        return ""
    return dt.datetime.strptime(" ".join(m.groups()), "%b %d %Y").date().isoformat()


def parse_thread(th: str, h: str) -> dict:
    m = re.search(r"<font size=\+1><b>(.*?)</b>", h, re.S)
    msgs = []
    for part in h.split('class="message"')[1:]:
        fm = re.search(r"<b>(.*?)</b>(?:&lt;)?([^<&]*@[^&>]*)", part)
        dm = re.search(r"<td align=right><font size=-1>(.*?)</font>", part)
        rc = re.search(r'class="recipient">(.*?)</font>', part, re.S)
        bm = re.search(r'<div style="overflow: hidden;">(.*)', part, re.S)
        full = to_text(bm.group(1)) if bm else ""
        body = re.split(r"\nOn .{5,80}wrote:|\n-{2,}\s*Original Message|\nFrom: .*\n(?:Sent|Date):",
                        full)[0].strip()
        rcpt = to_text(rc.group(1)) if rc else ""
        msgs.append({
            "from": H.unescape(fm.group(2)).strip().lower() if fm else "",
            "name": H.unescape(fm.group(1)).strip() if fm else "",
            "date": day(H.unescape(dm.group(1)) if dm else ""),
            "to": [a.lower() for a in EMAIL.findall(rcpt)],
            "body": body,
            "full": full,
        })
    return {"th": th, "subject": H.unescape(m.group(1)) if m else "", "msgs": msgs}


# ---------------------------------------------------------------- classification (pure)

def lead_for(addr: str, book: dict[str, str], doms: dict[str, str]) -> tuple[str, str]:
    """(lead id, how) for an address: exact match, else a single-lead business domain."""
    addr = addr.lower()
    if addr in book:
        return book[addr], "address"
    dom = addr.rsplit("@", 1)[-1]
    if dom in doms:
        return doms[dom], "domain"
    return "", ""


def classify(t: dict, me: str, book: dict[str, str], doms: dict[str, str]) -> dict | None:
    """One triage item for a thread, judged on its LATEST inbound message.
    None when the thread holds no inbound mail at all."""
    msgs = t["msgs"]
    inbound = [(i, m) for i, m in enumerate(msgs) if m["from"] and m["from"] != me]
    if not inbound:
        return None
    i, m = inbound[-1]
    subj = t["subject"]
    text = m["body"] or m["full"]
    item = {"th": t["th"], "date": m["date"], "from": m["from"], "name": m["name"],
            "subject": subj, "snippet": " ".join(text.split())[:160],
            "lead": "", "match": "", "address": m["from"]}

    # Bounce: a delivery-status notice. Recover the dead address from the DSN,
    # else from the last thing we sent in this thread.
    if DAEMON.search(m["from"]) or DAEMON.search(m["name"]) or DSN_BODY.search(m["full"]) \
            or (DSN_HINT.search(subj) and SYSTEM_FROM.search(m["from"])):
        failed = [x.lower() for x in DSN_BODY.findall(m["full"])]
        prior = [p for p in msgs[:i] if p["from"] == me]
        dead = failed or (prior[-1]["to"] if prior else [])
        dead = [a for a in dead if a != me]
        item["address"] = dead[0] if dead else ""
        item["lead"], item["match"] = lead_for(item["address"], book, doms) if dead else ("", "")
        item["bucket"] = "bounce"
        return item

    # Calendly booking: the north-star event.
    if "calendly" in m["from"] and re.match(r"\s*(new event|canceled|cancelled|rescheduled)", subj, re.I):
        inv = re.search(r"Invitee Email:?\s*\n?\s*([\w.+'-]+@[\w-]+(?:\.[\w-]+)+)", m["full"], re.I)
        item["address"] = inv.group(1).lower() if inv else ""
        item["lead"], item["match"] = lead_for(item["address"], book, doms) if inv else ("", "")
        item["bucket"] = "booking" if re.match(r"\s*new event", subj, re.I) else "system"
        if item["bucket"] == "system":
            item["snippet"] = ("CALENDLY " + subj)[:160]
        return item

    lead, how = lead_for(m["from"], book, doms)
    item["lead"], item["match"] = lead, how
    is_auto = bool(AUTO.search(subj) or AUTO.search(text[:600]))
    if lead:
        if is_auto:
            item["bucket"] = "auto_reply"
        elif au.OPT_OUT_RE.search(OWN_FOOTER.sub(" ", text)[:400]):
            item["bucket"] = "opt_out"
        elif MEETING.search(subj) or MEETING.search(text):
            item["bucket"] = "lead_meeting"
        else:
            item["bucket"] = "lead_reply"
        return item
    if is_auto or SYSTEM_FROM.search(m["from"]):
        item["bucket"] = "system" if not is_auto else "auto_reply"
        return item
    item["bucket"] = "unknown_human"
    return item


def hand_sends(t: dict, me: str, book: dict[str, str]) -> list[dict]:
    """Messages FROM the mailbox to a lead address, as read back from Sent."""
    out = []
    for m in t["msgs"]:
        if m["from"] != me:
            continue
        for a in m["to"]:
            if a in book:
                out.append({"th": t["th"], "date": m["date"], "to": a, "lead": book[a],
                            "subject": t["subject"]})
    return out


# ---------------------------------------------------------------- browser (own Chrome, read-only)

class Refused(Exception):
    pass


def launch(profile: str) -> tuple[subprocess.Popen, str]:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,39}", profile):
        raise Refused(f"sender_profile {profile!r} is not a plain profile slug")
    pdir = PROFILES / profile
    port_file = pdir / "DevToolsActivePort"
    try:
        port_file.unlink()
    except FileNotFoundError:
        pass
    proc = subprocess.Popen([str(CHROME), "--headless=new", f"--user-data-dir={pdir}",
                             "--remote-debugging-port=0", "--disable-extensions", "--no-first-run",
                             "--no-default-browser-check", "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(40):
            time.sleep(0.5)
            if proc.poll() is not None:
                raise Refused("Chrome exited at launch: the profile is open elsewhere "
                              "(a live send running, or Kenneth's window). Re-run after it closes.")
            if port_file.exists():
                first = port_file.read_text(encoding="utf-8").splitlines()[:1]
                if first and first[0].strip().isdigit():
                    base = f"http://127.0.0.1:{int(first[0])}"
                    OPENER.open(base + "/json/version", timeout=6).read()
                    return proc, base
        raise Refused("Chrome did not publish a DevTools port within 20s")
    except BaseException:
        stop(proc)
        raise


def stop(proc: subprocess.Popen | None) -> None:
    if proc is None:
        return
    try:
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True, timeout=20)
    except Exception:
        proc.kill()


class Page:
    def __init__(self, ws):
        self.ws, self.i = ws, 0

    async def ev(self, expr):
        self.i += 1
        mid = self.i
        await self.ws.send(json.dumps({"id": mid, "method": "Runtime.evaluate", "params": {
            "expression": expr, "returnByValue": True, "awaitPromise": True}}))
        while True:
            m = json.loads(await asyncio.wait_for(self.ws.recv(), 60))
            if m.get("id") == mid:
                return m.get("result", {}).get("result", {}).get("value")


ROWS_JS = r"""JSON.stringify(Array.from(document.querySelectorAll('div[role=main] tr.zA'))
 .map(r=>{const s=r.querySelector('[data-legacy-thread-id]');return s?s.getAttribute('data-legacy-thread-id'):null})
 .filter(Boolean))"""
PT_JS = r"""(async (th,box)=>{const r=await fetch('/mail/u/0/?ui=2&view=pt&search='+box+'&th='+th,{credentials:'include'});return await r.text()})"""


async def search(page: Page, query: str, max_pages: int) -> list[str]:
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
            if await page.ev("!!document.querySelector('div[role=main] td.TC')"):
                break
        new = [i for i in ids if i not in seen]
        if not new:
            break
        seen += new
    return seen


async def read_mailbox(base: str, me: str, days: int) -> tuple[list[dict], list[dict]]:
    import websockets
    r = json.loads(OPENER.open(urllib.request.Request(
        base + "/json/new?" + urllib.parse.quote("https://mail.google.com/mail/u/0/#inbox", safe=""),
        method="PUT"), timeout=25).read())
    inbound: dict[str, dict] = {}
    sent: dict[str, dict] = {}
    async with websockets.connect(r["webSocketDebuggerUrl"], max_size=None, open_timeout=30) as ws:
        page = Page(ws)
        title = ""
        for _ in range(20):
            await asyncio.sleep(1.5)
            title = await page.ev("document.title") or ""
            if "@" in title:
                break
        found = EMAIL.search(title)
        if not found or found.group(0).lower() != me:
            raise Refused(f"mailbox is {title!r}, not {me}")

        async def pull(ids, box, into):
            for th in ids:
                if th in inbound or th in into:
                    continue
                raw = await page.ev(f"({PT_JS})('{th}','{box}')")
                if isinstance(raw, str) and 'class="message"' in raw:
                    into[th] = parse_thread(th, raw)

        await pull(await search(page, f"in:inbox newer_than:{days}d", 6), "all", inbound)
        await pull(await search(page, f"in:spam newer_than:{days}d", 2), "spam", inbound)
        await pull(await search(page, f"in:sent newer_than:{days}d", 4), "all", sent)
    return list(inbound.values()), list(sent.values())


# ---------------------------------------------------------------- report + apply

def ledger_rows(items: list[dict], sends: list[dict], titles: dict[str, str],
                logged_notes: str, replied: set[str], logged_sends: set[tuple[str, str]],
                supp: set[str]) -> tuple[list[list[str]], list[str]]:
    """Pure: the log.csv rows and suppression lines an --apply would write.
    Idempotent on the thread id (`th=` in notes) and on (company, date) for sends."""
    rows: list[list[str]] = []
    new_supp: list[str] = []
    for it in items:
        tag = f"th={it['th']}"
        if tag in logged_notes:
            continue
        company = titles.get(it["lead"], it["lead"]) if it["lead"] else ""
        when = it["date"] or au.today()
        b = it["bucket"]
        if b in ("lead_reply", "lead_meeting", "opt_out") and company:
            if company.lower() not in replied:
                rows.append([when, company, "stage-change", "contacted", "replied", "", SOURCE,
                             f"{b} in Auctus inbox from {it['from']} ({it['match']} match); {tag}. lambo owns it now."])
                replied.add(company.lower())
            else:
                rows.append([when, company, "note", "", "", "", SOURCE,
                             f"another {b} from {it['from']}; {tag}"])
        elif b == "auto_reply" and company:
            rows.append([when, company, "note", "", "", "", SOURCE,
                         f"auto-reply / out-of-office from {it['from']}, NOT a reply, stage unchanged; {tag}"])
        elif b == "bounce" and it["address"]:
            rows.append([when, company or it["address"], "note", "", "", "", SOURCE,
                         f"BOUNCED {it['address']}: address is dead, suppressed; {tag}"])
        elif b == "booking":
            rows.append([when, company or it["address"] or "(unmatched invitee)", "note", "", "", "", SOURCE,
                         f"CALENDLY BOOKING invitee={it['address'] or '?'}: {it['subject'][:80]}; {tag}"])
        else:
            continue
        logged_notes += " " + tag
        if b in ("opt_out", "bounce") and it["address"] and it["address"] not in supp:
            new_supp.append(f"{it['address']}  # {'opt-out reply' if b == 'opt_out' else 'bounced'} "
                            f"{when} (mail-triage {tag})")
            supp.add(it["address"])
    for s in sends:
        company = titles.get(s["lead"], s["lead"])
        key = (company.lower(), s["date"])
        if not s["date"] or key in logged_sends:
            continue
        logged_sends.add(key)
        rows.append([s["date"], company, "email-sent", "", "", "", "kenneth:manual",
                     f"read back from Auctus Sent by mail-triage; to={s['to']}; subject={s['subject'][:80]}; th={s['th']}"])
    return rows, new_supp


def sheet(items: list[dict], sends_new: list[list[str]], me: str, days: int, applied: bool) -> str:
    now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    out = [f"# Auctus inbox triage, {now} ET", "",
           f"Mailbox `{me}`, last {days} days. Read-only pass by `bin/outbound/auctus_mail_triage.py`. "
           + ("Ledger rows written (`--apply`)." if applied else "Dry run: nothing written to log.csv."),
           "Classification is keyword triage, not truth. Every reply is lambo's; nothing here sent anything.", ""]
    for b in ORDER:
        grp = [i for i in items if i["bucket"] == b]
        if not grp or b == "system":
            continue
        out += [f"## {LABEL[b]} ({len(grp)})", ""]
        for it in sorted(grp, key=lambda x: x["date"], reverse=True):
            who = it["lead"] or "-"
            out.append(f"- **{it['date']}** `{it['from']}` lead: {who} ({it['match'] or 'no match'}). "
                       f"\"{it['subject'][:70]}\": {it['snippet'][:140]}")
        out.append("")
    sysn = sum(1 for i in items if i["bucket"] == "system")
    out += [f"System / vendor threads: {sysn} (not listed).", ""]
    if sends_new:
        out += [f"## Hand-sent to leads, not yet in the ledger ({len(sends_new)})", ""]
        out += [f"- {r[0]} {r[1]}: {r[7]}" for r in sends_new]
        out += ["", "Heads-up: `auctus_autosend.py watch` treats hand-sent lead mail with no CLICKING row as "
                "a rogue send and writes the KILLSWITCH. Don't run `watch` within 3 days of hand sends "
                "without expecting that.", ""]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], allow_abbrev=False)
    ap.add_argument("--apply", action="store_true", help="write log.csv rows + suppression")
    ap.add_argument("--days", type=int, default=21)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    c = au.cfg()
    me = c["sender_identity"].lower()
    book = address_book()
    doms = domain_book(book)
    proc, base = launch(c["sender_profile"])
    try:
        threads, sent_threads = asyncio.run(read_mailbox(base, me, a.days))
    finally:
        stop(proc)

    items = [x for x in (classify(t, me, book, doms) for t in threads) if x]
    sends = [s for t in sent_threads for s in hand_sends(t, me, book)]
    titles = au.deal_titles()
    logrows = au.log_rows()
    notes = " ".join(r.get("notes") or "" for r in logrows)
    replied = au.replied_companies()
    logged_sends = {((r.get("company") or "").lower(), r.get("date") or "")
                    for r in logrows if r.get("event") == "email-sent"}
    rows, supp_lines = ledger_rows(items, sends, titles, notes, set(replied), logged_sends, au.suppressed())
    send_rows = [r for r in rows if r[2] == "email-sent"]

    SHEETS.mkdir(parents=True, exist_ok=True)
    md = sheet(items, send_rows, me, a.days, a.apply)
    path = SHEETS / f"{dt.date.today().isoformat()}.md"
    path.write_text(md + "\n", encoding="utf-8")
    with TRIAGE_LOG.open("a", encoding="utf-8") as fh:
        for it in items:
            fh.write(json.dumps({"at": dt.datetime.now().isoformat(timespec="seconds"),
                                 **{k: it[k] for k in ("th", "date", "bucket", "from", "lead", "match", "address")}})
                     + "\n")
    if a.apply:
        if rows:
            au.append_log(rows)
        if supp_lines:
            with au.SUPPRESSION.open("a", encoding="utf-8") as fh:
                for l in supp_lines:
                    fh.write(l + "\n")

    if a.json:
        print(json.dumps({"items": items, "rows": rows, "suppress": supp_lines}, ensure_ascii=False, indent=1))
        return 0
    counts = {b: sum(1 for i in items if i["bucket"] == b) for b in ORDER}
    print(f"AUCTUS MAIL TRIAGE  {me}  {a.days}d  |  {len(threads)} inbound threads, "
          f"{len(sent_threads)} sent threads, {len(book)} known lead addresses")
    print("  " + "  ".join(f"{b}={n}" for b, n in counts.items()))
    print(f"ledger rows {'written' if a.apply else 'pending (--apply)'}: {len(rows)}   "
          f"suppressions: {len(supp_lines)}   sheet: {path.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refused as e:
        print(f"REFUSED: {e}")
        sys.exit(2)
