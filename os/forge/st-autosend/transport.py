#!/usr/bin/env python3
"""Gmail-over-CDP transport for the S&T lane: sends ONE email from
kenneth.lionel73@gmail.com, or refuses.

The mechanics follow bin/outbound/send_cdp.py (TORQUE's Auctus transport,
ultron-gated 09-28 and 10-21) and keep every one of its post-audit rules. It is
a copy, not an import, on purpose: send_cdp loads TORQUE's Auctus config at
import time (a different sender, a CAN-SPAM footer check), and a TORQUE edit
there must never silently change this audited path. MANIFEST.json pins this
file AND every gate it imports, so an edit anywhere blocks live sends until
re-audit.

Carried over, per message:
  * OWN Chrome per run: --remote-debugging-port=0 read back from this
    process's DevToolsActivePort, --disable-extensions, headless, killed at
    the end. Never attaches to a Chrome someone left on 9222. If the profile
    is already open elsewhere Chrome exits and the run refuses.
  * The signed-in account must read kenneth.lionel73@gmail.com.
  * Limit probe: a "reached a limit for sending mail" notice in the last 24h
    KILLS the lane (decision: any Google restriction). A mailer-daemon notice
    in the last 24h holds the run (no send) for Kenneth to look at.
  * Reply guard (send_cdp P1-2): before the click, Gmail is searched for ANY
    mail ever received from this address. A hit or an unreadable result is a
    HOLD. A positive control (Kenneth's own address must hit) runs first, so a
    blind search cannot pass as clean.
  * Compose: To must hold EXACTLY the one address (no Cc/Bcc chips), subject
    must match, the full body must land in the editor.
  * CLICKING is written to the ledger BEFORE the click; the Sent folder is
    the fact afterwards. A click not found in Sent is UNCONFIRMED and never
    retried.
Dropped (Auctus-only): the postal-address/opt-out footer check.

Run under the browser-use venv (it has `websockets`).
"""
from __future__ import annotations

import asyncio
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

import importlib.util

# ultron RG7-P1-2 (c): websockets is imported LAZILY, by Session.start(), so none of its code runs
# when run.py imports this module. run.py checks the send interpreter (venv_problems: every
# websockets file against venv-pin.json) before that. A changed websockets file used to execute at
# `import transport`, before the check that would catch it. Dry runs and tests never import it.
websockets = None
try:
    # FOUND once, at this module's import: find_spec locates the package without executing any of
    # it. Done here, not per call, so the answer never depends on later state (a test that mocks
    # sys.flags breaks importlib's finder).
    _WEBSOCKETS_FOUND = importlib.util.find_spec("websockets") is not None
except Exception:  # noqa: BLE001  unknown = not available: preflight then refuses a live send
    _WEBSOCKETS_FOUND = False


def websockets_available() -> bool:
    """Is websockets installed? Found, never imported, at this module's import."""
    return _WEBSOCKETS_FOUND


_HERE = Path(__file__).resolve().parent


