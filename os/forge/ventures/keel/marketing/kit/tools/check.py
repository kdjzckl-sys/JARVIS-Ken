"""Render-check the Keel marketing kit in headless Chromium (Python Playwright, already on the box; no install).

Run ONLY under the shared heavy lock (README "Checking"):
    mkdir "$LOCALAPPDATA/jarvis/heavy.lock"     # retry every 30 s while it exists
    py -3 -I os/forge/bench/preflight.py --json   # GO or DEGRADED only
    py -3 -I os/forge/ventures/keel/marketing/kit/tools/check.py <preflight-status> [shots-dir]
    rmdir "$LOCALAPPDATA/jarvis/heavy.lock"

Every page at 390x844 and 1280x900, in dark and light: horizontal overflow, clipped or off-screen text,
targets under 48 px, WCAG contrast of every text run against its real background (colors resolved to sRGB
through a canvas, so OKLCH tokens are measured as rendered), console errors and network requests.
Every social SVG: text runs outside the canvas, the smallest edge margin, text touching the mark, contrast.
The one-pager is printed to PDF on US Letter and its pages are counted. Writes checks/results.json.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

from playwright.sync_api import sync_playwright

KIT = Path(__file__).resolve().parent.parent
PAGES = ["landing.html", "manifesto.html", "principles.html", "one-pager.html", "index.html"]
VIEWPORTS = [(390, 844), (1280, 900)]
SCHEMES = ["dark", "light"]

PAGE_JS = r"""
() => {
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', { willReadFrequently: true });
  const rgba = (c) => { cx.clearRect(0,0,1,1); cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0,0,1,1);
    const d = cx.getImageData(0,0,1,1).data; const a = (c.match(/\/\s*([\d.]+)\s*\)|rgba\([^)]*,\s*([\d.]+)\)/) || []);
    let alpha = 1; if (a[1]) alpha = parseFloat(a[1]); else if (a[2]) alpha = parseFloat(a[2]);
    if (c === 'transparent') alpha = 0; return [d[0], d[1], d[2], alpha]; };
  const lum = ([r,g,b]) => { const f = v => { v /= 255; return v <= 0.04045 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); };
    return 0.2126*f(r) + 0.7152*f(g) + 0.0722*f(b); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05); };
  const visible = (el) => { const r = el.getBoundingClientRect(); if (r.width === 0 || r.height === 0) return false;
    const s = getComputedStyle(el); if (s.visibility === 'hidden' || s.display === 'none' || parseFloat(s.opacity) === 0) return false;
    if (el.closest('.sr-only')) return false; return true; };
  const bgOf = (el) => { let layers = []; for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      const c = rgba(getComputedStyle(n).backgroundColor); if (c[3] > 0) { layers.push(c); if (c[3] >= 1) break; } }
    let base = [255,255,255]; for (let i = layers.length - 1; i >= 0; i--) { const [r,g,b,a] = layers[i];
      base = [r*a + base[0]*(1-a), g*a + base[1]*(1-a), b*a + base[2]*(1-a)]; } return base; };
  const vw = document.documentElement.clientWidth;
  const out = { overflow_x_px: Math.max(0, document.documentElement.scrollWidth - vw, document.body.scrollWidth - vw),
    clipped: 0, clipped_detail: [], targets: 0, targets_small: 0, small_detail: [], min_target_px: 9999,
    texts: 0, min_contrast: 99, contrast_fails: 0, fail_detail: [] };
  const all = document.body.querySelectorAll('*');
  for (const el of all) {
    if (['SCRIPT','STYLE','svg','path','rect','g','title','IFRAME'].includes(el.tagName) || el.closest('svg')) continue;
    const hasText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!hasText || !visible(el)) continue;
    out.texts++;
    const s = getComputedStyle(el), r = el.getBoundingClientRect();
    const ox = s.overflowX, clipX = ox !== 'visible' && el.scrollWidth > el.clientWidth + 1 && !el.closest('.tbl');
    const off = r.right > vw + 1 || r.left < -1;
    if (clipX || off) { out.clipped++; out.clipped_detail.push(el.tagName + ': ' + el.textContent.trim().slice(0, 50)); }
    const fg = rgba(s.color), bg = bgOf(el); const c = ratio(fg, bg);
    const size = parseFloat(s.fontSize), bold = parseInt(s.fontWeight) >= 700;
    const need = (size >= 24 || (bold && size >= 18.66)) ? 3 : 4.5;
    if (c < out.min_contrast) out.min_contrast = c;
    if (c < need) { out.contrast_fails++; out.fail_detail.push(c.toFixed(2) + ' ' + el.textContent.trim().slice(0, 40)); }
  }
  // text touching the drawn mark (fin and bulb; the waterline rect is the page line itself)
  out.mark_overlaps = 0;
  const marks = [...document.querySelectorAll('.sym svg path')].filter(p => p.closest('svg').getBoundingClientRect().width > 0).map(p => p.getBoundingClientRect());
  for (const el of all) {
    if (el.closest('svg') || !visible(el) || !marks.length) continue;
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
    const rg = document.createRange(); rg.selectNodeContents(el);
    for (const tr of rg.getClientRects()) for (const m of marks) {
      if (Math.min(tr.right, m.right) - Math.max(tr.left, m.left) > 0 && Math.min(tr.bottom, m.bottom) - Math.max(tr.top, m.top) > 0) {
        out.mark_overlaps++; out.clipped_detail.push('touches mark: ' + el.textContent.trim().slice(0, 40)); }
    }
  }
  out.clipped += out.mark_overlaps;
  const tsel ='a[href], button, input:not([type=radio]):not([type=checkbox]):not([type=hidden]), select, textarea, label.choice, [tabindex]:not([tabindex="-1"])';
  for (const el of document.querySelectorAll(tsel)) {
    if (!visible(el)) continue; const r = el.getBoundingClientRect(); out.targets++;
    const m = Math.min(r.width, r.height); if (m < out.min_target_px) out.min_target_px = Math.round(m * 10) / 10;
    if (m < 48 - 0.01) { out.targets_small++; out.small_detail.push(el.tagName + ' ' + Math.round(r.width) + 'x' + Math.round(r.height) + ' ' + (el.textContent || el.name || '').trim().slice(0, 30)); }
  }
  out.min_contrast = Math.round(out.min_contrast * 100) / 100;
  return out;
}
"""

SVG_JS = r"""
() => {
  const svg = document.querySelector('svg'); const W = +svg.getAttribute('width'), H = +svg.getAttribute('height');
  const hex = h => [parseInt(h.slice(1,3),16), parseInt(h.slice(3,5),16), parseInt(h.slice(5,7),16)];
  const lum = ([r,g,b]) => { const f = v => { v /= 255; return v <= 0.04045 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); };
    return 0.2126*f(r) + 0.7152*f(g) + 0.0722*f(b); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05); };
  const rects = svg.querySelectorAll(':scope > g > rect');
  const pageBg = rects[0].getAttribute('fill'), aboveBg = rects[1].getAttribute('fill');
  const line = svg.querySelector('rect.waterline'); const lineY = +line.getAttribute('y');
  const keel = svg.querySelector('g.keel'); const kb = keel.getBoundingClientRect();
  // the fin and bulb only, below the waterline: the symbol's own waterline is part of the page line
  const finTop = lineY + +line.getAttribute('height');
  const out = { texts: 0, out_of_bounds: 0, min_margin_px: 9999, keel_overlaps: 0, min_contrast: 99, detail: [] };
  for (const t of svg.querySelectorAll('text')) {
    if (t.closest('svg.lockup')) continue;
    out.texts++; const r = t.getBoundingClientRect();
    const m = Math.min(r.left, r.top, W - r.right, H - r.bottom); if (m < out.min_margin_px) out.min_margin_px = Math.round(m);
    if (r.left < 0 || r.top < 0 || r.right > W || r.bottom > H) { out.out_of_bounds++; out.detail.push('outside: ' + t.textContent.slice(0, 40)); }
    const ix = Math.min(r.right, kb.right) - Math.max(r.left, kb.left), iy = Math.min(r.bottom, kb.bottom) - Math.max(r.top, Math.max(kb.top, finTop));
    if (ix > 0 && iy > 0) { out.keel_overlaps++; out.detail.push('touches mark: ' + t.textContent.slice(0, 40)); }
    const lr = line.getBoundingClientRect(); if (r.bottom > lr.top && r.top < lr.bottom) { out.keel_overlaps++; out.detail.push('crosses waterline: ' + t.textContent.slice(0, 40)); }
    const fi = t.closest('g.fillin'); const bg = fi ? fi.querySelector('rect').getAttribute('fill') : ((r.top + r.bottom) / 2 < lineY ? aboveBg : pageBg);
    const c = ratio(hex(t.getAttribute('fill')), hex(bg)); if (c < out.min_contrast) out.min_contrast = Math.round(c * 100) / 100;
  }
  return out;
}
"""


def main():
    preflight = sys.argv[1] if len(sys.argv) > 1 else "not run"
    shots = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
    res = {"ran_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "preflight": preflight, "pages": [], "svgs": []}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        res["engine"] = f"Chromium {browser.version} (Playwright, headless)"
        for name in PAGES:
            url = (KIT / name).as_uri()
            for (w, h) in VIEWPORTS:
                for scheme in SCHEMES:
                    ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme=scheme, device_scale_factor=1)
                    page = ctx.new_page()
                    reqs, errs = [], []
                    page.on("request", lambda r: reqs.append(r.url) if r.url != url else None)
                    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                    page.on("pageerror", lambda e: errs.append(str(e)))
                    page.goto(url, wait_until="load")
                    page.wait_for_timeout(250)
                    m = page.evaluate(PAGE_JS)
                    if shots:
                        page.screenshot(path=str(shots / f"{name[:-5]}-{w}-{scheme}.png"), full_page=True)
                    res["pages"].append({"file": name, "viewport": f"{w}x{h}", "scheme": scheme,
                                         "console_errors": len(errs), "console_detail": errs[:5],
                                         "requests": len(reqs), "request_detail": reqs[:5], **m})
                    if name == "one-pager.html" and (w, scheme) == (1280, "light"):
                        pdf = page.pdf(format="Letter", print_background=True, prefer_css_page_size=True)
                        (KIT / "one-pager.pdf").write_bytes(pdf)
                        res["onepager_pages"] = pdf.count(b"/Type /Page") - pdf.count(b"/Type /Pages")
                    ctx.close()
        for f in sorted((KIT / "social").glob("*.svg")):
            w = int(f.read_text(encoding="utf-8").split('width="', 1)[1].split('"', 1)[0])
            hh = int(f.read_text(encoding="utf-8").split('height="', 1)[1].split('"', 1)[0])
            ctx = browser.new_context(viewport={"width": w, "height": hh}, device_scale_factor=1)
            page = ctx.new_page()
            reqs, errs = [], []
            page.on("request", lambda r, u=f.as_uri(): reqs.append(r.url) if r.url != u else None)
            page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            page.goto(f.as_uri(), wait_until="load")
            m = page.evaluate(SVG_JS)
            if shots:
                page.screenshot(path=str(shots / f"{f.stem}.png"))
            res["svgs"].append({"file": f.name, "requests": len(reqs), "console_errors": len(errs), **m})
            ctx.close()
        browser.close()
    P = res["pages"]
    res["summary"] = {
        "overflow_max": max(p["overflow_x_px"] for p in P), "clipped": sum(p["clipped"] for p in P),
        "text_touching_mark": sum(p["mark_overlaps"] for p in P),
        "small_targets": sum(p["targets_small"] for p in P), "min_target_px": min(p["min_target_px"] for p in P),
        "min_contrast": min(p["min_contrast"] for p in P), "contrast_fails": sum(p["contrast_fails"] for p in P),
        "console_errors": sum(p["console_errors"] for p in P) + sum(s["console_errors"] for s in res["svgs"]),
        "requests": sum(p["requests"] for p in P) + sum(s["requests"] for s in res["svgs"]),
        "onepager_pages": res.get("onepager_pages"), "renders": len(P),
        "svg_out_of_bounds": sum(s["out_of_bounds"] for s in res["svgs"]), "svg_overlaps": sum(s["keel_overlaps"] for s in res["svgs"]),
        "svg_min_contrast": min(s["min_contrast"] for s in res["svgs"]), "svg_min_margin_px": min(s["min_margin_px"] for s in res["svgs"]),
    }
    (KIT / "checks" / "results.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res["summary"], indent=2))
    for p in P:
        if p["overflow_x_px"] or p["clipped"] or p["targets_small"] or p["contrast_fails"] or p["console_errors"] or p["requests"]:
            print("ISSUE", p["file"], p["viewport"], p["scheme"], p["overflow_x_px"], p["clipped_detail"][:3], p["small_detail"][:4], p["fail_detail"][:3], p["console_detail"][:2], p["request_detail"][:2])
    for s in res["svgs"]:
        if s["out_of_bounds"] or s["keel_overlaps"] or s["requests"] or s["console_errors"]:
            print("SVG ISSUE", s["file"], s["detail"][:4])


if __name__ == "__main__":
    main()
