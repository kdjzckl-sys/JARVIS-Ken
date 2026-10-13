"""Render data/*.json into a static tape.html (no JS needed, dark, mobile-legible). py -I build_tape.py"""
import json, os, html, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
D = lambda n: json.load(open(os.path.join(HERE, "data", n + ".json"), encoding="utf-8"))
tick, acts, meta, rev, unm = D("tickers"), D("actions"), D("meta"), D("revenue"), D("unmapped")
e = html.escape


def money(x, dec=1):
    s = "-" if x < 0 else ""
    x = abs(x)
    if x >= 1e9: return "%s$%.*fB" % (s, dec, x / 1e9)
    if x >= 1e6: return "%s$%.*fM" % (s, dec, x / 1e6)
    if x >= 1e3: return "%s$%.0fK" % (s, x / 1e3)
    return "%s$%.0f" % (s, x)


asof = dt.date.fromisoformat(meta["as_of"])
s30 = (asof - dt.timedelta(days=29)).isoformat()
rows = sorted(tick.values(), key=lambda r: -r["all_basis"]["30"])
tot = {k: meta["mapped_incl_parent"][k] for k in ("7", "30", "90")} if "7" in meta["mapped_incl_parent"] else {str(k): v for k, v in meta["mapped_incl_parent"].items()}
dodt = {str(k): v for k, v in meta["dod_total_obligated"].items()}

tr = []
for r in rows:
    t = r["ticker"]
    rv = rev.get(t, {})
    ctx = "n/a"
    if rv.get("revenue_usd"):
        ctx = "%.1f%%" % (100 * r["all_basis"]["30"] / rv["revenue_usd"])
        fy = '<a href="%s">%s</a>' % (e(rv["url"]), money(rv["revenue_usd"], 1))
    else:
        fy = "n/a"
    nm = r["name_basis"]["90"]
    tr.append("<tr><td class=tk>%s<small>%s</small></td><td class=n>%s</td><td class=n>%s</td><td class=n>%s</td>"
              "<td class=n dim>%s</td><td class=n dim>%s<small>%s</small></td></tr>" % (
                  e(t), e(r["company"]), money(r["all_basis"]["7"]), money(r["all_basis"]["30"]),
                  money(r["all_basis"]["90"]), money(nm), ctx, fy))


def award_row(a):
    return ('<a class=card href="%s"><div class=top><b>%s</b><span class=amt>%s</span></div>'
            '<div class=sub>%s &middot; %s &middot; mod %s</div>'
            '<div class=sub>%s</div><div class=desc>%s</div></a>') % (
        e(a["url"]), e(a["ticker"]), money(a["amount"]), e(a["action_date"]), e(a["recipient"].title()),
        e(str(a["mod"])), e(a["award_id"]) + (" &middot; " + e(a["sub_agency"]) if a.get("sub_agency") else ""),
        e(a["description"].lower()) if a["description"] else "no description in record")


top = sorted([a for a in acts if a["action_date"] <= meta["as_of"]], key=lambda a: -a["amount"])[:25]
recent = sorted([a for a in acts if s30 <= a["action_date"] <= meta["as_of"] and a["amount"] >= 5e6],
                key=lambda a: (a["action_date"], a["amount"]), reverse=True)[:40]
late = [a for a in acts if a["action_date"] > meta["as_of"]]
share = 100 * tot["90"] / dodt["90"] if dodt.get("90") else 0

