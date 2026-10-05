"""Render a berkshire brief (markdown + frontmatter) to a due-diligence PDF via headless Edge.

    python render_pdf.py <brief.md> <TICKER> [--date YYYY-MM-DD] [--open]

Writes areas/personal/berkshire/reports/<TICKER>-due-diligence-<date>.pdf.
Class C: no model, no network, no third-party packages.
"""
import argparse
import datetime
import html
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(HERE, "reports")
BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]

CSS = """
@page { size: Letter; margin: 15mm 14mm; }
* { box-sizing: border-box; }
body { font: 9.6pt/1.45 "Segoe UI", Arial, sans-serif; color: #1a1f2b; margin: 0; }
header { border-bottom: 3px solid #0b1f3a; padding-bottom: 8px; margin-bottom: 12px; }
header .kicker { font-size: 8pt; letter-spacing: 1.2px; text-transform: uppercase; color: #8a6d1f; font-weight: 700; }
h1 { font-size: 20pt; margin: 2px 0 0; letter-spacing: -0.3px; color: #0b1f3a; }
.sub { color: #5b6475; font-size: 8.5pt; margin-top: 4px; }
.top { background: #f4f6fa; border-left: 4px solid #0b1f3a; padding: 9px 12px; margin: 10px 0 14px; }
.top b { color: #0b1f3a; }
h2 { font-size: 12.5pt; margin: 18px 0 6px; padding-bottom: 3px; border-bottom: 1px solid #d6dae2;
     break-after: avoid; color: #0b1f3a; }
h3 { font-size: 10.8pt; margin: 13px 0 4px; color: #23395d; break-after: avoid; }
h4 { font-size: 9.8pt; margin: 10px 0 3px; color: #23395d; break-after: avoid; }
p { margin: 0 0 7px; }
ul, ol { margin: 0 0 7px; padding-left: 18px; }
li { margin: 0 0 3px; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px; font-size: 8.4pt; break-inside: auto; }
tr { break-inside: avoid; }
th { background: #0b1f3a; color: #fff; text-align: left; padding: 4px 6px; font-weight: 600; }
td { border-bottom: 1px solid #e3e6ec; padding: 3px 6px; vertical-align: top; }
tr:nth-child(even) td { background: #f8f9fb; }
code { font-family: Consolas, monospace; font-size: 8.4pt; background: #eef0f4; padding: 0 3px; border-radius: 2px; }
pre { background: #eef0f4; padding: 8px; font-size: 8pt; white-space: pre-wrap; border-radius: 3px; }
pre code { background: none; padding: 0; }
blockquote { margin: 6px 0; padding: 4px 10px; border-left: 3px solid #c9a227; color: #3b4352; background: #fbf8ef; }
hr { border: 0; border-top: 1px solid #d6dae2; margin: 12px 0; }
a { color: #1f4e8c; text-decoration: none; word-break: break-word; }
footer { margin-top: 18px; font-size: 7.5pt; color: #8a91a0; border-top: 1px solid #d6dae2; padding-top: 5px; }
"""


def split_frontmatter(text):
    text = text.lstrip("\ufeff")
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            fm_raw = text[3:end].strip("\n")
            body = text[end + 4:].lstrip("\n")
            fm = {}
            for line in fm_raw.splitlines():
                m = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", line)
                if m:
                    fm[m.group(1)] = m.group(2).strip().strip('"')
            return fm, body
    return {}, text


