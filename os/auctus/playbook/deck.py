"""Render a playbook deck (decks/<slug>.md, DECK-SPEC.md) to a 16:9 PDF in Downloads/Auctus Playbooks/Decks/.

  py -3 -I os/auctus/playbook/deck.py real-estate          one deck
  py -3 -I os/auctus/playbook/deck.py --all                every deck in decks/
  add --final to drop the draft mark (only after Kenneth approves that deck)

Kenneth 2026-11-21: "formatting/branding looks too ai and you can put it into slides". So the look is editorial, not
template: one idea per slide, left-aligned type on warm paper, ink-black cover and chapter openers, the site's own
typefaces, green used once at most per slide, no boxes, labels, badges, icons or card rows.
Class C: no model, nothing sent.
"""
from __future__ import annotations

import argparse
import html as H
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import render as R  # noqa: E402  (inline(), md_html(), logo_uri(), FONTS, edge(), read_edition())

DECKS = HERE / "decks"
OUTDIR = R.OUTDIR / "Decks"

CSS = """
@page { size: 13.333in 7.5in; margin: 0; }
:root { --ink:#0d0d0b; --paper:#f3efe5; --line:#d9d2c1; --muted:#6b665a; --soft:#8a8778; --green:#16b36a; --ledger:#0d6f3f;
        --serif:'Fraunces', Georgia, serif; --sans:'Instrument Sans', 'Segoe UI', sans-serif; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: var(--sans); color: var(--ink); }
.s { width: 13.333in; height: 7.5in; box-sizing: border-box; padding: 0.95in 1.1in 0.9in; position: relative;
     background: var(--paper); break-after: page; overflow: hidden; }
.s.dark { background: var(--ink); color: #ece7da; }
.foot { position: absolute; left: 1.1in; right: 1.1in; bottom: 0.42in; display: flex; justify-content: space-between;
        font-size: 9pt; color: var(--soft); letter-spacing: .02em; }
.dark .foot { color: #6f6c62; }
h2 { font-family: var(--serif); font-weight: 400; font-size: 32pt; line-height: 1.12; margin: 0 0 0.45in; max-width: 10.4in;
     letter-spacing: -.01em; }
p, li, td, th { font-size: 17pt; line-height: 1.4; }
a { color: inherit; }
/* cover + back */
.cover .logo { height: 52px; }
.cover .t { font-family: var(--serif); font-weight: 400; font-size: 58pt; line-height: 1.02; letter-spacing: -.02em;
            margin-top: 1.35in; max-width: 10.5in; }
.cover .sub { font-size: 18pt; color: #b4b09f; margin-top: 0.3in; max-width: 9in; line-height: 1.35; }
.cover .aud { font-size: 11pt; color: #8a8778; margin-top: 0.5in; }
.cover .draft { position: absolute; top: 0.55in; right: 1.1in; font-size: 10pt; color: #c9a36a; }
.back .t { font-family: var(--serif); font-weight: 400; font-size: 46pt; line-height: 1.08; max-width: 10in; margin-top: 0.9in; }
.back p { color: #b4b09f; max-width: 9.2in; margin-top: 0.3in; }
.back .link { margin-top: 0.45in; font-size: 15pt; color: var(--green); }
.back .logo { height: 40px; }
/* section */
.section .k { font-size: 13pt; color: #8a8778; margin-top: 1.7in; }
.section .t { font-family: var(--serif); font-weight: 400; font-size: 50pt; line-height: 1.05; margin-top: 0.18in; max-width: 10.6in; }
.section .t::after { content: ""; display: block; width: 0.7in; height: 3px; background: var(--green); margin-top: 0.38in; }
.section p { color: #b4b09f; max-width: 9in; margin-top: 0.3in; }
/* statement */
.statement .big { font-family: var(--serif); font-weight: 400; font-size: 42pt; line-height: 1.14; max-width: 10.6in;
                  margin-top: 1.25in; letter-spacing: -.012em; }
.statement p { color: var(--muted); max-width: 9.4in; margin-top: 0.4in; font-size: 18pt; }
/* number */
.number .n { font-family: var(--serif); font-weight: 400; font-size: 132pt; line-height: 1; color: var(--ledger); margin-top: 0.75in; letter-spacing: -.03em; }
.number .m { font-size: 24pt; line-height: 1.3; max-width: 9.6in; margin-top: 0.35in; }
.number .src { font-size: 10.5pt; color: var(--soft); margin-top: 0.35in; }
/* quote */
.quote .q { font-family: var(--serif); font-style: italic; font-weight: 400; font-size: 30pt; line-height: 1.25; margin: 0 0 0.3in;
            max-width: 10.4in; }
.quote .qs { margin-top: 0.8in; }
.quote .fn { font-size: 10.5pt; color: var(--soft); position: absolute; bottom: 0.9in; }
/* points + steps */
.points ul, .steps ol { list-style: none; padding: 0; margin: 0; max-width: 10.4in; }
.points li, .steps li { padding: 0.17in 0; border-top: 1px solid var(--line); }
.points li:last-child, .steps li:last-child { border-bottom: 1px solid var(--line); }
.steps ol { counter-reset: n; }
.steps li { counter-increment: n; display: flex; gap: 0.35in; }
.steps li::before { content: counter(n); font-family: var(--serif); color: var(--soft); min-width: 0.3in; }
/* split */
.split .cols { display: flex; gap: 0.7in; max-width: 11in; }
.split .col { flex: 1; border-top: 1px solid var(--ink); padding-top: 0.2in; }
.split .lab { font-size: 12pt; color: var(--muted); margin-bottom: 0.18in; }
.split .col p { margin: 0 0 0.12in; }
/* note */
.note .body p { font-size: 20pt; line-height: 1.45; max-width: 10in; margin: 0 0 0.2in; }
/* table */
.table table { border-collapse: collapse; width: 100%; max-width: 11.2in; }
.table th { text-align: left; font-weight: 500; font-size: 11.5pt; color: var(--muted); padding: 0 0.12in 0.1in 0; border-bottom: 1px solid var(--ink); }
.table td { font-size: 14.5pt; padding: 0.12in 0.12in 0.12in 0; border-bottom: 1px solid var(--line); vertical-align: top; line-height: 1.3; }
.table td.box { white-space: nowrap; }
.table td.box span { display: inline-block; width: 0.24in; height: 0.24in; border: 1px solid var(--muted); margin-right: 0.08in;
                     font-size: 9pt; text-align: center; line-height: 0.24in; color: var(--soft); }
.table .blank { display: inline-block; min-width: 1.4in; border-bottom: 1px solid var(--ink); height: 1em; }
.table .after { font-size: 12pt; color: var(--muted); margin-top: 0.2in; }
/* sources */
.sources h2 { font-size: 24pt; margin-bottom: 0.25in; }
.sources .list { columns: 2; column-gap: 0.6in; }
.sources .list p { font-size: 9.5pt; line-height: 1.35; margin: 0 0 0.08in; break-inside: avoid; color: #3b3a35; word-break: break-word; }
/* ---- Consulting pass (2026-11-21, Kenneth: "the font looks off, make the formatting clean like Strategy/management
   consulting"). Every slide white. Action title top-left in Georgia over a thin rule; Arial body; one green accent;
   chapter openers are white with a green chapter label; footer: firm left, page right. System fonts only. */
:root { --ink:#15181c; --paper:#ffffff; --line:#cdd1d6; --muted:#5d636b; --soft:#7b828a; --green:#0d6f3f; --ledger:#0d6f3f;
        --serif: Georgia, 'Times New Roman', serif; --sans: Arial, Helvetica, sans-serif; }
body { font-family: var(--sans); }
.s, .s.dark { background: #fff; color: var(--ink); padding: 0.7in 0.85in 0.8in; }
.foot, .dark .foot { left: 0.85in; right: 0.85in; bottom: 0.35in; color: var(--soft); font-size: 8.5pt; border-top: 1px solid var(--line); padding-top: 0.08in; }
h2 { font-family: var(--serif); font-size: 25pt; line-height: 1.2; letter-spacing: 0; max-width: 11.2in;
     padding-bottom: 0.16in; border-bottom: 1px solid var(--line); margin-bottom: 0.4in; }
p, li, td, th { font-size: 16pt; }
.cover .logo, .back .logo { height: 46px; }
.cover .t { font-family: var(--serif); font-size: 40pt; line-height: 1.12; letter-spacing: 0; margin-top: 1.5in; color: var(--ink); }
.cover .t::after { content: ""; display: block; width: 0.8in; height: 3px; background: var(--green); margin-top: 0.3in; }
.cover .sub { color: var(--muted); font-size: 17pt; }
.cover .aud { color: var(--soft); font-size: 11pt; }
.cover .draft { color: #8a2b14; font-size: 9.5pt; top: 0.7in; right: 0.85in; }
.section .k { color: var(--green); font-weight: 700; font-size: 13pt; margin-top: 2.1in; }
.section .t { font-family: var(--serif); font-size: 38pt; line-height: 1.12; color: var(--ink); }
.section .t::after { display: none; }
.section p { color: var(--muted); font-size: 17pt; }
.statement .big { font-family: var(--serif); font-size: 32pt; line-height: 1.22; letter-spacing: 0; margin-top: 1.4in; max-width: 10.8in; }
.statement .big::before { content: ""; display: block; width: 0.6in; height: 3px; background: var(--green); margin-bottom: 0.3in; }
.statement p { color: var(--muted); font-size: 17pt; }
.number .n { font-family: var(--serif); font-size: 104pt; color: var(--green); letter-spacing: 0; margin-top: 0.9in; }
.number .m { font-size: 21pt; }
.number .src { color: var(--soft); font-size: 10pt; }
.quote .q { font-family: var(--serif); font-size: 24pt; line-height: 1.3; border-left: 3px solid var(--green); padding-left: 0.3in; }
.quote .qs { margin-top: 0.9in; }
.quote .fn { color: var(--soft); font-size: 10pt; bottom: 0.75in; }
.points li, .steps li { padding: 0.15in 0; border-top: 1px solid var(--line); }
.steps li::before { font-family: var(--sans); font-weight: 700; color: var(--green); }
.split .col { border-top: 2px solid var(--ink); }
.split .lab { font-weight: 700; color: var(--ink); font-size: 13pt; }
.note .body p { font-size: 18pt; }
.table th { font-size: 11pt; font-weight: 700; color: var(--ink); border-bottom: 1.5px solid var(--ink); }
.table td { font-size: 13.5pt; }
.back .t { font-family: var(--serif); font-size: 34pt; line-height: 1.15; color: var(--ink); margin-top: 1.2in; }
.back p { color: var(--muted); font-size: 16pt; }
.back .link { color: var(--green); font-weight: 700; }
.sources h2 { font-size: 20pt; }
.sources .list p { color: var(--ink); }
/* ---- Fit pass (2026-11-21, Kenneth: "fix formatting on the slides"). A long statement steps down a size; worksheet
   blanks never break inside a cell; FIT_JS shrinks a slide only when its measured content would reach the footer. */
.statement .big.long { font-size: 26pt; line-height: 1.25; margin-top: 1.1in; }
.statement .big.xlong { font-size: 22pt; line-height: 1.3; margin-top: 0.8in; }
.table td.fill { white-space: nowrap; }
.table td.fill .blank, .table .blank { min-width: 0.8in; }
/* ---- Color pass (2026-11-21, Kenneth: "the decks for the playbooks are too blank"). Same consulting skeleton, more
   weight: ink cover, section, number and closing slides; a green rail on content slides; tinted panels for
   statements, quotes, splits and notes; points and steps as tiles; ink table heads. Amber (#F2A93B, the site's third
   color) marks numbers and title rules, never body text on white. FIT_JS also scales a sparse slide's body up. */
:root { --amber:#f2a93b; --tint:#eef5f0; --cream:#f5f0e5; --ink2:#15181c; --signal:#16b36a; --tile:#f1f4f2; }
.s { border-left: 0.14in solid var(--green); }
.s.dark, .s.number { border-left: 0; background: var(--ink2); color: #ece7da; }
.dark .foot, .number .foot { color: #8f8b80; border-top-color: #34363a; }
h2 { border-bottom: 0; padding-bottom: 0; }
h2::after { content: ""; display: block; width: 1.1in; height: 4px; background: var(--amber); margin-top: 0.16in; }
.cover .t, .back .t { color: #ffffff; }
.cover .t::after { background: var(--amber); width: 1in; height: 5px; }
.cover .sub, .back p { color: #cfcabc; }
.cover .aud { color: #a19d90; }
.cover .draft { color: var(--amber); }
.cover::after, .back::after { content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 0.22in; background: var(--signal); }
.back .link, .back .link a { color: var(--signal); }
.section .k { color: var(--amber); }
.section .t { color: #ffffff; }
.section .t::after { display: block; content: ""; width: 1in; height: 5px; background: var(--signal); margin-top: 0.35in; }
.section p { color: #cfcabc; }
.statement { background: var(--cream); }
.statement .big::before { background: var(--amber); height: 5px; width: 0.9in; }
.statement p { color: #4a4f56; }
.number .n { color: var(--amber); }
.number .m { color: #ffffff; }
.number .src { color: #a19d90; }
.quote { background: var(--tint); }
.quote .q { border-left: 5px solid var(--green); }
.points ul { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.2in 0.24in; max-width: none; }
.points li, .points li:last-child { border: 0; border-left: 5px solid var(--green); background: var(--tile); padding: 0.18in 0.22in; }
.points li:nth-child(even) { border-left-color: var(--amber); }
.steps ol { display: grid; gap: 0.14in; max-width: none; }
.steps li, .steps li:last-child { border: 0; background: var(--tile); padding: 0.16in 0.22in; align-items: center; }
.steps li::before { flex: none; width: 0.44in; height: 0.44in; border-radius: 50%; background: var(--green); color: #ffffff;
                    display: flex; align-items: center; justify-content: center; font-size: 15pt; min-width: 0.44in; }
.split .cols { max-width: none; }
.split .col { background: var(--tile); border-top: 5px solid var(--green); padding: 0.24in 0.26in; }
.split .col + .col { border-top-color: var(--amber); }
.note .body { background: var(--cream); border-left: 5px solid var(--amber); padding: 0.28in 0.34in; }
.table th { background: var(--ink2); color: #ffffff; border-bottom: 0; padding: 0.1in 0.12in; }
.table th:first-child, .table td:first-child { padding-left: 0.14in; }
.table tbody tr:nth-child(even) td { background: #f5f7f6; }
.points li.stretched { display: flex; flex-direction: column; justify-content: center; }
.quote .q { font-size: 27pt; }
"""

