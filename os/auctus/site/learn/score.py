#!/usr/bin/env python3
"""TORQUE landing-page learning layer: STRUCTURAL scorer. Class C, deterministic, no model.

Question it answers: before any traffic exists, is a page version structurally
better or worse than another at the job of getting an owner to book the free call?

  py -3.14 os/auctus/site/learn/score.py <target> --label LABEL [--static] [--no-write]

  <target>  a git ref in the site repo (e.g. 18aa6d4, feat/grey-blue-landing) -> its
            whole tree is exported to a temp dir and served, so CSS/fonts load as live;
            OR a path to an .html file (its folder is served).
  --static  no browser: parse the HTML only. Browser-only fields come back null and
            the row says mode=static. Fully deterministic (the test uses this).
  --no-write  print the row, don't upsert it into versions.jsonl.

Row = {"version": "<short-hash>-<label>", "mode", "structural": {...}, "browser": {...},
       "perf": {...}}. `structural` is deterministic for a given HTML. `browser` is
deterministic for a given HTML + fonts (it waits for document.fonts.ready). `perf` (LCP,
CLS, bytes) depends on the network and box load: compare it in the same session only.

Rules baked in:
  - A metric that could not be measured is null, never 0.
  - Forbidden-term hits are counted on VISIBLE copy for "website" (og:type="website"
    and JSON-LD "WebSite" are machine vocabulary, not copy) and on the FULL HTML for
    gmail and $2,500 (an address or price in JSON-LD is still published).
"""
from __future__ import annotations

import argparse, contextlib, datetime as dt, json, os, re
import socket, subprocess, sys, tarfile, tempfile
from html.parser import HTMLParser
from io import BytesIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
JARVIS = HERE.parents[3]
SITE = Path(os.environ.get("AUCTUS_SITE", r"C:\Users\lionelke\Downloads\Auctus Website New"))
LEDGER = HERE / "versions.jsonl"
SLOP = JARVIS / "bin" / "slop" / "score.py"
AVOID_PORTS = {4100, 4101, 8765}

# Outcome = what the owner gets. Deliverable = what we hand over. Lowercase, whole words.
OUTCOME_WORDS = ["hour", "hours", "time", "cost", "costs", "margin", "margins", "revenue",
                 "top line", "grow", "growth", "profit", "save", "saves", "saved", "leak",
                 "leaks", "money", "cash", "faster", "number", "numbers", "payroll",
                 "overtime", "close", "closes", "booked", "win", "wins"]
DELIVERABLE_WORDS = ["automation", "automations", "website", "websites", "workflow",
                     "workflows", "software", "tool", "tools", "agent", "agents", "chatbot",
                     "app", "apps", "integration", "integrations", "dashboard", "dashboards",
                     "crm", "platform", "system", "systems"]
IMPLIED_CLIENT = ["our clients", "clients say", "trusted by", "case study", "case studies",
                  "testimonial", "firms who saw it working", "clients asked for it",
                  "most engagements begin", "we've helped", "we have helped",
                  "results for clients", "clients like", "hundreds of businesses"]
CTA_HREF = re.compile(r"calendly|/book\b|#book|#call|#calendar|mailto:", re.I)
CTA_CLASS = re.compile(r"\b(cta|btn|button)\b", re.I)


# ---------------------------------------------------------------- static parse

class _Page(HTMLParser):
    SKIP = {"script", "style", "noscript", "template", "svg", "head", "title"}
    BLOCK = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "div", "section", "header",
             "footer", "nav", "main", "article", "aside", "dt", "dd", "td", "th", "tr",
             "blockquote", "figcaption", "summary", "details", "ul", "ol", "dl", "form",
             "label", "br", "hr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth_skip = 0
        self.hidden_stack: list[bool] = []
        self.text: list[str] = []
        self.h1: list[str] = []
        self._in_h1 = 0
        self.ctas: list[dict] = []
        self.sections = 0
        self.h2 = 0
        self.fonts: set[str] = set()
        self.first_section_text: list[str] = []
        self._sec_depth = 0
        self._sections_closed = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("link",) and "fonts.googleapis.com" in (a.get("href") or ""):
            self.fonts.add(a["href"])
        if tag in self.SKIP:
            self.depth_skip += 1
            return
        if tag in self.BLOCK:
            self.text.append("\n")
        hidden = "hidden" in a or a.get("aria-hidden") == "true"
        if tag not in ("br", "img", "input", "meta", "link", "hr", "source", "wbr"):
            self.hidden_stack.append(hidden)
        if tag == "h1":
            self._in_h1 += 1
        if tag == "h2":
            self.h2 += 1
        if tag == "section":
            self.sections += 1
        if tag in ("a", "button"):
            href = a.get("href") or ""
            cls = a.get("class") or ""
            if CTA_HREF.search(href) or CTA_CLASS.search(cls):
                self.ctas.append({"href": href, "class": cls})

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.depth_skip = max(0, self.depth_skip - 1)
            return
        if tag in self.BLOCK:
            self.text.append("\n")
        if tag == "h1":
            self._in_h1 = max(0, self._in_h1 - 1)
        if tag == "section":
            self._sections_closed += 1
        if self.hidden_stack and tag not in ("br", "img", "input", "meta", "link", "hr",
                                             "source", "wbr"):
            self.hidden_stack.pop()

    def handle_data(self, data):
        if self.depth_skip or any(self.hidden_stack):
            return
        s = data.strip()
        if not s:
            return
        self.text.append(s)
        if self._in_h1:
            self.h1.append(s)
        if self._sections_closed == 0:
            self.first_section_text.append(s)


