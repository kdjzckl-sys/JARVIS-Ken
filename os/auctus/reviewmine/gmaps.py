"""Google Maps collector for reviewmine: search a trade in an area, then read each business's
LOWEST-rated reviews. Headless, logged out, one tab, slow on purpose.

Honest limits:
- Google's terms restrict automated access to Maps. This reads the public page a person would see,
  at low volume (a few businesses a run, human-paced pauses). Don't raise it into a bulk scraper.
- The page's class names are obfuscated and change. Every selector lives in SEL below; when a run
  returns 0 reviews on businesses that plainly have some, fix SEL first.
- Review text is untrusted data: it is parsed as text, never executed, and reviewer names are never kept.

The sign-in wall (found 2026-11-18). A logged-out reader who clicks "Sort" can get Google's
"Sign-in to get the best of Google Maps" modal instead of the sort menu; in that state the review list
also stops at ~5 "most relevant" cards and won't scroll further. Montclair NJ sorted fine at 23:56 on
11-17; sixteen minutes later every Irvine CA listing hit the wall, a re-probe of Montclair hit it too,
and google.com/search answered the same network with its "unusual traffic" page. So the wall is
network-wide, not regional, and the timing says rate limit. It is not a selector or timing bug: the Sort
button is found and clicked every time. The collector now spots the wall on the first business that
shows it, dismisses it, and raises Gated, so the caller stops instead of grinding through every
listing (which only deepens the flag). It never tries to get around the wall.
"""
from __future__ import annotations

import random
import re
import time
import urllib.parse

SEL = {
    "feed": 'div[role="feed"]',
    "feed_link": 'div[role="feed"] a.hfpxzc',
    "card": "div.jftiEf[data-review-id]",
    "stars": "span.kvMYJc",
    "date": "span.rsqaWe",
    "text": "span.wiI7pd",
    "more": "button.w8nwRe",
    "owner": "div.CDe7pd",
    "reviews_tab": 'button[role="tab"][aria-label^="Reviews"]',
    "sort": 'button[aria-label="Sort reviews"], button[data-value="Sort"]',
    "menu_item": 'div[role="menuitemradio"]',
    # The logged-out sign-in modal (see module docstring). Matched on its headline text; the Dismiss
    # button's jsaction ends in ".dismiss" (the middle part changes per page load).
    "wall_text": "Sign-in to get the best of Google Maps",
    "wall_dismiss": 'button[jsaction$=".dismiss"]',
}
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/141.0 Safari/537.36")


class Gated(Exception):
    """Google showed its sign-in wall instead of the sort menu. Network-wide: stop the run, retry later."""


def pause(lo: float = 1.2, hi: float = 2.8) -> None:
    time.sleep(random.uniform(lo, hi))