# Runs in the page before Edge prints it (same engine that lays the slide out). For each slide, the lowest edge of any
# in-flow content must sit 0.14in above the footer rule; if it doesn't, zoom the slide's content down in 2% steps, no
# further than 80%. data-fit records the zoom used, data-over the overflow left (inches; > 0 = still too long).
FIT_JS = """
(function () {
  var IN = 96, FLOOR = 0.8;
  document.querySelectorAll('section.s').forEach(function (s) {
    var f = s.querySelector(':scope > .fit'); if (!f) return;
    var foot = s.querySelector(':scope > .foot');
    function limit() { return (foot ? foot.getBoundingClientRect().top : s.getBoundingClientRect().bottom) - 0.14 * IN; }
    function bottom() {
      var b = -1e9;
      f.querySelectorAll('*').forEach(function (e) {
        if (getComputedStyle(e).position === 'absolute') return;
        var r = e.getBoundingClientRect(); if (r.width || r.height) b = Math.max(b, r.bottom);
      });
      return b;
    }
    // Titles keep one size across the deck: zoom the body under an h2, or the whole slide when it has no h2.
    var kids = [].filter.call(f.children, function (c) { return c.tagName !== 'H2'; });
    var targets = kids.length < f.children.length ? kids : [f];
    var h2 = f.querySelector(':scope > h2');
    var span = (h2 || f).getBoundingClientRect().width;   // a zoomed table still spans the title rule
    function apply(z) {
      targets.forEach(function (t) {
        t.style.zoom = z;
        if (t.tagName === 'TABLE') { t.style.maxWidth = 'none'; t.style.width = (span / z) + 'px'; }
      });
    }
    var z = 1;
    while (bottom() > limit() && z > FLOOR + 1e-9) { z = Math.round((z - 0.02) * 100) / 100; apply(z); }
    // A sparse content slide reads blank: scale its body up (to GROW) while 0.45in still separates it from the
    // footer, then step back if the last step overshot. Designed slides (cover, section, statement, number,
    // closing, sources) keep their set sizes.
    // No backslashes in this JS: it lives in a plain Python string, where a regex word boundary becomes a backspace.
    var GROW = 1.3, grows = /(^| )(points|steps|split|note|table|quote)( |$)/.test(s.className);
    if (z === 1 && grows && targets[0] !== f) {
      while (z < GROW && bottom() < limit() - 0.45 * IN) { z = Math.round((z + 0.04) * 100) / 100; apply(z); }
      while (bottom() > limit() && z > 1) { z = Math.round((z - 0.02) * 100) / 100; apply(z); }
    }
    // Still space left after the cap: stretch tile rows (points, steps, split columns) to fill it, so the slide
    // ends in color, not white. The box is zoomed, so its own pixels are visual pixels divided by z.
    var box = f.querySelector(':scope > ul, :scope > ol, :scope > .cols');
    var spare = limit() - bottom() - 0.12 * IN;
    if (grows && box && spare > 0.3 * IN) {
      var items = [].slice.call(box.children);
      var rows = box.tagName === 'UL' ? Math.ceil(items.length / 2) : (box.tagName === 'OL' ? items.length : 1);
      var bz = parseFloat(box.style.zoom || '1') || 1;
      // Read every height BEFORE changing any: a grid row stretches its neighbours, so reading as we go
      // double-counts (11-21: 56 slides overflowed by up to 3.6in). Then back off until the footer is clear.
      var hs = items.map(function (it) { return it.getBoundingClientRect().height; });
      var stretch = function (k) {
        items.forEach(function (it, i) { it.style.minHeight = k > 0 ? ((hs[i] + k * spare / rows) / bz) + 'px' : ''; });
      };
      var k = 1;
      items.forEach(function (it) { it.classList.add('stretched'); });
      stretch(k);
      while (bottom() > limit() - 0.06 * IN && k > 0) { k = Math.round((k - 0.1) * 10) / 10; stretch(k); }
    }
    // A quote slide: center the quotes in the space above the footnote.
    var qs = f.querySelector(':scope > .qs');
    if (qs) {
      var room = limit() - 0.5 * IN - bottom();
      if (room > 0) qs.style.marginTop = (parseFloat(getComputedStyle(qs).marginTop) + room * 0.5) + 'px';
    }
    s.setAttribute('data-fit', z);
    s.setAttribute('data-over', ((bottom() - limit()) / IN).toFixed(2));
  });
})();
"""