def inline(s):
    codes = []

    def keep(m):
        codes.append("<code>" + html.escape(m.group(1)) + "</code>")
        return "\x00%d\x00" % (len(codes) - 1)

    s = re.sub(r"`([^`]+)`", keep, s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"(?<![\"'>=])(https?://[^\s<)]+)", r'<a href="\1">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], s)
    return s


def is_table_sep(line):
    return bool(re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", line))


def cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def md_to_html(body):
    lines = body.splitlines()
    out, i, n = [], 0, len(lines)
    para = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            flush(); i += 1; continue
        if s.startswith("```"):
            flush(); i += 1; buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
            i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush()
            lvl = min(len(m.group(1)) + (0 if len(m.group(1)) > 1 else 1), 4)
            out.append("<h%d>%s</h%d>" % (lvl, inline(m.group(2)), lvl)); i += 1; continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
            flush(); out.append("<hr>"); i += 1; continue
        if "|" in s and i + 1 < n and is_table_sep(lines[i + 1]):
            flush()
            head = cells(s); i += 2
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(cells(lines[i])); i += 1
            t = ["<table><thead><tr>"] + ["<th>%s</th>" % inline(c) for c in head] + ["</tr></thead><tbody>"]
            for r in rows:
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t)); continue
        if s.startswith(">"):
            flush(); buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            out.append("<blockquote>" + inline(" ".join(buf)) + "</blockquote>"); continue
        if re.match(r"^([-*+]|\d+[.)])\s+", s):
            flush()
            ordered = bool(re.match(r"^\d+[.)]", s))
            tag = "ol" if ordered else "ul"
            items = []
            while i < n:
                cur = lines[i]
                cs = cur.strip()
                mm = re.match(r"^([-*+]|\d+[.)])\s+(.*)$", cs)
                if mm and (len(cur) - len(cur.lstrip())) < 4:
                    items.append(mm.group(2)); i += 1
                elif cs and items and (cur.startswith("  ") or re.match(r"^([-*+]|\d+[.)])\s+", cs)):
                    sub = re.sub(r"^([-*+]|\d+[.)])\s+", "", cs)
                    items[-1] += ("<br>&nbsp;&nbsp;• " if re.match(r"^([-*+]|\d+[.)])\s+", cs) else " ") + sub
                    i += 1
                else:
                    break
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % inline(it).replace("&lt;br&gt;&amp;nbsp;&amp;nbsp;• ", "<br>&nbsp;&nbsp;• ") for it in items), tag))
            continue
        para.append(s); i += 1
    flush()
    return "\n".join(out)


def build(md_path, ticker, date):
    with open(md_path, encoding="utf-8") as f:
        fm, body = split_frontmatter(f.read())
    title_m = re.search(r"^#\s+(.+)$", body, re.M)
    title = title_m.group(1).strip() if title_m else ticker
    if title_m:
        body = body[:title_m.start()] + body[title_m.end():]
    top = fm.get("top_find", "")
    conv = fm.get("top_conviction", "")
    rounds = fm.get("rounds", "")
    sub = " · ".join(x for x in [
        "Berkshire due diligence", ticker, date,
        ("conviction: " + conv) if conv else "", ("rounds: " + rounds) if rounds else ""] if x)
    doc = ["<!doctype html><html><head><meta charset='utf-8'><title>%s due diligence</title><style>%s</style></head><body>"
           % (html.escape(ticker), CSS),
           "<header><div class='kicker'>%s · due diligence</div><h1>%s</h1><div class='sub'>%s</div></header>"
           % (html.escape(ticker), inline(title), html.escape(sub))]
    if top:
        doc.append("<div class='top'><b>Top find.</b> %s</div>" % inline(top))
    doc.append(md_to_html(body))
    doc.append("<footer>Source brief: %s · Rendered %s · Not investment advice; Kenneth decides every position.</footer>"
               % (html.escape(os.path.relpath(md_path, os.path.join(HERE, "..", "..", ".."))), date))
    doc.append("</body></html>")
    return "".join(doc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("brief")
    ap.add_argument("ticker")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--open", action="store_true")
    a = ap.parse_args()
    browser = next((b for b in BROWSERS if os.path.exists(b)), None)
    if not browser:
        sys.exit("no Edge/Chrome found")
    os.makedirs(REPORTS, exist_ok=True)
    ticker = a.ticker.upper()
    pdf = os.path.join(REPORTS, "%s-due-diligence-%s.pdf" % (ticker, a.date))
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as t:
        t.write(build(a.brief, ticker, a.date))
        tmp = t.name
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--user-data-dir=" + prof, "--print-to-pdf=" + pdf, "file:///" + tmp.replace("\\", "/")],
                       check=True, capture_output=True, timeout=120)
    os.unlink(tmp)
    print(pdf, os.path.getsize(pdf))
    if a.open:
        os.startfile(pdf)


if __name__ == "__main__":
    main()
