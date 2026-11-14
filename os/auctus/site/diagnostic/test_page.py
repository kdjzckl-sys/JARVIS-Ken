"""Browser checks, one Chromium session:
  1. the proposed /diagnostic page (served locally): errors, phone width, links, FAQ, screenshots
  2. PROD calendar (#book): does the iframe follow Calendly's own calendly.page_height (no inner scrollbar)?
  3. PROD top nav at 1001-1180 px: do the links fit on one line?
  py -3.14 os/auctus/site/diagnostic/test_page.py <scratch_dir>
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

HERE = Path(__file__).resolve().parent
SITE = Path("C:/Users/lionelke/Downloads/Auctus Website New")
OUT = Path(sys.argv[1])
ROOT = OUT / "dx-site"
if ROOT.exists():
    shutil.rmtree(ROOT)
ROOT.mkdir(parents=True)
shutil.copyfile(HERE / "diagnostic.proposed.html", ROOT / "diagnostic.html")
for f in ("logo.svg", "logo.png"):
    if (SITE / f).exists():
        shutil.copyfile(SITE / f, ROOT / f)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = socketserver.TCPServer(("127.0.0.1", 0), partial(Quiet, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
LOCAL = f"http://127.0.0.1:{srv.server_address[1]}/diagnostic.html"
PROD = "https://auctussystemsops.com/"
fails = []


def expect(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f": {detail}" if detail else ""))
    if not ok:
        fails.append(name)


PH = """window.__ph = []; window.addEventListener('message', e => {
  try { if (e.data && e.data.event === 'calendly.page_height') window.__ph.push(parseInt(e.data.payload.height, 10)); } catch (x) {} });"""

with sync_playwright() as p:
    b = p.chromium.launch()
    # 1. diagnostic page
    for vw, vh, tag in ((1280, 900, "desktop"), (390, 844, "mobile")):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        errs = []
        pg.on("pageerror", lambda e: errs.append(f"pageerror {e}"))
        pg.on("response", lambda r: errs.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        pg.goto(LOCAL, wait_until="domcontentloaded")
        pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelectorAll('.reveal').forEach(e => e.classList.add('in'))")
        real = [e for e in errs if "_vercel" not in e and "favicon" not in e]
        expect(f"diagnostic {tag}: no page errors or failed loads", not real, "; ".join(real)[:300])
        sw = pg.evaluate("document.documentElement.scrollWidth")
        expect(f"diagnostic {tag}: no horizontal scroll", sw <= vw, f"scrollWidth {sw}")
        if tag == "desktop":
            expect("h1", "before you build anything" in pg.locator("h1").inner_text())
            expect("4 at-a-glance facts", pg.locator(".hero .facts > div").count() == 4)
            expect("5 FAQ entries", pg.locator(".faq details").count() == 5)
            hrefs = pg.eval_on_selector_all("a.cta", "els => els.map(e => e.getAttribute('href'))")
            cal = [h for h in hrefs if "calendly.com" in h]
            expect("book CTAs carry utm_medium=diagnostic-page", len(cal) == 2 and all(
                parse_qs(urlparse(h).query).get("utm_medium") == ["diagnostic-page"] for h in cal), str(len(cal)))
            expect("calculator link", "/#calculator" in hrefs)
            bad = pg.eval_on_selector_all("a[href^='#']", "els => els.map(e => e.getAttribute('href')).filter(h => h !== '#main')")
            expect("no dead in-page anchors", not bad, str(bad))
            pg.screenshot(path=str(OUT / "dx-desktop-full.png"), full_page=True)
        else:
            pg.screenshot(path=str(OUT / "dx-mobile-full.png"), full_page=True)
        pg.close()

    # 2. prod calendar
    for vw, vh, tag in (((1280, 900, "1280"), (390, 844, "390")) if "local" not in sys.argv[2:] else ()):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        pg.add_init_script(PH)
        pg.goto(PROD + "#book", wait_until="domcontentloaded")
        try:
            pg.wait_for_selector("#cal-widget iframe", timeout=20000)
            pg.wait_for_function("window.__ph && window.__ph.length > 0", timeout=20000)
            pg.wait_for_timeout(1500)
            last = pg.evaluate("window.__ph[window.__ph.length - 1]")
            wh = pg.evaluate("parseInt(getComputedStyle(document.getElementById('cal-widget')).height, 10)")
            expect(f"calendar {tag}: frame follows Calendly height", abs(wh - (last + 4)) <= 2, f"reported {last}px, widget {wh}px")
            try:   # pick the first available day; the frame should grow with the time list
                fr = pg.frame_locator("#cal-widget iframe")
                fr.locator("button[aria-label*='Times available']").first.click(timeout=8000)
                pg.wait_for_timeout(2500)
                last2 = pg.evaluate("window.__ph[window.__ph.length - 1]")
                wh2 = pg.evaluate("parseInt(getComputedStyle(document.getElementById('cal-widget')).height, 10)")
                expect(f"calendar {tag}: after picking a day", abs(wh2 - (last2 + 4)) <= 2, f"reported {last2}px, widget {wh2}px")
            except Exception as e:
                print(f"note calendar {tag}: day click skipped ({str(e)[:90]})")
            pg.locator("#cal-frame").screenshot(path=str(OUT / f"cal-{tag}.png"))
        except Exception as e:
            expect(f"calendar {tag}: Calendly loaded and reported a height", False, str(e)[:160])
        pg.close()

    # 3. prod nav at the tight widths
    for vw in ((1001, 1050, 1100, 1180) if "local" not in sys.argv[2:] else ()):
        pg = b.new_page(viewport={"width": vw, "height": 800})
        pg.goto(PROD, wait_until="domcontentloaded")
        pg.wait_for_timeout(800)
        r = pg.evaluate("""() => { const n = document.querySelector('nav.top .navlinks'); if (!n) return null;
          const as = [...n.querySelectorAll('a')]; const tops = new Set(as.map(a => Math.round(a.getBoundingClientRect().top)));
          const cta = document.querySelector('nav.top .cta').getBoundingClientRect(); const last = as[as.length - 1].getBoundingClientRect();
          return { links: as.length, rows: tops.size, overflow: n.scrollWidth > n.clientWidth + 1, overlapCta: last.right > cta.left - 4,
                   visible: getComputedStyle(n).display !== 'none' }; }""")
        if r and r["visible"]:
            expect(f"nav {vw}px: {r['links']} links on one row, no overflow, clear of Book", r["rows"] == 1 and not r["overflow"] and not r["overlapCta"], str(r))
        else:
            print(f"note nav {vw}px: link row hidden at this width (collapsed menu)")
        pg.close()
    b.close()
srv.shutdown()
print("ALL PASS" if not fails else f"FAILED: {fails}")
