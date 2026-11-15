"""Live "in use" screen sessions for reel.py: a real page at phone size, driven by a visible finger, timed to the VO.

Kenneth, 2026-11-14, on the m1 reels: "it should feel like someone is using it". A use shot records the real page
(the live site, or a local report) frame by frame while a finger taps, types, drags sliders and swipes on the words
the voice says. Every frame is a real render of the real page; nothing is mocked.

Rules baked in:
- Network is allowlisted per session. Everything else is aborted (analytics, pixels, Calendly).
- A tap on a link that leaves the page is shown and never followed, so no booking page is opened and nothing is sent.
- Calendly is bot-protected and does not load headless; the recorder does not try to get past that.

Spec (in a reel spec):
  "sessions": {"site": {"url": "https://auctussystemsops.com/", "allow": ["auctussystemsops.com", ...],
                        "setup": [{"click": "#promo-close"}, {"scroll": {"sel": "#calc-h"}, "offset": 70}]}}
  shot: {"use": "site", "do": [{"type": {"sel": "#c-inq"}, "text": "100", "at": "100 inquiries"}, ...]}
Actions: tap, type (text, cps), drag (range input; to), point (dur), scroll (offset, dur), hide.
Targets: {"sel": css} or {"text": t} (the smallest visible element containing t, preferring one on screen).
Timing: "at" = a phrase in the scene's VO (the press lands on its first word), or "t" = seconds after the shot starts.
"""
import math
import os
import shutil
import subprocess
from pathlib import Path
from urllib.parse import urlparse

VW, VH, DPR = 430, 540, 1.8                  # phone viewport (CSS px) at 1.8x = 774 x 972 output px (both even)
SCR_W, SCR_H = round(VW * DPR), round(VH * DPR)
TRAVEL = 0.45                                # finger travel before a press lands on its word
TAP_HOLD = 0.14
RIPPLE = 0.4
ACTIONS = ("tap", "type", "drag", "point", "scroll", "hide")


def ease(p):
    p = max(0.0, min(1.0, p))
    return (1 - math.cos(math.pi * p)) / 2


FINGER_JS = r"""
(() => {
  if (window.__fg) return;
  const mk = () => {
    if (document.getElementById('__fg') || !document.documentElement) return;
    const s = document.createElement('style');
    s.textContent = `#__fg,#__rp{position:fixed;left:0;top:0;pointer-events:none;z-index:2147483647;border-radius:50%;
 opacity:0;width:46px;height:46px;margin:-23px 0 0 -23px;box-sizing:border-box}
#__fg{background:rgba(120,120,120,.42);border:2px solid rgba(255,255,255,.95);box-shadow:0 0 0 1.5px rgba(0,0,0,.45),0 3px 14px rgba(0,0,0,.45)}
#__rp{border:3px solid rgba(255,255,255,.9);box-shadow:0 0 0 1.5px rgba(0,0,0,.35)}
html{scroll-behavior:auto!important}
.reveal,.js .reveal{opacity:1!important;transform:none!important;transition:none!important}`;
    document.documentElement.appendChild(s);
    const r = document.createElement('div'); r.id = '__rp';
    const f = document.createElement('div'); f.id = '__fg';
    document.documentElement.appendChild(r); document.documentElement.appendChild(f);
  };
  window.__fg = (x, y, op, pr, rp, rx, ry) => {
    mk();
    const f = document.getElementById('__fg'), r = document.getElementById('__rp');
    f.style.transform = `translate(${x}px,${y}px) scale(${pr ? 0.82 : 1})`;
    f.style.opacity = op;
    f.style.background = pr ? 'rgba(120,120,120,.62)' : 'rgba(120,120,120,.42)';
    if (rp >= 0 && rp < 1) { r.style.transform = `translate(${rx}px,${ry}px) scale(${1 + rp * 1.7})`; r.style.opacity = (1 - rp) * 0.85; }
    else r.style.opacity = 0;
  };
  // a tap on a link that leaves the page (booking, new tab) is shown, never followed
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    const u = new URL(a.href, location.href);
    if (a.target === '_blank' || u.host !== location.host || u.pathname !== location.pathname) e.preventDefault();
  }, true);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mk); else mk();
})();
"""