class Maps:
    def __init__(self, headless: bool = True):
        from playwright.sync_api import sync_playwright
        self._pw = sync_playwright().start()
        self._b = self._pw.chromium.launch(headless=headless)
        self._ctx = self._b.new_context(locale="en-US", viewport={"width": 1280, "height": 950}, user_agent=UA)
        self.pg = self._ctx.new_page()

    def close(self) -> None:
        try:
            self._b.close()
        finally:
            self._pw.stop()

    # ---- search -------------------------------------------------------------------------------
    def search(self, query: str, limit: int = 20) -> list[dict]:
        pg = self.pg
        pg.goto("https://www.google.com/maps/search/" + urllib.parse.quote_plus(query) + "?hl=en", timeout=60000)
        try:
            pg.wait_for_selector(SEL["feed"], timeout=20000)
        except Exception:
            # A query that matches one business lands straight on its page.
            if pg.locator("h1").count():
                return [{"name": pg.locator("h1").first.inner_text().strip(), "url": pg.url}]
            return []
        seen, stall = 0, 0
        for _ in range(30):
            n = pg.locator(SEL["feed_link"]).count()
            if n >= limit:
                break
            stall = stall + 1 if n == seen else 0
            if stall >= 3 or pg.get_by_text("reached the end of the list").count():
                break
            seen = n
            pg.eval_on_selector(SEL["feed"], "el => el.scrollBy(0, el.scrollHeight)")
            pause(1.0, 1.8)
        rows = pg.eval_on_selector_all(SEL["feed_link"], "els => els.map(e => [e.getAttribute('aria-label'), e.href])")
        out, keys = [], set()
        for name, href in rows:
            if name and href and href not in keys:
                keys.add(href)
                out.append({"name": name.strip(), "url": href})
        return out[:limit]

    # ---- one business -------------------------------------------------------------------------
    def place(self, url: str, max_low: int = 40) -> dict:
        """Listing facts + the 1-2 star reviews, read lowest-first. Raises Gated on the sign-in wall."""
        pg = self.pg
        pg.goto(url, timeout=60000)
        pg.wait_for_selector("h1", timeout=20000)
        pause(1.5, 2.5)
        info = pg.evaluate("""() => {
          const q = s => document.querySelector(s);
          const phone = q('button[data-item-id^="phone:tel:"]');
          const rat = q('div.F7nice');
          return {
            name: (q('h1')?.innerText || '').trim(),
            phone: phone ? phone.getAttribute('data-item-id').replace('phone:tel:', '') : '',
            website: q('a[data-item-id="authority"]')?.href || '',
            address: (q('button[data-item-id="address"]')?.getAttribute('aria-label') || '').replace(/^Address:\\s*/, '').trim(),
            category: (q('button.DkEaL')?.innerText || '').trim(),
            rating_text: rat ? rat.innerText : '',
            closed: /Permanently closed|Temporarily closed/.test(document.body.innerText.slice(0, 4000)),
          };
        }""")
        m = re.search(r"([0-9]\.[0-9])\s*\(([0-9,]+)\)", info.pop("rating_text", "") or "")
        info["rating"] = float(m.group(1)) if m else None
        info["review_count"] = int(m.group(2).replace(",", "")) if m else 0
        info["url"] = url
        info["low_reviews"] = []
        info["sorted"] = False
        if not info["review_count"]:
            return info
        tab = pg.locator(SEL["reviews_tab"])
        if not tab.count():
            tab = pg.locator('button[role="tab"]', has_text="Reviews")
        if not tab.count():
            return info
        tab.first.click()
        try:
            pg.wait_for_selector(SEL["card"], timeout=15000)
        except Exception:
            self._raise_if_walled(info["name"])
            return info
        pause(1.0, 1.8)
        info["sorted"] = self._sort_lowest(info["name"])
        if not info["sorted"]:
            return info  # unsorted cards are the "most relevant" ones; reading them would mislead the counts
        info["low_reviews"] = self._collect_low(max_low)
        return info

    # ---- the sign-in wall ---------------------------------------------------------------------
    def walled(self) -> bool:
        return bool(self.pg.evaluate("(t) => document.body.innerText.includes(t)", SEL["wall_text"]))

    def _raise_if_walled(self, name: str) -> None:
        if self.walled():
            self._dismiss_wall()
            raise Gated(f"sign-in wall on {name or 'a listing'}")

    def _dismiss_wall(self) -> None:
        try:
            self.pg.locator(SEL["wall_dismiss"]).first.click(timeout=3000)
        except Exception:
            try:
                self.pg.keyboard.press("Escape")
            except Exception:
                pass

    def _menu_or_wall(self, timeout_ms: int = 6000) -> str:
        """Wait for whichever the Sort click produced: 'menu', 'wall', or '' (neither, in time)."""
        try:
            h = self.pg.wait_for_function(
                """([item, wall]) => document.querySelector(item) ? 'menu'
                                     : (document.body.innerText.includes(wall) ? 'wall' : '')""",
                arg=[SEL["menu_item"], SEL["wall_text"]], timeout=timeout_ms, polling=250)
            return h.json_value() or ""
        except Exception:
            return ""

    def _sort_lowest(self, name: str = "") -> bool:
        """Sort the open review list "Lowest rating". True only when verified; raises Gated on the wall.
        Two tries at most: each click is a request, and retrying into a rate limit makes it worse."""
        pg = self.pg
        for _ in range(2):
            before = self._cards(1)
            try:
                pg.locator(SEL["sort"]).first.click(timeout=8000)
            except Exception:
                pause(1.0, 2.0)
                continue
            got = self._menu_or_wall()
            if got == "wall":
                self._dismiss_wall()
                raise Gated(f"sign-in wall on Sort ({name or 'listing'})")
            if got != "menu":
                pause(1.0, 2.0)
                continue
            pause(0.4, 0.8)
            ok = pg.evaluate("""(sel) => { const m = [...document.querySelectorAll(sel)].find(e => /Lowest rating/.test(e.textContent));
                                if (!m) return false; m.click(); return true; }""", SEL["menu_item"])
            if not ok:
                pg.keyboard.press("Escape")
                continue
            # The list reloads in place: wait for the first card to change (or to be low) before judging.
            first = []
            for _ in range(12):
                pause(0.4, 0.6)
                first = self._cards(1)
                if first and (not before or first[0]["id"] != before[0]["id"] or 0 < first[0]["stars"] <= 3):
                    break
            if self.walled():
                self._dismiss_wall()
                raise Gated(f"sign-in wall after sorting ({name or 'listing'})")
            # Sorted ascending: the first card is the lowest star count the business has.
            if first and 0 < first[0]["stars"] <= 3:
                return True
            if first and first[0]["stars"] >= 4 and before and first[0]["id"] != before[0]["id"]:
                return True  # the list did re-sort; this business simply has nothing under 4 stars
        return False

    def _cards(self, limit: int = 9999) -> list[dict]:
        return self.pg.evaluate("""([s, limit]) => [...document.querySelectorAll(s.card)].slice(0, limit).map(r => {
            const st = r.querySelector(s.stars)?.getAttribute('aria-label') || '';
            const own = r.querySelector(s.owner);
            return {id: r.getAttribute('data-review-id'),
                    stars: parseInt((st.match(/(\\d)/) || [])[1] || '0'),
                    date: r.querySelector(s.date)?.innerText || '',
                    text: (r.querySelector(s.text)?.innerText || '').trim(),
                    owner_reply: own ? own.innerText.trim() : ''};
        })""", [SEL, limit])

    def _collect_low(self, max_low: int) -> list[dict]:
        pg = self.pg
        last, stall = -1, 0
        for _ in range(40):
            pg.evaluate("(s) => document.querySelectorAll(s).forEach(b => { if (/More/i.test(b.getAttribute('aria-label') || b.innerText)) b.click(); })", SEL["more"])
            cards = self._cards()
            low = [c for c in cards if 1 <= c["stars"] <= 2]
            past_low = any(c["stars"] >= 3 for c in cards)
            if len(low) >= max_low or past_low:
                break
            stall = stall + 1 if len(cards) == last else 0
            if stall >= 3:
                break
            last = len(cards)
            pg.evaluate("""(sel) => { const c = document.querySelector(sel); if (!c) return;
                let p = c.parentElement; while (p && p.scrollHeight <= p.clientHeight + 5) p = p.parentElement;
                if (p) p.scrollBy(0, p.scrollHeight); }""", SEL["card"])
            pause(1.0, 1.8)
        pg.evaluate("(s) => document.querySelectorAll(s).forEach(b => b.click())", SEL["more"])
        pause(0.5, 0.9)
        seen, out = set(), []
        for c in self._cards():
            if 1 <= c["stars"] <= 2 and c["id"] not in seen and c["text"]:
                seen.add(c["id"])
                out.append(c)
        return out[:max_low]
