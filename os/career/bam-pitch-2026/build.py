"""Render the BAM 2026 sector screen (data_*.py) to HTML, then PDF via headless Chrome."""
import html, importlib, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
MODULES = ["data_energy", "data_industrials", "data_retail", "data_healthcare"]
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
e = html.escape

TOP = [
 ("1", "KBR", "Industrials", "Long", "One ~6.6x multiple on a tech licensor + gov-services co.; SOTP ~$63 vs $34.83; spin 1/4/27."),
 ("2", "UHAL.B", "Retail / Comm.", "Long", "Storage alone ≈ market cap; >$500M capex cut → FCF inflection; ~0 analysts."),
 ("3", "TFX", "Healthcare", "Long", "Screen consensus 2027 EPS looks stale post-divestiture; integration miss is temporary; bid floor."),
 ("4", "ARLP", "Energy", "Long", "10% yield prices 6–7 yrs of life vs priced contracts to 2031; EIA-923 rebuilds the book."),
 ("5", "CHE", "Healthcare", "Short", "VITAS Cap accrual collapse vs dementia-admission practices; CMS PUF makes it testable."),
 ("6", "TDW", "Energy", "Long", "Street implies ~+$1.7k/day organic vs mgmt +$3–4k/day → +$1–2 2027 EPS."),
]

def card(i, r):
    side_cls = "short" if r["side"].lower().startswith("short") else "long"
    f = lambda k, lbl: f'<div class="f"><span>{lbl}</span><p>{e(r[k])}</p></div>'
    return f'''<section class="card">
  <header><div class="rk">{i}</div><div class="id"><b>{e(r["t"])}</b> <i>{e(r["n"])}</i></div>
  <div class="tags"><em class="{side_cls}">{e(r["side"])}</em><em>{e(r["px"])}</em><em>Cap {e(r["cap"])}</em><em>{e(r["cov"])} analysts</em></div></header>
  <p class="biz">{e(r["biz"])}</p>
  <div class="grid">{f("cons","Consensus")}{f("var","Variant view")}{f("cat","Catalysts")}{f("risk","Key risks")}{f("kill","Kill condition")}{f("data","Primary / alt-data check")}</div>
</section>'''

def sector(m):
    rows = "".join(f'<tr><td>{i}</td><td><b>{e(r["t"])}</b></td><td>{e(r["n"])}</td><td class="{"short" if r["side"].lower().startswith("short") else "long"}">{e(r["side"])}</td><td>{e(r["cap"])}</td><td>{e(r["cov"])}</td></tr>'
                   for i, r in enumerate(m.ROWS, 1))
    cards = "".join(card(i, r) for i, r in enumerate(m.ROWS, 1))
    return f'''<div class="sector"><h2>{e(m.SECTOR)}</h2>
<table class="sum"><tr><th>#</th><th>Ticker</th><th>Company</th><th>Side</th><th>Mkt cap</th><th>Analysts</th></tr>{rows}</table>
<div class="pick"><span>Sector pick</span> {e(m.PICK)}</div>{cards}</div>'''

