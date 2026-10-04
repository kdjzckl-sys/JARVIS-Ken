"""Render a firm's compiled facts.json to DOSSIER.html + DOSSIER.pdf (headless Edge/Chrome).

    py pdf.py ubs            # build learn.py output first
    py pdf.py ubs --open     # and open the PDF

Class C: no model, no network. Reads facts.json + firm.json only.
"""
import argparse
import html
import json
import os
import subprocess
import sys
import tempfile

import learn

BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]

CSS = """
@page { size: Letter; margin: 16mm 15mm; }
* { box-sizing: border-box; }
body { font: 10.2pt/1.45 "Segoe UI", Arial, sans-serif; color: #1a1f2b; margin: 0; }
header { border-bottom: 3px solid #e60000; padding-bottom: 8px; margin-bottom: 14px; }
h1 { font-size: 22pt; margin: 0; letter-spacing: -0.3px; }
.sub { color: #5b6475; font-size: 9pt; margin-top: 3px; }
h2 { font-size: 12.5pt; margin: 18px 0 6px; padding-bottom: 3px; border-bottom: 1px solid #d6dae2;
     break-after: avoid; color: #0b1f3a; }
.thesis { background: #f4f6fa; border-left: 4px solid #0b1f3a; padding: 10px 12px; margin: 8px 0 4px; }
.thesis p { margin: 0 0 6px; } .thesis p:last-child { margin: 0; }
ul { margin: 0; padding-left: 16px; }
li { margin: 0 0 5px; break-inside: avoid; }
.val { font-weight: 700; color: #0b1f3a; white-space: nowrap; }
.tag { font-size: 7.5pt; font-weight: 700; padding: 0 4px; border-radius: 3px; margin-left: 3px; }
.verify { background: #fff1d6; color: #8a5300; }
.low { background: #eceef2; color: #5b6475; }
.src { color: #6b7385; font-size: 8.2pt; }
.src a { color: #2b5bb8; text-decoration: none; }
.use { color: #34495e; font-size: 9pt; margin-top: 1px; }
.use b { color: #e60000; font-weight: 600; }
.stats { display: flex; gap: 8px; margin: 10px 0 0; }
.stat { flex: 1; border: 1px solid #d6dae2; border-radius: 4px; padding: 6px 8px; }
.stat .n { font-size: 15pt; font-weight: 700; color: #0b1f3a; } .stat .l { font-size: 8pt; color: #5b6475; }
.net li { font-size: 9.2pt; }
.why { color: #6b7385; font-size: 8.2pt; }
"""


def e(s):
    return html.escape(str(s or ""))


def fmt_val(r):
    v = r.get("value")
    if v is None:
        return ""
    return ' <span class="val">%s %s%s</span>' % (
        e(v), e(r.get("unit") or ""), (" " + e(r["period"])) if r.get("period") else "")


def render(firm, facts):
    m, net, rows = facts["meta"], facts["network"], facts["facts"]
    out = ["<!doctype html><html><head><meta charset='utf-8'><title>%s</title><style>%s</style></head><body>"
           % (e(firm["name"]), CSS)]
    out.append("<header><h1>%s</h1><div class='sub'>Firm intel for S&amp;T recruiting · built %s from %d cited"
               " rows · <b>VERIFY</b> = volatile fact older than %d days; re-pull the week of an interview</div>"
               % (e(firm["name"]), e(m["built"]), m["rows"], firm.get("stale_days", 120)))
    first_party = sum(1 for r in rows if r.get("source_type") in ("first-party", "regulator"))
    sq = sum(1 for r in rows if r.get("category") == "smart-question")
    out.append("<div class='stats'>" + "".join(
        "<div class='stat'><div class='n'>%s</div><div class='l'>%s</div></div>" % (n, l) for n, l in [
            (m["rows"], "cited facts"), (first_party, "first-party / regulator"),
            (m["stale"], "to verify"), (sq, "smart questions"),
            (len(net["crm_current"]) + len([x for x in net["linkedin"] if "name" in x]), "direct contacts")])
        + "</div></header>")
    if firm.get("thesis"):
        paras = [p.strip() for p in firm["thesis"].split("\n\n") if p.strip()]
        out.append("<h2>The read</h2><div class='thesis'>%s</div>" % "".join("<p>%s</p>" % e(p) for p in paras))

    out.append("<h2>Your way in</h2><ul class='net'>")
    if not net["crm_current"]:
        out.append("<li>No CRM contact is currently at the firm.</li>")
    for c in net["crm_current"]:
        out.append("<li><b>%s</b>: %s (%s)</li>" % (e(c["slug"]), e(c["role"]), e(c["status"])))
    for c in net["linkedin"]:
        if "name" in c:
            out.append("<li><b>%s</b> (LinkedIn): %s, %s. %s%s</li>" % (
                e(c["name"]), e(c["company"]), e(c["position"]), e(c["state"]),
                " · markets seat" if c["markets"] else ""))
    for c in net["crm_alumni"]:
        out.append("<li><b>%s</b> (CRM, mentions firm): %s (%s)<div class='why'>“…%s…”</div></li>"
                   % (e(c["slug"]), e(c["role"]), e(c["status"]), e(c.get("why", ""))))
    out.append("</ul>")

    by = {}
    for r in rows:
        by.setdefault(r.get("category", "other"), []).append(r)
    names = dict(learn.SECTIONS)
    for cat in [k for k, _ in learn.SECTIONS] + sorted(k for k in by if k not in names):
        if cat not in by:
            continue
        out.append("<h2>%s</h2><ul>" % e(names.get(cat, cat.title())))
        for r in by[cat]:
            tags = ""
            if r.get("stale"):
                tags += "<span class='tag verify'>VERIFY</span>"
            if r.get("confidence") == "low":
                tags += "<span class='tag low'>LOW CONF</span>"
            use = ("<div class='use'><b>Use →</b> %s</div>" % e(r["interview_use"])) if r.get("interview_use") else ""
            out.append("<li>%s%s%s <span class='src'>(<a href='%s'>%s</a>, %s)</span>%s</li>" % (
                e(r["claim"]), fmt_val(r), tags, e(r["source_url"]), e(r.get("source_type") or "source"),
                e(r.get("as_of") or "undated"), use))
        out.append("</ul>")
    out.append("</body></html>")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("firm")
    ap.add_argument("--open", action="store_true")
    a = ap.parse_args()
    d = os.path.join(learn.HERE, "firms", a.firm)
    with open(os.path.join(d, "firm.json"), encoding="utf-8") as f:
        firm = json.load(f)
    with open(os.path.join(d, "facts.json"), encoding="utf-8") as f:
        facts = json.load(f)
    hp, pp = os.path.join(d, "DOSSIER.html"), os.path.join(d, "DOSSIER.pdf")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(render(firm, facts))
    exe = next((b for b in BROWSERS if os.path.exists(b)), None)
    if not exe:
        print("no Edge/Chrome found; wrote %s only" % hp)
        return 1
    # A throwaway profile: without it headless attaches to Kenneth's running browser and hangs.
    prof = tempfile.mkdtemp(prefix="firmintel-pdf-")
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--user-data-dir=" + prof, "--no-first-run", "--no-default-browser-check",
                    "--print-to-pdf=" + pp, "file:///" + hp.replace("\\", "/")],
                   check=True, timeout=120, capture_output=True)
    print("wrote %s (%d KB)" % (pp, os.path.getsize(pp) // 1024))
    if a.open:
        os.startfile(pp)
    return 0


if __name__ == "__main__":
    sys.exit(main())
