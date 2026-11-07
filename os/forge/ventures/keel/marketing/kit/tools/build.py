"""Build the Keel marketing kit. Python standard library only; no install, no network.

    py -3 -I os/forge/ventures/keel/marketing/kit/tools/build.py          # build everything
    py -3 -I os/forge/ventures/keel/marketing/kit/tools/build.py --index  # rebuild index.html only (after checks)

What it does, in order:
1. Reads brand/tokens.css and the drawn logo files in brand/logo/ (read only; brand/ is never written).
2. Inlines tokens.css, src/base.css, the favicon (as a data URI) and the logo SVGs, unchanged in geometry
   and fill, into src/*.html, and writes landing.html, manifesto.html, principles.html, one-pager.html.
3. Writes the social/ SVG templates, colored from the dark-theme hex values in tokens.css.
4. Writes every draft in src/drafts.py to a text file, scores it with bin/slop/score.py, and writes
   content/calendar.md, content/show-hn.md, content/product-hunt.md and outreach/*.
5. Writes index.html, the one review page, with every page, SVG and draft inlined (iframe srcdoc), and the
   numbers from checks/results.json when that file exists.
"""
from __future__ import annotations

import html
import importlib.util
import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
KEEL = KIT.parent.parent
BRAND = KEEL / "brand"
REPO = KEEL.parents[3]
SLOP = REPO / "bin" / "slop" / "score.py"
SRC = KIT / "src"
BUILD_DATE = "2026-11-07"


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def write(p: Path, s: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------------------------
# brand inputs
# ---------------------------------------------------------------------------------------------

TOKENS_CSS = read(BRAND / "tokens.css")


def dark_hex() -> dict:
    """The dark ('night watch', Keel's home) hex values, from the forced-dark block of tokens.css."""
    m = re.search(r':root\[data-theme="dark"\]\s*\{(.*?)\}', TOKENS_CSS, re.S)
    return dict(re.findall(r"--k-([a-z0-9-]+):\s*(#[0-9a-f]{6})", m.group(1)))


DARK = dark_hex()
FONT_SANS = re.search(r"--k-font-sans:\s*([^;]+);", TOKENS_CSS).group(1).strip()


def logo_parts(name: str):
    """(viewBox, inner markup) of a drawn logo file. Drops only the XML comment and the <title>,
    so the paths, rects, transforms and fills are byte-for-byte the file's own."""
    s = read(BRAND / "logo" / f"{name}.svg")
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    inner = s[s.index(">", s.index("<svg")) + 1: s.rindex("</svg>")]
    inner = re.sub(r"<!--.*?-->", "", inner, flags=re.S)
    inner = re.sub(r"<title[^>]*>.*?</title>", "", inner, flags=re.S)
    inner = "\n".join(line for line in inner.splitlines() if line.strip())
    return vb, inner


def inline_svg(name: str, cls: str, w=None, h=None) -> str:
    vb, inner = logo_parts(name)
    size = (f' width="{w}"' if w else "") + (f' height="{h}"' if h else "")
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{size} '
            f'role="img" aria-label="Keel" focusable="false">\n{inner}\n</svg>')


def lockup_pair(h: int) -> str:
    w = round(h * 97 / 26, 1)
    return inline_svg("keel-lockup", "on-light", w, h) + "\n" + inline_svg("keel-lockup-on-dark", "on-dark", w, h)


def symbol_pair() -> str:
    return inline_svg("keel-symbol", "on-light") + "\n" + inline_svg("keel-symbol-on-dark", "on-dark")


def favicon_link() -> str:
    s = read(BRAND / "logo" / "keel-favicon-16.svg")
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"\s+", " ", s).strip()
    return f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,{urllib.parse.quote(s, safe=" =:/,;")}">'


# ---------------------------------------------------------------------------------------------
# pages
# ---------------------------------------------------------------------------------------------

PAGES = ["landing.html", "manifesto.html", "principles.html", "one-pager.html"]


def render_page(name: str) -> str:
    s = read(SRC / name)
    lock_h = 28 if name == "one-pager.html" else 32
    s = s.replace("{{TOKENS}}", TOKENS_CSS.strip())
    s = s.replace("{{BASE}}", read(SRC / "base.css").strip())
    s = s.replace("{{FAVICON}}", favicon_link())
    s = s.replace("{{LOCKUP}}", lockup_pair(lock_h))
    s = s.replace("{{SYMBOL}}", symbol_pair())
    assert "{{" not in s, f"unfilled marker in {name}"
    return s


# ---------------------------------------------------------------------------------------------
# social SVG templates (dark theme: Keel's home)
# ---------------------------------------------------------------------------------------------

def esc(t: str) -> str:
    return html.escape(t, quote=False)


