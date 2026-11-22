"""Render the Four Leaks playbooks -> PDF.

Since 2026-11-20 (Kenneth: "create each playbook tailored to that industry besides the one at scale and the one at
scale should be a generalist playbook") there are two kinds of document:

  The Four Leaks at Scale   2026-11-17-playbook.md, the GENERALIST edition (the sector markers render empty)
  industry editions         editions/<slug>.md, each a standalone playbook written for one industry (EDITION-SPEC.md)

  py -3 os/auctus/playbook/render.py                            the generalist edition
  py -3 os/auctus/playbook/render.py --edition real-estate      one industry edition
  py -3 os/auctus/playbook/render.py --all                      generalist + every industry edition
  py -3 os/auctus/playbook/render.py --lead "Acme Realty"       the edition that matches that lead (else the
                                                                generalist), with "Prepared for <company>" and its
                                                                reviewmine diagnosis as an extra page if one exists
  add --final to drop the DRAFT badge (only once Kenneth has approved that document's copy)

Layout (methods in EDITION-SPEC.md): a full cover page, a contents page, labelled callout boxes, stat boxes,
scorecard and worksheet tables, page breaks, and a back-page call to book the free call.
Output: Downloads/Auctus Playbooks/*.pdf (Edge headless, Letter). Class C: no model, nothing sent.
The internal dropped-claims note and the frontmatter never reach the PDF. sectors/*.md stay as evidence only.
"""
from __future__ import annotations

import argparse
import glob
import html as H
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
CORE = HERE / "2026-11-17-playbook.md"
SECTORS = HERE / "sectors"
EDITIONS = HERE / "editions"
OUTDIR = Path.home() / "Downloads" / "Auctus Playbooks"
MARKERS = ("intro", "leaks", "data", "example")
BOOKING = "https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=playbook&utm_content={slug}"
CALLOUTS = {"quick win this week": "win", "quick win": "win", "watch out": "warn", "the number to pull": "num",
            "where ai helps, where a person decides": "ai", "invented example": "eg", "rule of thumb": "rule",
            "what your system already does": "rule", "what your system already does, and where it stops": "rule",
            "how we handle your data": "rule"}


# ---------------------------------------------------------------- sources
def read_sector(slug: str) -> dict:
    t = (SECTORS / f"{slug}.md").read_text(encoding="utf-8")
    meta, body = {}, t
    m = re.match(r"\A---\n(.*?)\n---\n", t, re.S)
    if m:
        body = t[m.end():]
        for ln in m.group(1).splitlines():
            if ":" in ln:
                k, v = ln.split(":", 1)
                meta[k.strip()] = v.strip().strip('"').strip("'")
    parts, cur = {}, None
    for ln in body.splitlines():
        h = re.match(r"^##\s+(intro|leaks|data|example)\s*$", ln.strip(), re.I)
        if h:
            cur = h.group(1).lower()
            parts[cur] = []
            continue
        if cur:
            parts[cur].append(ln)
    meta["slug"] = slug
    meta["parts"] = {k: "\n".join(v).strip() for k, v in parts.items()}
    return meta


def sectors() -> list[dict]:
    """What --lead matches against: per industry, the standalone edition if it exists, else the old sector file
    (which --lead then renders as the generalist edition, since sector files are evidence only now)."""
    eds = {e["slug"]: e for e in editions()}
    old = [read_sector(Path(p).stem) for p in sorted(glob.glob(str(SECTORS / "*.md")))]
    return [eds.get(s["slug"], s) for s in old] + [e for k, e in eds.items() if k not in {s["slug"] for s in old}]


def read_edition(slug: str) -> dict:
    t = (EDITIONS / f"{slug}.md").read_text(encoding="utf-8")
    meta, body = {}, t
    m = re.match(r"\A---\n(.*?)\n---\n", t, re.S)
    if m:
        body = t[m.end():]
        for ln in m.group(1).splitlines():
            if ":" in ln:
                k, v = ln.split(":", 1)
                meta[k.strip()] = v.strip().strip('"').strip("'")
    meta["slug"] = slug
    meta["body"] = body.strip() + "\n"
    meta["edition"] = True
    return meta


def editions() -> list[dict]:
    return [read_edition(Path(p).stem) for p in sorted(glob.glob(str(EDITIONS / "*.md")))]


def assemble_edition(ed: dict, company: str = "", diagnosis_md: str = "") -> str:
    t = ed["body"]
    if company:
        t = re.sub(r"(?m)^(# .+)$", lambda m: m.group(1) + f"\n\n**Prepared for {company}.**", t, count=1)
    if diagnosis_md:
        t += "\n\n<!-- pagebreak -->\n\n## Your reviews, read\n\n" + diagnosis_md + "\n"
    return t


def clean_core(t: str) -> str:
    t = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)            # frontmatter
    t = re.sub(r"\A\s*(>.*\n)+", "", t.lstrip("\n"))                 # internal dropped-claims note
    t = re.sub(r"(?m)^\*\(Title is a draft.*\)\*\s*$\n?", "", t)
    return t


def assemble(sector: dict | None, company: str = "", diagnosis_md: str = "") -> str:
    t = clean_core(CORE.read_text(encoding="utf-8"))
    for k in MARKERS:
        block = (sector or {}).get("parts", {}).get(k, "")
        t = t.replace(f"<!-- sector:{k} -->", ("\n\n" + block + "\n\n") if block else "")
    lines = t.splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith("# "):
            title = ln[2:]
            if sector and sector.get("title_suffix"):
                head, sep, tail = title.partition(":")
                title = f"{head} {sector['title_suffix']}{sep}{tail}"
            lines[i] = "# " + title
            extra = []
            if company:
                extra.append(f"**Prepared for {company}.**")
            if diagnosis_md:
                extra.append("Your own reviews are read on the last page.")
            if extra:
                lines.insert(i + 1, "")
                lines.insert(i + 2, " ".join(extra))
            break
    t = "\n".join(lines)
    if diagnosis_md:
        t += "\n\n---\n\n## Your reviews, read\n\n" + diagnosis_md + "\n"
    return t