FIND_JS = """([sel, text]) => {
  const vis = e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden';
  const onScreen = e => { const r = e.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; };
  let c = [];
  if (sel) c = [...document.querySelectorAll(sel)].filter(vis);
  else c = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6,p,li,th,td,dt,dd,a,button,label,summary,legend,caption,figcaption,span,strong,b,em,div,output,small')]
        .filter(e => vis(e) && (e.innerText || '').includes(text));
  if (!c.length) return null;
  // a text match keeps only the innermost elements: a big on-screen wrapper that also contains the text must
  // never win over the exact element (u4: the setup scroll landed on the wrong section)
  if (!sel) c = c.filter(e => !c.some(o => o !== e && e.contains(o)));
  c.sort((a, b) => (onScreen(b) - onScreen(a)) || (sel ? 0 : a.innerText.length - b.innerText.length));
  return c[0];
}"""

RECT_JS = "e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height, scrollY]; }"




def resolve(page, tgt):
    if isinstance(tgt, str):
        tgt = {"sel": tgt}
    h = page.evaluate_handle(FIND_JS, [tgt.get("sel"), tgt.get("text")])
    el = h.as_element()
    if el is None:
        raise SystemExit(f"use: target not found on the page: {tgt!r}")
    return el


def open_session(browser, sess, root):
    """A phone-sized page on the session's URL, network allowlisted, setup applied off camera."""
    allow = [h.lower() for h in sess.get("allow", [])]
    blocked = set()
    # "mobile": false for a page with no viewport meta (a local report): a phone would lay it out at 980 px and
    # zoom out; a plain 430 px window renders it at true phone width instead
    mob = bool(sess.get("mobile", True))
    ctx = browser.new_context(viewport={"width": VW, "height": VH}, device_scale_factor=DPR, is_mobile=mob,
                              has_touch=True)
    ctx.add_init_script(FINGER_JS)
    page = ctx.new_page()

    def gate(route):
        u = urlparse(route.request.url)
        if u.scheme in ("file", "data", "blob", "about"):
            return route.continue_()
        h = (u.hostname or "").lower()
        if any(h == a or h.endswith("." + a) for a in allow):
            return route.continue_()
        blocked.add(h)
        return route.abort()

    page.route("**/*", gate)
    url = sess.get("url") or (root / sess["src"]).resolve().as_uri()
    try:
        page.goto(url, wait_until="networkidle", timeout=30000)
    except Exception:
        page.goto(url, wait_until="domcontentloaded", timeout=30000)
    if sess.get("css"):   # phone-fit styling for a page we own (e.g. a wide report table); never its text
        page.add_style_tag(content=sess["css"])
    page.evaluate("document.fonts.ready.then(() => true)")
    page.evaluate("() => window.__fg && window.__fg(0, 0, 0, false, -1, 0, 0)")
    for st in sess.get("setup", []):
        if "click" in st:
            loc = page.locator(st["click"])
            if loc.count():
                loc.first.click()
        elif "scroll" in st:
            el = resolve(page, st["scroll"])
            l, t, w, h, sy = el.evaluate(RECT_JS)
            page.evaluate(f"window.scrollTo(0, {max(0.0, sy + t - float(st.get('offset', 80)))})")
        elif "js" in st:
            page.evaluate(st["js"])
        elif "set" in st:   # {"set": {"sel": "#c-inq"}, "value": "60"} off camera
            el = resolve(page, st["set"])
            el.evaluate("(e, v) => { e.value = v; e.dispatchEvent(new Event('input', {bubbles: true}));"
                        " e.dispatchEvent(new Event('change', {bubbles: true})); }", str(st["value"]))
        page.wait_for_timeout(int(st.get("wait", 250)))
    page.wait_for_timeout(400)
    return ctx, page, blocked


def snapshot(browser, sess, root, path):
    ctx, page, _ = open_session(browser, sess, root)
    page.screenshot(path=str(path), type="png")
    ctx.close()


def plan(acts):
    """Windows per action (seconds on the reel clock): w0 = finger starts moving, w1 = action done."""
    for a in acts:
        k, ta = a["kind"], a["ta"]
        if k == "scroll":
            a["w0"], a["w1"] = ta, ta + float(a.get("dur", 0.9))
        elif k == "hide":
            a["w0"], a["w1"] = ta, ta
        else:
            a["w0"] = ta - TRAVEL
            if k == "tap":
                a["w1"] = ta + 0.55
            elif k == "type":
                a["w1"] = ta + 0.15 + len(str(a["text"])) / float(a.get("cps", 9)) + 0.45
            elif k == "drag":
                a["w1"] = ta + float(a.get("dur", 0.8)) + 0.35
            elif k == "point":
                a["w1"] = ta + float(a.get("dur", 1.1))
    return acts


