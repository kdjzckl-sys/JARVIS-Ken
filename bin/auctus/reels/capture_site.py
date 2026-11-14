"""Capture the live site's calculator section as a reel source screen, plus named element boxes.

Logged-out public read of our own site (auctussystemsops.com). Third-party requests (Calendly embed, analytics,
pixels) are blocked, so the capture loads nothing but the site itself and registers no booking-widget traffic.

  py -3.14 bin/auctus/reels/capture_site.py                      # defaults on the live page (the site's example inputs)
  py -3.14 bin/auctus/reels/capture_site.py --set c-inq=40 --set c-val=60000 --name calculator-alt

Writes os/auctus/content/reels-lab/screens/site/<name>.png (the #calculator section at phone width, DPR 3) and
<name>.boxes.json: {box name: [x, y, w, h]} in image px, which reel.py resolves for {"box": {"name": ...}}.
It also records every output value it read, so a spec's claims can quote the exact figures on screen.
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "os/auctus/content/reels-lab/screens/site"
SITE = "https://auctussystemsops.com/"

BOXES = {
    "head": "#calculator .head",
    "title": "#calc-h",
    "inq": ".f:has(#c-inq)",
    "val": ".f:has(#c-val)",
    "cold": ".f:has(#c-cold)",
    "close": ".f:has(#c-close)",
    "win": ".f:has(#c-win)",
    "leakgroup": "#calc-form fieldset:nth-of-type(1)",
    "task": "#c-tasks .item",
    "taskgroup": "#calc-form fieldset:nth-of-type(2)",
    "out": ".calc-out",
    "total": ".calc-total",
    "totalnum": "#c-total",
    "leak": ".calc-row:has(#c-leak)",
    "leaknum": "#c-leak",
    "back": ".calc-row:has(#c-back)",
    "hours": ".calc-row:has(#c-hours)",
    "math": "#c-math",
    "book": "#c-book",
    "note": ".calc-note",
}
VALUES = ["c-total", "c-leak", "c-leak-x", "c-back", "c-back-x", "c-hours", "c-hours-x", "c-math"]
INPUTS = ["c-inq", "c-val", "c-cold", "c-close", "c-win", "c-ppl", "c-hrs", "c-cost", "c-ai"]

SHOW_CSS = """
.reveal, .js .reveal { opacity: 1 !important; transform: none !important; transition: none !important; }
*, *::before, *::after { animation: none !important; transition: none !important; caret-color: transparent !important; }
"""

RECT_JS = """([sels, root]) => {
  const r0 = document.querySelector(root).getBoundingClientRect();
  const out = {};
  for (const [k, s] of Object.entries(sels)) {
    const els = [...document.querySelectorAll(s)].filter(e => e.getClientRects().length);
    if (!els.length) { out[k] = null; continue; }
    const rs = els.map(e => e.getBoundingClientRect());
    const L = Math.min(...rs.map(r => r.left)), T = Math.min(...rs.map(r => r.top));
    const R = Math.max(...rs.map(r => r.right)), B = Math.max(...rs.map(r => r.bottom));
    out[k] = [L - r0.left, T - r0.top, R - L, B - T];
  }
  return out;
}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", default="calculator-430")
    ap.add_argument("--vw", type=int, default=430)
    ap.add_argument("--dpr", type=float, default=3.0)
    ap.add_argument("--set", action="append", default=[], help="input=value, e.g. c-inq=40 (typed as a visitor would)")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright

    OUT.mkdir(parents=True, exist_ok=True)
    host = urlparse(SITE).hostname
    blocked = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": a.vw, "height": 932}, device_scale_factor=a.dpr,
                            reduced_motion="reduce")
        pg = ctx.new_page()

        def gatekeep(route):
            h = urlparse(route.request.url).hostname or ""
            ok = h == host or h.endswith("." + host) or h in ("fonts.googleapis.com", "fonts.gstatic.com")
            if ok:
                return route.continue_()
            blocked.append(h)
            return route.abort()

        pg.route("**/*", gatekeep)
        pg.goto(SITE, wait_until="domcontentloaded")
        pg.add_style_tag(content=SHOW_CSS)
        pg.wait_for_selector("#c-total")
        pg.evaluate("document.fonts.ready.then(() => true)")
        for kv in a.set:
            k, v = kv.split("=", 1)
            loc = pg.locator(f"#{k}")
            if (loc.get_attribute("type") or "") == "range":
                loc.evaluate("(e, v) => { e.value = v; e.dispatchEvent(new Event('input', {bubbles: true})); }", v)
            else:
                loc.fill(v)
                loc.dispatch_event("input")
        pg.evaluate("() => { const d = document.querySelector('details.calc-math'); if (d) d.open = true; }")
        pg.wait_for_function("() => (document.getElementById('c-total').textContent || '').trim() !== '$0'", timeout=8000)
        pg.locator("#calculator").scroll_into_view_if_needed()
        pg.wait_for_timeout(400)
        # a sticky site header would overlay the section in an element screenshot; hide only fixed/sticky chrome
        pg.evaluate("""() => { for (const e of document.querySelectorAll('body *')) {
            const p = getComputedStyle(e).position;
            if ((p === 'fixed' || p === 'sticky') && !e.closest('#calculator')) e.style.setProperty('display', 'none', 'important'); } }""")
        pg.locator("#calculator").scroll_into_view_if_needed()
        pg.wait_for_timeout(250)
        rects = pg.evaluate(RECT_JS, [BOXES, "#calculator"])
        values = {k: (pg.locator(f"#{k}").inner_text().strip() if pg.locator(f"#{k}").count() else None) for k in VALUES}
        inputs = {k: pg.locator(f"#{k}").input_value() for k in INPUTS}
        png = OUT / f"{a.name}.png"
        pg.locator("#calculator").screenshot(path=str(png))
        ctx.close()
        b.close()

    boxes = {k: (None if r is None else [round(v * a.dpr, 1) for v in r]) for k, r in rects.items()}
    missing = [k for k, v in boxes.items() if v is None]
    meta = {"source": SITE + "#calculator", "captured_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "viewport_css": a.vw, "dpr": a.dpr, "units": "image px", "inputs": inputs, "values": values,
            "set_by_capture": a.set, "blocked_third_party_hosts": sorted(set(blocked)), "missing": missing}
    (OUT / f"{a.name}.boxes.json").write_text(json.dumps({"meta": meta, "boxes": boxes}, indent=1), encoding="utf-8")
    from PIL import Image
    w, h = Image.open(png).size
    print(f"{png}  {w}x{h}")
    print("inputs:", json.dumps(inputs))
    print("values:", json.dumps({k: v for k, v in values.items() if k != "c-math"}))
    print("math:", (values.get("c-math") or "").replace("\n", " | ")[:600])
    if missing:
        print("MISSING boxes:", missing)


if __name__ == "__main__":
    main()