# ---------------------------------------------------------------- leads
def find_lead(q: str) -> dict | None:
    ql = q.lower().strip()
    try:
        deals = json.load(open(REPO / "areas/auctus/lambo/deals.json", encoding="utf-8-sig"))["deals"]
    except Exception:
        deals = []
    hits = [d for d in deals if ql == str(d.get("id", "")).lower() or ql in str(d.get("title", "")).lower()]
    import csv
    industry = ""
    company = hits[0].get("title", "") if hits else ""
    for p in sorted(glob.glob(str(REPO / "JARVIS/wiki/raw/agents/bmw/*.csv")), reverse=True):
        try:
            for r in csv.DictReader(open(p, encoding="utf-8-sig", newline="")):
                name = (r.get("company") or "")
                if (company and name.lower() == company.lower()) or (not company and ql in name.lower()):
                    company = company or name
                    industry = " ".join(r.get(k, "") for k in ("industry", "niche"))
                    raise StopIteration
        except StopIteration:
            break
        except Exception:
            continue
    if not company:
        return None
    d = hits[0] if hits else {}
    # primary = what the COMPANY is; secondary = the contact's role line ("Jane Doe · Principal Broker").
    return {"company": company,
            "primary": " ".join(x for x in (company, str(d.get("source") or ""), industry) if x),
            "secondary": str(d.get("subtitle") or "")}


# Most specific first: a title company that also does closings for brokers is title-escrow, a property
# manager owned by a brokerage is property-management, a "Capital Realty" is real estate, not wealth.
PRECEDENCE = ["title-escrow", "property-management", "home-services", "construction", "real-estate", "wealth-advisory",
              "law-firms", "accounting-firms", "distribution", "professional-services-distribution"]


def _patterns(match: str) -> list[re.Pattern]:
    out = []
    for w in (x.strip() for x in match.split("|")):
        if not w:
            continue
        if len(w) <= 4 and w.upper() == w:  # RIA, CRE, HOA, A/E: whole word, exact case ("material" is not an RIA)
            out.append(re.compile(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])"))
        else:                               # stems allowed at the end ("manufactur", "advis"), word start required
            out.append(re.compile(r"(?<![A-Za-z])" + re.escape(w), re.I))
    return out


def match_sector(lead: dict) -> dict | None:
    by = {s["slug"]: s for s in sectors()}
    order = [by[k] for k in PRECEDENCE if k in by] + [s for k, s in by.items() if k not in PRECEDENCE]
    for field, skip in (("primary", set()), ("secondary", {"title-escrow"})):  # a job title is never "title"
        text = lead.get(field, "")
        for s in order:
            if s["slug"] in skip:
                continue
            if any(p.search(text) for p in _patterns(s.get("match", ""))):
                return s
    return None


def lead_diagnosis(company: str) -> str:
    """The reviewmine card for this company, if a run has read it (newest report wins)."""
    key = re.sub(r"[^a-z0-9]+", " ", company.lower()).strip()
    for p in sorted(glob.glob(str(REPO / "os/auctus/reviewmine/out/*.md")), reverse=True):
        t = Path(p).read_text(encoding="utf-8")
        for block in re.split(r"(?m)^## \d+\. ", t)[1:]:
            name = block.split("  ·  ")[0]
            if re.sub(r"[^a-z0-9]+", " ", name.lower()).strip() == key:
                body = block.split("\n", 1)[1] if "\n" in block else ""
                body = re.sub(r"(?m)^\[Google Maps listing\].*$", "", body)
                body = re.sub(r"(?m)^\*\*Ask first:\*\*.*$", "", body)   # call prep, not for the prospect
                return body.strip() + f"\n\n*Read from public Google reviews on {Path(p).stem[:10]}.*"
    return ""


# ---------------------------------------------------------------- markdown -> html
def inline(s: str) -> str:
    s = H.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"(?<![\"'>=])(https?://[^\s<)]+[^\s<).,])", r'<a href="\1">\1</a>', s)
    return s


