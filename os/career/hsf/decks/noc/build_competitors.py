"""NOC competitor overview PDF (Kenneth, 2026-11-05). Data below is from the companies' Q3 2026 releases (Oct 2026), the team deck,
and Yahoo daily closes (peer_prices.json). Every ratio is computed here, not typed. HTML -> PDF via headless Edge.
Run: py build_competitors.py   ->  Downloads/NOC_Competitor_Overview_2026-11-05.pdf"""
import json, os, statistics, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_HTML = os.path.join(HERE, "competitor_overview.html")
OUT_PDF = r"C:\Users\lionelke\Downloads\NOC_Competitor_Overview_2026-11-05.pdf"
PX = json.load(open(os.path.join(HERE, "peer_prices.json")))["px"]

# name, ticker, 2025 revenue $B (deck slide 8), Q3'26 sales $B, Q3 growth %, backlog $B, 2026 EPS guide lo/hi, EPS basis
P = [
    ("Northrop Grumman", "NOC", 42.0, 11.1, 7, 109.6, 29.35, 29.75, "MTM-adjusted"),
    ("Lockheed Martin", "LMT", 75.0, 20.7, 11, 292.0, 30.35, 30.75, "GAAP"),
    ("RTX", "RTX", 88.6, 25.0, 11, 340.0, 7.65, 7.75, "adjusted"),
    ("General Dynamics", "GD", 52.6, 14.6, 12.9, 220.3, 17.20, 17.30, "GAAP"),
    ("L3Harris", "LHX", 21.9, 6.1, 7, 53.2, 12.25, 12.35, "GAAP"),
    ("Boeing Defense&dagger;", "BA", None, 7.9, 15, 101.0, None, None, None),
]
rows = []
for n, t, r25, q3, g, bl, lo, hi, basis in P:
    px = PX[t]
    pe = px["nov4"] / ((lo + hi) / 2) if lo else None
    rows.append(dict(n=n, t=t, r25=r25, q3=q3, g=g, bl=bl, lo=lo, hi=hi, basis=basis, px=px["nov4"], ytd=px["ytd"], pe=pe))
R = {r["t"]: r for r in rows}
peer_pe = [R[t]["pe"] for t in ("LMT", "RTX", "GD", "LHX")]
med = statistics.median(peer_pe)
disc = 1 - R["NOC"]["pe"] / med
assert abs(R["NOC"]["pe"] - 17.8) < .05, R["NOC"]["pe"]          # ties to deck slide 9 (17.8x)
assert abs(R["NOC"]["px"] - 525.35) < .01

NAVY, N3, INK, GREY, RULE, TINT = "#1D2C3C", "#8FA3B8", "#16202B", "#5B6672", "#D3D7DC", "#E9EFF4"
f1 = lambda v: f"{v:,.1f}"


def bars_pe():
    data = sorted([r for r in rows if r["pe"]], key=lambda r: -r["pe"])
    W, lab, bw, rh = 330, 110, 180, 24
    vmax = 28
    svg = [f'<svg viewBox="0 0 {W} {len(data) * rh + 26}" width="100%">']
    mx = lab + med / vmax * bw; yb = len(data) * rh + 4   # median line first, so the bars and their labels sit on top of it
    svg.append(f'<line x1="{mx:.1f}" y1="0" x2="{mx:.1f}" y2="{yb}" stroke="{INK}" stroke-width="1" stroke-dasharray="3,2"/>')
    for i, r in enumerate(data):
        y = i * rh + 4; w = r["pe"] / vmax * bw; noc = r["t"] == "NOC"
        svg.append(f'<text x="0" y="{y + 14}" font-size="11" fill="{INK}" font-weight="{700 if noc else 400}">{r["t"]}</text>')
        svg.append(f'<rect x="{lab}" y="{y + 3}" width="{w:.1f}" height="15" fill="{NAVY if noc else N3}"/>')
        svg.append(f'<text x="{lab + w - 5:.1f}" y="{y + 14.5}" font-size="10.5" fill="#FFFFFF" text-anchor="end" font-weight="700">{r["pe"]:.1f}x</text>')
    svg.append(f'<text x="{mx:.1f}" y="{yb + 14}" font-size="10" fill="{GREY}" text-anchor="middle">Peer median {med:.1f}x</text>')
    return "".join(svg) + "</svg>"