def parse(md: str) -> tuple[dict, list[tuple[str, list[str]]]]:
    meta = {}
    m = re.match(r"\A---\n(.*?)\n---\n", md, re.S)
    if m:
        for ln in m.group(1).splitlines():
            if ":" in ln:
                k, v = ln.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
        md = md[m.end():]
    slides = []
    for chunk in re.split(r"(?m)^---\s*$", md):
        lines = [ln.rstrip() for ln in chunk.strip("\n").splitlines()]
        while lines and not lines[0].strip():
            lines.pop(0)
        if not lines:
            continue
        lay = lines[0].strip()
        if not lay.startswith("@"):
            lay, body = "@points", lines
        else:
            body = lines[1:]
        slides.append((lay[1:].lower(), body))
    return meta, slides


def title_of(body: list[str]) -> tuple[str, list[str]]:
    for i, ln in enumerate(body):
        if ln.startswith("# "):
            return ln[2:].strip(), body[:i] + body[i + 1:]
    return "", body


def precall_line(meta: dict) -> str:
    """What we read before the call, per industry (frontmatter `precall:`). Council 2026-11-21: Google reviews say
    nothing about a GC, an RIA or a law firm; readers want their own export read. Reviews stay the default only where
    customers review the business (home services, the multi-location generalist)."""
    pre = (meta.get("precall") or "").strip().rstrip(".")
    if pre:
        return f"Before it, send us {pre}. We read it before we talk."
    return "Before it, we read your public reviews and sort them into the four leaks."