def record(browser, sess, root, acts, t0, t1, fps, outdir: Path, log=print):
    """Frames of the live session for reel-clock [t0, t1) into outdir/f00000.jpg..., then outdir.mp4. Returns frame count."""
    if outdir.exists():
        shutil.rmtree(outdir)
    outdir.mkdir(parents=True)
    ctx, page, blocked = open_session(browser, sess, root)
    acts = plan(sorted(acts, key=lambda a: a["ta"]))
    n = int(round((t1 - t0) * fps)) + 2
    fx, fy, op = VW * 0.6, VH * 0.7, 0.0
    started, fired = set(), set()
    st = {}
    typed = {}
    prev = None
    shots = 0
    for i in range(n):
        t = t0 + i / fps
        # start actions whose window opened (resolve targets on the live page as it is now)
        for j, a in enumerate(acts):
            if j in started or t < a["w0"]:
                continue
            started.add(j)
            s = st.setdefault(j, {})
            s["from"] = (fx, fy) if op > 0.3 else None
            if a["kind"] == "hide":
                op = 0.0
            elif a["kind"] == "scroll":
                el = resolve(page, a["to"]) if a.get("to") is not None else None
                sy = page.evaluate("scrollY")
                maxy = page.evaluate("document.documentElement.scrollHeight - innerHeight")
                if el is not None:
                    l, tt, w, h, _ = el.evaluate(RECT_JS)
                    goal = sy + tt - float(a.get("offset", 80))
                else:
                    goal = sy + float(a.get("by", 300))
                s["y0"], s["y1"] = sy, max(0.0, min(maxy, goal))
                if os.environ.get("USE_DEBUG"):
                    print(f"  scroll {j} t={t:.2f} y0={sy:.0f} goal={goal:.0f} max={maxy:.0f}")
            else:
                s["el"] = resolve(page, a["on"] if a["kind"] == "drag" else a["to"])
                l, tt, w, h, _ = s["el"].evaluate(RECT_JS)
                if tt + h < 40 or tt > VH - 30:   # a finger can't touch what isn't on screen: the spec needs a scroll first
                    print(f"WARN use: {a['kind']} target is off screen at t={t:.2f} (top {tt:.0f} of {VH}): {a.get('to') or a.get('on')}")
                if a["kind"] == "drag":
                    s["v0"] = float(s["el"].evaluate("e => e.value"))
                    s["mn"] = float(s["el"].evaluate("e => e.min || 0"))
                    s["mx"] = float(s["el"].evaluate("e => e.max || 100"))
        # scrolling runs on its own clock, alongside the finger (a finger move never stalls a scroll)
        sc = None
        for j, a in enumerate(acts):
            if a["kind"] != "scroll" or j not in started:
                continue
            if t >= a["w1"]:
                if not st[j].get("done"):
                    page.evaluate(f"window.scrollTo(0, {st[j]['y1']:.2f})")
                    st[j]["done"] = True
            else:
                sc = j
        if sc is not None:
            a, s = acts[sc], st[sc]
            p = (t - a["w0"]) / max(0.01, a["w1"] - a["w0"])
            y = s["y0"] + (s["y1"] - s["y0"]) * ease(p)
            page.evaluate(f"window.scrollTo(0, {y:.2f})")
            if os.environ.get("USE_DEBUG") and i % 5 == 0:
                print(f"    t={t:.2f} want={y:.0f} got={page.evaluate('scrollY'):.0f}")
        # the finger: the latest finger action whose window holds t; else the swipe of a running scroll; else it fades
        cur = None
        for j, a in enumerate(acts):
            if a["kind"] not in ("scroll", "hide") and a["w0"] <= t <= a["w1"] + 1e-6:
                cur = j
        press, rp, rx, ry = False, -1.0, 0.0, 0.0
        if cur is None and sc is not None:
            a, s = acts[sc], st[sc]
            p = (t - a["w0"]) / max(0.01, a["w1"] - a["w0"])
            dy = s["y1"] - s["y0"]
            sw = min(230.0, abs(dy) * 0.5) * (1 if dy > 0 else -1)
            x0, y0 = VW * 0.62, VH * (0.74 if dy > 0 else 0.34)
            fx, fy = x0, y0 - sw * ease(p / 0.8)
            press = p < 0.8
            op = min(1.0, (t - a["w0"]) / 0.08) if p < 0.8 else max(0.0, 1 - (p - 0.8) / 0.2)
        elif cur is not None:
            a = acts[cur]
            s = st[cur]
            k = a["kind"]
            l, tt, w, h, _ = s["el"].evaluate(RECT_JS)
            if k == "drag":
                span = max(1e-6, s["mx"] - s["mn"])
                pd = ease((t - a["ta"]) / float(a.get("dur", 0.8))) if t >= a["ta"] else 0.0
                v = s["v0"] + (float(a["value"]) - s["v0"]) * pd
                v = round(v / float(a.get("step", 1))) * float(a.get("step", 1))
                if t >= a["ta"] and typed.get(cur) != v:
                    s["el"].evaluate("(e, v) => { e.value = v; e.dispatchEvent(new Event('input', {bubbles: true})); }", str(v))
                    typed[cur] = v
                vv = float(s["el"].evaluate("e => e.value"))
                tx = l + 11 + (w - 22) * (vv - s["mn"]) / span
                ty = tt + h / 2
                press = a["ta"] <= t <= a["ta"] + float(a.get("dur", 0.8))
            else:
                tx, ty = l + w * float(a.get("x", 0.5)), tt + h * float(a.get("y", 0.5))
                tx = min(max(tx, 30.0), VW - 30.0)
            if t < a["ta"]:
                p = ease((t - a["w0"]) / TRAVEL)
                if s["from"] is None:
                    fx, fy = tx + 34 * (1 - p), ty + 80 * (1 - p)
                    op = min(1.0, (t - a["w0"]) / 0.15)
                else:
                    fx = s["from"][0] + (tx - s["from"][0]) * p
                    fy = s["from"][1] + (ty - s["from"][1]) * p
                    op = 1.0
            else:
                fx, fy, op = tx, ty, 1.0
                if k == "type" and t > a["ta"] + TAP_HOLD:   # the finger lifts so the typed digits show
                    op = max(0.0, 1 - (t - a["ta"] - TAP_HOLD) / 0.25)
            if k in ("tap", "type"):
                if t >= a["ta"] and cur not in fired:
                    fired.add(cur)
                    page.touchscreen.tap(tx, ty)   # a touch, so no mouse hover lingers where the finger was
                press = a["ta"] <= t < a["ta"] + TAP_HOLD
                if 0 <= t - a["ta"] < RIPPLE:
                    rp, rx, ry = (t - a["ta"]) / RIPPLE, tx, ty
            if k == "type" and t >= a["ta"] + 0.15:
                txt = str(a["text"])
                kk = min(len(txt), int((t - a["ta"] - 0.15) * float(a.get("cps", 9))) + 1)
                if typed.get(cur) != kk:
                    s["el"].evaluate("(e, v) => { e.value = v; e.dispatchEvent(new Event('input', {bubbles: true}));"
                                     " e.dispatchEvent(new Event('change', {bubbles: true})); }", txt[:kk])
                    typed[cur] = kk
        else:
            op = max(0.0, op - (1.0 / fps) / 0.2)
        page.evaluate(f"window.__fg && window.__fg({fx:.2f}, {fy:.2f}, {op:.3f}, {str(press).lower()}, {rp:.3f}, {rx:.2f}, {ry:.2f})")
        busy = any(a["w0"] - 0.05 <= t <= a["w1"] + 0.6 for a in acts) or op > 0.001
        f = outdir / f"f{i:05d}.jpg"
        if busy or prev is None or i % 3 == 0:
            page.screenshot(path=str(f), type="jpeg", quality=93, caret="initial")
            shots += 1
        else:
            try:
                os.link(prev, f)
            except OSError:
                shutil.copyfile(prev, f)
        prev = f
    ctx.close()
    mp4 = outdir.with_suffix(".mp4")
    r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-framerate", str(fps), "-i",
                        str(outdir / "f%05d.jpg"), "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
                        "-pix_fmt", "yuv420p", str(mp4)], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"use: encoding {outdir.name} failed: {r.stderr[-800:]}")
    log(f"use {outdir.name}: {n} frames ({shots} rendered), {t1 - t0:.2f} s"
        + (f"; blocked hosts: {', '.join(sorted(blocked))}" if blocked else ""))
    return n, sorted(blocked)