def md_html(md: str) -> str:
    lines, out, para, stack = md.splitlines(), [], [], []
    LIST = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")

    def flush():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(para)))
            para.clear()

    def close(to=-1):
        while stack and stack[-1][0] > to:
            out.append("</li></%s>" % stack.pop()[1])

    i = 0
    while i < len(lines):
        ln, st = lines[i], lines[i].strip()
        if not st:
            flush(); i += 1; continue
        if st == "---":
            flush(); close(); out.append("<hr>"); i += 1; continue
        if st.startswith("<!--"):
            flush(); close()
            if "pagebreak" in st:
                out.append('<div class="pb"></div>')
            i += 1; continue
        if st.startswith("!!"):
            flush(); close()
            stats = []
            while i < len(lines) and lines[i].strip().startswith("!!"):
                parts = [p.strip() for p in lines[i].strip()[2:].split("|")] + ["", ""]
                stats.append('<div class="stat"><div class="n">%s</div><div class="t">%s</div><div class="s">%s</div></div>'
                             % (inline(parts[0]), inline(parts[1]), inline(parts[2])))
                i += 1
            out.append('<div class="stats">%s</div>' % "".join(stats)); continue
        m = re.match(r"^(#{1,4})\s+(.*)$", st)
        if m:
            flush(); close()
            n = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (n, inline(m.group(2)), n)); i += 1; continue
        if st.startswith("|"):
            flush(); close()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            rows = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?", c) for c in r if c) or not any(rows)]
            body = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?", c) or c == "" for c in r)]
            score = bool(re.match(r"score", body[0][-1].strip(), re.I))
            work = any("____" in c for r in body[1:] for c in r)
            cls = " class='score'" if score else (" class='work'" if work else "")
            out.append("<table%s><thead><tr>%s</tr></thead><tbody>" % (cls, "".join("<th>%s</th>" % inline(c) for c in body[0])))
            for r in body[1:]:
                cells = []
                for j, c in enumerate(r):
                    if score and j == len(r) - 1 and not c.strip():
                        cells.append('<td class="box"><span>0</span><span>1</span><span>2</span></td>')
                    else:
                        cells.append("<td>%s</td>" % inline(c).replace("____", '<span class="blank"></span>'))
                out.append("<tr>%s</tr>" % "".join(cells))
            out.append("</tbody></table>"); continue
        if st.startswith(">"):
            flush()
            q = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q.append(lines[i].strip().lstrip(">").strip()); i += 1
            text = "\n".join(q)
            m = re.match(r"\*\*([^*]+?)\.?\*\*\s*", text)
            kind = CALLOUTS.get(m.group(1).strip().rstrip(".").lower()) if m else None
            if kind:
                rest = text[m.end():]
                inner = "".join("<p>%s</p>" % inline(p.replace("\n", " ")) for p in re.split(r"\n\s*\n|\n(?=[-*] )", rest) if p.strip())
                out.append('<div class="callout c-%s"><div class="lab">%s</div>%s</div>' % (kind, inline(m.group(1)), inner))
            else:
                out.append("<blockquote>%s</blockquote>" % inline(" ".join(q)))
            continue
        m = LIST.match(ln)
        if m:
            flush()
            ind = len(m.group(1).replace("\t", "    "))
            tag = "ol" if m.group(2)[0].isdigit() else "ul"
            if not stack or ind > stack[-1][0]:
                out.append("<%s>" % tag); stack.append((ind, tag))
            else:
                close(ind)
                if stack and stack[-1][0] == ind:
                    out.append("</li>")
                else:
                    out.append("<%s>" % tag); stack.append((ind, tag))
            out.append("<li>%s" % inline(m.group(3))); i += 1
            while i < len(lines) and lines[i].strip() and not LIST.match(lines[i]) and lines[i].startswith(" ") \
                    and not lines[i].strip().startswith(("|", ">")):
                out[-1] += " " + inline(lines[i].strip()); i += 1
            continue
        close()
        para.append(st); i += 1
    flush(); close()
    return "\n".join(out)


