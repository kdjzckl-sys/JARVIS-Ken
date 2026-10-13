"""Minimal markdown -> printable HTML for the scripts PDF. No deps."""
import html
import re
import pathlib

root = pathlib.Path("C:/Users/lionelke/Downloads/JARVIS")
work = root / "runtime/overnight/2026-10-12/work-reels-scripts"


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def convert(md):
    out = []
    lines = md.splitlines()
    i = 0
    in_ul = False

    def close_ul():
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            close_ul()
            head = [c.strip() for c in ln.strip().strip("|").split("|")]
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            t = ["<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"]
            for r in rows:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", ln)
        if m:
            close_ul()
            lvl = len(m.group(1))
            txt = m.group(2)
            cls = ' class="script"' if lvl == 2 and re.match(r"[AE]\d+\.", txt) else ""
            out.append(f"<h{lvl}{cls}>{inline(txt)}</h{lvl}>")
        elif re.match(r"^\s*-\s+", ln):
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append("<li>" + inline(re.sub(r"^\s*-\s+", "", ln)) + "</li>")
        elif ln.strip() == "---":
            close_ul()
        elif ln.strip() == "":
            close_ul()
        else:
            close_ul()
            out.append(f"<p>{inline(ln)}</p>")
        i += 1
    close_ul()
    return "\n".join(out)


css = """
@page { size: Letter; margin: 0.7in 0.75in; }
body { font: 10.5pt/1.45 'Segoe UI', Arial, sans-serif; color: #111; }
h1 { font-size: 20pt; margin: 0 0 6pt; }
h2 { font-size: 14pt; margin: 16pt 0 6pt; border-bottom: 1.5pt solid #444; padding-bottom: 2pt; }
h2.script { break-before: page; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt; }
p { margin: 4pt 0; }
ul { margin: 4pt 0 4pt 16pt; padding: 0; }
li { margin: 2pt 0; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0; font-size: 9pt; break-inside: avoid; }
th, td { border: 0.75pt solid #999; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #eee; }
code { font: 9pt Consolas, monospace; background: #f1f1f1; padding: 0 2pt; }
.part { break-before: page; }
.cover { margin-bottom: 14pt; }
.cover p { font-size: 11pt; }
"""

parts = []
cover = """<div class="cover"><h1>Scripts: Auctus (10) and Alt. Ego (10)</h1>
<p>Overnight 2026-10-12 to 10-13. Drafts only: Kenneth records, posts, dials and sends every one by hand. Part 1 is Auctus (calls are booked Friday and Saturday). Part 2 is Alt. Ego (take the free read, link in bio).</p></div>"""
parts.append(cover)
for label, path in [("Part 1", "os/auctus/content/2026-10-12-marketing-scripts.md"), ("Part 2", "os/altego/content/2026-10-12-reel-scripts.md")]:
    md = (root / path).read_text(encoding="utf-8")
    body = convert(md)
    parts.append(f'<div class="part"><p><em>{label}</em></p>{body}</div>' if label == "Part 2" else f'<div><p><em>{label}</em></p>{body}</div>')

doc = f'<!doctype html><html><head><meta charset="utf-8"><title>Scripts</title><style>{css}</style></head><body>{"".join(parts)}</body></html>'
(work / "scripts-print.html").write_text(doc, encoding="utf-8")
print(len(doc))
