"""Read one public web page for the sales school. Class C: no model, writes nothing.

  py -3 -I os/auctus/sales-school/fetch.py <url> [--max-chars 20000]

A polite reader, not a way around anyone's controls:
  - It identifies itself honestly (UA below) and obeys robots.txt for that agent and for "*".
  - Tier 1 is plain HTTP. Tier 2 is headless Chromium (the box's Python Playwright install), used ONLY when the page
    is open but renders its text with JavaScript (thin or "enable JavaScript" on tier 1).
  - A refusal is final. HTTP 401 / 403 / 429, a bot or CAPTCHA wall, a login wall or a robots.txt disallow ends the
    attempt with "unreadable": the agent picks another source. No tier exists to get past a block.
  - Refused outright: LinkedIn (CLAUDE.md section 6: interactive only, never headless), non-http(s), private or
    local addresses.
First line printed is a JSON header {url, tier, chars, title, tried}; the page text follows.
Exit 0 ok, 2 refused before fetching, 3 unreadable (blocked, missing, or empty).
"""
from __future__ import annotations

import argparse
import html
import ipaddress
import json
import re
import socket
import sys
import urllib.error
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser
from urllib.parse import urlparse

AGENT = "AuctusSalesSchool"
UA = f"{AGENT}/1.0 (+https://auctussystemsops.com; reads public pages for internal sales research)"
MIN_CHARS = 1200
WALL = ("captcha", "are you a robot", "access denied", "just a moment", "attention required", "verify you are human",
        "cf-chl", "request blocked", "unusual traffic", "sign in to continue", "log in to continue")
NEEDS_JS = ("enable javascript", "requires javascript", "javascript is disabled", "turn on javascript")
REFUSE_HOSTS = ("linkedin.com", "lnkd.in")


class Final(Exception):
    """The site said no, or the page doesn't exist. Nothing else is tried."""


class _Text(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "nav", "footer", "header", "form", "iframe"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.depth, self.title, self._in_title = [], 0, "", False

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.depth += 1
        if tag == "title":
            self._in_title = True
        if tag in ("p", "br", "li", "h1", "h2", "h3", "h4", "tr", "div", "section", "article"):
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth:
            self.depth -= 1
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif not self.depth:
            self.out.append(data)


def clean(text: str) -> str:
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    return text.strip()


def walled(text: str) -> bool:
    return len(text) < 3000 and any(w in text[:3000].lower() for w in WALL)


def refuse(url: str) -> str:
    u = urlparse(url)
    if u.scheme not in ("http", "https") or not u.hostname:
        return "not an http(s) URL"
    host = u.hostname.lower()
    if any(host == h or host.endswith("." + h) for h in REFUSE_HOSTS):
        return "LinkedIn is interactive only (CLAUDE.md section 6); never fetched headless"
    try:
        ip = ipaddress.ip_address(socket.gethostbyname(host))
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            return "private or local address"
    except (socket.gaierror, ValueError):
        return "host does not resolve"
    return ""


def robots_allows(url: str) -> bool:
    u = urlparse(url)
    rp = urllib.robotparser.RobotFileParser()
    try:
        req = urllib.request.Request(f"{u.scheme}://{u.netloc}/robots.txt", headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=10) as r:
            rp.parse(r.read(500_000).decode("utf-8", "replace").splitlines())
    except urllib.error.HTTPError as e:
        return e.code not in (401, 403)          # no robots.txt (404) = allowed; a refused robots.txt = treat as no
    except Exception:
        return True                               # unreachable robots.txt: the page fetch itself will tell
    return rp.can_fetch(AGENT, url)


def tier_http(url: str) -> tuple[str, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    try:
        r = urllib.request.urlopen(req, timeout=20)
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 429):
            raise Final(f"HTTP {e.code}: the site refuses automated reading")
        if e.code in (404, 410):
            raise Final(f"HTTP {e.code}: the page does not exist")
        raise
    with r:
        ctype = r.headers.get("Content-Type") or "text/html"
        raw = r.read(4_000_000).decode(r.headers.get_content_charset() or "utf-8", "replace")
    if "html" not in ctype:
        return clean(raw), ""
    p = _Text()
    p.feed(raw)
    return clean(html.unescape("".join(p.out))), clean(p.title)


def tier_browser(url: str) -> tuple[str, str]:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True)
        try:
            ctx = b.new_context(user_agent=UA, viewport={"width": 1280, "height": 900})
            # images, fonts and media add RAM and time and carry no text
            ctx.route("**/*", lambda route: route.abort()
                      if route.request.resource_type in ("image", "media", "font") else route.continue_())
            pg = ctx.new_page()
            resp = pg.goto(url, wait_until="domcontentloaded", timeout=25000)
            if resp is not None and resp.status >= 400:
                raise Final(f"HTTP {resp.status} in the browser")
            pg.wait_for_timeout(2500)
            return clean(pg.inner_text("body")), clean(pg.title())
        finally:
            b.close()


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--max-chars", type=int, default=20000)
    a = ap.parse_args()
    why = refuse(a.url)
    if why:
        print(json.dumps({"url": a.url, "tier": None, "refused": why}))
        return 2
    if not robots_allows(a.url):
        print(json.dumps({"url": a.url, "tier": None, "unreadable": "robots.txt disallows this page"}))
        return 3
    tried = []
    try:
        text, title = tier_http(a.url)
        if walled(text):
            raise Final("bot or login wall: the site refuses automated reading")
        if len(text) >= MIN_CHARS and not any(w in text[:2000].lower() for w in NEEDS_JS):
            print(json.dumps({"url": a.url, "tier": "http", "chars": len(text), "title": title, "tried": tried}))
            print(text[:a.max_chars])
            return 0
        tried.append(f"http: {len(text)} chars, needs JavaScript")
        text, title = tier_browser(a.url)
        if walled(text):
            raise Final("bot or login wall after rendering")
        if len(text) < MIN_CHARS:
            raise Final(f"rendered page is thin ({len(text)} chars)")
    except Final as e:
        print(json.dumps({"url": a.url, "tier": None, "unreadable": str(e), "tried": tried}))
        return 3
    except Exception as e:
        print(json.dumps({"url": a.url, "tier": None, "unreadable": f"{type(e).__name__}: {str(e)[:160]}", "tried": tried}))
        return 3
    print(json.dumps({"url": a.url, "tier": "browser", "chars": len(text), "title": title, "tried": tried}))
    print(text[:a.max_chars])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