CSS = """
@page { size: Letter; margin: 0.7in 0.75in 0.75in 0.75in; }
:root { --ink:#16181d; --muted:#5b6270; --rule:#d9dce3; --accent:#1f3a5f; --soft:#f4f6f9; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif; color: var(--ink); font-size: 10.4pt; line-height: 1.5; margin: 0; background: #fff; }
.cover { border-bottom: 3px solid var(--accent); padding-bottom: 10px; margin-bottom: 14px; }
.cover .kicker { font-size: 8.5pt; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); }
.cover .conf { float: right; font-size: 8pt; color: #8a1c1c; border: 1px solid #8a1c1c; padding: 2px 7px; border-radius: 3px; letter-spacing: .08em; text-transform: uppercase; }
h1 { font-size: 22pt; margin: 4px 0 6px; color: var(--accent); line-height: 1.15; }
h2 { font-size: 13.5pt; color: var(--accent); margin: 20px 0 8px; padding-bottom: 3px; border-bottom: 1px solid var(--rule); break-after: avoid; }
h3 { font-size: 11pt; margin: 14px 0 6px; break-after: avoid; }
p { margin: 6px 0; } ul, ol { margin: 4px 0 8px; padding-left: 20px; } li { margin: 2px 0; }
strong { color: #0e1116; } a { color: var(--accent); word-break: break-all; }
code { font-family: Consolas, monospace; font-size: 8.8pt; background: var(--soft); padding: 0 3px; }
hr { border: 0; border-top: 1px solid var(--rule); margin: 14px 0; }
table { width: 100%; border-collapse: collapse; margin: 8px 0 12px; font-size: 9pt; line-height: 1.35; }
thead { display: table-header-group; } tr { break-inside: avoid; }
th { background: var(--accent); color: #fff; text-align: left; font-weight: 600; padding: 5px 6px; }
td { border-bottom: 1px solid var(--rule); padding: 5px 6px; vertical-align: top; }
tbody tr:nth-child(even) td { background: var(--soft); }
blockquote { margin: 6px 0 8px; padding: 6px 10px; border-left: 3px solid var(--accent); background: var(--soft); font-style: italic; }
.foot { margin-top: 18px; font-size: 8pt; color: var(--muted); border-top: 1px solid var(--rule); padding-top: 6px; }
/* v2 layout, 2026-11-20 (EDITION-SPEC.md): cover page, contents, callouts, stats, scorecard, worksheet, back page */
.pb { break-after: page; height: 0; }
.coverpage { height: 9.3in; display: flex; flex-direction: column; justify-content: space-between; break-after: page;
             border-left: 10px solid var(--accent); padding: 0.3in 0 0.2in 0.45in; box-sizing: border-box; }
.coverpage .top { font-size: 9pt; letter-spacing: .18em; text-transform: uppercase; color: var(--muted); }
.coverpage .big { font-size: 34pt; line-height: 1.06; font-weight: 700; color: var(--accent); margin: 0 0 14px; letter-spacing: -.01em; }
.coverpage .sub { font-size: 14pt; line-height: 1.35; color: #2b3340; max-width: 5.6in; }
.coverpage .who { margin-top: 22px; font-size: 10pt; color: var(--muted); max-width: 5.4in; }
.coverpage .prep { margin-top: 18px; font-size: 12pt; font-weight: 600; color: var(--ink); }
.coverpage .mark { font-size: 9.5pt; color: var(--muted); }
.coverpage .mark b { color: var(--accent); font-size: 11pt; }
.coverpage .conf { display: inline-block; margin-bottom: 8px; font-size: 8pt; color: #8a1c1c; border: 1px solid #8a1c1c; padding: 2px 7px; border-radius: 3px; letter-spacing: .08em; text-transform: uppercase; }
.toc { break-after: page; }
.toc h2 { border: 0; font-size: 16pt; }
.toc ol { list-style: none; padding: 0; counter-reset: c; }
.toc li { counter-increment: c; padding: 7px 0; border-bottom: 1px solid var(--rule); font-size: 10.5pt; }
.toc li::before { content: counter(c, decimal-leading-zero); color: var(--accent); font-weight: 700; margin-right: 12px; }
.callout { break-inside: avoid; margin: 10px 0 12px; padding: 9px 12px 7px; border-radius: 4px; border: 1px solid var(--rule); background: #fff; }
.callout .lab { font-size: 7.8pt; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; margin-bottom: 3px; }
.callout p { margin: 3px 0; }
.c-win { border-left: 5px solid #1d7a4f; background: #f1f8f4; } .c-win .lab { color: #1d7a4f; }
.c-warn { border-left: 5px solid #a3361c; background: #fbf2ef; } .c-warn .lab { color: #a3361c; }
.c-num { border-left: 5px solid var(--accent); background: var(--soft); } .c-num .lab { color: var(--accent); }
.c-ai { border-left: 5px solid #6b4fa3; background: #f5f2fa; } .c-ai .lab { color: #6b4fa3; }
.c-eg { border-left: 5px solid #8a6d1d; background: #faf6ea; } .c-eg .lab { color: #8a6d1d; }
.c-rule { border-left: 5px solid #444; background: #f6f6f6; } .c-rule .lab { color: #444; }
.stats { display: flex; gap: 10px; margin: 10px 0 12px; break-inside: avoid; }
.stat { flex: 1; border-top: 3px solid var(--accent); background: var(--soft); padding: 8px 10px; }
.stat .n { font-size: 20pt; font-weight: 700; color: var(--accent); line-height: 1.1; }
.stat .t { font-size: 9pt; margin-top: 3px; } .stat .s { font-size: 7.5pt; color: var(--muted); margin-top: 3px; }
table.score td.box { white-space: nowrap; width: 1.1in; }
table.score td.box span { display: inline-block; width: 18px; height: 16px; border: 1px solid #9aa1ad; margin-right: 4px; text-align: center; font-size: 7.5pt; line-height: 16px; color: #6b7280; }
.blank { display: inline-block; min-width: 0.9in; border-bottom: 1px solid #6b7280; height: 1em; }
table.work td { padding: 7px 6px; }
.backpage { break-before: page; height: 9.2in; display: flex; flex-direction: column; justify-content: center;
            border-left: 10px solid var(--accent); padding-left: 0.45in; box-sizing: border-box; }
.backpage .big { font-size: 26pt; font-weight: 700; color: var(--accent); line-height: 1.12; margin-bottom: 14px; }
.backpage p { font-size: 11.5pt; max-width: 5.4in; }
.backpage .btn { display: inline-block; margin: 16px 0 8px; padding: 10px 18px; background: var(--accent); color: #fff; font-weight: 600; border-radius: 4px; text-decoration: none; word-break: normal; }
.backpage .small { font-size: 9pt; color: var(--muted); }
/* ---- Auctus theme (2026-11-20, Kenneth: "make the playbook Auctus theme or branded").
   Palette, type and logo are the live site's (Auctus Website New: index + logo.svg): ink #0d0d0b, paper #ece7da,
   signal #16b36a, ledger #0d6f3f; Fraunces / Instrument Sans / JetBrains Mono. Cover and back page are full-bleed
   ink like the site; inside pages stay light so they print and read cleanly. */
:root { --ink:#0d0d0b; --paper:#ece7da; --signal:#16b36a; --ledger:#0d6f3f; --muted:#5f5b50; --rule:#dcd6c6;
        --accent:#0d6f3f; --soft:#f4f1e8;
        --serif:'Fraunces', Georgia, 'Times New Roman', serif;
        --sans:'Instrument Sans', 'Segoe UI', system-ui, sans-serif;
        --mono:'JetBrains Mono', Consolas, ui-monospace, monospace; }
@page cover { margin: 0; }
@page back { margin: 0; }
body { font-family: var(--sans); color: var(--ink); font-size: 10.3pt; line-height: 1.55; }
h1, h2, h3 { font-family: var(--serif); font-weight: 500; color: var(--ink); letter-spacing: -.005em; }
h2 { font-size: 16pt; border-bottom: 2px solid var(--ink); padding-bottom: 4px; margin-top: 24px; }
h2::before { content: ""; display: inline-block; width: 9px; height: 9px; background: var(--signal); margin: 0 9px 2px 0; }
h3 { font-size: 11.5pt; }
strong { color: var(--ink); } a { color: var(--ledger); }
th { background: var(--ink); color: var(--paper); font-family: var(--mono); font-weight: 500; font-size: 8pt; letter-spacing: .04em; text-transform: uppercase; }
tbody tr:nth-child(even) td { background: var(--soft); }
.coverpage { page: cover; width: 8.5in; height: 11in; margin: 0; border: 0; padding: 0.85in 0.8in 0.75in; box-sizing: border-box;
             background: var(--ink); color: var(--paper); }
.coverpage .logo { height: 54px; width: auto; display: block; }
.coverpage .top { font-family: var(--mono); color: #8a8778; font-size: 8.5pt; letter-spacing: .16em; margin-top: 26px; }
.coverpage .big { font-family: var(--serif); font-weight: 500; color: var(--paper); font-size: 40pt; line-height: 1.04; letter-spacing: -.015em; }
.coverpage .big::after { content: ""; display: block; width: 64px; height: 4px; background: var(--signal); margin-top: 22px; }
.coverpage .sub { color: #b4b09f; font-size: 13.5pt; margin-top: 18px; }
.coverpage .who { color: #8a8778; font-family: var(--mono); font-size: 8.5pt; letter-spacing: .04em; }
.coverpage .prep { color: var(--signal); font-family: var(--mono); font-size: 10pt; font-weight: 500; }
.coverpage .mark { font-family: var(--mono); color: #8a8778; font-size: 8.5pt; letter-spacing: .06em; }
.coverpage .mark b { color: var(--paper); font-family: var(--serif); font-weight: 500; font-size: 11pt; letter-spacing: 0; }
.coverpage .conf { color: #e8a27a; border-color: #e8a27a; font-family: var(--mono); }
.toc h2 { font-size: 22pt; border: 0; }
.toc h2::before { display: none; }
.toc li { font-family: var(--sans); border-bottom: 1px solid var(--rule); }
.toc li::before { font-family: var(--mono); color: var(--ledger); }
.callout { border-radius: 2px; border: 0; border-left: 4px solid var(--ink); background: var(--soft); }
.callout .lab { font-family: var(--mono); font-weight: 500; letter-spacing: .14em; }
.c-win { border-left-color: var(--signal); background: #eef7f1; } .c-win .lab { color: var(--ledger); }
.c-num { border-left-color: var(--ink); background: var(--soft); } .c-num .lab { color: var(--ink); }
.c-ai { border-left-color: var(--ledger); background: #f1f4ef; } .c-ai .lab { color: var(--ledger); }
.c-warn { border-left-color: #a3361c; background: #fbf1ec; } .c-warn .lab { color: #a3361c; }
.c-eg { border-left-color: #b08a2e; background: #faf5e8; } .c-eg .lab { color: #7d611c; }
.stat { border-top: 0; background: var(--ink); color: var(--paper); padding: 10px 12px; }
.stat .n { font-family: var(--serif); font-weight: 500; color: var(--signal); font-size: 24pt; }
.stat .t { color: var(--paper); } .stat .s { color: #8a8778; font-family: var(--mono); font-size: 7pt; }
table.score td.box span { border-color: var(--ink); font-family: var(--mono); color: var(--muted); }
.blank { border-bottom-color: var(--ink); }
.backpage { page: back; width: 8.5in; height: 11in; border: 0; padding: 0.85in 0.8in; box-sizing: border-box; background: var(--ink); color: var(--paper); }
.backpage .big { font-family: var(--serif); font-weight: 500; color: var(--paper); font-size: 30pt; }
.backpage p { color: #b4b09f; }
.backpage .btn { background: var(--signal); color: var(--ink); font-family: var(--mono); font-weight: 500; border-radius: 2px; }
.backpage .small { color: #8a8778; font-family: var(--mono); }
.backpage .logo { height: 44px; width: auto; display: block; margin-bottom: 40px; }
/* ---- Quiet pass (2026-11-21, Kenneth: "formatting/branding looks too ai"). Off: the green square on every heading,
   uppercase tracked mono labels, tinted boxes, dark table headers. On: hairline rules, italic serif labels, plain tables. */
h2 { border-bottom: 1px solid var(--rule); font-size: 17pt; }
h2::before { display: none; }
th { background: transparent; color: var(--ink); font-family: var(--sans); font-weight: 600; font-size: 9pt;
     text-transform: none; letter-spacing: 0; border-bottom: 1px solid var(--ink); }
tbody tr:nth-child(even) td { background: transparent; }
.callout, .c-win, .c-num, .c-ai, .c-eg, .c-rule { background: transparent; border: 0; border-left: 2px solid var(--rule);
          border-radius: 0; padding: 2px 0 2px 14px; margin: 12px 0 14px; }
.c-warn { background: transparent; border-left: 2px solid #a3361c; }
.callout .lab, .c-win .lab, .c-num .lab, .c-ai .lab, .c-eg .lab, .c-rule .lab, .c-warn .lab {
          font-family: var(--serif); font-style: italic; font-weight: 400; text-transform: none; letter-spacing: 0;
          font-size: 10.5pt; color: var(--muted); margin-bottom: 2px; }
.c-warn .lab { color: #a3361c; }
.stat { background: transparent; color: var(--ink); border-top: 1px solid var(--ink); padding: 8px 0 0; }
.stat .n { color: var(--ledger); } .stat .t { color: var(--ink); } .stat .s { color: var(--muted); font-family: var(--sans); }
.toc li::before { font-family: var(--serif); color: var(--muted); font-weight: 400; }
.coverpage .top, .coverpage .who, .coverpage .mark { font-family: var(--sans); text-transform: none; letter-spacing: 0; }
.coverpage .big::after { width: 48px; height: 2px; }
.coverpage .conf { border: 0; padding: 0; font-family: var(--sans); text-transform: none; letter-spacing: 0; }
.backpage .btn { font-family: var(--sans); background: transparent; color: var(--paper); border: 1px solid var(--paper); }
/* ---- Consulting pass (2026-11-21, Kenneth: "the font looks off, make the formatting clean like Strategy/management
   consulting"). White pages, ink text, Auctus green as the one accent; Georgia headings, Arial body (system fonts:
   no web-font load); action titles; grey sidebars; ruled tables; white cover and back page with the dark logo. */
:root { --ink:#15181c; --muted:#5d636b; --rule:#cdd1d6; --soft:#f3f4f6; --accent:#0d6f3f; --ledger:#0d6f3f;
        --serif: Georgia, 'Times New Roman', serif; --sans: Arial, Helvetica, sans-serif; --mono: Arial, Helvetica, sans-serif; }
@page { margin: 0.75in 0.85in 0.8in; }
body { font-family: var(--sans); font-size: 10.2pt; line-height: 1.5; color: var(--ink); }
h1, h2, h3 { font-family: var(--serif); font-weight: 400; color: var(--ink); letter-spacing: 0; }
h2 { font-size: 17pt; line-height: 1.25; border: 0; border-top: 2px solid var(--ink); padding-top: 8px; margin-top: 26px; }
h3 { font-size: 12pt; font-weight: 700; font-family: var(--sans); }
strong { color: var(--ink); }
th { font-family: var(--sans); font-weight: 700; font-size: 8.6pt; color: var(--ink); background: transparent; border-bottom: 1.5px solid var(--ink); }
td { border-bottom: 1px solid var(--rule); }
.callout, .c-win, .c-num, .c-ai, .c-eg, .c-rule, .c-warn { background: var(--soft); border: 0; border-left: 0; padding: 10px 14px; margin: 12px 0 14px; }
.callout .lab, .c-win .lab, .c-num .lab, .c-ai .lab, .c-eg .lab, .c-rule .lab, .c-warn .lab {
          font-family: var(--sans); font-style: normal; font-weight: 700; font-size: 9pt; color: var(--ink); }
.c-warn .lab { color: #8a2b14; }
.stats { gap: 18px; }
.stat { background: transparent; border-top: 2px solid var(--accent); padding: 8px 0 0; }
.stat .n { font-family: var(--serif); font-weight: 400; color: var(--accent); }
.stat .s { font-family: var(--sans); }
.coverpage { background: #fff; color: var(--ink); }
.coverpage .top, .coverpage .who, .coverpage .mark { color: var(--muted); }
.coverpage .big { font-family: var(--serif); font-weight: 400; color: var(--ink); font-size: 36pt; letter-spacing: 0; }
.coverpage .big::after { background: var(--accent); width: 56px; height: 3px; }
.coverpage .sub { color: var(--muted); font-family: var(--sans); }
.coverpage .mark b { color: var(--ink); font-family: var(--sans); font-weight: 700; }
.coverpage .conf { color: #8a2b14; }
.toc h2 { border-top: 0; }
.toc li { font-family: var(--sans); }
.toc li::before { font-family: var(--sans); font-weight: 700; color: var(--accent); }
.backpage { background: #fff; color: var(--ink); border-left: 0; }
.backpage .big { font-family: var(--serif); font-weight: 400; color: var(--ink); }
.backpage p { color: var(--muted); }
.backpage .btn { background: var(--accent); color: #fff; border: 0; font-family: var(--sans); font-weight: 700; }
.backpage .small { color: var(--muted); font-family: var(--sans); }
/* ---- Page pass (2026-11-21, Kenneth: "fix formatting on the slides and the playbook"). A running footer like the
   decks (firm left, page right; none on the cover or back page), 3-line widows and orphans, and soft page breaks:
   render() keeps a writer's page break only where the page it ends is at least 55% full (measured in the PDF). */
@page { @bottom-left { content: "Auctus Systems & Ops"; font-family: Arial, Helvetica, sans-serif; font-size: 8pt;
                       color: #7b828a; vertical-align: top; padding-top: 0.3in; }
        @bottom-right { content: counter(page) " / " counter(pages); font-family: Arial, Helvetica, sans-serif;
                        font-size: 8pt; color: #7b828a; vertical-align: top; padding-top: 0.3in; } }
@page cover { @bottom-left { content: none; } @bottom-right { content: none; } }
@page back { @bottom-left { content: none; } @bottom-right { content: none; } }
p, li { orphans: 3; widows: 3; }
.endnotes p, .endnotes li { font-size: 8.4pt; line-height: 1.4; margin-top: 3px; margin-bottom: 3px; }
.endnotes ol, .endnotes ul { padding-left: 18px; }
h2 + p, h3 + p, h2 + ul, h3 + ul, h2 + ol, h3 + ol { break-before: avoid; }
"""

