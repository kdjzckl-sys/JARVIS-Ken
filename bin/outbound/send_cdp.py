#!/usr/bin/env python3
"""Gmail-over-CDP transport: sends gate-authorized Auctus mail from
kenneth.lionel73@gmail.com by driving the browser-use Chrome profile.

Why this exists: Kenneth, 2026-09-28, ruled that auto-send is acceptable and
that the mailbox is kenneth.lionel73@gmail.com driven through the headless
browser profile, with no app password (decisions/2026-09-28-auctus-email-auto-send.md).
send_gmail.py (SMTP + app password) is therefore not the transport.

TRUST MODEL (rebuilt after Ultron's 2026-09-28 NO-GO,
JARVIS/wiki/raw/agents/ultron/2026-09-28-auctus-autosend-cdp.md):

  * P0-1: the authorized set is NOT trusted. The SMTP transport had a secret
    (the app password) that agents did not hold; this one drives a logged-in
    session, so a hand-made '*.authorized.json' would otherwise be a full send
    capability. Every message is re-run through the gate's own checks (lead
    provenance, suppression, CAN-SPAM, guessed patterns) and the human-voice
    rule immediately before it is sent. The daily cap is re-counted from
    transport records that actually went out (CLICKING/SENT/UNCONFIRMED), not
    from gate ALLOWs. There is no flag that skips the send window.
  * P1-1: a CLICKING record is written to the audit log AND the receipt
    (atomically) BEFORE the Send click. A crash, kill or reconcile failure
    after a click can therefore never lead to a second send: every later run
    treats CLICKING as already emailed.
  * P1-3: the transport launches its OWN Chrome for each batch, on a random
    port chosen by Chrome (--remote-debugging-port=0, read back from the
    profile's DevToolsActivePort file that this process's Chrome wrote), with
    no --remote-allow-origins, and kills it when the batch ends. It never
    attaches to a Chrome someone else left listening on 9222. If the profile is
    already open in another Chrome, it refuses.

Per message, in the compose window itself: the To field must hold EXACTLY the
authorized address and nothing else; the subject box must match; the body in
the editor must contain the physical address and the opt-out line. Otherwise
it is not sent. After the batch, the Sent folder is the fact: a click only
counts as SENT once the subject is found there.

Run with the browser-use venv (it has `websockets`):
  C:\\Users\\lionelke\\browser-use-agent\\.venv\\Scripts\\python.exe bin/outbound/send_cdp.py --authorized <f.authorized.json> [--live]
"""

from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import json
import os
import random
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import send_gmail as sg  # noqa: E402  (shared contract: config, authorized set, audit, receipt)
import send_gate as gate  # noqa: E402  (the gate's own checks, re-run per message)
from human_voice import MAX_BATCH_SHARE, batch_boilerplate, check_voice  # noqa: E402

try:
    import websockets
except ModuleNotFoundError:
    websockets = None  # dry run still works; live refuses in preflight

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

# The system proxy intercepts localhost; an explicit empty ProxyHandler is the
# only reliable way to reach the debug port on this box.
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
PROFILES = Path(r"C:\Users\lionelke\browser-use-agent\profiles")
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
CDP = ""  # set by launch_chrome(); never a fixed port

WINDOW = (dt.time(8, 30), dt.time(17, 30))
GAP_SEC = (45, 150)
WS_TIMEOUT = 30
# Transport records that mean "this address may have received mail".
TX_DECISIONS = ("CLICKING", "SENT", "UNCONFIRMED")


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


def in_window(now: dt.datetime | None = None) -> bool:
    t = to_eastern(now or dt.datetime.now(dt.timezone.utc))
    return t.weekday() < 5 and WINDOW[0] <= t.time() <= WINDOW[1]


def http(method: str, path: str, timeout: int = 25) -> str:
    req = urllib.request.Request(CDP + path, method=method)
    return OPENER.open(req, timeout=timeout).read().decode("utf-8", "replace")


def preflight(requested_live: bool) -> tuple[bool, list[str]]:
    blockers: list[str] = []
    if not requested_live:
        blockers.append("--live not passed")
    if os.environ.get("AUCTUS_ALLOW_SEND") != "1":
        blockers.append("AUCTUS_ALLOW_SEND != 1")
    if sg.KILLSWITCH.exists():
        blockers.append("killswitch present")
    if websockets is None:
        blockers.append("websockets missing (run with browser-use-agent\\.venv python)")
    if not in_window():
        blockers.append("outside send window (weekdays 08:30-17:30 ET)")
    return (not blockers), blockers