WORD = re.compile(r"[A-Za-z0-9$][A-Za-z0-9'’$,.%-]*")


def words(t: str) -> list[str]:
    return [w.strip(".,") for w in WORD.findall(t) if w.strip(".,")]


def syllables(w: str) -> int:
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def fk_grade(text: str) -> float | None:
    sents = [s for s in re.split(r"(?<=[.!?])\s+|\n+", text) if words(s)]
    ws = [w for w in words(text) if re.search(r"[A-Za-z]", w)]
    if not sents or not ws:
        return None
    syl = sum(syllables(w) for w in ws)
    return round(0.39 * len(ws) / len(sents) + 11.8 * syl / len(ws) - 15.59, 2)


def count_terms(text: str, terms: list[str]) -> dict:
    low = " " + re.sub(r"\s+", " ", text.lower()) + " "
    out = {}
    for t in terms:
        n = len(re.findall(r"(?<![a-z])" + re.escape(t) + r"(?![a-z])", low))
        if n:
            out[t] = n
    return out


def slop(text: str) -> dict | None:
    try:
        p = subprocess.run([sys.executable, str(SLOP), "--stdin", "--json", "--no-limits"],
                           input=text, capture_output=True, text=True, encoding="utf-8",
                           timeout=120, env={**os.environ, "PYTHONUTF8": "1",
                                             "PYTHONIOENCODING": "utf-8"})
        j = json.loads(p.stdout)
        return {"score": j.get("score"), "band": j.get("band"),
                "clarity_hits": j.get("clarity_hits"), "words": j.get("words")}
    except Exception as e:  # unmeasured, never 0
        return {"score": None, "error": type(e).__name__}


def structural(html: str) -> dict:
    p = _Page()
    p.feed(html)
    visible = re.sub(r"[ \t]*\n\s*", "\n", " ".join(p.text)).strip()
    vw = words(visible)
    dest = sorted({re.sub(r"[?#].*$", "", c["href"]) or c["href"] for c in p.ctas if c["href"]})
    outcome = count_terms(visible, OUTCOME_WORDS)
    deliver = count_terms(visible, DELIVERABLE_WORDS)
    implied = count_terms(visible, IMPLIED_CLIENT)
    o, d = sum(outcome.values()), sum(deliver.values())
    return {
        "total_words": len(vw),
        "fk_grade": fk_grade(visible),
        "headline": " ".join(p.h1).strip(),
        "headline_words": len(words(" ".join(p.h1))),
        "ctas": len(p.ctas),
        "cta_destinations": len(dest),
        "cta_destination_list": dest,
        "sections": p.sections,
        "h2": p.h2,
        "outcome_words": o,
        "deliverable_words": d,
        "outcome_ratio": round(o / (o + d), 3) if (o + d) else None,
        "outcome_terms": outcome,
        "deliverable_terms": deliver,
        "first_section_words_static": len(words(" ".join(p.first_section_text))),
        "forbidden": {
            "website_visible": count_terms(visible, ["website", "websites", "web site",
                                                     "web design"]),
            "gmail_html": len(re.findall(r"gmail\.com", html, re.I)),
            "price_2500_html": len(re.findall(r"\$?2,500\b|\$2500\b", html)),
            "implied_client_visible": implied,
        },
        "google_font_links": len(p.fonts),
        "html_bytes": len(html.encode("utf-8")),
        "slop": slop(visible),
    }, visible


# ---------------------------------------------------------------- serving

def free_port() -> int:
    while True:
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        if port not in AVOID_PORTS:
            return port