FILL_MIN = 0.55      # a hard page break is kept only if the page it ends is at least this full
BOTTOM_MARGIN_IN = 0.8  # matches @page margin-bottom above; the footer prints inside it

FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..600&family=Instrument+Sans:wght@400;500;600"
         "&family=JetBrains+Mono:wght@400;500&display=swap")


def logo_uri(dark: bool = True) -> str:
    """The site logo. dark=True recolours the cream wordmark to ink so it reads on white pages."""
    import base64
    p = HERE / "brand" / "logo.svg"
    if not p.exists():
        return ""
    svg = p.read_text(encoding="utf-8")
    if dark:
        svg = svg.replace("#ece7da", "#15181c")
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode()


def cover_html(meta: dict, title: str, final: bool, company: str = "") -> str:
    head, sep, tail = title.partition(":")
    big = meta.get("title") or (head if sep else title)
    sub = meta.get("subtitle") or (tail.strip() if sep else "")
    badge = "" if final else '<div class="conf">Draft · not yet published</div>'
    who = meta.get("audience", "")
    prep = f'<div class="prep">Prepared for {H.escape(company)}</div>' if company else ""
    logo = f'<img class="logo" src="{logo_uri()}" alt="Auctus Systems &amp; Ops">' if logo_uri() else ""
    return (f'<div class="coverpage"><div>{badge}{logo}<div class="top">{H.escape(meta.get("kicker") or "Auctus Systems & Ops · Free playbook")}</div></div>'
            f'<div><div class="big">{inline(big)}</div><div class="sub">{inline(sub)}</div>'
            f'{"<div class=who>For " + inline(who) + "</div>" if who else ""}{prep}</div>'
            f'<div class="mark"><b>Auctus Systems &amp; Ops</b><br>auctussystemsops.com</div></div>')