# ------------------------------------------------------------ P0-1 re-verify

def transported_today() -> int:
    """Messages that may actually have gone out today, from transport records."""
    n, stamp = 0, sg.now().date().isoformat()
    if not sg.AUDIT_LOG.exists():
        return 0
    for line in sg.AUDIT_LOG.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except Exception:
            n += 1  # unparseable counts against the cap
            continue
        if r.get("decision") == "CLICKING" and str(r.get("ts", "")).startswith(stamp):
            n += 1
    return n


def reverify(messages: list[dict], exclude: Path) -> tuple[list[dict], list[tuple[dict, list[str]]]]:
    """Re-run the gate's checks and the voice rule on every message. The
    authorized file proves nothing on its own. History excludes this batch's
    own file, or every message would match itself."""
    cfg = gate.load_config()                       # raises Denied on null address
    suppressed = gate.load_suppression()
    verified = gate.load_verified_recipients("auctus")
    addr = str(cfg.get("physical_address") or "")
    shares = batch_boilerplate([str(m.get("body", "")) for m in messages], addr,
                               history=gate.recent_bodies(exclude=exclude))
    book = lead_book()
    hist = lead_history(book)
    ok: list[dict] = []
    bad: list[tuple[dict, list[str]]] = []
    for i, m in enumerate(messages):
        if not isinstance(m, dict):
            bad.append(({}, ["not an object"]))
            continue
        allowed, reasons, _ = gate.check_message(m, i, cfg, suppressed, verified)
        voice = check_voice(str(m.get("subject", "")), str(m.get("body", "")), addr)
        if shares[i] > MAX_BATCH_SHARE:
            voice.append(f"{shares[i]:.0%} shared with this batch or recent batches")
        stage = reply_state_problem(m, book, hist)
        if allowed and not voice and not stage:
            ok.append(m)
        else:
            bad.append((m, reasons + [f"reads like AI: {v}" for v in voice] + ([stage] if stage else [])))
    return ok, bad


# ------------------------------------------------------------ P1-2 reply guard
# Ultron 2026-10-21 P1-2 (os/forge/audits/2026-10-21-send-cdp.md): a follow-up
# must never reach someone who already wrote back. Two layers, both failing
# toward no-send:
#   1. the ledger: the lead's stage in deals.json and every stage-change in
#      lambo's log.csv, matched by lead SLUG (log.csv carries titles, and a
#      title that differs by one character used to switch the skip off);
#   2. the channel's own truth: one Gmail search per message, immediately
#      before compose, in the mailbox that is about to send. Any hit, and any
#      inconclusive search, holds the message for lambo.

DEALS = sg.REPO / "areas" / "auctus" / "lambo" / "deals.json"
LAMBO_LOG = sg.REPO / "areas" / "auctus" / "lambo" / "log.csv"
SIDECAR = gate.SIDECAR                     # bosch's channels.json: second contacts live here
OPEN_STAGES = ("sourced", "contacted")     # the only stages outbound may touch (dyno's rule)
# RG2-2/RG2-6: every w43 first touch was a call or voicemail. A callback is most
# likely, and least likely to be logged yet, in the first few business days, so
# a follow-up waits this long after the last logged touch. gate.config.json
# `followup_min_business_days` overrides it.
FOLLOWUP_MIN_BUSINESS_DAYS = 3
# log.csv events that count as a touch for that window (RG3-1). `drafted`,
# `routed` and `email-send-failed` never reached the lead, so they don't.
TOUCH_EVENTS = frozenset({"email-sent", "call", "note"})
FREEMAIL = frozenset({
    "gmail.com", "googlemail.com", "yahoo.com", "ymail.com", "rocketmail.com", "hotmail.com",
    "outlook.com", "live.com", "msn.com", "aol.com", "icloud.com", "me.com", "mac.com",
    "comcast.net", "verizon.net", "optonline.net", "att.net", "sbcglobal.net", "bellsouth.net",
    "cox.net", "charter.net", "earthlink.net", "protonmail.com", "proton.me", "gmx.com",
    "mail.com", "zoho.com", "yandex.com", "fastmail.com", "hey.com"})