def lower_first(s: str) -> str:
    """'Managing partners of ...' -> 'managing partners of ...' after 'For'; leaves acronyms ('COOs', 'CEOs') alone."""
    return s[0].lower() + s[1:] if len(s) > 1 and s[0].isupper() and s[1].islower() else s


def curly(s: str) -> str:
    s = re.sub(r'(^|[\s(])"', "\\1\u201c", s)
    return s.replace('"', "\u201d").replace("'", "\u2019")


def texts(body: list[str]) -> list[str]:
    return [ln.strip() for ln in body if ln.strip()]


def slide(kind: str, body: list[str]) -> tuple[str, bool]:
    """(inner html, dark?)"""
    I = R.inline
    if kind == "section":
        t = texts(body) + ["", "", ""]
        return (f'<div class="k">{I(t[0])}</div><div class="t">{I(t[1])}</div>' + (f"<p>{I(t[2])}</p>" if t[2] else "")), True
    if kind == "statement":
        t = texts(body) + [""]
        n = len(re.sub(r"[*`]", "", t[0]))
        size = " xlong" if n > 230 else (" long" if n > 160 else "")
        return f'<div class="big{size}">{I(t[0])}</div>' + (f"<p>{I(t[1])}</p>" if t[1] else ""), False
    if kind == "number":
        t = texts(body) + ["", ""]
        src = re.sub(r"(?i)^source:\s*", "", t[2])
        return (f'<div class="n">{I(t[0])}</div><div class="m">{I(t[1])}</div>'
                + (f'<div class="src">Source: {I(src)}</div>' if src else "")), False
    if kind == "quote":
        t = texts(body)
        fn = t[-1] if t and not t[-1].startswith(('"', "“")) else ""
        qs = [x for x in t if x != fn]
        return ('<div class="qs">' + "".join(f'<div class="q">{I(curly(q))}</div>' for q in qs) + "</div>"
                + (f'<div class="fn">{I(fn)}</div>' if fn else "")), False
    title, rest = title_of(body)
    head = f"<h2>{I(title)}</h2>" if title else ""
    if kind == "split":
        cols, cur = [], None
        for ln in texts(rest):
            m = re.match(r"(?i)^(left|right):\s*(.*)$", ln)
            if m:
                cur = {"lab": m.group(2), "lines": []}
                cols.append(cur)
            elif cur is not None:
                cur["lines"].append(re.sub(r"^[-*]\s+", "", ln))
        inner = "".join(f'<div class="col"><div class="lab">{I(c["lab"])}</div>'
                        + "".join(f"<p>{I(x)}</p>" for x in c["lines"]) + "</div>" for c in cols)
        return head + f'<div class="cols">{inner}</div>', False
    if kind == "note":
        return head + '<div class="body">' + "".join(f"<p>{I(x)}</p>" for x in texts(rest)) + "</div>", False
    if kind == "table":
        tbl = [ln for ln in rest if ln.strip().startswith("|")]
        after = [ln.strip() for ln in rest if ln.strip() and not ln.strip().startswith("|")]
        table = re.sub(r'<td>((?:(?!</td>).)*?class="blank"(?:(?!</td>).)*?)</td>', r'<td class="fill">\1</td>',
                       R.md_html("\n".join(tbl)))
        return head + table + "".join(f'<div class="after">{I(a)}</div>' for a in after), False
    # points / steps: plain list lines, numbering stripped (CSS numbers steps)
    items = [re.sub(r"^(?:[-*]|\d+[.)])\s+", "", ln) for ln in texts(rest)]
    tag = "ol" if kind == "steps" else "ul"
    return head + f"<{tag}>" + "".join(f"<li>{I(x)}</li>" for x in items) + f"</{tag}>", False