def bars_ytd():
    data = sorted(rows, key=lambda r: -r["ytd"])
    W, lab, rh = 330, 110, 22
    zero, scale = lab + 80, 96 / 0.25           # 25% = 96px
    svg = [f'<svg viewBox="0 0 {W} {len(data) * rh + 8}" width="100%">']
    svg.append(f'<line x1="{zero}" y1="0" x2="{zero}" y2="{len(data) * rh + 4}" stroke="{RULE}" stroke-width="1"/>')
    for i, r in enumerate(data):
        y = i * rh + 4; v = r["ytd"]; w = abs(v) * scale; noc = r["t"] == "NOC"
        x = zero if v >= 0 else zero - w
        svg.append(f'<text x="0" y="{y + 13}" font-size="11" fill="{INK}" font-weight="{700 if noc else 400}">{r["t"]}</text>')
        svg.append(f'<rect x="{x:.1f}" y="{y + 3}" width="{w:.1f}" height="14" fill="{NAVY if noc else N3}"/>')
        tx, anc = (zero + w + 4, "start") if v >= 0 else (zero - w - 4, "end")
        svg.append(f'<text x="{tx:.1f}" y="{y + 13}" font-size="11" fill="{INK}" text-anchor="{anc}" font-weight="{700 if noc else 400}">{v:+.1%}</text>')
    return "".join(svg) + "</svg>"


def snapshot():
    h = ["<table class='t'><tr><th>Company</th><th class='r'>2025 revenue</th><th class='r'>Q3 2026 sales</th><th class='r'>Q3 growth</th>"
         "<th class='r'>Backlog</th><th class='r'>Price, Nov 4</th><th class='r'>2026 EPS guide</th><th class='r'>P/E</th><th class='r'>YTD</th></tr>"]
    for r in rows:
        cls = " class='subj'" if r["t"] == "NOC" else ""
        r25 = f"${f1(r['r25'])}" + ("*" if r["t"] == "RTX" else "") if r["r25"] else "n.a."
        bl = f"${f1(r['bl'])}" + ("**" if r["t"] == "RTX" else "")
        eps = f"${r['lo']:.2f} to ${r['hi']:.2f}" if r["lo"] else "n.m. (loss)"
        pe = f"{r['pe']:.1f}x" if r["pe"] else "n.m."
        h.append(f"<tr{cls}><td class='nw'>{r['n']} ({r['t']})</td><td class='r'>{r25}</td><td class='r'>${f1(r['q3'])}</td><td class='r'>+{r['g']:g}%</td>"
                 f"<td class='r'>{bl}</td><td class='r'>${r['px']:,.2f}</td><td class='r'>{eps}</td><td class='r'>{pe}</td><td class='r'>{r['ytd']:+.1%}</td></tr>")
    h.append(f"<tr class='med'><td class='nw'>Peer median (LMT, RTX, GD, LHX)</td><td></td><td></td><td></td><td></td><td></td><td></td><td class='r'>{med:.1f}x</td><td></td></tr>")
    return "".join(h) + "</table>"


PROFILES = [
    ("Lockheed Martin (LMT)", "Largest U.S. prime: F-35, missiles (PAC-3), space, helicopters",
     "Space, missile defense, interceptors", "Scale: record $292.0B backlog, incl. a $52.5B multi-year PAC-3 award. Q3 sales +11%",
     "No bomber or land-based ICBM; F-35 Lot 20+ costs now running ahead of funding"),
    ("RTX (RTX)", "Raytheon (missiles, radars), Collins avionics, Pratt & Whitney engines",
     "Radar and sensors, missiles, electronic warfare", "Missile demand: Raytheon Q3 sales +14%; Tomahawk and AMRAAM multi-year contracts",
     "Mostly commercial aerospace by backlog ($176B of $340B); smaller in space and strategic systems"),
    ("General Dynamics (GD)", "Submarines, combat vehicles, Gulfstream jets, government IT",
     "Munitions, C4ISR and government IT", "Submarines: $42.1B Virginia and $29.5B Columbia awards in Q3; backlog $220.3B",
     "Little overlap in aircraft and space"),
    ("L3Harris (LHX)", "Space sensors, tactical radios, Aerojet Rocketdyne rocket motors",
     "Space sensors and satellites, solid rocket motors", "Rocket motors (Aerojet bought in 2023); record $53.2B backlog, Q3 book-to-bill 3.2x",
     "About half Northrop's size; a supplier rather than the prime on most large platforms"),
    ("Boeing Defense, Space & Security (BA)", "Fighters, tankers, helicopters, satellites",
     "Combat aircraft", "Won the last two fighter competitions: Air Force F-47 (Mar 2025) and Navy F/A-XX (Sep 2026)",
     "Q3 segment margin 6.2%, helped by a $252M one-time gain; history of fixed-price losses"),
    ("Anduril (private)", "Autonomous systems, drones, counter-drone, rocket motors",
     "Collaborative combat aircraft, rocket motors, new attritable programs", "Speed and cost; valued at $61B (May 2026, $5B round) on $2.2B of 2025 revenue",
     "No sole-source strategic franchise; competes for new, smaller programs"),
]
H2H = [
    ("B-21 Raider stealth bomber", "Oct 2015", "Northrop", "Beat a Boeing-Lockheed team. Sole prime; capacity +25% under a Feb 2026 deal"),
    ("Sentinel ICBM", "Sep 2020", "Northrop", "Only bidder after Boeing withdrew in 2019. Milestone B due by end-2026"),
    ("Next Generation Interceptor (MDA)", "Apr 2024", "Lockheed", "Northrop, teamed with Raytheon, lost"),
    ("CCA Increment 1 (drone wingmen)", "Apr 2024", "Anduril, General Atomics", "Northrop, Boeing and Lockheed not selected"),
    ("Glide Phase Interceptor (MDA)", "Sep 2024", "Northrop", "Selected to continue development"),
    ("F-47 (Air Force next-gen fighter)", "Mar 2025", "Boeing", "Northrop had stepped back from bidding as prime in 2023"),
    ("F/A-XX (Navy next-gen fighter)", "Sep 2026", "Boeing", "Northrop lost; the program was never in Northrop's guidance"),
]

