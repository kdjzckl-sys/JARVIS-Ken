"""Assemble and render the Four Leaks playbook: core + a sector edition (+ one lead's own diagnosis) -> PDF.

  py -3 os/auctus/playbook/render.py                          generic edition
  py -3 os/auctus/playbook/render.py --sector real-estate     one sector edition
  py -3 os/auctus/playbook/render.py --all                    generic + every sector edition
  py -3 os/auctus/playbook/render.py --lead "Acme Realty"     the edition that matches that lead's sector, with
                                                              "Prepared for <company>" and, if reviewmine has read
                                                              that company, its own diagnosis as an extra page
  add --final to drop the DRAFT badge (only once Kenneth has approved the copy)

Core: 2026-11-17-playbook.md, with insertion markers <!-- sector:intro|leaks|data|example -->.
Editions: sectors/<slug>.md, frontmatter (name, title_suffix, match, icp) + "## intro/leaks/data/example".
Output: Downloads/Auctus Playbooks/*.pdf (Edge headless, Letter). Class C: no model, nothing sent.
The internal dropped-claims note and the frontmatter never reach the PDF.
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
OUTDIR = Path.home() / "Downloads" / "Auctus Playbooks"
MARKERS = ("intro", "leaks", "data", "example")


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
    return [read_sector(Path(p).stem) for p in sorted(glob.glob(str(SECTORS / "*.md")))]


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
PRECEDENCE = ["title-escrow", "property-management", "construction", "real-estate", "wealth-advisory",
              "professional-services-distribution"]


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
            i += 1; continue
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
            out.append("<table><thead><tr>%s</tr></thead><tbody>" % "".join("<th>%s</th>" % inline(c) for c in body[0]))
            for r in body[1:]:
                out.append("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r))
            out.append("</tbody></table>"); continue
        if st.startswith(">"):
            flush()
            q = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q.append(lines[i].strip().lstrip(">").strip()); i += 1
            out.append("<blockquote>%s</blockquote>" % inline(" ".join(q))); continue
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
"""


def to_html(md: str, title: str, final: bool) -> str:
    body = md_html(md)
    badge = "" if final else '<span class="conf">Draft · not yet published</span>'
    body = re.sub(r"^<h1>(.*?)</h1>", lambda m: f'<div class="cover">{badge}<div class="kicker">Auctus Systems &amp; Ops · '
                  f'Free playbook</div><h1>{m.group(1)}</h1></div>', body, count=1)
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{H.escape(title)}</title><style>{CSS}</style>"
            f"</head><body>{body}<div class='foot'>Auctus Systems &amp; Ops · auctussystemsops.com</div></body></html>")


def edge() -> str:
    for p in (os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
              os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe")):
        if os.path.exists(p):
            return p
    raise SystemExit("Microsoft Edge not found: needed to print the PDF")


def render(md: str, name: str, final: bool) -> Path:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    title = re.search(r"(?m)^# (.+)$", md).group(1) if re.search(r"(?m)^# (.+)$", md) else name
    tmp = Path(tempfile.mkdtemp(prefix="playbook-"))
    page = tmp / "playbook.html"
    page.write_text(to_html(md, title, final), encoding="utf-8")
    pdf = OUTDIR / (re.sub(r'[<>:"/\\|?*]+', "-", name) + ("" if final else " (draft)") + ".pdf")
    subprocess.run([edge(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={tmp / 'edge'}", f"--print-to-pdf={pdf}", page.as_uri()],
                   capture_output=True, timeout=120)
    if not pdf.exists() or pdf.stat().st_size < 5000:
        raise SystemExit(f"PDF not written: {pdf}")
    return pdf


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--sector")
    ap.add_argument("--lead", help="deals.json id or company name (substring), or a bmw CSV company")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--md", action="store_true", help="also write the assembled markdown next to the PDF")
    a = ap.parse_args()
    jobs = []
    if a.all:
        jobs.append((None, "", "", "The Four Leaks at Scale"))
        for s in sectors():
            jobs.append((s, "", "", f"The Four Leaks at Scale {s.get('title_suffix') or '- ' + s['slug']}"))
    elif a.lead:
        lead = find_lead(a.lead)
        if not lead:
            raise SystemExit(f"no lead matching {a.lead!r} in deals.json or bmw CSVs")
        s = match_sector(lead)
        diag = lead_diagnosis(lead["company"])
        print(f"lead: {lead['company']} -> edition: {s['slug'] if s else 'generic'}"
              f"{' + its own review diagnosis' if diag else ''}")
        jobs.append((s, lead["company"], diag, f"The Four Leaks - prepared for {lead['company']}"))
    else:
        s = read_sector(a.sector) if a.sector else None
        jobs.append((s, "", "", f"The Four Leaks at Scale {s.get('title_suffix') or '- ' + s['slug']}" if s else "The Four Leaks at Scale"))
    for s, company, diag, name in jobs:
        md = assemble(s, company, diag)
        left = re.findall(r"<!-- sector:\w+ -->", md)
        if left:
            raise SystemExit(f"unfilled markers: {left}")
        pdf = render(md, name, a.final)
        if a.md:
            pdf.with_suffix(".md").write_text(md, encoding="utf-8")
        print("pdf:", pdf)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
