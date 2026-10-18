#!/usr/bin/env python3
"""v6 verification for the homepage on the running preview (:4100 serves the branch
worktree). One Chromium, one page at a time, closed after. Class C.

  py -3.14 os/auctus/site/masterpiece/v6_verify.py [--port 4100]

Shots -> os/auctus/site/masterpiece/shots/v6-*.png. Prints a JSON report:
overflow, console errors, promo rotation / hover pause / focus stop / dismiss
persistence / reduced-motion, promo target sizes, and the computed contrast of
every visible text node inside the Paper chapters.
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHOTS = HERE / "shots"

CONTRAST_JS = r"""
() => {
  function rgb(s){ const m = s.match(/rgba?\(([^)]+)\)/); if(!m) return null;
    const p = m[1].split(',').map(x=>parseFloat(x)); return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}; }
  function lum(c){ const f=v=>{v/=255; return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};
    return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b); }
  function bgOf(el){ while(el){ const c=rgb(getComputedStyle(el).backgroundColor); if(c&&c.a>0.95) return c; el=el.parentElement; } return {r:13,g:13,b:11,a:1}; }
  const out=[]; let min=99, minAt='';
  document.querySelectorAll('section.paper, .close').forEach(sec=>{
    const w=document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
    let n; while((n=w.nextNode())){
      const t=n.textContent.trim(); if(!t) continue;
      const el=n.parentElement; const cs=getComputedStyle(el);
      if(cs.visibility==='hidden'||cs.display==='none'||parseFloat(cs.opacity)===0) continue;
      const r=el.getBoundingClientRect(); if(r.width===0||r.height===0) continue;
      const fg=rgb(cs.color), bg=bgOf(el); if(!fg) continue;
      const a=lum(fg), b=lum(bg); const ratio=(Math.max(a,b)+0.05)/(Math.min(a,b)+0.05);
      const size=parseFloat(cs.fontSize), bold=parseInt(cs.fontWeight)>=700;
      const large = size>=24 || (size>=18.66 && bold);
      const need = large?3:4.5;
      if(ratio<min){min=ratio; minAt=(sec.id||sec.className)+': '+t.slice(0,40);}
      if(ratio<need) out.push({sec:sec.id||sec.className, text:t.slice(0,50), ratio:+ratio.toFixed(2), need});
    }
  });
  return {fails: out, min:+min.toFixed(2), minAt};
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=4100)
    a = ap.parse_args()
    url = f"http://127.0.0.1:{a.port}/"
    SHOTS.mkdir(parents=True, exist_ok=True)
    rep = {}
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        try:
            # 1) screenshots + overflow + console at both widths (reduced motion so reveals settle)
            for tag, vp in (("1440", {"width": 1440, "height": 900}), ("390", {"width": 390, "height": 844})):
                ctx = b.new_context(viewport=vp, reduced_motion="reduce")
                pg = ctx.new_page()
                errs = []
                pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                pg.on("pageerror", lambda e: errs.append(str(e)))
                pg.goto(url, wait_until="networkidle", timeout=60000)
                pg.wait_for_timeout(800)
                pg.screenshot(path=str(SHOTS / f"v6-home-{tag}-fold.png"))
                pg.screenshot(path=str(SHOTS / f"v6-home-{tag}.png"), full_page=True)
                ov = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                rep[f"overflow_{tag}"] = ov
                rep[f"console_{tag}"] = [e for e in errs if "_vercel" not in e and "insights" not in e.lower() and "404" not in e]
                if tag == "1440":
                    rep["contrast"] = pg.evaluate(CONTRAST_JS)
                    rep["promo_targets"] = pg.evaluate("""() => [...document.querySelectorAll('#promo button, #promo a')]
                        .filter(e => e.offsetParent).map(e => { const r = e.getBoundingClientRect();
                        return [e.getAttribute('aria-label') || e.textContent.trim().slice(0, 20), Math.round(r.width), Math.round(r.height)]; })""")
                    rep["reduced_motion_rotates"] = None
                    first = pg.evaluate("document.querySelector('.promo-slide.is-on').getAttribute('aria-label')")
                    pg.wait_for_timeout(8000)
                    after = pg.evaluate("document.querySelector('.promo-slide.is-on').getAttribute('aria-label')")
                    rep["reduced_motion_rotates"] = first != after
                    rep["reduced_motion_stop_label"] = pg.get_attribute("#promo-pause", "aria-label")
                ctx.close()

            # 2) motion on: rotation, hover pause, focus stop, dismiss persistence
            ctx = b.new_context(viewport={"width": 1440, "height": 900})
            pg = ctx.new_page()
            pg.goto(url, wait_until="networkidle", timeout=60000)
            on = "document.querySelector('.promo-slide.is-on').getAttribute('aria-label')"
            s0 = pg.evaluate(on)
            pg.mouse.move(700, 600)
            pg.wait_for_timeout(7800)
            s1 = pg.evaluate(on)
            rep["rotates"] = s0 != s1
            pg.hover("#promo-view")
            pg.wait_for_timeout(7800)
            s2 = pg.evaluate(on)
            rep["hover_pauses"] = s1 == s2
            pg.mouse.move(700, 600)
            pg.focus("#promo-next")
            label = pg.get_attribute("#promo-pause", "aria-label")
            pg.wait_for_timeout(7800)
            s3 = pg.evaluate(on)
            pg.mouse.move(700, 700)
            pg.wait_for_timeout(7800)
            s4 = pg.evaluate(on)
            rep["focus_stops_for_good"] = (label == "Start slide rotation") and s3 == s4
            pg.click("#promo-next")
            rep["next_button_advances"] = pg.evaluate(on) != s4
            pg.click("#promo-close")
            rep["dismiss_hides"] = pg.evaluate("document.getElementById('promo').hidden")
            pg.reload(wait_until="domcontentloaded")
            rep["dismiss_persists"] = pg.evaluate("document.getElementById('promo').hidden")
            pg.evaluate("localStorage.removeItem('auctus-promo')")
            ctx.close()

            # 3) mobile promo shot (motion on, before any dismissal)
            ctx = b.new_context(viewport={"width": 390, "height": 844})
            pg = ctx.new_page()
            pg.goto(url, wait_until="networkidle", timeout=60000)
            pg.screenshot(path=str(SHOTS / "v6-promo-390.png"), clip={"x": 0, "y": 0, "width": 390, "height": 120})
            rep["promo_overflow_390"] = pg.evaluate("document.querySelector('#promo').scrollWidth - document.querySelector('#promo').clientWidth")
            ctx.close()
        finally:
            b.close()
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