def _key(s: object) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(s or "").lower())


def lead_book() -> dict:
    """slug -> deal, title-key -> slug, and email -> every slug that owns it
    (deals.json channels.email, plus bosch's sidecar, where second contacts live)."""
    try:
        d = json.loads(DEALS.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise sg.Refused(f"deals.json unreadable ({exc!r}); cannot check reply state. Refusing.")
    deals = d if isinstance(d, list) else d.get("deals", [])
    by_slug, by_title, owners = {}, {}, {}
    for x in deals:
        if not isinstance(x, dict) or not x.get("id"):
            continue
        slug = str(x["id"])
        by_slug[slug] = x
        by_title.setdefault(_key(x.get("title")), slug)
        ch = x.get("channels") if isinstance(x.get("channels"), dict) else {}
        e = str(ch.get("email") or "").strip().lower()
        if "@" in e:
            owners.setdefault(e, set()).add(slug)
    try:
        side = json.loads(SIDECAR.read_text(encoding="utf-8-sig")) if SIDECAR.exists() else {}
    except Exception as exc:
        raise sg.Refused(f"enrichment sidecar unreadable ({exc!r}); cannot bind address to lead. Refusing.")
    for lid, rec in (side.get("leads") or {}).items():
        em = ((rec or {}).get("channels") or {}).get("email") or {}
        e = str((em.get("value") if isinstance(em, dict) else "") or "").strip().lower()
        if "@" in e:
            owners.setdefault(e, set()).add(str(lid))
    return {"by_slug": by_slug, "by_title": by_title, "owners": owners}


def business_days_since(last: str, today: str) -> int:
    """Weekdays d with last < d <= today."""
    a, b = dt.date.fromisoformat(last), dt.date.fromisoformat(today)
    n, d = 0, a
    while d < b:
        d += dt.timedelta(days=1)
        n += d.weekday() < 5
    return n


def followup_min_days() -> int:
    try:
        v = json.loads(sg.CONFIG_PATH.read_text(encoding="utf-8-sig")).get("followup_min_business_days")
        return max(1, int(v)) if v is not None else FOLLOWUP_MIN_BUSINESS_DAYS
    except Exception:
        return FOLLOWUP_MIN_BUSINESS_DAYS


def _slug_for(company: str, book: dict) -> str | None:
    if company in book["by_slug"]:
        return company
    return book["by_title"].get(_key(company))


def lead_history(book: dict) -> dict[str, dict]:
    """Per slug: every non-open stage it has ever moved to, and the last date it
    was touched (moved to contacted, or emailed)."""
    hist: dict[str, dict] = {}
    rows: list[dict] = []
    if LAMBO_LOG.exists():
        import csv
        try:
            rows = list(csv.DictReader(LAMBO_LOG.open(encoding="utf-8-sig", newline="")))
        except Exception as exc:
            raise sg.Refused(f"lambo log.csv unreadable ({exc!r}); cannot check reply state. Refusing.")
    for r in rows:
        slug = _slug_for(str(r.get("company") or "").strip(), book)
        if not slug:
            continue
        h = hist.setdefault(slug, {"responded": set(), "last_touch": ""})
        ev, to_stage = (r.get("event") or "").strip(), (r.get("to_stage") or "").strip().lower()
        if ev == "stage-change" and to_stage and to_stage not in OPEN_STAGES:
            h["responded"].add(to_stage)
        # RG3-1 (Ultron re-gate 2026-10-22): a callback is usually logged as a
        # `note` or `call` row, not a stage change, so those start the window too.
        # Log a callback that is a reply as stage-change -> replied (that ends it).
        if ev in TOUCH_EVENTS or (ev == "stage-change" and to_stage == "contacted"):
            h["last_touch"] = max(h["last_touch"], str(r.get("date") or "")[:10])
    return hist


def _stage(book: dict, slug: str) -> str:
    return str(book["by_slug"][slug].get("stage") or "").strip().lower()


def _response_problem(slug: str, book: dict, hist: dict) -> str | None:
    """Applies to EVERY lead that owns the address: a reply on any duplicate
    record is still a reply."""
    if slug not in book["by_slug"]:
        return f"lead {slug!r} owns this address but has no deals.json record to check reply state against"
    stage = _stage(book, slug)
    if stage not in OPEN_STAGES:
        return f"lead {slug} stage is {stage or 'blank'!r}: lambo owns this lead, no automated touch"
    h = hist.get(slug) or {"responded": set(), "last_touch": ""}
    if h["responded"]:
        return (f"lead {slug} has moved to {sorted(h['responded'])} before: a response is on record, "
                "hand to lambo")
    return None


def reply_state_problem(m: dict, book: dict, hist: dict, today: str | None = None,
                        min_days: int | None = None) -> str | None:
    """None if the ledger allows this message; otherwise the reason it doesn't.
    RG2-3: the address is bound to its lead. Every lead that owns `to` is
    checked, and a `lead_slug` that doesn't own `to` is refused."""
    to = str(m.get("to") or "").strip().lower()
    slug = str(m.get("lead_slug") or "")
    owners = book["owners"].get(to, set())
    if not owners:
        return "address is not any lead's own email (deals.json or bosch sidecar); cannot check reply state"
    if slug and slug not in owners:
        return f"lead_slug {slug!r} does not own {to} (owned by {sorted(owners)}); refusing the mismatch"
    for s in sorted(owners):
        p = _response_problem(s, book, hist)
        if p:
            return p
    if str(m.get("touch") or "").lower() != "followup":
        return None
    # The follow-up rules bind the lead being followed up (or, with no slug,
    # any owner). The callback window counts from the newest touch on ANY owner,
    # so a duplicate deal record can't hide a recent call.
    named = [slug] if slug else sorted(owners)
    if not any(_stage(book, s) == "contacted" for s in named):
        return f"follow-up to {'/'.join(named)}, never recorded as contacted"
    last = max((hist.get(s) or {}).get("last_touch", "") for s in owners)
    if not last:
        return f"follow-up to {'/'.join(named)} with no dated first touch in lambo's log"
    today = today or sg.now().date().isoformat()
    min_days = followup_min_days() if min_days is None else min_days
    n = business_days_since(last, today)
    if n < min_days:
        return (f"follow-up only {n} business day(s) after the last touch ({last}); "
                f"wait {min_days} so a callback can land and be logged")
    return None


def inbound_query(to: str, address_only: bool | None = None) -> str:
    """Everything this address (or, for a company domain, anyone at it) ever
    sent us, spam and trash included: an old reply is still a reply. The
    address is quoted (RG2-4) so a leading '-' can't turn into a negation."""
    to = to.strip().lower()
    dom = to.rsplit("@", 1)[-1]
    if address_only is None:
        address_only = dom in FREEMAIL
    who = f'"{to}"' if address_only else f'"{to}" OR @{dom}'
    return f"in:anywhere from:({who})"


SEARCH_STATE = r"""(function(){
  var vis=function(e){return !!(e.offsetParent||e.getClientRects().length);};
  var mains=[].slice.call(document.querySelectorAll('[role="main"]')).filter(vis);
  if(!mains.length)return {ready:false,hash:location.hash};
  var rows=[],txt='';
  mains.forEach(function(mn){
    txt+=' '+(mn.innerText||'');
    [].slice.call(mn.querySelectorAll('tr.zA')).filter(vis).forEach(function(r){
      rows.push([].slice.call(r.querySelectorAll('[email]')).map(function(e){
        return (e.getAttribute('email')||'').toLowerCase();}));});});
  return {ready:true,hash:location.hash,rows:rows,
          empty:/No messages matched your search/i.test(txt)};})()"""


def read_search(v: object, to: str) -> bool | None:
    """True = inbound from this sender exists. False = Gmail says nothing matched.
    None = not loaded or not readable yet (the caller treats a final None as a hold)."""
    if not isinstance(v, dict) or not v.get("ready"):
        return None
    if not str(v.get("hash") or "").startswith("#search"):
        return None
    to = to.strip().lower()
    dom = to.rsplit("@", 1)[-1]

    def match(e: str) -> bool:
        return e == to or (dom not in FREEMAIL and (e.endswith("@" + dom) or e.endswith("." + dom)))

    rows = v.get("rows") or []
    if any(any(match(str(e)) for e in (r or [])) for r in rows):
        return True
    if v.get("empty") and not rows:
        return False
    return None


async def inbound_exists(to: str, tries: int = 15, every: float = 2.0,
                         address_only: bool | None = None) -> tuple[bool | None, str]:
    """A hit returns at once. A clean answer counts only after two consecutive
    empty reads at least `every` seconds apart (RG2-5), so a "no match" painted
    before the server answers can't send."""
    q = inbound_query(to, address_only)
    tid, wsurl = await open_tab("https://mail.google.com/mail/u/0/#search/" + urllib.parse.quote(q))
    try:
        async with websockets.connect(wsurl, max_size=None, open_timeout=WS_TIMEOUT) as ws:
            p = Page(ws)
            empties = 0
            for _ in range(tries):
                await asyncio.sleep(every)
                got = read_search(await p.ev(SEARCH_STATE), to)
                if got is True:
                    return True, q
                empties = empties + 1 if got is False else 0
                if empties >= 2:
                    return False, q
            return None, q
    finally:
        close_tab(tid)


async def positive_control(sender: str) -> None:
    """RG2-1: prove the search can see a known hit before trusting any clean
    result. Two probes, each of which must hit:
      1. a random address on the sender's own domain, which can match only
         through the `OR @domain` term (Kenneth's own mail is from that domain);
      2. the sender's own address, alone and quoted, which is the exact form
         used for free-mail leads.
    If either comes back anything but a hit, the batch is refused."""
    sender = sender.strip().lower()
    dom = sender.rsplit("@", 1)[-1]
    probes = [(sender, True)]
    if dom not in FREEMAIL:
        import secrets
        probes.insert(0, (f"zz-control-{secrets.token_hex(3)}@{dom}", False))
    for addr, only in probes:
        try:
            hit, q = await inbound_exists(addr, address_only=only)
        except Exception as exc:
            hit, q = None, f"error {exc!r}"
        if hit is not True:
            raise sg.Refused(f"reply-guard positive control failed ({hit!r} on {q}): the inbox check "
                             "cannot see a known hit, so a clean result would mean nothing. Holding the batch.")


# ------------------------------------------------------------ P1-3 own Chrome

def profile_dir() -> Path:
    """The sending Chrome profile, named by `sender_profile` in gate.config.json
    (2026-10-15: sender moved to the Workspace mailbox). A bare slug, never a
    path, so the config cannot point Chrome at an arbitrary directory."""
    name = str(sg.load_config().get("sender_profile") or "")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,39}", name):
        raise sg.Refused(f"sender_profile {name!r} is not a plain profile slug")
    return PROFILES / name