def toc_html(body_html: str) -> str:
    items = [re.sub(r"^\s*\d+\.\s*", "", re.sub(r"<[^>]+>", "", h)) for h in re.findall(r"<h2>(.*?)</h2>", body_html)]
    items = [i for i in items if i.strip().lower() not in ("sources", "contents")]
    if len(items) < 4:
        return ""
    return '<div class="toc"><h2>Contents</h2><ol>%s</ol></div>' % "".join(f"<li>{H.escape(H.unescape(i))}</li>" for i in items)


def back_html(slug: str, meta: dict | None = None) -> str:
    url = BOOKING.format(slug=slug or "core")
    logo = f'<img class="logo" src="{logo_uri()}" alt="Auctus Systems &amp; Ops">' if logo_uri() else ""
    pre = ((meta or {}).get("precall") or "").strip().rstrip(".")
    before = (f"Before it, send us {inline(pre)}; we read it before we talk. " if pre else
              "Before it, we read your public reviews and sort them into the four leaks. ")
    return (f'<div class="backpage">{logo}<div class="big">Want a second set of eyes on your numbers?</div>'
            f"<p>Book the free 20-minute call. {before}Bring your scorecard and the worksheet, even half filled in. "
            "We'll tell you which leak to fix first, and whether it's a job for your own team.</p>"
            f'<a class="btn" href="{url}">Book the free 20-minute call</a>'
            f'<p class="small">{url}</p><p class="small">Auctus Systems &amp; Ops · auctussystemsops.com</p></div>')