def text_lines(x, y, lines, size, weight=400, fill="ink", lh=None, cls="t", anchor="start", tracking=None):
    lh = lh or round(size * 1.15)
    ls = f' letter-spacing="{tracking}"' if tracking else ""
    out = [f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{DARK[fill]}" text-anchor="{anchor}"{ls}>']
    for i, ln in enumerate(lines):
        out.append(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{esc(ln)}</tspan>')
    out.append("</text>")
    return "".join(out)


def keel_symbol(x, y, s):
    """The drawn symbol (keel-symbol-on-dark.svg), scaled by s units per px, its own waterline at y + 4s."""
    _, inner = logo_parts("keel-symbol-on-dark")
    return f'<g class="keel" transform="translate({x} {y}) scale({s})">{inner}</g>'


def lockup_at(x, y, h):
    vb, inner = logo_parts("keel-lockup-on-dark")
    w = round(h * 97 / 26, 1)
    return f'<svg class="lockup" x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'


def frame(w, h, line_y, s, sym_x, body: str, title: str) -> str:
    """Above the waterline is surface, below is the page color, as on the app icon (BRAND section 6).
    The page waterline is 2 units thick, the same as the symbol's own, and the symbol sits on it."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}">
<!-- Keel marketing kit, {BUILD_DATE}. Colors are the dark-theme hex values from brand/tokens.css. The mark and the
     lockup are the drawn files from brand/logo/, inlined unchanged. Text uses the system sans stack (no web font). -->
<title>{esc(title)}</title>
<g font-family='{FONT_SANS.replace("'", "")}'>
<rect width="{w}" height="{h}" fill="{DARK["bg"]}"/>
<rect width="{w}" height="{line_y}" fill="{DARK["surface"]}"/>
<rect class="waterline" y="{line_y}" width="{w}" height="{2 * s}" fill="{DARK["ink"]}"/>
{keel_symbol(sym_x, line_y - 4 * s, s)}
{body}
</g>
</svg>
'''


def fill_box(x, y, w, h, label, cls):
    return (f'<g class="fillin {cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{DARK["fill-in"]}"/>'
            f'<text x="{x + w / 2}" y="{y + h * 0.66}" font-size="{round(h * 0.5)}" font-weight="600" fill="{DARK["fill-in-ink"]}" text-anchor="middle">{esc(label)}</text></g>')


def social_svgs() -> dict:
    S = {}
    S["og-1200x630.svg"] = frame(1200, 630, 392, 8, 872, "\n".join([
        lockup_at(72, 64, 44),
        text_lines(72, 236, ["Reads and drafts.", "Cannot send."], 84, 600, "ink", 94, tracking="-1.5"),
        text_lines(72, 480, ["An inbox tool for founders with no assistant."], 32, 400, "ink-2"),
        text_lines(72, 534, ["You press send, in Gmail."], 32, 600, "ink"),
    ]), "Keel. Reads and drafts. Cannot send.")

    S["x-header-1500x500.svg"] = frame(1500, 500, 290, 6, 1148, "\n".join([
        text_lines(420, 160, ["Reads and drafts.", "Cannot send."], 64, 600, "ink", 74, tracking="-1"),
        text_lines(420, 356, ["An inbox tool for founders with no assistant."], 28, 400, "ink-2"),
    ]), "Keel. Reads and drafts. Cannot send.")

    S["linkedin-banner-1584x396.svg"] = frame(1584, 396, 236, 5, 1304, "\n".join([
        text_lines(560, 196, ["Reads and drafts. Cannot send."], 52, 600, "ink", tracking="-0.8"),
        text_lines(560, 302, ["An inbox tool for founders with no assistant."], 30, 400, "ink-2"),
    ]), "Keel. Reads and drafts. Cannot send.")

    S["post-1080x1080.svg"] = frame(1080, 1080, 660, 8, 744, "\n".join([
        lockup_at(80, 80, 48),
        text_lines(80, 430, ["Reads and drafts.", "Cannot send."], 104, 600, "ink", 116, tracking="-2"),
        text_lines(80, 770, ["An inbox tool for founders", "with no assistant."], 40, 400, "ink-2", 52),
        text_lines(80, 970, ["You press send, in Gmail."], 40, 600, "ink"),
    ]), "Keel. Reads and drafts. Cannot send.")

    def slide(n, head, head_size, body, ref=None, tail=None):
        parts = [lockup_at(80, 80, 40),
                 text_lines(80, 360 if len(head) > 2 else 440, head, head_size, 600, "ink", round(head_size * 1.1), tracking="-1.5"),
                 text_lines(80, 860, body, 36, 400, "ink-2", 50),
                 text_lines(1000, 1270, [f"{n} / 5"], 28, 400, "ink-3", anchor="end")]
        if ref:
            parts.append(text_lines(80, 1140, [ref], 28, 400, "ink-3"))
        if tail:
            parts.append(text_lines(80, 1150, [tail], 40, 600, "ink"))
        return frame(1080, 1350, 760, 8, 744, "\n".join(parts), f"Keel, what Keel will not do, slide {n} of 5")

    S["carousel-1-cover.svg"] = slide(1, ["What Keel", "will not do"], 120,
                                      ["Three lines it holds to,", "and where each is true."])
    S["carousel-2-send.svg"] = slide(2, ["It cannot send,", "forward, label", "or delete."], 84,
                                     ["Its Google grant is read-only", "mail and calendar. A token", "carrying any other permission", "is revoked and refused."],
                                     ref="Where it's true: tests/crypto-oauth.test.ts")
    S["carousel-3-recipients.svg"] = slide(3, ["It never picks", "who a reply", "goes to."], 84,
                                           ["The address comes from", "the thread's own headers,", "never from Keel's judgment."],
                                           ref="Where it's true: tests/handoff.test.ts")
    S["carousel-4-kept.svg"] = slide(4, ["What it", "learned, on", "one page."], 84,
                                     ["Every fact Keel learned", "about you is on one page,", "with its source. Delete any", "line. Mail bodies are gone", "within 24 hours."])
    S["carousel-5-check.svg"] = slide(5, ["Check it", "yourself."], 120,
                                      ["After you connect Keel,", "myaccount.google.com/linkedapps", "lists the access it holds.", "Remove it there any time."],
                                      tail="Reads and drafts. Cannot send.")

    rows = [("Founder calls done, of 10", "calls"), ("Asked to keep using it, bar is 3", "asked"),
            ("Scope test, passed", "scope"), ("Recipient test, passed", "recipient")]
    body = [lockup_at(80, 80, 40),
            text_lines(80, 270, ["Keel build log"], 72, 600, "ink", tracking="-1.2"),
            text_lines(80, 346, ["Week of"], 40, 400, "ink-2"),
            fill_box(240, 306, 220, 56, "fill: date", "f-week")]
    for i, (label, key) in enumerate(rows):
        y = 470 + i * 84
        body.append(text_lines(80, y, [label], 36, 400, "ink-2"))
        body.append(fill_box(820, y - 42, 180, 56, "fill", f"f-{key}"))
    body += [text_lines(80, 930, ["Sent by Keel"], 44, 400, "ink-2"),
             text_lines(72, 1130, ["0"], 200, 600, "ink"),
             text_lines(80, 1206, ["It can't send."], 40, 400, "ink-2"),
             text_lines(80, 1290, ["Counts from the latest test run and the founder-test log. No mail content."], 24, 400, "ink-3")]
    S["weekly-receipt-1080x1350.svg"] = frame(1080, 1350, 820, 8, 744, "\n".join(body), "Keel build log, weekly receipt")
    return S


# ---------------------------------------------------------------------------------------------
# drafts and scoring
# ---------------------------------------------------------------------------------------------

def load_drafts():
    spec = importlib.util.spec_from_file_location("keel_drafts", SRC / "drafts.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def score(path: Path) -> dict:
    out = subprocess.run([sys.executable, "-I", str(SLOP), str(path), "--json", "--no-limits"],
                         capture_output=True, text=True, encoding="utf-8", cwd=str(REPO))
    if out.returncode not in (0, 1):
        raise SystemExit(f"slop scorer failed on {path}: {out.stderr[:400]}")
    j = json.loads(out.stdout)
    return {"score": j["score"], "band": j["band"], "words": j["words"], "short": j.get("short_document", False)}


def words(t: str) -> int:
    return len(re.findall(r"[A-Za-z0-9'\[\]:.,$/@-]+", t))


def build_drafts():
    d = load_drafts()
    results = {"calendar": [], "launch": [], "outreach": []}
    for day in d.CALENDAR:
        posts = []
        for p in day["posts"]:
            f = KIT / "content" / "drafts" / f"{day['date']}-{p['id']}.txt"
            write(f, p["text"] + "\n")
            sc = score(f)
            chars = len(p["text"])
            lim = p.get("limit")
            posts.append({**p, "file": f.relative_to(KIT).as_posix(), "slop": sc, "chars": chars,
                          "within_limit": (chars <= lim) if lim else None})
        results["calendar"].append({**day, "posts": posts})
    for p in d.LAUNCH:
        f = KIT / "content" / f"{p['id'].lower()}.txt"
        write(f, p["text"] + "\n")
        sc = score(f)
        checks = {}
        for k in ("title", "tagline", "description"):
            if k in p:
                checks[k] = {"chars": len(p[k]), "limit": p[f"{k}_limit"], "ok": len(p[k]) <= p[f"{k}_limit"]}
        results["launch"].append({**p, "file": f.relative_to(KIT).as_posix(), "slop": sc, "limits": checks})
    for p in d.OUTREACH:
        f = KIT / "outreach" / f"{p['id']}.txt"
        write(f, p["text"] + "\n")
        sc = score(f)
        chars = len(p["text"])
        ok = sc["words"] < p["limit_words"] and (chars <= p["limit_chars"] if p.get("limit_chars") else True)
        results["outreach"].append({**p, "file": f.relative_to(KIT).as_posix(), "slop": sc, "chars": chars,
                                    "words": sc["words"], "within_limit": ok})
    write(KIT / "checks" / "drafts.json", json.dumps(results, indent=2))
    write_draft_docs(results)
    return results


def slop_txt(sc):
    return f"{sc['score']:.1f} {sc['band']}" + (" (short: rate floored at 150 words)" if sc.get("short") else "")


def write_draft_docs(r):
    L = ["# Keel content calendar, 2026-11-07 to 2026-11-20",
         "",
         "Drafts only. Nothing here is posted, scheduled or sent by anything but Kenneth, by hand.",
         "Follows STRATEGY.md section 6. LinkedIn carries the four posts the strategy schedules (11-09, 11-12, 11-13, 11-20) plus one gated mid-test note (11-16).",
         "X mirrors them in shorter form, plus two posts that teach the proof (11-11) and carry the one link (11-18). Days without a post say why: the strategy puts the hours into messages and calls, and posting volume reads as slop to this buyer (STRATEGY section 3).",
         "",
         f"Slop scores: `py -3 -I bin/slop/score.py <file> --json --no-limits`, run by tools/build.py on {BUILD_DATE}. A clean score is not a human pass: read each one aloud before it goes anywhere.",
         "`[[fill: ...]]` is a blank Kenneth fills from a real count. Never a remembered number.",
         ""]
    for day in r["calendar"]:
        L.append(f"## {day['day']} {day['date']}")
        L.append("")
        if not day["posts"]:
            L += [f"No post. {day['none']}", ""]
            continue
        for p in day["posts"]:
            lim = f", {p['chars']} of {p['limit']} characters" if p.get("limit") else f", {p['slop']['words']} words"
            L += [f"### {p['id']}, {p['channel']}", "",
                  f"- **Date:** {day['date']}",
                  f"- **Channel:** {p['channel']}",
                  f"- **Goal:** {p['goal']}"]
            if p.get("gate"):
                L.append(f"- **Gate:** {p['gate']}")
            L += [f"- **Slop score:** {slop_txt(p['slop'])}{lim}",
                  f"- **File:** `{p['file']}`", ""]
            L += ["> " + ln if ln else ">" for ln in p["text"].split("\n")]
            L.append("")
            if p.get("notes"):
                L += [f"Note: {p['notes']}", ""]
            for s in p.get("sources", []):
                L.append(f"- Source: {s}")
            if p.get("sources"):
                L.append("")
        if day.get("none"):
            L += [f"Also today: {day['none']}", ""]
    write(KIT / "content" / "calendar.md", "\n".join(L))

    for p in r["launch"]:
        name = "show-hn.md" if p["id"] == "SHOW-HN" else "product-hunt.md"
        L = [f"# {p['channel']} draft", "", f"**{p['hold'].upper().split('.')[0]}.** {p['hold'].split('.', 1)[1].strip()}", "",
             f"- **Slop score (body):** {slop_txt(p['slop'])}, {p['slop']['words']} words", f"- **File:** `{p['file']}`", ""]
        for k, v in p["limits"].items():
            L.append(f"- **{k.capitalize()}** ({v['chars']} of {v['limit']} characters): {p[k]}")
        L += ["", "## Body", ""] + ["> " + ln if ln else ">" for ln in p["text"].split("\n")] + [""]
        for s in p.get("sources", []):
            L.append(f"- {s}")
        write(KIT / "content" / name, "\n".join(L) + "\n")

    L = ["# Founder-test outreach", "",
         "Kenneth types and sends every one of these himself. No named recipient, no mutual, no automation (CLAUDE.md section 6 bars headless LinkedIn work).",
         "Every ask is under 80 words. Log the version used in the TEST.md `ask version` column, and every request in the opener log (sent, accepted, messaged, replied, screened, booked, ask version, source).", "The funnel runs warm rungs first (first-degree founders, then intro asks), then strangers: a blank connection request, acceptance, then the message (STRATEGY section 4, REVIEW M1).", ""]
    for p in r["outreach"]:
        L += [f"## {p['name']}", "", f"- **Use:** {p['use']}",
              f"- **Words:** {p['words']} (limit under {p['limit_words']})",
              *([f"- **Characters:** {p['chars']} of {p['limit_chars']} (LinkedIn's note limit; the fill counts too)"] if p.get("limit_chars") else []),
              f"- **Slop score:** {slop_txt(p['slop'])}", f"- **File:** `{p['file']}`", ""]
        L += ["> " + ln if ln else ">" for ln in p["text"].split("\n")] + [""]
    write(KIT / "outreach" / "README.md", "\n".join(L))


# ---------------------------------------------------------------------------------------------
# index.html: the one review page
# ---------------------------------------------------------------------------------------------

def fills(t: str) -> str:
    t = esc(t)
    return re.sub(r"(\[\[fill:[^\]]*\]\]|\[name\])", r'<span class="fill">\1</span>', t)


def srcdoc(s: str) -> str:
    return html.escape(s, quote=True)


INDEX_CSS = """
.top { display: flex; align-items: center; justify-content: space-between; gap: var(--k-space-4); padding-block: var(--k-space-3); }
.intro { padding-block: var(--k-space-7) var(--k-space-8); }
.intro .t-lede { margin-top: var(--k-space-4); max-width: 62ch; }
.toc { display: flex; flex-wrap: wrap; gap: 0 var(--k-space-5); margin-top: var(--k-space-5); }
section.block { padding-block: var(--k-space-8); border-top: 1px solid var(--k-line); }
section.block > .wrap > .t-lede { margin-top: var(--k-space-3); max-width: 64ch; }
.item { margin-top: var(--k-space-7); }
.item h3 { margin-bottom: var(--k-space-2); }
.item > .t-meta { max-width: 70ch; }
.previews { display: grid; gap: var(--k-space-5); margin-top: var(--k-space-5); align-items: start; }
@media (min-width: 1000px) { .previews { grid-template-columns: 300px 1fr; } }
.pv { display: grid; gap: var(--k-space-2); }
.pv .box { position: relative; overflow: hidden; border-radius: var(--k-radius-control); box-shadow: var(--k-elev-1); background: var(--k-bg-sunk); border: 1px solid var(--k-line); }
.pv iframe { position: absolute; top: 0; left: 0; border: 0; transform-origin: 0 0; background: var(--k-bg); }
.svgs { display: grid; gap: var(--k-space-6); margin-top: var(--k-space-6); }
@media (min-width: 900px) { .svgs { grid-template-columns: 1fr 1fr; } }
.svgs figure { display: grid; gap: var(--k-space-2); }
.svgs svg { width: 100%; height: auto; border-radius: var(--k-radius-control); border: 1px solid var(--k-line); }
.svgs .wide { grid-column: 1 / -1; }
.day { margin-top: var(--k-space-7); padding-top: var(--k-space-5); border-top: 2px solid var(--k-ink); }
.day h3 { margin-bottom: var(--k-space-2); }
.post { margin-top: var(--k-space-5); background: var(--k-surface); border-radius: var(--k-radius-card); padding: var(--k-space-5); }
.post .meta { display: flex; flex-wrap: wrap; gap: var(--k-space-2) var(--k-space-4); align-items: center; }
.chip { display: inline-flex; align-items: center; min-height: 28px; padding: 0 var(--k-space-3); border-radius: var(--k-radius-mark); background: var(--k-surface-raised); border: 1px solid var(--k-line); font-size: var(--k-text-meta); font-weight: 600; }
.chip.clean { color: var(--k-ink); }
.chip.warn { color: var(--k-kill); border-color: var(--k-kill); }
.post .goal { margin-top: var(--k-space-3); color: var(--k-ink-2); max-width: 70ch; }
.post .gate { margin-top: var(--k-space-3); background: var(--k-hold-tint); color: var(--k-ink); border-radius: var(--k-radius-control); padding: var(--k-space-3) var(--k-space-4); max-width: 70ch; }
.post .well { margin-top: var(--k-space-4); background: var(--k-surface-raised); border-radius: var(--k-radius-control); padding: var(--k-space-4) var(--k-space-5); }
.post .src { margin-top: var(--k-space-3); display: grid; gap: var(--k-space-1); }
.none { margin-top: var(--k-space-3); color: var(--k-ink-2); max-width: 70ch; }
.tbl { overflow-x: auto; margin-top: var(--k-space-5); border: 1px solid var(--k-line); border-radius: var(--k-radius-control); }
table { border-collapse: collapse; width: 100%; font-size: var(--k-text-meta); line-height: var(--k-leading-meta); }
th, td { text-align: left; padding: var(--k-space-3) var(--k-space-4); border-bottom: 1px solid var(--k-line); vertical-align: top; }
th { font-weight: 600; background: var(--k-surface); }
td.num, th.num { text-align: right; }
tbody th { font-weight: 600; background: transparent; }
@media (max-width: 699px) {
  .stack table, .stack tbody, .stack tr, .stack th, .stack td { display: block; }
  .stack thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
  .stack tr { padding: var(--k-space-3) 0; border-bottom: 1px solid var(--k-line); }
  .stack th, .stack td { border: 0; padding: var(--k-space-1) var(--k-space-4); }
  .stack td { display: flex; justify-content: space-between; gap: var(--k-space-4); }
  .stack td::before { content: attr(data-label); color: var(--k-ink-3); text-align: left; }
}
.plan { display: grid; gap: var(--k-space-4); margin-top: var(--k-space-5); max-width: 70ch; counter-reset: plan; }
.plan li { counter-increment: plan; display: grid; grid-template-columns: var(--k-space-6) 1fr; gap: var(--k-space-3); color: var(--k-ink-2); }
.plan li b { color: var(--k-ink); }
.plan li::before { content: counter(plan); font-weight: 600; color: var(--k-ink-3); }
.bul { display: grid; gap: var(--k-space-3); margin-top: var(--k-space-4); max-width: 70ch; }
.bul li { display: flex; gap: var(--k-space-4); align-items: baseline; color: var(--k-ink-2); }
.bul li::before { content: ""; flex: none; width: var(--k-space-4); height: 2px; background: var(--k-ink-3); transform: translateY(-4px); }
footer { border-top: 1px solid var(--k-line); padding-block: var(--k-space-7) var(--k-space-8); background: var(--k-bg-sunk); }
"""

INDEX_JS = """
(function () {
  function fit() {
    document.querySelectorAll('.pv').forEach(function (pv) {
      var box = pv.querySelector('.box'), fr = pv.querySelector('iframe');
      var w = +fr.getAttribute('width'), h = +fr.getAttribute('height');
      var s = Math.min(1, box.clientWidth / w);
      fr.style.transform = 'scale(' + s + ')';
      box.style.height = Math.round(h * s) + 'px';
    });
  }
  window.addEventListener('resize', fit);
  document.addEventListener('DOMContentLoaded', fit);
  fit();
})();
"""

PAGE_NOTES = {
    "landing.html": ("Waitlist and beta page", "Phone-first. Positioning line, the three pillars, the Google check, the beta status, the Ask about the beta form. Do not share this page until /api/waitlist exists and is hosted with it (REVIEW M7); the form posts there. The founding-seats section ships with the hidden attribute until the founder test passes and the hosted build is live; this preview shows it unhidden so you can review it."),
    "manifesto.html": ("Manifesto", "STRATEGY section 2.2, word for word, set to be shared. The last line sits below the waterline."),
    "principles.html": ("What Keel will not do", "The one link in every message (STRATEGY D8). Claims-table rows only, each with where it's true, plus what Keel doesn't do yet and what it won't say about itself."),
    "one-pager.html": ("One-pager for founder calls", "US Letter, forced light so it prints on white. Hand it over after the call's log row is written, never before: it names the read-only angle, which would tilt the test."),
}

SVG_NOTES = {
    "og-1200x630.svg": "Link preview. Platforms need a PNG: rasterize at hosting time (README).",
    "x-header-1500x500.svg": "X header. Text sits right of the avatar's corner.",
    "linkedin-banner-1584x396.svg": "LinkedIn banner. Text starts at x 560 to clear the profile photo.",
    "post-1080x1080.svg": "Square post, pairs with LI-01 or X-02.",
    "carousel-1-cover.svg": "Carousel cover, 1 of 5. Pairs with X-06 or a LinkedIn document post.",
    "carousel-2-send.svg": "Carousel 2 of 5.",
    "carousel-3-recipients.svg": "Carousel 3 of 5.",
    "carousel-4-kept.svg": "Carousel 4 of 5.",
    "carousel-5-check.svg": "Carousel end, 5 of 5.",
    "weekly-receipt-1080x1350.svg": "The Friday build-log card, counts only. Replace each fill box's text with the real count from the latest run. It is Keel's own log, not a tester's receipt: the product receipt stays deferred behind three gates (STRATEGY section 5.3).",
}


def chip(sc):
    cls = "clean" if sc["band"] == "clean" else "warn"
    return f'<span class="chip {cls}">slop {sc["score"]:.1f}, {esc(sc["band"])}</span>'


def checks_section() -> str:
    p = KIT / "checks" / "results.json"
    if not p.exists():
        return '<p class="t-lede">Render checks have not run yet. Run tools/check.py under the heavy lock (README).</p>'
    r = json.loads(read(p))
    def tr(cells):
        first, rest = cells[0], cells[1:]
        return (f'<tr><th scope="row">{esc(first)}</th>' +
                "".join(f'<td class=num data-label="{esc(k)}">{esc(str(v))}</td>' for k, v in rest) + "</tr>")
    rows = [tr([f"{x['file']}, {x['viewport']}, {x['scheme']}",
                ("Overflow px", x["overflow_x_px"]), ("Clipped", x["clipped"]),
                ("Targets under 48", f"{x['targets_small']} of {x['targets']}"), ("Smallest target", x["min_target_px"]),
                ("Lowest contrast", f"{x['min_contrast']:.2f}"), ("Under AA", x["contrast_fails"]),
                ("Console errors", x["console_errors"]), ("Requests", x["requests"])]) for x in r["pages"]]
    srows = [tr([x["file"], ("Text runs", x["texts"]), ("Outside canvas", x["out_of_bounds"]),
                 ("Smallest margin px", x["min_margin_px"]), ("Touching the mark", x["keel_overlaps"]),
                 ("Lowest contrast", f"{x['min_contrast']:.2f}")]) for x in r["svgs"]]
    summ = r.get("summary", {})
    return f'''<p class="t-lede">Run {esc(r["ran_at"])} with {esc(r["engine"])}, under the heavy lock, preflight {esc(r["preflight"])}. Every page at 390x844 and 1280x900, in both color schemes.</p>
<ul class="bul">
<li>Pages: horizontal overflow {summ.get("overflow_max", "?")} px at most, clipped text {summ.get("clipped", "?")}, targets under 48 px {summ.get("small_targets", "?")}, lowest text contrast {summ.get("min_contrast", 0):.2f} (AA is 4.50), console errors {summ.get("console_errors", "?")}, network requests {summ.get("requests", "?")}.</li>
<li>One-pager printed to {summ.get("onepager_pages", "?")} US Letter page(s).</li>
<li>SVGs: {summ.get("svg_out_of_bounds", "?")} text runs outside the canvas, {summ.get("svg_overlaps", "?")} touching the mark, lowest contrast {summ.get("svg_min_contrast", 0):.2f}.</li>
</ul>
<div class="tbl stack"><table><thead><tr><th>Page, viewport, scheme</th><th class=num>Overflow px</th><th class=num>Clipped</th><th class=num>Targets under 48</th><th class=num>Smallest target</th><th class=num>Lowest contrast</th><th class=num>Under AA</th><th class=num>Console errors</th><th class=num>Requests</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<div class="tbl stack"><table><thead><tr><th>SVG</th><th class=num>Text runs</th><th class=num>Outside canvas</th><th class=num>Smallest margin px</th><th class=num>Touching the mark</th><th class=num>Lowest contrast</th></tr></thead><tbody>{"".join(srows)}</tbody></table></div>'''


def build_index(drafts) -> str:
    pages_html = []
    for name in PAGES:
        title, note = PAGE_NOTES[name]
        page = read(KIT / name)
        if name == "landing.html":
            page = page.replace(' hidden data-gate=', ' data-gate=')
        sd = srcdoc(page)
        pages_html.append(f'''<div class="item"><h3 class="t-section">{esc(title)}</h3><p class="t-meta">{esc(name)}. {esc(note)}</p>
<div class="previews">
<div class="pv"><span class="t-meta">Phone, 390 by 844</span><div class="box"><iframe title="{esc(title)} at 390 by 844" width="390" height="844" srcdoc="{sd}"></iframe></div></div>
<div class="pv"><span class="t-meta">Desktop, 1280 by 900</span><div class="box"><iframe title="{esc(title)} at 1280 by 900" width="1280" height="900" srcdoc="{sd}"></iframe></div></div>
</div></div>''')

    svgs_html = []
    for f in sorted((KIT / "social").glob("*.svg"), key=lambda p: list(SVG_NOTES).index(p.name) if p.name in SVG_NOTES else 99):
        s = read(f)
        s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
        s = s.replace("<svg ", '<svg class="pv-svg" ', 1)
        wide = " wide" if any(k in f.name for k in ("x-header", "linkedin")) else ""
        svgs_html.append(f'<figure class="{wide.strip()}">{s}<figcaption class="t-meta">{esc(f.name)}. {esc(SVG_NOTES.get(f.name, ""))}</figcaption></figure>')

    cal = []
    for day in drafts["calendar"]:
        posts = []
        for p in day["posts"]:
            lim = f'<span class="t-meta">{p["chars"]} of {p["limit"]} characters</span>' if p.get("limit") else f'<span class="t-meta">{p["slop"]["words"]} words</span>'
            gate = f'<p class="gate">Gate: {esc(p["gate"])}</p>' if p.get("gate") else ""
            src = "".join(f'<p class="t-meta">Source: {esc(s)}</p>' for s in p.get("sources", []))
            note = f'<p class="t-meta">{esc(p["notes"])}</p>' if p.get("notes") else ""
            posts.append(f'''<div class="post"><div class="meta"><span class="chip">{esc(p["id"])}</span><span class="t-meta">{esc(p["channel"])}</span>{chip(p["slop"])}{lim}</div>
<p class="goal">Goal: {esc(p["goal"])}</p>{gate}<div class="well"><p class="letter">{fills(p["text"])}</p></div><div class="src">{note}{src}</div></div>''')
        none = f'<p class="none">{"No post. " if not day["posts"] else "Also today: "}{esc(day["none"])}</p>' if day.get("none") else ""
        cal.append(f'<div class="day"><h3 class="t-section">{esc(day["day"])} {esc(day["date"])}</h3>{none}{"".join(posts)}</div>')

    launch = []
    for p in drafts["launch"]:
        lims = "".join(f'<p class="t-meta">{esc(k.capitalize())}, {v["chars"]} of {v["limit"]} characters: {esc(p[k])}</p>' for k, v in p["limits"].items())
        src = "".join(f'<p class="t-meta">{esc(s)}</p>' for s in p.get("sources", []))
        launch.append(f'''<div class="post"><div class="meta"><span class="chip">{esc(p["id"])}</span><span class="t-meta">{esc(p["channel"])}</span>{chip(p["slop"])}<span class="t-meta">{p["slop"]["words"]} words</span></div>
<p class="gate">{esc(p["hold"])}</p><div class="src">{lims}</div><div class="well"><p class="letter">{fills(p["text"])}</p></div><div class="src">{src}</div></div>''')

    outr = []
    for p in drafts["outreach"]:
        outr.append(f'''<div class="post"><div class="meta"><span class="t-section" style="font-size:var(--k-text-body)">{esc(p["name"])}</span></div>
<div class="meta" style="margin-top:var(--k-space-2)">{chip(p["slop"])}<span class="t-meta">{p["words"]} words, limit under {p["limit_words"]}</span></div>
<p class="goal">{esc(p["use"])}</p><div class="well"><p class="letter">{fills(p["text"])}</p></div></div>''')

    body = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Keel marketing kit</title>
<meta name="description" content="Review page for the Keel marketing kit: pages, social templates, 14 days of drafts, outreach and render checks.">
{favicon_link()}
<style>
{TOKENS_CSS.strip()}
{read(SRC / "base.css").strip()}
{INDEX_CSS}
</style>
</head>
<body>
<header class="above"><div class="wrap top"><span class="logo" role="img" aria-label="Keel">{lockup_pair(32)}</span><span class="t-meta">Built {BUILD_DATE}</span></div></header>
<main>
<div class="above"><div class="wrap intro">
<h1 class="t-hero">Keel marketing kit</h1>
<p class="t-lede">Everything for a start on 2026-11-07, in one place. Every word is a draft: nothing was posted, sent, scheduled or submitted, and Kenneth sends each one by hand. Product claims come only from BRAND.md's claims table.</p>
<nav class="toc" aria-label="Kit sections"><a class="tlink" href="#plan">The plan</a><a class="tlink" href="#pages">Pages</a><a class="tlink" href="#social">Social</a><a class="tlink" href="#calendar">14 days</a><a class="tlink" href="#launch">Held launches</a><a class="tlink" href="#outreach">Outreach</a><a class="tlink" href="#checks">Checks</a><a class="tlink" href="#handoff">Handoff</a></nav>
</div></div>

<section class="block" id="plan" aria-labelledby="plan-h"><div class="wrap">
<h2 id="plan-h" class="t-display">The plan in one screen</h2>
<p class="t-lede">From STRATEGY.md. The kit serves this, and nothing in it moves the founder test's pass line.</p>
<ol class="plan">
<li><span><b>Who.</b> No-EA founders and solo execs who already hold the rule "if it goes out under my name, I read it first".</span></li>
<li><span><b>What we say.</b> Reads and drafts. Cannot send. Always with the proof next to it: the grant is read-only, and the founder can see it on their own Google Account page.</span></li>
<li><span><b>How the 10 come.</b> Warm rungs first: first-degree founders and intro asks to people Kenneth knows. Then about 100 blank LinkedIn connection requests on 11-07 and 11-08, and the ask once each is accepted. A checkpoint on 11-10 that counts acceptances, an intro ask after every call, three founder rooms. 10 calls done by 11-24, test closed by 11-28.</span></li>
<li><span><b>How the audience starts.</b> Call, then the logged words, then the Friday build log, then replies, then the next call. People join by replying "in". Nobody is added from a contact list.</span></li>
<li><span><b>North star.</b> In-segment people who chose to hear from Keel: 20 by 2026-12-07, 50 by 2027-01-06, 100 by 2027-02-05.</span></li>
<li><span><b>Cost.</b> $0 committed. About 22 of Kenneth's hours over 14 days.</span></li>
</ol>
<div class="tbl"><table><thead><tr><th>Target</th><th class=num>30 days</th><th class=num>60 days</th><th class=num>90 days</th></tr></thead><tbody>
<tr><td>In-segment opt-ins (north star)</td><td class=num>20</td><td class=num>50</td><td class=num>100</td></tr>
<tr><td>Watched calls, cumulative</td><td class=num>20</td><td class=num>45</td><td class=num>80</td></tr>
<tr><td>Founding seats given</td><td class=num>5</td><td class=num>25</td><td class=num>60</td></tr>
<tr><td>Build logs sent on time</td><td class=num>4 of 4</td><td class=num>8 of 8</td><td class=num>13 of 13</td></tr>
</tbody></table></div>
<h3 class="t-section" style="margin-top:var(--k-space-6)">Stop rules</h3>
<ul class="bul">
<li>Day 30: under 10 in-segment opt-ins. Posts drop to every two weeks; the hours go to calls and intros.</li>
<li>Any 30 days: under 25% of the list replies to anything. Change the format, re-measure; fail twice and stop list sends.</li>
<li>Day 60: under 25 opt-ins, or under 40% "very disappointed" among 40 or more hosted users. Back to the product.</li>
<li>Any time: a published number didn't come from a test or a log. Correct it in the first line of the next log.</li>
<li>Any time: 5 or more of the first 10 call read-only a cost. The angle dies and this messaging goes with it.</li>
<li>11-28 KILL: the plan parks with Keel. One last note to the list, and the list is never sold or reused.</li>
</ul>
</div></section>

<section class="block" id="pages" aria-labelledby="pages-h"><div class="wrap">
<h2 id="pages-h" class="t-display">Pages</h2>
<p class="t-lede">Each page is one self-contained file: tokens, the drawn logo and the favicon are inlined. No web font, no script, no external request.</p>
{"".join(pages_html)}
</div></section>

<section class="block" id="social" aria-labelledby="social-h"><div class="wrap">
<h2 id="social-h" class="t-display">Social templates</h2>
<p class="t-lede">SVG, dark theme, built on the tokens. The mark sits on a waterline that runs edge to edge, as on the app icon. Brass appears only in the ballast.</p>
<div class="svgs">{"".join(svgs_html)}</div>
</div></section>

<section class="block" id="calendar" aria-labelledby="cal-h"><div class="wrap">
<h2 id="cal-h" class="t-display">14 days of drafts</h2>
<p class="t-lede">LinkedIn and X, 11-07 to 11-20, in Kenneth's voice, set in the serif because they go out under his name. Days without a post say why.</p>
{"".join(cal)}
</div></section>

<section class="block" id="launch" aria-labelledby="launch-h"><div class="wrap">
<h2 id="launch-h" class="t-display">Held launches</h2>
<p class="t-lede">Not before the beta is live. The strategy keeps launch sites off while Google caps the real-inbox beta at 100 named testers.</p>
{"".join(launch)}
</div></section>

<section class="block" id="outreach" aria-labelledby="out-h"><div class="wrap">
<h2 id="out-h" class="t-display">Founder-test outreach</h2>
<p class="t-lede">Warm rungs first (first-degree founders, intro asks), then a blank connection request and the message after acceptance. Three notes a month at most, 200 characters each. Plus the screen, the one follow-up, the thank-you and the line said in person. Kenneth sends every one.</p>
{"".join(outr)}
</div></section>

<section class="block" id="checks" aria-labelledby="checks-h"><div class="wrap">
<h2 id="checks-h" class="t-display">Render checks</h2>
{checks_section()}
</div></section>

<section class="block" id="handoff" aria-labelledby="hand-h"><div class="wrap">
<h2 id="hand-h" class="t-display">Handoff</h2>
<ul class="bul">
<li>Until /api/waitlist exists and is hosted with the landing page, share only principles.html and manifesto.html; neither links to the form (REVIEW M7).</li>
<li>stark, at hosting time: build POST /api/waitlist for the landing form (fields name, email, role, handled_by, build_log). Store the request for Kenneth to read, share it with no one, send nothing. The page promises both.</li>
<li>stark, at hosting time: rasterize og-1200x630.svg to PNG for link previews, and keep the founding-seats section hidden until the founder test passes and the hosted build is live.</li>
<li>Kenneth, on 11-07: read every draft aloud, write and commit the frozen pool, decide the pool rule, the one-line prototype change, and whether X-01a and X-01b go up before call 1 or after call 10. Add the TEST.md columns, including saw a Keel post before the call (y/n/unknown) (STRATEGY section 6, REVIEW M11).</li>
<li>Not claimable yet and left out of every file: the fill-in gate, the Permissions panel, the weekly receipt, open loops by role (STRATEGY sections 2.4 and 9).</li>
</ul>
</div></section>
</main>
<footer><div class="wrap"><p class="t-meta">Keel works below the waterline. The course is yours.</p></div></footer>
<script>{INDEX_JS}</script>
</body>
</html>
'''
    return body


def main():
    only_index = "--index" in sys.argv
    if not only_index:
        for name in PAGES:
            write(KIT / name, render_page(name))
        for name, svg in social_svgs().items():
            write(KIT / "social" / name, svg)
        drafts = build_drafts()
    else:
        drafts = json.loads(read(KIT / "checks" / "drafts.json"))
    write(KIT / "index.html", build_index(drafts))
    bad = [p["id"] for d in drafts["calendar"] for p in d["posts"] if p.get("within_limit") is False]
    bad += [p["id"] for p in drafts["outreach"] if not p["within_limit"]]
    bad += [f'{p["id"]}.{k}' for p in drafts["launch"] for k, v in p["limits"].items() if not v["ok"]]
    scores = [p["slop"]["score"] for d in drafts["calendar"] for p in d["posts"]] + \
             [p["slop"]["score"] for p in drafts["launch"]] + [p["slop"]["score"] for p in drafts["outreach"]]
    print(f"built: {len(PAGES)} pages, {len(list((KIT / 'social').glob('*.svg')))} svgs, {len(scores)} drafts; "
          f"max slop {max(scores):.1f}; over limit: {bad or 'none'}")


if __name__ == "__main__":
    main()