def launch_chrome(headed: bool = False) -> subprocess.Popen:
    global CDP
    PROFILE_DIR = profile_dir()
    port_file = PROFILE_DIR / "DevToolsActivePort"
    try:
        port_file.unlink()
    except FileNotFoundError:
        pass
    # --disable-extensions (re-audit N-1): the profile carries 18 extensions,
    # two with the `debugger` permission and several that read every page. None
    # of them belongs inside a session that is about to click Send.
    args = [str(CHROME), f"--user-data-dir={PROFILE_DIR}", "--remote-debugging-port=0",
            "--disable-extensions", "--no-first-run", "--no-default-browser-check", "about:blank"]
    if not headed:
        args.insert(1, "--headless=new")
    proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Re-audit N-2: any failure between Popen and return must not leave a
    # headless Chrome with an open debug port behind.
    try:
        for _ in range(40):
            time.sleep(0.5)
            if proc.poll() is not None:
                raise sg.Refused("Chrome exited at launch: the profile is probably open in another "
                                 "Chrome. Close it and re-run.")
            if port_file.exists():
                first = port_file.read_text(encoding="utf-8").splitlines()[:1]
                if first and first[0].strip().isdigit():
                    CDP = f"http://127.0.0.1:{int(first[0])}"
                    json.loads(http("GET", "/json/version", timeout=6))
                    return proc
        raise sg.Refused("Chrome did not publish a DevTools port within 20s; refusing.")
    except BaseException:
        stop_chrome(proc)
        raise