@contextlib.contextmanager
def serve(root: Path):
    """Serve `root` in a CHILD process. The site's own serve.py is preferred (it applies
    vercel.json, so routes behave as in production). An in-process server thread
    deadlocked under playwright's sync API on this box (2026-10-16), hence a child."""
    import time, urllib.request
    port = free_port()
    cmd = ([sys.executable, "serve.py", "--port", str(port)] if (root / "serve.py").exists()
           else [sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"])
    proc = subprocess.Popen(cmd, cwd=str(root), stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL)
    url = f"http://127.0.0.1:{port}"
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(url + "/", timeout=2)
                break
            except Exception:
                time.sleep(0.2)
        yield url
    finally:
        proc.kill()
        proc.wait(timeout=10)


def export_ref(ref: str, dest: Path) -> tuple[str, str]:
    short = subprocess.run(["git", "-C", str(SITE), "rev-parse", "--short", ref],
                           capture_output=True, text=True, check=True).stdout.strip()
    tar = subprocess.run(["git", "-C", str(SITE), "archive", "--format=tar", short],
                         capture_output=True, check=True).stdout
    with tarfile.open(fileobj=BytesIO(tar)) as tf:
        tf.extractall(dest, filter="data")
    return short, (dest / "index.html").read_text(encoding="utf-8")


# ---------------------------------------------------------------- browser

BROWSER_JS = r"""
async (vh) => {
  await document.fonts.ready;
  const isVis = el => { const s = getComputedStyle(el);
    return s.display !== 'none' && s.visibility !== 'hidden' && parseFloat(s.opacity) > 0.01; };
  // words above the fold: text nodes whose box top is inside the first viewport
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let above = 0, n;
  while ((n = walker.nextNode())) {
    const p = n.parentElement; if (!p || !n.textContent.trim()) continue;
    if (p.closest('script,style,noscript,template,svg,[aria-hidden="true"],[hidden]')) continue;
    if (!isVis(p)) continue;
    const r = document.createRange(); r.selectNodeContents(n);
    const rects = [...r.getClientRects()].filter(b => b.width > 0 && b.height > 0);
    if (!rects.length) continue;
    const top = rects[0].top + scrollY;
    if (top < vh) above += (n.textContent.trim().match(/[A-Za-z0-9$][^\s]*/g) || []).length;
  }
  const ctaRe = /calendly|\/book\b|#book|#call|#calendar|mailto:/i, clsRe = /\b(cta|btn|button)\b/i;
  const ctas = [...document.querySelectorAll('a,button')].filter(a =>
     (ctaRe.test(a.getAttribute('href')||'') || clsRe.test(a.className||'')) && isVis(a));
  const tops = ctas.map(a => a.getBoundingClientRect().top + scrollY).filter(t => t >= 0);
  // body CTA = not in the nav bar (nav element, or any fixed/sticky ancestor)
  const inBar = a => { if (a.closest('nav')) return true;
     for (let e = a; e; e = e.parentElement) { const p = getComputedStyle(e).position;
       if (p === 'fixed' || p === 'sticky') return true; } return false; };
  const mainTops = ctas.filter(a => !inBar(a))
     .map(a => a.getBoundingClientRect().top + scrollY).filter(t => t >= 0);
  const small = ctas.filter(a => { const b = a.getBoundingClientRect();
     return b.width > 0 && (b.height < 44 || b.width < 44); }).length;
  // contrast of every text colour pair
  const lin = c => { c /= 255; return c <= 0.03928 ? c/12.92 : Math.pow((c+0.055)/1.055, 2.4); };
  const parse = s => { const m = s.match(/[\d.]+/g); return m ? m.map(Number) : null; };
  const L = rgb => 0.2126*lin(rgb[0]) + 0.7152*lin(rgb[1]) + 0.0722*lin(rgb[2]);
  const bgOf = el => { for (let e = el; e; e = e.parentElement) {
      const c = parse(getComputedStyle(e).backgroundColor);
      if (c && (c.length < 4 || c[3] > 0.5)) return c.slice(0,3); }
      return parse(getComputedStyle(document.documentElement).backgroundColor) || [255,255,255]; };
  const pairs = {};
  for (const el of document.body.querySelectorAll('*')) {
    if (el.closest('script,style,svg,noscript,[aria-hidden="true"]')) continue;
    const own = [...el.childNodes].some(c => c.nodeType === 3 && c.textContent.trim());
    if (!own || !isVis(el)) continue;
    const cs = getComputedStyle(el), fg = parse(cs.color).slice(0,3), bg = bgOf(el);
    const a = L(fg), b = L(bg), ratio = (Math.max(a,b)+0.05)/(Math.min(a,b)+0.05);
    const px = parseFloat(cs.fontSize), bold = parseInt(cs.fontWeight) >= 700;
    const large = px >= 24 || (bold && px >= 18.66);
    const key = `rgb(${fg}) on rgb(${bg})`;
    const prev = pairs[key];
    const need = Math.max(large ? 3 : 4.5, prev ? prev.need : 0);  // strictest use wins
    const minPx = prev ? Math.min(prev.min_px, px) : px;
    pairs[key] = {ratio: Math.round(ratio*100)/100, min_px: minPx, need,
                  pass: ratio >= need, n: (prev ? prev.n : 0) + 1};
  }
  const sw = document.documentElement.scrollWidth, cw = document.documentElement.clientWidth;
  return {above_fold_words: above, cta_visible: ctas.length,
          first_cta_px: tops.length ? Math.round(Math.min(...tops)) : null,
          first_body_cta_px: mainTops.length ? Math.round(Math.min(...mainTops)) : null,
          body_cta_above_fold: mainTops.some(t => t < vh),
          cta_under_44px: small, contrast_pairs: pairs,
          contrast_fails: Object.values(pairs).filter(p => p.ratio < p.need).length,
          min_contrast: Math.min(...Object.values(pairs).map(p => p.ratio)),
          horizontal_overflow_px: Math.max(0, sw - cw),
          page_height_px: document.documentElement.scrollHeight};
}
"""

PERF_INIT = r"""
window.__lcp = null; window.__cls = 0;
new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = e.startTime; })
  .observe({type: 'largest-contentful-paint', buffered: true});
new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; })
  .observe({type: 'layout-shift', buffered: true});
"""


def browser_metrics(url: str) -> tuple[dict | None, dict | None, str | None]:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return None, None, "playwright not installed for this python"
    out, perf, err = {}, {}, None
    pw = sync_playwright().start()
    b = None
    try:
        b = pw.chromium.launch()
        for name, vp in (("desktop", {"width": 1440, "height": 900}),
                         ("mobile", {"width": 375, "height": 812})):
            # reduced_motion: score the page's settled state, not a mid-reveal frame
            ctx = b.new_context(viewport=vp, reduced_motion="reduce", device_scale_factor=1)
            page = ctx.new_page()
            page.add_init_script(PERF_INIT)
            reqs = []
            page.on("requestfinished", lambda r: reqs.append(r))  # sizes read AFTER
            page.goto(url + "/", wait_until="domcontentloaded", timeout=60000)
            try:  # third-party embeds (Calendly) can hold `load` open indefinitely
                page.wait_for_load_state("load", timeout=20000)
            except Exception:
                pass
            page.wait_for_timeout(1500)
            out[name] = page.evaluate(BROWSER_JS, vp["height"])
            page.mouse.wheel(0, 4000)
            page.wait_for_timeout(800)
            lcp, cls = page.evaluate("[window.__lcp, window.__cls]")
            sizes = {"first_party": 0, "third_party": 0, "fonts": 0, "css": 0,
                     "requests": len(reqs)}
            for req in list(reqs):
                try:
                    n = req.sizes().get("responseBodySize", 0) or 0
                except Exception:
                    n = 0
                sizes["first_party" if req.url.startswith(url) else "third_party"] += n
                if req.resource_type == "font":
                    sizes["fonts"] += n
                if req.resource_type == "stylesheet":
                    sizes["css"] += n
            perf[name] = {"lcp_ms": round(lcp) if lcp is not None else None,
                          "cls": round(cls, 4), **sizes}
    except Exception as e:
        err = f"{type(e).__name__}: {e}"[:300]
    finally:
        for f in ((lambda: b.close()) if b else None, pw.stop):
            try:
                f and f()
            except Exception:
                pass  # a slow/dirty close must not discard measurements already taken
    if err and not out:
        return None, None, err
    return out or None, perf or None, err


# ---------------------------------------------------------------- ledger

def upsert(row: dict) -> None:
    rows = []
    if LEDGER.exists():
        rows = [json.loads(l) for l in LEDGER.read_text(encoding="utf-8").splitlines() if l.strip()]
    rows = [r for r in rows if r["version"] != row["version"]] + [row]
    LEDGER.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows),
                      encoding="utf-8")


def score(target: str, label: str, static: bool) -> dict:
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        p = Path(target)
        if p.suffix == ".html" and p.exists():
            html = p.read_text(encoding="utf-8")
            short, root = "file", p.parent
        else:
            short, html = export_ref(target, root)
        st, _visible = structural(html)
        row = {"version": f"{short}-{label}", "ref": target, "label": label,
               "scored_at": dt.datetime.now().isoformat(timespec="seconds"),
               "mode": "static" if static else "browser",
               "structural": st, "browser": None, "perf": None, "browser_error": None}
        if not static:
            with serve(root) as url:
                br, perf, err = browser_metrics(url)
            row.update(browser=br, perf=perf, browser_error=err)
            if err:
                row["mode"] = "static (browser failed)"
    return row


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("target")
    ap.add_argument("--label", required=True)
    ap.add_argument("--static", action="store_true")
    ap.add_argument("--no-write", action="store_true")
    a = ap.parse_args(argv)
    row = score(a.target, a.label, a.static)
    if not a.no_write:
        upsert(row)
    print(json.dumps(row, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