page = """<!doctype html><html lang=en><head><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>MUSTER tape</title>
<style>
:root{--bg:#08090b;--panel:#101214;--line:#1f2326;--ink:#ece8df;--dim:#8b8f8c;--acc:#ff5a36;--warn:#ff5a36}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 'Inter',system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
.w{max-width:980px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:28px;letter-spacing:.28em;margin:8px 0 0;font-weight:700}h1 span{color:var(--acc)}
.tag{color:var(--dim);margin:2px 0 18px}
h2{font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--acc);margin:34px 0 10px}
.banner{border:1px solid var(--warn);background:#170e0b;border-radius:8px;padding:12px 14px;color:#f3c9bd;font-size:14px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:16px 0}
.kpi{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:12px}
.kpi b{display:block;font-size:22px}.kpi span{color:var(--dim);font-size:12px}
.tbl{overflow-x:auto;border:1px solid var(--line);border-radius:8px}
table{border-collapse:collapse;width:100%%;min-width:560px;background:var(--panel)}
th,td{padding:9px 10px;border-bottom:1px solid var(--line);text-align:left;white-space:nowrap}
th{color:var(--dim);font-size:12px;font-weight:600}td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
td.tk{font-weight:700}td small{display:block;color:var(--dim);font-weight:400;font-size:11px}
td[dim]{color:var(--dim)}a{color:var(--acc);text-decoration:none}
.card{display:block;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:11px 13px;margin:8px 0;color:var(--ink)}
.card:hover{border-color:var(--acc)}.top{display:flex;justify-content:space-between;gap:10px}
.amt{color:var(--ink);font-weight:700;font-variant-numeric:tabular-nums}.sub{color:var(--dim);font-size:12.5px}
.desc{font-size:13px;margin-top:4px;color:#c9d2dc}.fine{color:var(--dim);font-size:12.5px}
</style></head><body><div class=w>
<h1>MUS<span>T</span>ER</h1><p class=tag>Who got paid. DoD contract obligations, mapped to the public company they move.</p>
<div class=banner><b>As of %(asof)s, not today.</b> USAspending posts DoD contract data about 90 days late (generated %(gen)s; newest action for a mapped prime is %(asof)s).
7/30/90-day windows end on the as-of date. The last few days before it can still be incomplete. This prototype is a delayed tape; a daily one needs DoD's own announcements as a second source.</div>
<div class=kpis>
<div class=kpi><b>%(m30)s</b><span>mapped obligations, 30d to %(asof)s</span></div>
<div class=kpi><b>%(m90)s</b><span>mapped obligations, 90d</span></div>
<div class=kpi><b>%(share).0f%%</b><span>of all DoD contract obligations in 90d (%(d90)s) sit in these 20 tickers</span></div>
<div class=kpi><b>%(nun)d</b><span>top-100 recipients by $ left unmapped, never guessed</span></div>
</div>
<h2>Obligations by ticker</h2>
<div class=tbl><table><tr><th>Ticker<th class=n>7d<th class=n>30d<th class=n>90d<th class=n>90d name-only<th class=n>30d / FY rev<small>context, not a signal</small></tr>
%(rows)s</table></div>
<p class=fine>7/30/90d include recipients matched through USAspending's parent-recipient field; "name-only" counts only recipients whose own legal name carries the brand (the gap is the part resting on the parent field, e.g. Electric Boat under GD). Joint ventures (Bell Boeing) are left unmapped. Amounts are net obligations (deobligations subtract). Last-FY revenue is the latest 10-K annual figure from SEC XBRL (linked). Obligations are not revenue and rarely convert within one year; the last column is context, not a signal. Award types A-D only (contracts, POs, delivery orders, BPA calls); OTAs, grants and IDV parents are not in this pull.</p>
<h2>Newest large actions (30d to %(asof)s, $5M+)</h2>%(recent)s
<h2>Largest actions (90d)</h2>%(top)s
<h2>Method</h2>
<p class=fine>Source: api.usaspending.gov, no key, %(calls)d calls. Mapping: hand-built in ticker_map.py, one source per recipient in data/recipients.json. Tape rows link to each award page on usaspending.gov. Not investment advice. [CONTACT TBD]</p>
</div></body></html>""" % {
    "asof": meta["as_of"], "gen": meta["generated"][:10], "m30": money(tot["30"]), "m90": money(tot["90"]),
    "share": share, "d90": money(dodt["90"]), "nun": meta["unmapped_top_recipients_90d"],
    "rows": "\n".join(tr), "recent": "\n".join(award_row(a) for a in recent),
    "top": "\n".join(award_row(a) for a in top), "calls": meta["api_calls"], "late": len(late)}
open(os.path.join(HERE, "tape.html"), "w", encoding="utf-8").write(page)
print("wrote tape.html", len(page), "bytes; recent", len(recent), "top", len(top), "late", len(late))