def stop_chrome(proc: subprocess.Popen | None) -> None:
    if proc is None:
        return
    try:
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                       capture_output=True, timeout=20)
    except Exception:
        proc.kill()


class Page:
    def __init__(self, ws):
        self.ws, self.i, self.ctx = ws, 0, []

    async def cmd(self, method, params=None):
        self.i += 1
        mid = self.i
        await self.ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
        while True:
            m = json.loads(await asyncio.wait_for(self.ws.recv(), WS_TIMEOUT))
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
    """The account Gmail shows, read from the tab title
    ('Inbox (3) - someone@gmail.com - Gmail')."""
    tid, wsurl = await open_tab("https://mail.google.com/mail/u/0/#inbox")
    try:
        async with websockets.connect(wsurl, max_size=None, open_timeout=WS_TIMEOUT) as ws:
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

# Every recipient chip in the compose dialog (To, Cc and Bcc all render as
# [data-hovercard-id] chips inside the dialog), plus the subject box.
FIELDS = ("(function(){var d=document.querySelector('[role=\"dialog\"]')||document;"
          "var s=d.querySelector('input[name=\"subjectbox\"]');"
          "var chips=[].slice.call(d.querySelectorAll('[data-hovercard-id]'))"
          ".map(function(x){return (x.getAttribute('data-hovercard-id')||'').toLowerCase();})"
          ".filter(function(x){return x.indexOf('@')>0;});"
          "return {subject:s?s.value:null, chips:chips};})()")