CSS = """
@page{size:Letter;margin:.5in .55in}
*{box-sizing:border-box}body{font:9.2pt/1.38 'Segoe UI',Arial,sans-serif;color:#1b1f24;margin:0;background:#fff}
h1{font-size:22pt;margin:0 0 4px;letter-spacing:-.3px}h2{font-size:15pt;margin:0 0 8px;padding-bottom:4px;border-bottom:2.5px solid #0f3d5e;color:#0f3d5e}
.sub{color:#5a6570;font-size:10pt;margin-bottom:14px}.box{border:1px solid #d5dbe1;border-radius:6px;padding:10px 12px;margin:10px 0;background:#f6f8fa}
.box h3{margin:0 0 6px;font-size:10.5pt;color:#0f3d5e}.box ul{margin:0;padding-left:16px}
table{width:100%;border-collapse:collapse;font-size:8.8pt}th,td{text-align:left;padding:4px 6px;border-bottom:1px solid #e1e5e9;vertical-align:top}
th{background:#0f3d5e;color:#fff;font-weight:600}
.long{color:#1a7f37;font-weight:600}.short{color:#c0392b;font-weight:600}
.sector{break-before:page}.pick{margin:8px 0 10px;padding:7px 10px;border-left:3px solid #c9a227;background:#fbf7e9;font-size:8.8pt}
.pick span{font-weight:700;color:#8a6d0b;margin-right:4px}
.card{border:1px solid #d5dbe1;border-radius:6px;padding:8px 10px;margin:0 0 8px;break-inside:avoid}
.card header{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.rk{background:#0f3d5e;color:#fff;border-radius:50%;width:20px;height:20px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:8.5pt}
.id b{font-size:11pt}.id i{color:#5a6570;font-style:normal}.tags{margin-left:auto;display:flex;gap:4px}
.tags em{font-style:normal;font-size:7.8pt;padding:1px 6px;border-radius:9px;background:#eef1f4}.tags em.long{background:#e3f4e8}.tags em.short{background:#fbe5e2}
.biz{margin:4px 0 6px;color:#39424b}.grid{display:grid;grid-template-columns:1fr 1fr;gap:4px 12px}
.f span{font-size:7.4pt;text-transform:uppercase;letter-spacing:.5px;color:#0f3d5e;font-weight:700}.f p{margin:0}
.foot{font-size:7.8pt;color:#6b7580;margin-top:12px}
"""

def main():
    mods = [importlib.import_module(n) for n in MODULES]
    top = "".join(f'<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td class="{"short" if d=="Short" else "long"}">{d}</td><td>{e(t)}</td></tr>' for a,b,c,d,t in TOP)
    body = f'''<h1>BAM Fall 2026 Stock Pitch: Idea Screen</h1>
<div class="sub">Energy · Industrials · Retail/Commercial · Healthcare — 10 under-followed US names per sector · prepared 2026-09-29</div>
<div class="box"><h3>Competition criteria (from the BAM prompt)</h3><ul>
<li>US stock, market cap ≥ $3B; single best idea with the highest expected return over 12 months.</li>
<li>Judged on: variant/independent view · depth and uniqueness of research · risk/reward · clarity · <b>modeling implications vs Wall Street consensus</b> · "teach us something we don't know."</li>
<li>Deliverables: team name · 1–2 slide process · ≤15-slide thesis · 10-min video · compliance certs. <b>Due Fri Oct 16, 12pm ET.</b> Top 5 notified Oct 30; NYC finals Nov 11–12.</li></ul></div>
<div class="box"><h3>Screen method</h3>"Unknown" = under-followed (low sell-side coverage), $3–15B sweet spot, not crowded at multi-managers. Each idea must reduce to one model line where the team differs from consensus, with a dated catalyst in the window and a free primary-data source a student team can actually run. Excluded: sub-$3B names, pending acquisitions, binary biotech, crowded AI-infrastructure/GLP-1 trades.</div>
<h2 style="margin-top:14px">Cross-sector shortlist</h2>
<table><tr><th>#</th><th>Ticker</th><th>Sector</th><th>Side</th><th>Why</th></tr>{top}</table>
<div class="box"><h3>Read before relying on any number</h3>Prices, market caps and analyst counts: stockanalysis.com intraday 2026-09-29; aggregator analyst counts understate true coverage, so treat them as a floor. Valuation multiples and several consensus figures are estimates, and items marked "unverified" in the research were not confirmed. Pull every figure from the 10-K/10-Q/8-K and Bloomberg/FactSet before it goes on a slide. Names near the $3B floor (ARLP, ABG, BSM) must be re-checked on submission day.</div>
{"".join(sector(m) for m in mods)}
<p class="foot">Research screen only, not investment advice. Sources: company SEC filings, earnings releases/call transcripts, stockanalysis.com, and trade press as cited in the underlying research notes (screen-2026-09-29.md).</p>'''
    doc = f'<!doctype html><html><head><meta charset="utf-8"><title>BAM Pitch Screen</title><style>{CSS}</style></head><body>{body}</body></html>'
    out_html = HERE / "BAM-2026-idea-screen.html"
    out_pdf = HERE / "BAM-2026-idea-screen.pdf"
    out_html.write_text(doc, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out_pdf}", out_html.as_uri()], check=True, timeout=120)
    print(out_pdf, out_pdf.stat().st_size)

if __name__ == "__main__":
    main()