def sources_slides(slug: str) -> list[str]:
    try:
        src = R.read_edition(slug)["body"] if (R.EDITIONS / f"{slug}.md").exists() else R.CORE.read_text(encoding="utf-8")
    except Exception:
        return []
    m = re.search(r"(?mis)^##\s+[^\n]*sources[^\n]*\n(.*?)(?=^##\s|\Z)", src)
    if not m:
        return []
    items = [re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", ln).strip() for ln in m.group(1).splitlines() if ln.strip()]
    items = [i for i in items if len(i) > 8]
    if not items:
        return []
    # Paginate by length, not item count: one slide holds about 3,300 characters or 18 entries at 9.5pt in two
    # columns (measured 2026-11-21: 3,821 chars fit with 0.33in to spare, 4,316 ran into the footer). Balance pages.
    budget, cap = 3300, 18
    total = sum(len(i) for i in items)
    n_pages = max(-(-total // budget), -(-len(items) // cap))
    target, parts, cur, size = total / n_pages, [], [], 0
    for i in items:
        if cur and (size + len(i) / 2 > target or len(cur) >= cap) and len(parts) < n_pages - 1:
            parts.append(cur)
            cur, size = [], 0
        cur.append(i)
        size += len(i)
    parts.append(cur)
    title = lambda k: "Sources" if len(parts) == 1 else f"Sources ({k + 1} of {len(parts)})"
    return [f'<h2>{title(k)}</h2><div class="list">' + "".join(f"<p>{R.inline(i)}</p>" for i in part) + "</div>"
            for k, part in enumerate(parts)]


def build(path: Path, final: bool) -> Path:
    meta, slides = parse(path.read_text(encoding="utf-8"))
    slug = meta.get("slug") or path.stem
    logo = R.logo_uri(dark=False)   # the cover and closing slides are ink since the 11-21 color pass: cream logo
    total = len(slides) + 2 + len(sources_slides(slug))
    out, n = [], 0

    def wrap(inner: str, cls: str, dark: bool) -> str:
        nonlocal n
        n += 1
        foot = f'<div class="foot"><span>Auctus Systems &amp; Ops</span><span>{n} / {total}</span></div>'
        return f'<section class="s {cls}{" dark" if dark else ""}"><div class="fit">{inner}</div>{foot}</section>'

    cover = ((f'<img class="logo" src="{logo}" alt="Auctus Systems &amp; Ops">' if logo else "")
             + ("" if final else '<div class="draft">Draft</div>')
             + f'<div class="t">{R.inline(meta.get("title", slug))}</div>'
             + (f'<div class="sub">{R.inline(meta.get("subtitle", ""))}</div>' if meta.get("subtitle") else "")
             + (f'<div class="aud">For {R.inline(lower_first(meta.get("audience", "")))}</div>' if meta.get("audience") else ""))
    out.append(wrap(cover, "cover", True))
    for kind, body in slides:
        inner, dark = slide(kind, body)
        out.append(wrap(inner, kind, dark))
    url = R.BOOKING.format(slug=slug + "-deck")
    back = ((f'<img class="logo" src="{logo}" alt="Auctus Systems &amp; Ops">' if logo else "")
            + '<div class="t">Bring the scorecard. We\'ll tell you which leak to fix first.</div>'
            + f"<p>Book the free 20-minute call. {R.inline(precall_line(meta))} You leave with your biggest leak, what "
              "it costs on your numbers, and a straight answer on whether to fix it yourself.</p>"
            + f'<div class="link"><a href="{url}">Book the free 20-minute call</a> &nbsp;·&nbsp; auctussystemsops.com</div>')
    out.append(wrap(back, "back", True))
    for pg in sources_slides(slug):
        out.append(wrap(pg, "sources", False))
    html = (f"<!doctype html><html><head><meta charset='utf-8'><title>{H.escape(meta.get('title', slug))}</title>"
            f"<style>{CSS}</style></head><body>{''.join(out)}<script>{FIT_JS}</script></body></html>")
    OUTDIR.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="deck-"))
    page = tmp / "deck.html"
    page.write_text(html, encoding="utf-8")
    name = re.sub(r'[<>:"/\\|?*]+', "-", meta.get("title", slug)) + ("" if final else " (draft)")
    pdf = OUTDIR / f"{name}.pdf"
    subprocess.run([R.edge(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=10000",
                    f"--user-data-dir={tmp / 'edge'}", f"--print-to-pdf={pdf}", page.as_uri()],
                   capture_output=True, timeout=300)
    if not pdf.exists() or pdf.stat().st_size < 5000:
        raise SystemExit(f"deck PDF not written: {pdf}")
    (tmp / "deck.html").replace(tmp / "deck.html")
    return pdf


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--final", action="store_true")
    a = ap.parse_args()
    paths = sorted(DECKS.glob("*.md")) if a.all else [DECKS / f"{a.slug}.md"]
    for p in paths:
        print("deck:", build(p, a.final))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
