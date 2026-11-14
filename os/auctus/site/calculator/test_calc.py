"""Browser test for the site patch: serves a temp copy of the site with index.proposed.html, then checks
the calculator math against hand-computed values, the a1 booking prefill, console errors, and takes screenshots.

  py -3.14 os/auctus/site/calculator/test_calc.py <scratch_dir>                      # local copy + proposed page
  py -3.14 os/auctus/site/calculator/test_calc.py <scratch_dir> https://auctussystemsops.com/   # the live site
"""
import http.server
import shutil
import socketserver
import sys
import threading
from functools import partial
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from playwright.sync_api import sync_playwright

SITE = Path("C:/Users/lionelke/Downloads/Auctus Website New")
HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
PROD = sys.argv[2] if len(sys.argv) > 2 else None


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = None
if PROD:
    url = PROD
else:
    ROOT = OUT / "site"
    if ROOT.exists():
        shutil.rmtree(ROOT)
    shutil.copytree(SITE, ROOT, ignore=shutil.ignore_patterns(".git", "*.pdf"))
    shutil.copyfile(HERE.parent / "index.proposed.html", ROOT / "index.html")
    srv = socketserver.TCPServer(("127.0.0.1", 0), partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/"

fails = []


def expect(name, got, want):
    ok = got == want
    print(f"{'PASS' if ok else 'FAIL'} {name}: {got!r}" + ("" if ok else f" (want {want!r})"))
    if not ok:
        fails.append(name)


with sync_playwright() as p:
    b = p.chromium.launch()
    errs = []
    for vw, vh, tag in ((1280, 900, "desktop"), (390, 844, "mobile")):
        pg = b.new_page(viewport={"width": vw, "height": vh}, device_scale_factor=1)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "Failed to load resource" not in m.text else None)
        pg.on("response", lambda r: errs.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        pg.goto(url, wait_until="domcontentloaded")
        pg.wait_for_timeout(1200)
        if tag == "desktop":
            expect("kicker", pg.locator(".hero .kicker").inner_text().strip().upper(), "AI CONSULTANCY · TRI-STATE FIRST, NATIONWIDE")
            expect("title says mid-market", "mid-market companies" in pg.title(), True)
            # defaults: read the page's own default inputs, then check its math (defaults changed 11-14; any set passes)
            v = pg.evaluate("""() => Object.fromEntries(['c-inq','c-val','c-cold','c-close','c-win','c-ppl','c-hrs','c-cost','c-ai']
                               .map(id => [id, parseFloat(document.getElementById(id).value)]))""")
            leak = v["c-inq"] * 12 * v["c-cold"] / 100 * v["c-close"] / 100 * v["c-val"]
            back = leak * v["c-win"] / 100
            hrs = v["c-ppl"] * v["c-hrs"] * v["c-ai"] / 100 * 48
            total = back + hrs * v["c-cost"]
            usd = lambda x: f"${round(x):,}"
            print("   defaults read off the page:", v)
            expect("default leak", pg.locator("#c-leak").inner_text(), usd(leak))
            expect("default back", pg.locator("#c-back").inner_text(), usd(back))
            expect("default hours", pg.locator("#c-hours").inner_text(), f"{round(hrs):,}")
            expect("default total", pg.locator("#c-total").inner_text(), usd(total))
            if pg.locator("#c-leaks").count():   # calculator v2 (ANVIL a355444): any leak, any repeat task
                pg.locator('button.add[data-add="leak"][data-name="Missed calls"]').click()
                line = pg.locator("#c-leaks .item").last
                expect("v2 new line named", line.locator(".nm").input_value() if line.locator(".nm").evaluate("e => 'value' in e")
                       else line.locator(".nm").inner_text().strip(), "Missed calls")
                for k, v in (("times", "20"), ("each", "300"), ("win", "50")):
                    line.locator(f'[data-k="{k}"]').fill(v) if line.locator(f'[data-k="{k}"]').get_attribute("type") != "range" \
                        else line.locator(f'[data-k="{k}"]').evaluate(f"e => {{ e.value = {v}; e.dispatchEvent(new Event('input', {{bubbles: true}})); }}")
                pg.wait_for_timeout(100)
                expect("v2 leak +missed calls", pg.locator("#c-leak").inner_text(), usd(leak + 20 * 12 * 300))
                expect("v2 back", pg.locator("#c-back").inner_text(), usd(back + 72000 * 0.5))
                expect("v2 total", pg.locator("#c-total").inner_text(), usd(total + 36000))
                line.locator(".rm").click()
                pg.wait_for_timeout(100)
                expect("v2 remove restores", pg.locator("#c-total").inner_text(), usd(total))
                btn = pg.locator('button.add[data-add="task"]').first
                for _ in range(15):
                    if btn.is_disabled():
                        break
                    btn.click()
                expect("v2 task cap 12", pg.locator("#c-tasks .item").count(), 12)
                expect("v2 add disabled at cap", btn.is_disabled(), True)
                href = pg.locator("#c-book").get_attribute("href")
                expect("v2 booking url under 1,400 chars", len(href) <= 1400, True)
                pg.reload(wait_until="domcontentloaded")
                pg.wait_for_timeout(800)
            # custom inputs
            pg.fill("#c-inq", "100"); pg.fill("#c-val", "12000")
            pg.evaluate("""() => { const s = (id, v) => { const e = document.getElementById(id); e.value = v;
                e.dispatchEvent(new Event('input', {bubbles: true})); };
                s('c-cold', 30); s('c-close', 25); s('c-win', 60); s('c-ai', 50); }""")
            pg.fill("#c-ppl", "5"); pg.fill("#c-hrs", "12"); pg.fill("#c-cost", "55")
            pg.wait_for_timeout(100)
            expect("custom leak", pg.locator("#c-leak").inner_text(), "$1,080,000")     # 100*12*.3*.25*12000
            expect("custom back", pg.locator("#c-back").inner_text(), "$648,000")
            expect("custom hours", pg.locator("#c-hours").inner_text(), "1,440")        # 5*12*.5*48
            expect("custom total", pg.locator("#c-total").inner_text(), "$727,200")     # 648000 + 1440*55
            pg.fill("#c-inq", "-5")
            pg.wait_for_timeout(50)
            expect("negative input clamps", pg.locator("#c-leak").inner_text(), "$0")
            pg.fill("#c-inq", "100")
            href = pg.locator("#c-book").get_attribute("href")
            q = parse_qs(urlparse(href).query)
            expect("book utm", q.get("utm_medium", [""])[0], "calculator")
            expect("a1 prefill", q.get("a1", [""])[0][:30], "Calculator: $1,080,000/yr leak")
            expect("nav link", pg.locator('nav.top a[href="#calculator"]').count(), 1)
        pg.locator("#calculator").scroll_into_view_if_needed()
        pg.wait_for_timeout(900)
        pg.screenshot(path=str(OUT / f"calc-{tag}.png"), full_page=False)
        if tag == "mobile":
            sw = pg.evaluate("document.documentElement.scrollWidth")
            expect("no horizontal scroll at 390", sw <= 390, True)
            el = pg.locator(".calc-out")
            el.scroll_into_view_if_needed()
            pg.wait_for_timeout(700)
            pg.screenshot(path=str(OUT / "calc-mobile-out.png"))
        pg.close()
    real = [e for e in errs if "calendly" not in e.lower() and "_vercel" not in e and "favicon" not in e.lower()]
    expect("console/page errors", real, [])
    b.close()
if srv:
    srv.shutdown()
print("ALL PASS" if not fails else f"FAILED: {fails}")
sys.exit(1 if fails else 0)