CSS = f"""
@page {{ size: letter; margin: 0.55in 0.6in 0.6in 0.6in; }}
body {{ font-family: Arial, Helvetica, sans-serif; color: {INK}; font-size: 9.5pt; line-height: 1.32; margin: 0; }}
h1 {{ color: {NAVY}; font-size: 19pt; margin: 0; }}
.sub {{ color: {GREY}; font-size: 11pt; margin: 3px 0 8px; }}
.rule {{ border-top: 1.5px solid {NAVY}; margin-bottom: 12px; }}
.ex {{ margin-bottom: 12px; break-inside: avoid; }}
.ex h2 {{ font-size: 11pt; color: {NAVY}; margin: 0 0 3px; }}
.ex .hr {{ border-top: 1px solid {NAVY}; margin-bottom: 6px; }}
.units {{ color: {GREY}; font-size: 8.5pt; margin-bottom: 3px; }}
table.t {{ width: 100%; border-collapse: collapse; font-size: 8.5pt; }}
table.t th {{ background: {NAVY}; color: #fff; text-align: left; padding: 3px 5px; font-weight: 700; }}
table.t td {{ padding: 3px 5px; border-bottom: 1px solid {RULE}; vertical-align: top; }}
td.nw {{ white-space: nowrap; }}
table.t .r {{ text-align: right; white-space: nowrap; }}
tr.subj td {{ background: {TINT}; font-weight: 700; }}
tr.med td {{ font-style: italic; color: {GREY}; border-bottom: none; }}
.two {{ display: flex; gap: 22px; }}
.two > div {{ flex: 1; }}
.take p {{ margin: 0 0 6px; }}
.src {{ color: {GREY}; font-size: 7.5pt; line-height: 1.3; margin-top: 6px; }}
.foot {{ color: {GREY}; font-size: 7.5pt; border-top: 1px solid {RULE}; padding-top: 4px; margin-top: 10px; }}
.pb {{ break-before: page; }}
"""