def to_html(md: str, title: str, final: bool, meta: dict | None = None, company: str = "") -> str:
    meta = meta or {}
    md = re.sub(r"(?m)^\*\*Prepared for .+?\.\*\*\s*$", "", md)          # shown on the cover instead
    body = md_html(md)
    # The cover shows the title, so the document's h1 never prints again, even when a line sits above it (law-firms).
    m = re.search(r"<h1>(.*?)</h1>\s*", body)
    if m and "<h2>" in body[:m.start()]:
        m = None
    h1 = H.unescape(re.sub(r"<[^>]+>", "", m.group(1))) if m else title
    if m:
        body = body[:m.start()] + body[m.end():]
    # Sources read as endnotes: smaller type from the Sources heading to the next h2 (or the end).
    body = re.sub(r"(<h2>[^<]*Sources[^<]*</h2>)(.*?)(?=<h2>|\Z)", r'\1<div class="endnotes">\2</div>', body, flags=re.S)
    page = cover_html(meta, h1, final, company) + toc_html(body) + body + back_html(meta.get("slug", ""), meta)
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{H.escape(title)}</title>"
            f"<style>{CSS}</style></head><body>{page}</body></html>")


def edge() -> str:
    for p in (os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
              os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe")):
        if os.path.exists(p):
            return p
    raise SystemExit("Microsoft Edge not found: needed to print the PDF")


def _norm(s: str) -> str:
    s = H.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def number_breaks(html: str) -> tuple[str, dict[int, str]]:
    """Give every writer's page break an id, and note the first text that follows it (to find it in the PDF)."""
    n = [0]

    def tag(_m):
        n[0] += 1
        return f'<div class="pb" data-pb="{n[0]}"></div>'

    html = re.sub(r'<div class="pb"></div>', tag, html)
    after = {}
    for m in re.finditer(r'<div class="pb" data-pb="(\d+)"></div>\s*<(h[1-4]|p|div)[^>]*>(.*?)</\2>', html, re.S):
        after[int(m.group(1))] = _norm(m.group(3))
    return html, after


def underfilled_breaks(pdf: Path, after: dict[int, str], dropped: set[int]) -> tuple[set[int], list[float]]:
    """Breaks that end a page filled under FILL_MIN. Fill = how far down the content area the last line reaches; the
    footer sits in the bottom margin and doesn't count. Cover (first) and back page (last) are never judged."""
    import pymupdf
    doc = pymupdf.open(pdf)
    fills, firsts = [], []
    for pg in doc:
        h = pg.rect.height
        top, bot = 0.75 * 72, h - BOTTOM_MARGIN_IN * 72
        lines = [(ln["bbox"][1], ln["bbox"][3], "".join(s["text"] for s in ln["spans"]))
                 for b in pg.get_text("dict")["blocks"] for ln in b.get("lines", [])
                 if "".join(s["text"] for s in ln["spans"]).strip() and ln["bbox"][1] < bot - 1]
        lines.sort()
        fills.append(max((ln[1] for ln in lines), default=top) - top)
        fills[-1] = fills[-1] / (bot - top)
        firsts.append(_norm(lines[0][2]) if lines else "")
    doc.close()
    drop = set()
    for k in range(1, len(fills) - 2):
        if fills[k] >= FILL_MIN or not firsts[k + 1]:
            continue
        head = firsts[k + 1][:30]
        for bid, text in after.items():
            if bid not in dropped and text and (text.startswith(head) or head.startswith(text[:30])):
                drop.add(bid)
                break
    return drop, fills


def render(md: str, name: str, final: bool, meta: dict | None = None, company: str = "") -> Path:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    title = re.search(r"(?m)^# (.+)$", md).group(1) if re.search(r"(?m)^# (.+)$", md) else name
    tmp = Path(tempfile.mkdtemp(prefix="playbook-"))
    page = tmp / "playbook.html"
    html, after = number_breaks(to_html(md, title, final, meta, company))
    pdf = OUTDIR / (re.sub(r'[<>:"/\\|?*]+', "-", name) + ("" if final else " (draft)") + ".pdf")
    try:
        import pymupdf  # noqa: F401  (soft breaks need it; without it every writer's break is kept)
        passes = 6
    except ImportError:
        print("  pymupdf missing: page breaks kept as written")
        passes = 1
    def tight(step: int) -> str:   # endnote type, one notch per step; used only to pull a short tail back
        return ("" if not step else "<style>.endnotes p, .endnotes li { font-size: %.1fpt; line-height: %.2f; "
                "margin-top: 2px; margin-bottom: 2px; }</style>" % (8.4 - 0.3 * step, 1.4 - 0.05 * step))

    def print_pdf(dropped: set[int], step: int) -> None:
        out = re.sub(r'<div class="pb" data-pb="(\d+)"></div>',
                     lambda m: "" if int(m.group(1)) in dropped else m.group(0), html)
        page.write_text(out.replace("</head>", tight(step) + "</head>", 1), encoding="utf-8")
        if pdf.exists():
            pdf.unlink()
        subprocess.run([edge(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=10000",
                        f"--user-data-dir={tmp / 'edge'}", f"--print-to-pdf={pdf}", page.as_uri()],
                       capture_output=True, timeout=300)
        if not pdf.exists() or pdf.stat().st_size < 5000:
            raise SystemExit(f"PDF not written: {pdf}")

    dropped: set[int] = set()
    print_pdf(dropped, 0)
    if passes == 1:
        return pdf
    for _ in range(passes):                      # 1. soften breaks that leave a page under FILL_MIN
        new, fills = underfilled_breaks(pdf, after, dropped)
        if not new:
            break
        dropped |= new
        print_pdf(dropped, 0)
    step, base = 0, len(fills)                   # 2. a last body page under 25% (endnotes spilling): tighten notes
    while len(fills) > 3 and fills[-2] < 0.25 and step < 3:
        step += 1
        print_pdf(dropped, step)
        fills = underfilled_breaks(pdf, after, dropped)[1]
        if len(fills) < base:
            break
    if step and len(fills) >= base:              # tightening didn't remove the page: keep the normal notes
        step = 0
        print_pdf(dropped, 0)
        fills = underfilled_breaks(pdf, after, dropped)[1]
    low = [f"p{k + 1} {f:.0%}" for k, f in enumerate(fills[1:-1], start=1) if f < FILL_MIN]
    print(f"  {len(fills)} pages; {len(dropped)} of {len(after)} page breaks softened"
          + (f"; endnotes tightened {step} step(s)" if step else "")
          + (f"; pages under {FILL_MIN:.0%}: {', '.join(low)}" if low else ""))
    return pdf


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--edition", help="an industry edition slug (editions/<slug>.md)")
    ap.add_argument("--sector", help="old name for --edition")
    ap.add_argument("--lead", help="deals.json id or company name (substring), or a bmw CSV company")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--md", action="store_true", help="also write the assembled markdown next to the PDF")
    a = ap.parse_args()
    core = {"slug": "core", "kicker": "Auctus Systems & Ops · Free playbook · Generalist edition",
            "audience": "CEOs, COOs and operating partners of US middle-market companies ($10M to $1B), "
                        "multi-location service operators first"}

    def ed_name(e: dict) -> str:
        return re.sub(r"\s+", " ", (e.get("title") or f"The Four Leaks {e.get('title_suffix') or e['slug']}")).strip()

    jobs = []                                   # (meta, edition-or-None, company, diagnosis, file name)
    if a.all:
        jobs.append((core, None, "", "", "The Four Leaks at Scale"))
        for e in editions():
            jobs.append((e, e, "", "", ed_name(e)))
    elif a.lead:
        lead = find_lead(a.lead)
        if not lead:
            raise SystemExit(f"no lead matching {a.lead!r} in deals.json or bmw CSVs")
        e = match_sector(lead)
        e = e if e and e.get("edition") else None
        diag = lead_diagnosis(lead["company"])
        print(f"lead: {lead['company']} -> edition: {e['slug'] if e else 'generalist (at scale)'}"
              f"{' + its own review diagnosis' if diag else ''}")
        jobs.append((e or core, e, lead["company"], diag, f"The Four Leaks - prepared for {lead['company']}"))
    elif a.edition or a.sector:
        e = read_edition(a.edition or a.sector)
        jobs.append((e, e, "", "", ed_name(e)))
    else:
        jobs.append((core, None, "", "", "The Four Leaks at Scale"))
    for meta, e, company, diag, name in jobs:
        md = assemble_edition(e, company, diag) if e else assemble(None, company, diag)
        left = re.findall(r"<!-- sector:\w+ -->", md)
        if left:
            raise SystemExit(f"unfilled markers: {left}")
        pdf = render(md, name, a.final, meta, company)
        if a.md:
            pdf.with_suffix(".md").write_text(md, encoding="utf-8")
        print("pdf:", pdf)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