CLICK_SEND = r"""(function(){
  var b=document.querySelector('[role="button"][aria-label^="Send"]');
  if(!b)return'no-send-button';
  b.click();return'clicked';})()"""


def _squash(s: str) -> str:
    return " ".join(s.split()).lower()


async def send_one(m: dict, address: str, before_click) -> dict:
    url = "https://mail.google.com/mail/u/0/?" + urllib.parse.urlencode(
        {"view": "cm", "tf": "1", "to": m["to"], "su": m["subject"]})
    tid, wsurl = await open_tab(url)
    try:
        async with websockets.connect(wsurl, max_size=None, open_timeout=WS_TIMEOUT) as ws:
            p = Page(ws)
            await p.cmd("Runtime.enable")
            for _ in range(30):
                if await p.ev("!!document.querySelector('input[name=\"subjectbox\"]')") is True:
                    break
                await asyncio.sleep(1)
            await asyncio.sleep(2)

            v = await p.ev(FIELDS) or {}
            if (v.get("subject") or "").strip() != m["subject"].strip():
                return {"status": "not-sent", "why": f"subject box mismatch: {v.get('subject')!r}"}
            chips = sorted(set(c for c in (v.get("chips") or []) if c))
            if chips != [m["to"].lower()]:
                return {"status": "not-sent", "why": f"recipients are not exactly the one authorized address: {chips}"}

            # 10-27 (TORQUE): 3 of 10 live sends on 10-20 (Lette, Del Forno, MIG)
            # aborted "body did not land". The probe ran once, 2 s after the
            # subject box appeared; when the body editor had not mounted yet the
            # inject fell back to document.body, where insertText is a no-op.
            # Now: wait up to ~12 s for an editor in any frame, never fall back
            # to document.body, and retry the insert only if the editor is
            # still EMPTY (a partial or wrong landing still aborts).
            target, found = None, False
            for _ in range(12):
                for c in list(p.ctx):
                    try:
                        if await p.ev(PROBE, c["id"]) is True:
                            target, found = c["id"], True
                            break
                    except Exception:
                        pass
                if not found and await p.ev(PROBE) is True:
                    found = True
                if found:
                    break
                await asyncio.sleep(1)
            if not found:
                return {"status": "not-sent", "why": "body editor never mounted"}
            inj = ("(function(){var ce=document.querySelector("
                   "'[contenteditable=\"true\"],[contenteditable=\"plaintext-only\"]');"
                   "if(!ce)return null;"
                   "if(%s && (ce.innerText||'').trim()!=='')return (ce.innerText||'');"
                   "ce.focus();"
                   "document.execCommand('insertText',false,%s);"
                   "return (ce.innerText||'');})()")
            body_js = json.dumps(m["body"])
            got = await p.ev(inj % ("false", body_js), target)
            if got is not None and _squash(got) == "":
                await asyncio.sleep(2)   # editor present but insert did not take
                got = await p.ev(inj % ("true", body_js), target)
            filled = _squash(got or "")
            # The whole body must be in the editor, and the CAN-SPAM footer with it.
            if _squash(m["body"])[:60] not in filled:
                return {"status": "not-sent", "why": "body did not land in the editor"}
            if _squash(address) not in filled or "reply stop" not in filled:
                return {"status": "not-sent", "why": "compliance footer missing in the editor"}

            await asyncio.sleep(random.uniform(2, 5))
            if sg.KILLSWITCH.exists():
                return {"status": "not-sent", "why": "killswitch appeared before Send"}
            before_click(m)            # P1-1: durable record BEFORE the click
            clicked = await p.ev(CLICK_SEND)
            if clicked != "clicked":
                return {"status": "click-failed", "why": clicked}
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
        async with websockets.connect(wsurl, max_size=None, open_timeout=WS_TIMEOUT) as ws:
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