def html():
    nb = R["NOC"]
    prof = "".join(f"<tr{' class=subj' if False else ''}><td><b>{a}</b><br><span style='color:{GREY}'>{b}</span></td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in PROFILES)
    h2h = "".join(f"<tr><td>{a}</td><td class='r'>{b}</td><td><b>{c}</b></td><td>{d}</td></tr>" for a, b, c, d in H2H)
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>NOC Competitor Overview</title><style>{CSS}</style></head><body>
<h1>Northrop Grumman: Competitor Overview</h1>
<div class="sub">The cheapest defense prime on earnings, growing slower than its peers this year, and sole prime on the bomber and ICBM programs.</div>
<div class="rule"></div>

<div class="ex"><h2>Peer Snapshot</h2><div class="hr"></div><div class="units">($ in billions, except per-share data; prices and returns as of Nov 4, 2026)</div>
{snapshot()}</div>

<div class="two">
<div class="ex"><h2>P/E on 2026 EPS Guidance</h2><div class="hr"></div>{bars_pe()}</div>
<div class="ex"><h2>Share Price Change in 2026 (to Nov 4)</h2><div class="hr"></div>{bars_ytd()}</div>
</div>

<div class="ex take"><h2>What It Means for Our Thesis</h2><div class="hr"></div>
<p><b>Northrop is the cheapest prime on earnings.</b> At {nb['pe']:.1f}x 2026 EPS guidance it trades {disc:.0%} below the peer median of {med:.1f}x,
and it is down {abs(nb['ytd']):.1%} this year while Lockheed is up {R['LMT']['ytd']:.1%}. The discount is the opportunity our BUY rests on.</p>
<p><b>The discount has a reason: near-term growth.</b> Northrop's Q3 sales grew {nb['g']}%, against {R['LMT']['g']}% at Lockheed, {R['RTX']['g']}% at RTX,
{R['GD']['g']:g}% at General Dynamics and {R['BA']['g']}% at Boeing's defense unit. The Street is pricing the gap. Our view is that the record
${nb['bl']:.1f}B backlog (Q3 book-to-bill 1.5x) and the B-21 ramp close it from 2028.</p>
<p><b>Northrop lost the fighters but holds the strategic franchises.</b> Boeing won both next-generation fighters (F-47 and F/A-XX). Northrop is sole prime
on B-21 and Sentinel, the bomber and ICBM legs of the nuclear triad, which no peer can bid for during their production lives.</p>
</div>
<div class="src">Notes: P/E = Nov 4, 2026 close divided by the midpoint of each company's 2026 EPS guidance as reported in Q3 2026 (Northrop MTM-adjusted, RTX adjusted;
Lockheed, General Dynamics and L3Harris diluted GAAP), so the bases differ slightly. &dagger;Boeing Defense, Space &amp; Security segment only; price, P/E and YTD are for all of Boeing, which has a loss (n.m.).
*RTX revenue includes commercial aerospace (Collins, Pratt &amp; Whitney). **RTX backlog includes $176B commercial; defense backlog is $164B.<br>
Sources: Q3 2026 earnings releases of Northrop Grumman (Oct 20), RTX (Oct 20), Lockheed Martin (Oct 22), Boeing (Oct 27), L3Harris (Oct 29) and General Dynamics;
2025 revenue from company annual reports; Yahoo Finance daily closes (Dec 31, 2025 and Nov 4, 2026).</div>
<div class="foot">Hall Street Fund Equity Research | Preliminary draft for discussion</div>

<div class="pb"></div>
<div class="ex"><h2>Where Each Competitor Meets Northrop</h2><div class="hr"></div>
<table class="t"><tr><th style="width:27%">Competitor</th><th style="width:20%">Overlap with Northrop</th><th style="width:28%">Its edge</th><th>Its gap (our view)</th></tr>{prof}</table></div>

<div class="ex"><h2>Head-to-Head: Recent Program Competitions</h2><div class="hr"></div>
<table class="t"><tr><th style="width:30%">Program</th><th class="r" style="width:10%">Decided</th><th style="width:20%">Winner</th><th>Northrop's position</th></tr>{h2h}</table></div>

<div class="ex take"><h2>How to Use This in Q&amp;A</h2><div class="hr"></div>
<p><b>"Northrop keeps losing competitions."</b> It lost fighters and one interceptor, but it won the two programs with the longest production tails, B-21 and Sentinel,
plus the Glide Phase Interceptor. F/A-XX was never in Northrop's guidance, and guidance held at Q3.</p>
<p><b>"Why not own Lockheed or RTX instead?"</b> They are growing faster, and the market has paid for it: {R['LMT']['pe']:.1f}x and {R['RTX']['pe']:.1f}x earnings against {nb['pe']:.1f}x.
Our case is that Northrop's growth re-accelerates while its multiple has not moved.</p>
<p><b>"What about Anduril?"</b> It is the best-funded new entrant ($61B valuation on $2.2B of revenue) and it beat the primes on drone wingmen.
It competes for new, smaller programs. Northrop's value sits in sole-source franchises with decades-long production and sustainment.</p>
</div>
<div class="src">Sources: U.S. Air Force, Navy and Missile Defense Agency award announcements and company releases (B-21, Oct 2015; Sentinel, Sep 2020; NGI and CCA, Apr 2024;
GPI, Sep 2024; F-47, Mar 2025; F/A-XX, Sep 29, 2026). Company Q3 2026 earnings releases (backlog, awards, margins). Anduril: Series H reports (May 2026) and 2025 revenue as reported;
Anduril is private and does not publish audited figures. "Its gap" column is the team's view.</div>
<div class="foot">Hall Street Fund Equity Research | Preliminary draft for discussion</div>
</body></html>"""


open(OUT_HTML, "w", encoding="utf-8").write(html())
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf-no-header",
                f"--print-to-pdf={OUT_PDF}", "file:///" + OUT_HTML.replace("\\", "/")], check=True, timeout=90)
print("peer median P/E", round(med, 2), "NOC discount", f"{disc:.1%}")
for r in rows:
    print(r["t"], "P/E", None if r["pe"] is None else round(r["pe"], 2), "YTD", f"{r['ytd']:+.1%}")
print("wrote", OUT_PDF, os.path.getsize(OUT_PDF))
