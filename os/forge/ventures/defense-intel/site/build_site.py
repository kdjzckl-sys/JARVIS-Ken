"""Generate site/index.html from the tape's real data. Local file only, not published. py -I build_site.py"""
import json, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "prototype", "data")
J = lambda n: json.load(open(os.path.join(P, n + ".json"), encoding="utf-8"))
meta, tick, acts = J("meta"), J("tickers"), J("actions")
e = html.escape


def money(x):
    return "$%.1fB" % (x / 1e9) if x >= 1e9 else "$%.0fM" % (x / 1e6)


top = sorted([a for a in acts if a["action_date"] <= meta["as_of"]], key=lambda a: -a["amount"])[:5]
rows = "".join(
    '<a class=r href="%s"><span class=t>%s</span><span class=who>%s</span><span class=d>%s &middot; %s</span><span class=m>%s</span></a>'
    % (e(a["url"]), e(a["ticker"]), e(a["recipient"].title()), e(a["action_date"]), e(a["award_id"]), money(a["amount"]))
    for a in top)
m90 = meta["mapped_incl_parent"]["90"]
d90 = meta["dod_total_obligated"]["90"]
share = 100 * m90 / d90

page = """<!doctype html><html lang=en><head><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>MUSTER: who got paid</title>
<meta name=description content="Every DoD contract obligation, mapped to the public company it moves.">
<style>
:root{--g:#08090b;--p:#101214;--l:#1f2326;--ink:#ece8df;--dim:#8b8f8c;--f:#ff5a36;--st:#5d6a73;
--disp:'Barlow Condensed','Arial Narrow','Helvetica Neue',sans-serif;--mono:'IBM Plex Mono',ui-monospace,Consolas,monospace}
*{box-sizing:border-box}body{margin:0;background:var(--g);color:var(--ink);font:16px/1.6 'Inter',system-ui,-apple-system,'Segoe UI',sans-serif}
.w{max-width:960px;margin:0 auto;padding:0 16px}
nav{display:flex;justify-content:space-between;align-items:center;padding:18px 0;border-bottom:1px solid var(--l)}
.logo{font:700 24px var(--disp);letter-spacing:.24em}.logo i{color:var(--f);font-style:normal}
nav a{color:var(--dim);text-decoration:none;font-size:14px}
.hero{padding:72px 0 40px}h1{font:700 clamp(44px,9vw,92px)/.95 var(--disp);letter-spacing:.02em;margin:0 0 18px;text-transform:uppercase}
h1 em{color:var(--f);font-style:normal}.lede{font-size:19px;color:#cfcac0;max-width:640px;margin:0 0 26px}
.btn{display:inline-block;background:var(--f);color:#08090b;font-weight:700;padding:13px 20px;border-radius:8px;text-decoration:none;min-height:44px}
.btn.o{background:none;border:1px solid var(--st);color:var(--ink);margin-left:8px}
h2{font:700 14px var(--mono);letter-spacing:.18em;text-transform:uppercase;color:var(--f);margin:56px 0 14px}
.tape{border:1px solid var(--l);border-radius:8px;background:var(--p);overflow:hidden}
.r{display:grid;grid-template-columns:64px 1fr auto;gap:2px 12px;padding:12px 14px;border-bottom:1px solid var(--l);color:var(--ink);text-decoration:none}
.r:last-child{border-bottom:0}.r:hover{background:#15181b}.t{font:600 15px var(--mono)}.who{font-size:14px}
.d{grid-column:2;color:var(--dim);font:12px var(--mono)}.m{grid-row:1;grid-column:3;font:600 16px var(--mono)}
.cap{color:var(--dim);font-size:13px;margin-top:10px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}
.c{background:var(--p);border:1px solid var(--l);border-radius:8px;padding:18px}.c h3{margin:0 0 6px;font:700 20px var(--disp);letter-spacing:.08em;text-transform:uppercase}
.c p{margin:0;color:#c3beb4;font-size:15px}
iframe{width:100%%;height:560px;border:1px solid var(--l);border-radius:8px;background:var(--g)}
.kp{display:flex;gap:28px;flex-wrap:wrap;margin:6px 0 0}.kp div{font:600 28px var(--mono)}.kp span{display:block;color:var(--dim);font:12px var(--mono)}
footer{border-top:1px solid var(--l);margin-top:70px;padding:24px 0 50px;color:var(--dim);font-size:13px}
</style></head><body><div class=w>
<nav><div class=logo>MUS<i>T</i>ER</div><a href="../prototype/tape.html">The tape</a></nav>
<section class=hero>
<h1>Who got <em>paid.</em></h1>
<p class=lede>Headlines report contract ceilings. Revenue follows obligations. MUSTER maps every Department of Defense obligation to the public company it moves, and links each line to the award record.</p>
<a class=btn href="../prototype/tape.html">Open the tape</a><a class="btn o" href="#access">Request the feed</a>
<div class=kp><div>%(m90)s<span>mapped obligations, 90 days to %(asof)s</span></div><div>%(share).0f%%<span>of all DoD contract $ in that window, across 20 tickers</span></div></div>
</section>
<h2>Largest recent actions</h2>
<div class=tape>%(rows)s</div>
<p class=cap>Real rows from the live pull, as of %(asof)s. Each links to usaspending.gov. The tape runs about 90 days behind because USAspending posts DoD data late; the date is on every page.</p>
<h2>What you get</h2>
<div class=cols>
<div class=c><h3>Ticker-level $</h3><p>Obligations by ticker over 7, 30 and 90 days, next to each company's last 10-K revenue for scale. Context, not a signal.</p></div>
<div class=c><h3>Audit trail</h3><p>Every recipient-to-ticker match carries its source and its basis: legal name, or parent field. Joint ventures stay unmapped. We count what we cannot place instead of guessing.</p></div>
<div class=c><h3>Public data only</h3><p>No clearance, no CUI, no export-controlled data. Everything traces to USAspending and SEC filings.</p></div>
</div>
<h2>Live tape</h2>
<iframe src="../prototype/tape.html" title="MUSTER tape" loading=lazy></iframe>
<h2 id=access>Request the feed</h2>
<p>Daily CSV and API for analysts and desks covering aerospace and defense. Access is by request while the product is in prototype. [CONTACT TBD]</p>
<footer>MUSTER is a prototype. Not investment advice. Data: USAspending.gov and SEC EDGAR. No customer or performance claims are made on this page.</footer>
</div></body></html>""" % {"m90": money(m90), "share": share, "asof": meta["as_of"], "rows": rows}
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("wrote index.html", len(page))