# ------------------------------------------------------------ receipt (atomic)

def load_receipt(path: Path) -> dict:
    rp = sg.receipt_path(path)
    if not rp.exists():
        return {"sent": [], "unconfirmed": [], "clicking": []}
    try:
        data = json.loads(rp.read_text(encoding="utf-8-sig"))
    except Exception:
        raise sg.Refused(f"receipt exists but is unreadable: {rp}. Refusing to re-send.")
    for k in ("sent", "unconfirmed", "clicking"):
        data.setdefault(k, [])
    return data


def write_receipt(path: Path, batch_id: str, data: dict) -> Path:
    rp = sg.receipt_path(path)
    tmp = rp.with_suffix(".tmp")
    tmp.write_text(json.dumps({**data, "batch_id": batch_id, "transport": "cdp"},
                              indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, rp)
    return rp


async def run(args) -> int:
    cfg = sg.load_config()
    path = Path(args.authorized)
    if not path.is_absolute():
        path = sg.REPO / path
    batch_id, messages = sg.load_authorized(path)
    rec = load_receipt(path)
    skip = {str(r["to"]).lower() for k in ("sent", "unconfirmed", "clicking") for r in rec[k]}
    is_live, blockers = preflight(args.live)

    # P0-1: nothing in the authorized file is trusted until it passes again.
    good, bad = reverify([m for m in messages if str(m.get("to", "")).lower() not in skip], path)
    for m, reasons in bad:
        sg.audit({"batch": batch_id, "decision": "REVERIFY_DENY", "to": m.get("to"),
                  "live": False, "reasons": reasons, "transport": "cdp"})

    print(f"batch     : {batch_id}")
    print(f"sender    : {cfg['sender_identity']}  (Gmail over CDP, own Chrome per batch)")
    print(f"messages  : {len(messages)}  skip {len(skip)} already transported, "
          f"{len(bad)} failed re-verification, {len(good)} to send")
    for m, reasons in bad:
        print(f"  DENIED {m.get('to')}: {'; '.join(reasons)}")
    print(f"mode      : {'LIVE' if is_live else 'DRY RUN'}")
    for b in blockers:
        print(f"  dry-run because: {b}")

    cap_left = max(0, int(cfg.get("daily_cap", 0)) - transported_today())
    todo = good[:cap_left]
    if len(good) > cap_left:
        print(f"daily cap : {cap_left} left today; holding {len(good) - cap_left} for tomorrow")
    if not todo:
        print("nothing to send.")
        return 0
    if not is_live:
        for m in todo:
            print(f"  WOULD SEND -> {m['to']}  |  {m['subject']}")
        print("\ndry run: no browser launched, nothing transmitted.")
        return 0

    def before_click(m: dict) -> None:
        row = {"to": m["to"], "subject": m["subject"], "lead": m.get("lead_slug"),
               "ts": sg.now().isoformat()}
        sg.audit({"batch": batch_id, "decision": "CLICKING", "to": m["to"], "subject": m["subject"],
                  "lead": m.get("lead_slug"), "live": True, "reasons": [], "transport": "cdp"})
        rec["clicking"].append(row)
        write_receipt(path, batch_id, rec)

    proc = None
    clicked: list[dict] = []
    try:
        proc = launch_chrome(args.headed)
        who = await signed_in_as()
        if who != cfg["sender_identity"].lower():
            raise sg.Refused(f"profile is signed in as {who or 'nobody'!r}, not "
                             f"{cfg['sender_identity']!r}. Refusing the batch.")
        print(f"account   : {who} (verified)")
        await positive_control(cfg["sender_identity"])
        print("reply chk : positive control hit (domain term + quoted address term)")

        for i, m in enumerate(todo):
            if sg.KILLSWITCH.exists() or not in_window():
                why = "killswitch" if sg.KILLSWITCH.exists() else "send window closed"
                print(f"stopping mid-batch: {why}")
                sg.audit({"batch": batch_id, "decision": "ABORT", "live": True, "reasons": [why]})
                break
            # P1-2: ask the mailbox itself, right now, whether this sender has
            # written to us. A hit or an unreadable answer is a hold, not a send.
            try:
                found, q = await inbound_exists(m["to"])
            except Exception as exc:
                found, q = None, f"search error {exc!r}"
            if found is not False:
                why = ("inbound mail exists from this sender: hand to lambo" if found
                       else "inbox check inconclusive: holding (fail toward no-send)")
                sg.audit({"batch": batch_id, "decision": "INBOUND_HOLD", "to": m["to"],
                          "lead": m.get("lead_slug"), "live": True, "reasons": [why, q],
                          "transport": "cdp"})
                print(f"  HELD   -> {m['to']}: {why}", file=sys.stderr)
                continue
            try:
                res = await send_one(m, cfg["physical_address"], before_click)
            except Exception as exc:
                res = {"status": "error", "why": repr(exc)}
                # P3-2: a disconnect AFTER the CLICKING row is a click whose tab
                # Gmail closed, not a failed send. Report it as what it is.
                if any(str(r.get("to")).lower() == str(m["to"]).lower() for r in rec["clicking"]):
                    sg.audit({"batch": batch_id, "decision": "CLICKED_DISCONNECTED", "to": m["to"],
                              "lead": m.get("lead_slug"), "live": True, "reasons": [res["why"]],
                              "transport": "cdp"})
                    res = {"status": "clicked", "why": "tab closed after click"}
            if res["status"] == "clicked":
                clicked.append(m)
                print(f"  clicked send -> {m['to']}")
            else:
                sg.audit({"batch": batch_id, "decision": "SEND_FAILED", "to": m["to"],
                          "lead": m.get("lead_slug"), "live": True,
                          "reasons": [f"{res['status']}: {res.get('why', '')}"], "transport": "cdp"})
                print(f"  NOT SENT -> {m['to']}: {res.get('why')}", file=sys.stderr)
            if i < len(todo) - 1:
                await asyncio.sleep(random.uniform(*GAP_SEC))

        # Reconcile against the Sent folder. The folder is the fact. A failure
        # here leaves every click as CLICKING, which later runs treat as sent.
        subjects: set[str] = set()
        if rec["clicking"]:
            await asyncio.sleep(5)
            try:
                subjects = {norm(s) for s in await sent_folder_subjects()}
            except Exception as exc:
                print(f"Sent-folder reconcile failed ({exc!r}); clicks stay CLICKING.", file=sys.stderr)
                return 1
    finally:
        stop_chrome(proc)

    still = []
    for r in rec["clicking"]:
        if norm(r["subject"]) in subjects:
            rec["sent"].append(r)
            sg.audit({"batch": batch_id, "decision": "SENT", "to": r["to"], "lead": r["lead"],
                      "live": True, "reasons": [], "transport": "cdp"})
        elif subjects:
            rec["unconfirmed"].append(r)
            sg.audit({"batch": batch_id, "decision": "UNCONFIRMED", "to": r["to"], "lead": r["lead"],
                      "live": True, "transport": "cdp",
                      "reasons": ["Send clicked but subject not found in Sent folder; never "
                                  "retried automatically (double-send risk). Check Gmail."]})
        else:
            still.append(r)
    rec["clicking"] = still
    rp = write_receipt(path, batch_id, rec)
    print(f"\nconfirmed in Sent: {len(rec['sent'])}   unconfirmed: {len(rec['unconfirmed'])}   "
          f"still clicking: {len(still)}")
    print(f"receipt: {rp}")
    return 0 if rec["sent"] else 1


def main(argv: list[str]) -> int:
    # allow_abbrev=False (re-audit N-4): '--liv' must not mean '--live' and slip
    # past string-matched deny rules.
    ap = argparse.ArgumentParser(description="Gmail-over-CDP transport for gate-authorized mail.",
                                 allow_abbrev=False)
    ap.add_argument("--authorized", required=True)
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--headed", action="store_true", help="show the Chrome window (supervised runs)")
    return asyncio.run(run(ap.parse_args(argv)))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (sg.Refused, gate.Denied) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        sg.audit({"decision": "REFUSED", "reasons": [str(exc)], "live": False, "transport": "cdp"})
        sys.exit(2)