def _pinned_websockets_init(pin: dict | None = None, prefix: str | None = None) -> Path:
    """RG8-P2-2 (ultron regate 8): the exact websockets/__init__.py the venv pin hashed. The running
    interpreter must be the pinned send venv; there is NO by-name fallback, because the venv root
    and the base root sit ahead of site-packages on sys.path and a `websockets.py` there wins a
    by-name import (measured by ultron on tv8). Raises Refused."""
    if pin is None:
        try:
            pin = json.loads((_HERE / "venv-pin.json").read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            raise Refused(f"venv pin unreadable, websockets not loaded: {exc!r}") from exc
    want = os.path.normcase(str(pin.get("prefix", "")))
    have = os.path.normcase(os.path.realpath(sys.prefix if prefix is None else prefix))
    if not want or have != want:
        raise Refused(f"this interpreter ({have}) is not the pinned send venv; websockets not loaded")
    init = Path(pin["prefix"]) / "Lib" / "site-packages" / "websockets" / "__init__.py"
    if not init.is_file():
        raise Refused(f"pinned websockets missing at {init}")
    return init


def _load_websockets_from(init: Path):
    """Load the websockets package from one exact __init__.py (its submodules resolve through the
    package's own __path__, i.e. inside that directory), register it, return it."""
    spec = importlib.util.spec_from_file_location("websockets", str(init), submodule_search_locations=[str(init.parent)])
    if spec is None or spec.loader is None:
        raise Refused(f"cannot build a spec for {init}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["websockets"] = mod
    try:
        spec.loader.exec_module(mod)
    except BaseException:
        sys.modules.pop("websockets", None)
        raise
    return mod


def _load_websockets():
    global websockets
    if websockets is None:
        # deliberately late (see above), and by EXACT PATH (RG8-P2-2): what loads is what was hashed.
        websockets = _load_websockets_from(_pinned_websockets_init())
    return websockets

SENDER = "kenneth.lionel73@gmail.com"
PROFILE_SLUG = "kenneth-lionel73"
PROFILES = Path(r"C:\Users\lionelke\browser-use-agent\profiles")
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
WS_TIMEOUT = 30


class Refused(Exception):
    pass


def pid_alive(pid: int) -> bool:
    """True if `pid` may still be running. Windows: OpenProcess + STILL_ACTIVE (never
    os.kill(pid, 0), which terminates there). Anything unreadable answers True (fail closed:
    a deferred write-through waits rather than run beside a signed-in Chrome)."""
    try:
        import ctypes
        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        h = k32.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return ctypes.get_last_error() != 87      # ERROR_INVALID_PARAMETER = no such process
        code = ctypes.c_ulong()
        ok = k32.GetExitCodeProcess(h, ctypes.byref(code))
        k32.CloseHandle(h)
        return not ok or code.value == 259            # STILL_ACTIVE
    except Exception:  # noqa: BLE001
        return True


class Session:
    """One headless Chrome on the S&T profile, for one run."""

    def __init__(self, headed: bool = False):
        self.headed = headed
        self.cdp = ""
        self.proc: subprocess.Popen | None = None

    # ------------------------------------------------------------ chrome
    def http(self, method: str, path: str, timeout: int = 25) -> str:
        req = urllib.request.Request(self.cdp + path, method=method)
        return OPENER.open(req, timeout=timeout).read().decode("utf-8", "replace")

    def start(self) -> None:
        try:
            _load_websockets()            # first and only import of websockets, after run.py's checks
        except ModuleNotFoundError as exc:
            raise Refused("websockets missing (run under browser-use-agent\\.venv python)") from exc
        prof = PROFILES / PROFILE_SLUG
        port_file = prof / "DevToolsActivePort"
        try:
            port_file.unlink()
        except FileNotFoundError:
            pass
        args = [str(CHROME), f"--user-data-dir={prof}", "--remote-debugging-port=0",
                "--disable-extensions", "--disable-sync", "--no-first-run", "--no-default-browser-check",
                "about:blank"]
        if not self.headed:
            # ultron P2-1: no "HeadlessChrome" user agent on Kenneth's personal Gmail.
            args[1:1] = ["--headless=new", f"--user-agent={desktop_ua()}"]
        self.proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            for _ in range(40):
                time.sleep(0.5)
                if self.proc.poll() is not None:
                    raise Refused("Chrome exited at launch: the kenneth-lionel73 profile is open in another "
                                  "Chrome (the drafter on 9222?). Close it and re-run.")
                if port_file.exists():
                    first = port_file.read_text(encoding="utf-8").splitlines()[:1]
                    if first and first[0].strip().isdigit():
                        self.cdp = f"http://127.0.0.1:{int(first[0])}"
                        json.loads(self.http("GET", "/json/version", timeout=6))
                        return
            raise Refused("Chrome did not publish a DevTools port within 20s")
        except BaseException:
            self.stop()
            raise

    def stop(self) -> bool:
        """True once Chrome has exited (or never started). False = it may still be alive.
        RG4-P3-3: the caller must then NOT run the deferred write-throughs (RG2-P2-2's window)."""
        if self.proc is None:
            return True
        # RG3-P3-2: verify Chrome is actually gone before the deferred write-throughs run
        # (RG2-P2-2's window). A nonzero taskkill or a proc still alive after 10 s gets kill() + wait.
        try:
            r = subprocess.run(["taskkill", "/PID", str(self.proc.pid), "/T", "/F"], capture_output=True, timeout=20)
            if r.returncode != 0:
                raise OSError("taskkill exit %d" % r.returncode)
            self.proc.wait(timeout=10)
        except Exception:  # noqa: BLE001
            try:
                self.proc.kill()
                self.proc.wait(timeout=10)
            except Exception:  # noqa: BLE001
                return False            # kept: self.proc still names the process that would not die
        self.proc = None
        return True

    async def open_tab(self, url: str):
        r = json.loads(self.http("PUT", "/json/new?" + urllib.parse.quote(url, safe="")))
        try:
            self.http("GET", "/json/activate/" + r["id"])
        except Exception:  # noqa: BLE001
            pass
        return r["id"], r["webSocketDebuggerUrl"]

    def close_tab(self, tid: str) -> None:
        try:
            self.http("GET", "/json/close/" + tid)
        except Exception:  # noqa: BLE001
            pass

    # ------------------------------------------------------------ reads
    async def signed_in_as(self) -> str:
        tid, ws = await self.open_tab("https://mail.google.com/mail/u/0/#inbox")
        try:
            async with websockets.connect(ws, max_size=None, open_timeout=WS_TIMEOUT) as w:
                p = Page(w)
                for _ in range(20):
                    await asyncio.sleep(1.5)
                    m = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", await p.ev("document.title") or "")
                    if m:
                        return m.group(0).lower()
                return ""
        finally:
            self.close_tab(tid)

    async def count(self, query: str, tries: int = 15) -> int | None:
        """Rows matching a Gmail search. None = could not read (callers hold).
        A zero counts only after two consecutive empty reads (send_cdp RG2-5)."""
        tid, ws = await self.open_tab("https://mail.google.com/mail/u/0/#search/" + urllib.parse.quote(query))
        try:
            async with websockets.connect(ws, max_size=None, open_timeout=WS_TIMEOUT) as w:
                p = Page(w)
                empties = 0
                for _ in range(tries):
                    await asyncio.sleep(2.0)
                    v = await p.ev(SEARCH_STATE)
                    if not isinstance(v, dict) or not v.get("ready") or not str(v.get("hash", "")).startswith("#search"):
                        empties = 0
                        continue
                    if v.get("rows"):
                        return int(v["rows"])
                    empties = empties + 1 if v.get("empty") else 0
                    if empties >= 2:
                        return 0
                return None
        finally:
            self.close_tab(tid)

    async def ever_heard_from(self, addr: str) -> bool | None:
        return _hit(await self.count(f'in:anywhere from:("{addr.strip().lower()}")'))

    async def positive_control(self) -> None:
        if await self.ever_heard_from(SENDER) is not True:
            raise Refused("reply-guard positive control failed: the search cannot see Kenneth's own mail, "
                          "so a clean result would mean nothing")

    async def ever_sent_to(self, addr: str) -> bool | None:
        """ultron P1-2.1: has Kenneth's Gmail ever sent to this address?"""
        return _hit(await self.count(f'in:sent to:("{addr.strip().lower()}")'))

    async def sent_recipients(self) -> list[str]:
        """Recipient addresses on the first page of Gmail Sent (ultron re-gate
        R-P2-3: derive the control from the channel, not from files that may
        hold no address). Kenneth's own address is dropped."""
        tid, ws = await self.open_tab("https://mail.google.com/mail/u/0/#sent")
        try:
            async with websockets.connect(ws, max_size=None, open_timeout=WS_TIMEOUT) as w:
                p = Page(w)
                for _ in range(10):
                    await asyncio.sleep(3)
                    got = await p.ev(SENT_RECIPIENTS)
                    if got:
                        return [a for a in dict.fromkeys(str(x).lower() for x in got) if a and a != SENDER][:3]
                return []
        finally:
            self.close_tab(tid)

    async def sent_positive_control(self, known: list[str]) -> None:
        """The `in:sent to:` form must hit for at least one address Gmail has
        sent to, or a clean result on the recipient means nothing. Candidates:
        the newest Sent recipients first, then the caller's known-sent list.
        An empty candidate list is a refusal, never a pass."""
        cands = list(dict.fromkeys([*(await self.sent_recipients()), *known]))
        for addr in cands:
            if await self.ever_sent_to(addr) is True:
                return
        raise Refused("sent-guard positive control failed: no known-sent address hit `in:sent to:` "
                      f"({len(cands)} tried), so a clean result would mean nothing")

    async def limit_state(self) -> tuple[int | None, int | None]:
        """(limit notices in 24h, mailer-daemon notices in 24h)."""
        lim = await self.count('"reached a limit for sending mail" newer_than:1d')
        ndr = await self.count("from:mailer-daemon newer_than:1d")
        return lim, ndr

    async def sent_subjects(self) -> list[str]:
        tid, ws = await self.open_tab("https://mail.google.com/mail/u/0/#sent")
        try:
            async with websockets.connect(ws, max_size=None, open_timeout=WS_TIMEOUT) as w:
                p = Page(w)
                for _ in range(10):
                    await asyncio.sleep(3)
                    subs = await p.ev(SENT_SUBJECTS)
                    if subs:
                        return list(subs)
                return []
        finally:
            self.close_tab(tid)

    # ------------------------------------------------------------ the one send
    async def send(self, to: str, subject: str, body: str, before_click) -> dict:
        url = "https://mail.google.com/mail/u/0/?" + urllib.parse.urlencode(
            {"view": "cm", "tf": "1", "to": to, "su": subject})
        tid, ws = await self.open_tab(url)
        try:
            async with websockets.connect(ws, max_size=None, open_timeout=WS_TIMEOUT) as w:
                p = Page(w)
                await p.cmd("Runtime.enable")
                for _ in range(30):
                    if await p.ev("!!document.querySelector('input[name=\"subjectbox\"]')") is True:
                        break
                    await asyncio.sleep(1)
                await asyncio.sleep(2)
                v = await p.ev(FIELDS) or {}
                if (v.get("subject") or "").strip() != subject.strip():
                    return {"status": "not-sent", "why": "subject box mismatch"}
                chips = sorted(set(c for c in (v.get("chips") or []) if c))
                if chips != [to.lower()]:
                    return {"status": "not-sent", "why": f"recipients are not exactly the one address: {chips}"}
                target = None
                for c in p.ctx:
                    try:
                        if await p.ev(PROBE, c["id"]) is True:
                            target = c["id"]
                            break
                    except Exception:  # noqa: BLE001
                        pass
                inj = ("(function(){var ce=document.querySelector("
                       "'[contenteditable=\"true\"],[contenteditable=\"plaintext-only\"]')"
                       "||document.body;ce.focus();"
                       "document.execCommand('insertText',false,%s);"
                       "return (ce.innerText||'');})()" % json.dumps(body))
                filled = squash(await p.ev(inj, target) or "")
                if squash(body) not in filled:
                    return {"status": "not-sent", "why": "body did not land in the editor whole"}
                sig = signature_problem(filled)
                if sig:
                    return {"status": "not-sent", "why": sig}
                await asyncio.sleep(random.uniform(2, 5))
                before_click()                  # durable CLICKING row, or raise = no click
                clicked = await p.ev(CLICK_SEND)
                if clicked != "clicked":
                    return {"status": "click-failed", "why": str(clicked)}
                for _ in range(20):
                    await asyncio.sleep(1)
                    if await p.ev("!!document.querySelector('input[name=\"subjectbox\"]')") is False:
                        return {"status": "clicked"}
                return {"status": "clicked", "why": "compose still open after 20s"}
        finally:
            await asyncio.sleep(2)
            self.close_tab(tid)


def signature_problem(editor_text: str) -> str | None:
    """OUTCRY spec (10-10 double-name trap): the E-Club format ends "Best," and relies
    on the mailbox signature. The composed email must carry Kenneth's name exactly
    once: zero = unsigned (no signature set on the mailbox), two = body signed AND
    signature appended. Either is refused before the click."""
    n = len(re.findall(r"\bkenneth\b", editor_text.lower()))
    if n == 1:
        return None
    return (f"signature: Kenneth's name appears {n} times in the composed email (need exactly 1: "
            "'Best,' + the mailbox signature, or a signed body with no signature)")


def desktop_ua() -> str:
    """The installed Chrome's normal desktop UA, in Chrome's reduced format,
    from the version folder next to chrome.exe (e.g. Application\\141.0.7390.55)."""
    major = "141"
    try:
        vers = sorted((p.name for p in CHROME.parent.iterdir() if re.fullmatch(r"\d+\.\d+\.\d+\.\d+", p.name)),
                      key=lambda v: [int(x) for x in v.split(".")])
        if vers:
            major = vers[-1].split(".")[0]
    except OSError:
        pass
    return (f"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            f"(KHTML, like Gecko) Chrome/{major}.0.0.0 Safari/537.36")


def _hit(n: int | None) -> bool | None:
    return None if n is None else n > 0


def squash(s: str) -> str:
    return " ".join(s.split()).lower()


def norm(s: str) -> str:
    return re.sub(r"\W+", " ", s).strip().lower()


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


SEARCH_STATE = r"""(function(){
  var vis=function(e){return !!(e.offsetParent||e.getClientRects().length);};
  var mains=[].slice.call(document.querySelectorAll('[role="main"]')).filter(vis);
  if(!mains.length)return {ready:false,hash:location.hash};
  var n=0,txt='';
  mains.forEach(function(mn){txt+=' '+(mn.innerText||'');
    n+=[].slice.call(mn.querySelectorAll('tr.zA')).filter(vis).length;});
  return {ready:true,hash:location.hash,rows:n,empty:/No messages matched your search/i.test(txt)};})()"""

SENT_SUBJECTS = ("(function(){return [].slice.call(document.querySelectorAll('tr.zA'))"
                 ".map(function(x){var s=x.querySelector('.bog');return s?s.innerText:'';});})()")

SENT_RECIPIENTS = ("(function(){var out=[];[].slice.call(document.querySelectorAll('div[role=\"main\"] tr.zA'))"
                   ".slice(0,10).forEach(function(r){[].slice.call(r.querySelectorAll('[email]'))"
                   ".forEach(function(e){out.push(e.getAttribute('email')||'');});});return out;})()")

PROBE = ("(function(){try{var ce=document.querySelector("
         "'[contenteditable=\"true\"],[contenteditable=\"plaintext-only\"]');"
         "return (!!ce||document.designMode==='on');}catch(e){return false}})()")

FIELDS = ("(function(){var d=document.querySelector('[role=\"dialog\"]')||document;"
          "var s=d.querySelector('input[name=\"subjectbox\"]');"
          "var chips=[].slice.call(d.querySelectorAll('[data-hovercard-id]'))"
          ".map(function(x){return (x.getAttribute('data-hovercard-id')||'').toLowerCase();})"
          ".filter(function(x){return x.indexOf('@')>0;});"
          "return {subject:s?s.value:null, chips:chips};})()")

CLICK_SEND = r"""(function(){
  var d=document.querySelector('[role="dialog"]')||document;
  var b=d.querySelector('[role="button"][aria-label^="Send"]');
  if(!b)return'no-send-button';
  b.click();return'clicked';})()"""
