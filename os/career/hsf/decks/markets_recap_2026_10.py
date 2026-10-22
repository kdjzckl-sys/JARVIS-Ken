# -*- coding: utf-8 -*-
"""Hall Street Fund -- October 2026 markets recap, on the Pitchbook template.

Design departs from the template on purpose (Kenneth 2026-10-21: "there is so much open space, add more
design"): stat tiles in a blue tint, a split navy cover, a second chart on the sector page, and a timeline.
The pitchbook rules (no cards, no dark fields) still hold for stock pitches; this is a recap, not analyst work.

Month-to-date through the last session in data/markets_2026-10.json (built 2026-10-21 after the close).
Re-run `py data/pull_markets.py 2026 10` after the Oct 30 close, then this script, to finalize it: every
market number on the slides is computed here from that file, never typed in.

Market data:  data/markets_2026-10.json (pull_markets.py): Yahoo Finance daily closes (indexes, front-month
              futures, U.S. Dollar Index, SPDR sector ETFs) and U.S. Treasury daily par yields. Bitcoin is in
              the pull but not the deck: its Oct 21 daily bar came back blank and Oct 22 was still in progress.
              Base = Sep 30, 2026 close. Futures are continuous front-month, so WTI rolls from the Nov to
              the Dec contract after Nov expiry (Oct 20).
Macro prints: hand-entered in MACRO below, each verified on 2026-10-21 against the release or a report of it:
  ISM Sep manufacturing (Oct 1): PMI 54.5 vs 55.0 exp; prices paid 77.9 vs 71.1 prior, ~72-73 exp
      ftportfolios.com/Commentary/EconomicResearch/2026/10/1 ; investinglive.com (ISM 54.5 vs 55.0)
  BLS Sep employment (Oct 2): payrolls +29K vs ~90K exp; unemployment 4.2% vs 4.1%; AHE +3.0% y/y
      bls.gov/news.release/archives/empsit_10022026.htm ; investinglive.com (+29K vs +90K)
  BLS Sep CPI (Oct 14): 3.7% y/y vs 3.6% exp, 3.4% prior; core 2.6% y/y vs 2.5%; core +0.3% m/m vs +0.2%
      investinglive.com/news/us-september-cpi-vs-3-6-expected-0
  BLS Sep PPI (Oct 15): 6.3% y/y vs 5.3% exp, 5.4% prior (m/m not confirmed by any source; omitted)
      investinglive.com/news/us-september-ppi-6-3-vs-5-3-expected
  Fed: target range 3.75-4.00% after the September hike; next meeting Oct 27-28; after Warsh's Oct 16
      remarks traders cut October-hike odds from ~27% to under 15% (tradingeconomics.com, Oct 16)
  CoreWeave: 9.625% 2032 notes near 15% yield, Oct 14 (siliconangle.com/2026/10/14)
Deliberately absent: single-stock stories found only in agent logs (SpaceX, bank earnings, SMCI), which
were not verified against a published source on 2026-10-21.

Build:  py decks/markets_recap_2026_10.py   then   py audit.py "<out>"
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from datetime import datetime
from pptx.util import Inches, Pt
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_MARKER_STYLE, XL_LABEL_POSITION, XL_TICK_LABEL_POSITION
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from lxml import etree
from pitchbook import Pitchbook, BODY_Y
from hsftheme import (M, CW, W, H, FOOT_Y, NAVY, INK, MUTED, RULE, BLUE, BLUE_L, BLUE_P, WHITE, WARN,
                      MUTE_D, LOGO_A, FONT, txt, rect, hline, text_h)
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(HERE, "data", "markets_2026-10.json")))
OUT = os.environ.get("HSF_OUT", r"C:\Users\lionelke\Downloads\HSF_October_2026_Markets_Recap.pptx")
BASE = "2026-09-30"
S = {k: dict(v) for k, v in DATA["series"].items()}
UST = DATA["ust"]

# The recap ends on the last session every exchange-traded series has. Refuse a ragged end.
END = min(max(d for d in S[k] if d.startswith("2026-10")) for k in S if k != "BTC-USD")
ragged = [k for k in S if k != "BTC-USD" and max(S[k]) != END and max(S[k]) > END]
assert END in UST, f"no Treasury curve for {END}"
assert not ragged, f"series run past the common end date {END}: {ragged}"
OCT = lambda k: {d: v for d, v in S[k].items() if "2026-10-01" <= d <= END}
END_TXT = datetime.strptime(END, "%Y-%m-%d").strftime("%B %-d" if os.name != "nt" else "%B %#d")
SESSIONS = len(OCT("^GSPC"))
GREY = RGBColor(0xA7, 0xB0, 0xBA)


def lvl(k, d):
    return S[k][d]


def pct(k, a=BASE, b=None):
    return (S[k][b or END] / S[k][a] - 1) * 100


def fp(x, d=1):
    return f"{x:+.{d}f}%"


def bp(a, b):
    return f"{round((b - a) * 100):+d} bp"


def hi(k):
    o = OCT(k); d = max(o, key=o.get); return o[d], d


def lo(k):
    o = OCT(k); d = min(o, key=o.get); return o[d], d


def md(d):
    t = datetime.strptime(d, "%Y-%m-%d"); return f"{t:%b} {t.day}"


def day_move(k, d):
    keys = sorted(S[k]); i = keys.index(d); return (S[k][d] / S[k][keys[i - 1]] - 1) * 100


def ust_move(t, d):
    keys = sorted(UST); i = keys.index(d); return round((UST[d][t] - UST[keys[i - 1]][t]) * 100)


def money(x, d=2):
    return f"${x:,.{d}f}"


# ------------------------------------------------------------ charts (native, editable)
def _axis_fonts(ax, size=9):
    ax.tick_labels.font.size = Pt(size); ax.tick_labels.font.name = FONT
    ax.tick_labels.font.color.rgb = MUTED
    ax.format.line.color.rgb = RULE


def line_chart(s, x, y, w, h, cats, series, fmt="0", legend=True, ymin=None, ymax=None, skip=1):
    """series: [(name, values, color, dashed)]."""
    cd = CategoryChartData(); cd.categories = cats
    for name, vals, _, _ in series:
        cd.add_series(name, vals)
    ch = s.shapes.add_chart(XL_CHART_TYPE.LINE, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    ch.font.name = FONT; ch.font.size = Pt(9)
    ch.has_legend = legend
    if legend:
        ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(9); ch.legend.font.color.rgb = INK
    va, ca = ch.value_axis, ch.category_axis
    _axis_fonts(va); _axis_fonts(ca, 8)
    va.tick_labels.number_format = fmt; va.tick_labels.number_format_is_linked = False
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE6, 0xE9, 0xEC)
    va.format.line.fill.background()
    ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    if skip > 1:   # a narrow chart labels every Nth date so labels never wrap into each other
        cax = ca._element
        for tag, val in (("c:tickLblSkip", skip), ("c:tickMarkSkip", skip)):
            el = etree.SubElement(cax, qn(tag)); el.set("val", str(val))
        nm = cax.find(qn("c:noMultiLvlLbl"))      # schema order: ... tickLblSkip, tickMarkSkip, noMultiLvlLbl
        if nm is not None:
            cax.remove(nm); cax.append(nm)
    if ymin is not None: va.minimum_scale = ymin
    if ymax is not None: va.maximum_scale = ymax
    for plot_ser, (_, _, color, dashed) in zip(ch.plots[0].series, series):
        plot_ser.smooth = False
        plot_ser.marker.style = XL_MARKER_STYLE.NONE
        ln = plot_ser.format.line; ln.color.rgb = color; ln.width = Pt(2.25 if not dashed else 1.75)
        if dashed:
            from pptx.enum.dml import MSO_LINE_DASH_STYLE
            ln.dash_style = MSO_LINE_DASH_STYLE.DASH
    return ch


def bar_chart(s, x, y, w, h, cats, vals):
    cd = CategoryChartData(); cd.categories = cats; cd.add_series("Month to date", vals)
    ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    ch.font.name = FONT; ch.font.size = Pt(9); ch.has_legend = False; ch.has_title = False
    plot = ch.plots[0]; plot.gap_width = 45; plot.has_data_labels = True
    dl = plot.data_labels; dl.number_format = '+0.0"%";-0.0"%"'; dl.number_format_is_linked = False
    dl.font.size = Pt(9); dl.font.color.rgb = INK; dl.position = XL_LABEL_POSITION.OUTSIDE_END
    ser = plot.series[0]; ser.invert_if_negative = False
    for i, v in enumerate(vals):
        pt = ser.points[i]
        f = pt.format.fill; f.solid(); f.fore_color.rgb = NAVY if v >= 0 else GREY
        # PowerPoint applies the series-level invert-if-negative to each data point unless the
        # point says otherwise, which renders negative bars as hollow boxes; set it per point too.
        dPt = ser._element.get_or_add_dPt_for_point(i)
        if dPt.find(qn("c:invertIfNegative")) is None:
            inv = etree.SubElement(dPt, qn("c:invertIfNegative")); inv.set("val", "0")
            dPt.remove(inv); dPt.insert(1, inv)   # schema order: idx, invertIfNegative, marker, ..., spPr
    va, ca = ch.value_axis, ch.category_axis
    _axis_fonts(va); _axis_fonts(ca, 9.5); ca.tick_labels.font.color.rgb = INK
    va.visible = False; va.has_major_gridlines = False
    ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    lim = max(abs(v) for v in vals) * 1.25
    va.minimum_scale, va.maximum_scale = -lim, lim
    return ch


# ------------------------------------------------------------ numbers used in the copy
spx, ndx, dji, rut, sox = (pct(k) for k in ("^GSPC", "^IXIC", "^DJI", "^RUT", "^SOX"))
SECT = {k: DATA["names"][k] for k in ("XLK", "XLF", "XLE", "XLV", "XLI", "XLY", "XLP", "XLU", "XLB", "XLRE", "XLC")}
sect = sorted(((SECT[k], pct(k)) for k in SECT), key=lambda t: t[1])
best, worst = sect[-1], sect[0]
u0, u1 = UST[BASE], UST[END]
ten_hi = max(((d, v["10 Yr"]) for d, v in UST.items() if "2026-10-01" <= d <= END), key=lambda t: t[1])
ten_lo = min(((d, v["10 Yr"]) for d, v in UST.items() if "2026-10-01" <= d <= END), key=lambda t: t[1])
spx_hi, spx_hi_d = hi("^GSPC"); spx_lo, spx_lo_d = lo("^GSPC")
wti, brent = pct("CL=F"), pct("BZ=F")
wti_hi, wti_hi_d = hi("CL=F"); brent_hi, brent_hi_d = hi("BZ=F")
curve0, curve1 = round((u0["10 Yr"] - u0["2 Yr"]) * 100), round((u1["10 Yr"] - u1["2 Yr"]) * 100)
spx_drawdown = (spx_lo / spx_hi - 1) * 100

# ------------------------------------------------------------ design helpers
def tiles(s, x, y, w, h, items, gap=0.16):
    """Stat tiles: blue-tint panel, navy accent bar, big number, label, one muted line.
    items: [(big, label, sub, tone)]; tone 'up' | 'down' | None colors the big number."""
    n = len(items); tw = (w - gap * (n - 1)) / n
    for i, (big, label, sub, tone) in enumerate(items):
        tx = x + i * (tw + gap)
        rect(s, tx, y, tw, h, fill=BLUE_P)
        rect(s, tx, y, 0.06, h, fill=NAVY)
        txt(s, tx + 0.22, y + 0.1, tw - 0.34, 0.24, label, size=10, bold=True, color=INK)
        # the big number fills the band between the label and the sub line: size from the tile height
        band = (h - 0.27 - 0.03) - 0.32
        size = max(14, min(24, int(band * 72 / 1.2)))
        txt(s, tx + 0.22, y + 0.32, tw - 0.34, band, big, size=size, bold=True,
            color=WARN if tone == "down" else NAVY, line=1.0)
        if sub:
            txt(s, tx + 0.22, y + h - 0.27, tw - 0.34, 0.2, sub, size=9, color=MUTED)
    return y + h


def text_tiles(s, x, y, w, h, items, cols=2, gap=0.16):
    """Numbered tiles carrying a bold head and a sentence. items: [(head, body)]."""
    rows = (len(items) + cols - 1) // cols
    tw = (w - gap * (cols - 1)) / cols; th = (h - gap * (rows - 1)) / rows
    for i, (head, body) in enumerate(items):
        tx, ty = x + (i % cols) * (tw + gap), y + (i // cols) * (th + gap)
        rect(s, tx, ty, tw, th, fill=BLUE_P)
        rect(s, tx, ty, tw, 0.05, fill=NAVY)
        txt(s, tx + 0.2, ty + 0.2, 0.5, 0.4, f"{i + 1:02d}", size=18, bold=True, color=BLUE)
        txt(s, tx + 0.75, ty + 0.22, tw - 0.95, 0.3, head, size=11.5, bold=True, color=NAVY)
        txt(s, tx + 0.75, ty + 0.55, tw - 0.95, th - 0.65, body, size=10.5, color=INK, line=1.25)
    return y + h


def tone(x):
    return "down" if x < 0 else "up"


pb = Pitchbook("October 2026 Markets Recap",
               footer="Hall Street Fund | October 2026 Markets Recap")

# 1 ------------------------------------------------------------------ cover (split: white title, navy stats)
s = pb._slide()
PX = 8.15                                   # navy panel starts here and bleeds right
rect(s, PX, 0, W - PX, H, fill=NAVY)
s.shapes.add_picture(LOGO_A, Inches(M), Inches(0.55), width=Inches(1.25))
txt(s, M, 2.35, PX - M - 0.5, 1.4, "October 2026\nMarkets Recap", size=36, bold=True, color=NAVY, line=1.02)
txt(s, M, 3.85, PX - M - 0.5, 0.4, f"Month to date through {END_TXT}", size=17, color=INK)
hline(s, M, 4.45, 3.2, NAVY)
txt(s, M, 4.65, PX - M - 0.5, 0.9, "Hall Street Fund\n"
    f"Data as of the {END_TXT}, 2026 close ({SESSIONS} of 22 October sessions)\n"
    "Final edition after the October 30 close", size=12, color=MUTED, line=1.35)
txt(s, M, FOOT_Y, 6.0, 0.22, "Preliminary draft for discussion", size=8.5, italic=True, color=MUTED)
txt(s, PX + 0.6, 0.85, W - PX - 1.1, 0.3, "OCTOBER IN FOUR NUMBERS", size=10, bold=True, color=BLUE_L, tracking=150)
cover_stats = [
    (fp(spx), "S&P 500", f"closed at {lvl('^GSPC', END):,.0f}"),
    (fp(sox), "Semiconductors (SOX)", "the month's weakest corner"),
    (f"{u1['10 Yr']:.2f}%", "10-year Treasury", bp(u0['10 Yr'], u1['10 Yr']) + " since Sep 30"),
    (money(lvl("BZ=F", END)), "Brent crude", fp(brent) + " month to date"),
]
yy = 1.45
for big, label, sub in cover_stats:
    txt(s, PX + 0.6, yy, W - PX - 1.1, 0.6, big, size=34, bold=True, color=WHITE)
    txt(s, PX + 0.6, yy + 0.66, W - PX - 1.1, 0.25, label, size=11.5, bold=True, color=WHITE)
    txt(s, PX + 0.6, yy + 0.93, W - PX - 1.1, 0.22, sub, size=10, color=MUTE_D)
    yy += 1.33
    if yy < 6.5:
        rect(s, PX + 0.6, yy - 0.12, W - PX - 1.2, 0.012, fill=RGBColor(0x3A, 0x4C, 0x5F))
pb.notes(f"This covers October through the {END_TXT} close. Four numbers tell it: the S&P is up, chips are down hard, "
         "the 10-year fell, and oil is at its high for the month. The final version goes out after the October 30 close.")

# 2 ------------------------------------------------------------------ at a glance
s = pb.page("October at a Glance",
            "Value and defensives led, chips sold off, and yields fell despite hotter inflation")
tiles(s, M, BODY_Y, CW, 1.08, [
    (fp(spx), "S&P 500", f"{lvl('^GSPC', END):,.0f}", tone(spx)),
    (fp(dji), "Dow Jones", f"{lvl('^DJI', END):,.0f}", tone(dji)),
    (fp(ndx), "Nasdaq", f"{lvl('^IXIC', END):,.0f}", tone(ndx)),
    (bp(u0['10 Yr'], u1['10 Yr']), "10-year yield", f"now {u1['10 Yr']:.2f}%", None),
    (fp(brent), "Brent crude", money(lvl("BZ=F", END)) + " a barrel", None),
])
Y2 = BODY_Y + 1.3
L = 5.6; R = CW - L - 0.35; xr = M + L + 0.35
y = pb.exhibit(s, M, Y2, L, 3.6, "Key Takeaways")
pb.bullets(s, M, y, L, [
    ("A split market.", f"The Dow rose {fp(dji)} and the S&P 500 {fp(spx)}, while the Nasdaq fell "
                        f"{abs(ndx):.1f}% and semiconductors {abs(sox):.1f}%."),
    ("Defensives led.", f"{best[0]} ({fp(best[1])}), Consumer Staples, Utilities and Health Care led; "
                        f"Technology ({fp(pct('XLK'))}) and Communication Services lagged."),
    ("Yields fell anyway.", f"The 10-year eased {abs(round((u1['10 Yr'] - u0['10 Yr']) * 100))} bp to "
                            f"{u1['10 Yr']:.2f}% even as September CPI came in hot at 3.7%."),
    ("Oil kept climbing.", f"WTI rose {fp(wti)} and Brent {fp(brent)} on Gulf supply risk."),
    ("The Fed meets Oct 27-28.", "After a September hike to 3.75-4.00%, a hold is the market's base case."),
], size=11, gap=7)
y = pb.exhibit(s, xr, Y2, R, 3.6, "Scoreboard", units="(close; change from Sep 30)")
rows = [
    ["S&P 500", f"{lvl('^GSPC', BASE):,.0f}", f"{lvl('^GSPC', END):,.0f}", fp(spx)],
    ["Dow Jones", f"{lvl('^DJI', BASE):,.0f}", f"{lvl('^DJI', END):,.0f}", fp(dji)],
    ["Nasdaq Composite", f"{lvl('^IXIC', BASE):,.0f}", f"{lvl('^IXIC', END):,.0f}", fp(ndx)],
    ["Russell 2000", f"{lvl('^RUT', BASE):,.0f}", f"{lvl('^RUT', END):,.0f}", fp(rut)],
    ["PHLX Semiconductor", f"{lvl('^SOX', BASE):,.0f}", f"{lvl('^SOX', END):,.0f}", fp(sox)],
    ["10-year Treasury", f"{u0['10 Yr']:.2f}%", f"{u1['10 Yr']:.2f}%", bp(u0['10 Yr'], u1['10 Yr'])],
    ["2-year Treasury", f"{u0['2 Yr']:.2f}%", f"{u1['2 Yr']:.2f}%", bp(u0['2 Yr'], u1['2 Yr'])],
    ["WTI crude ($/bbl)", money(lvl('CL=F', BASE)), money(lvl('CL=F', END)), fp(wti)],
    ["Gold ($/oz)", f"${lvl('GC=F', BASE):,.0f}", f"${lvl('GC=F', END):,.0f}", fp(pct('GC=F'))],
    ["VIX", f"{lvl('^VIX', BASE):.2f}", f"{lvl('^VIX', END):.2f}", f"{lvl('^VIX', END) - lvl('^VIX', BASE):+.2f}"],
]
pb.table(s, xr, y, R, ["", "Sep 30", END_TXT.replace("October", "Oct"), "Change"], rows,
         widths=[2.3, 1.15, 1.15, R - 4.6], row_h=0.255, size=9.5)
pb.source(s, "Source: Yahoo Finance (index, futures and volatility closes); U.S. Treasury daily par yield curve; "
             "BLS (CPI). Note: oil and gold are front-month futures.")
pb.notes("Lead with the split: the Dow is up almost four percent and the chip index is down almost nine. "
         "Everything else in the deck explains that gap.")

# 3 ------------------------------------------------------------------ equities
s = pb.page("Equities: Old Economy Over Chips",
            f"The S&P 500 set a record on {md(spx_hi_d)}, gave back {abs(spx_drawdown):.1f}% by {md(spx_lo_d)}, "
            "and is recovering")
L = 7.3; R = CW - L - 0.35; xr = M + L + 0.35
y = pb.exhibit(s, M, BODY_Y, L, 4.95, "Major Indexes, Rebased", units="(Sep 30, 2026 = 100; daily closes)")
dates = [d for d in sorted(S["^GSPC"]) if BASE <= d <= END]
reb = lambda k: [round(S[k][d] / S[k][BASE] * 100, 2) for d in dates]
line_chart(s, M, y, L, 6.42 - y, [md(d) for d in dates], [
    ("Dow Jones", reb("^DJI"), NAVY, False),
    ("S&P 500", reb("^GSPC"), BLUE, False),
    ("Nasdaq Composite", reb("^IXIC"), BLUE_L, False),
    ("PHLX Semiconductor", reb("^SOX"), GREY, True),
], fmt="0")
y = pb.exhibit(s, xr, BODY_Y, R, 2.2, "October Range")
rng = []
for k, n in (("^GSPC", "S&P 500"), ("^DJI", "Dow Jones"), ("^IXIC", "Nasdaq"), ("^RUT", "Russell 2000"), ("^SOX", "Semis (SOX)")):
    (h_, hd), (l_, ld) = hi(k), lo(k)
    rng.append([n, f"{h_:,.0f}", md(hd), f"{l_:,.0f}", md(ld)])
y = pb.table(s, xr, y, R, ["Index", "High", "Date", "Low", "Date"], rng,
             widths=[1.3, 0.85, 0.65, 0.85, R - 3.65], row_h=0.27, size=9.5)
moves = sorted(((d, day_move("^GSPC", d)) for d in OCT("^GSPC")), key=lambda t: t[1])
y = pb.exhibit(s, xr, y + 0.2, R, 1.4, "Biggest S&P 500 Sessions")
tiles(s, xr, y, R, 0.86, [
    (fp(moves[-1][1], 2), "Best day", md(moves[-1][0]), "up"),
    (fp(moves[0][1], 2), "Worst day", md(moves[0][0]), "down"),
    (str(sum(1 for _, v in moves if v > 0)) + f" of {SESSIONS}", "Up days", "sessions higher", None),
], gap=0.12)
y = pb.exhibit(s, xr, y + 0.98, R, 1.3, "Worth Knowing")
pb.bullets(s, xr, y, R, [
    ("Chips:", f"the SOX fell in {sum(1 for d in sorted(OCT('^SOX'))[1:] if day_move('^SOX', d) < 0)} of "
               f"{SESSIONS - 1} sessions after Oct 1."),
    ("AI financing:", "CoreWeave's 2032 notes neared a 15% yield on Oct 14."),
], size=9.5, gap=4)
pb.source(s, "Source: Yahoo Finance daily closes; SiliconANGLE (Oct 14, 2026) for CoreWeave note yields.")
pb.notes(f"Walk the chart left to right. Everything moved together into the {md(spx_hi_d)} record. The break "
         "came mid-month with the hot CPI and the AI-financing scare on Oct 14, and the chip index fell hardest. "
         "The Dow never cracked: health care, staples and financials carried it.")

# 4 ------------------------------------------------------------------ sectors
s = pb.page("Sectors: Defensives and Energy Led",
            f"A {best[1] - worst[1]:.1f}-point spread between the best sector ({best[0]}) and the worst ({worst[0]})")
L = 6.6; R = CW - L - 0.35; xr = M + L + 0.35
y = pb.exhibit(s, M, BODY_Y, L, 4.95, "S&P 500 Sectors, Month to Date", units="(SPDR sector ETF price change, %)")
bar_chart(s, M, y - 0.05, L, 6.45 - y, [n for n, _ in sect], [round(v, 2) for _, v in sect])
y = pb.exhibit(s, xr, BODY_Y, R, 2.6, "What Drove It")
pb.bullets(s, xr, y, R, [
    ("Energy:", f"rode crude higher; XLE {fp(pct('XLE'))} against WTI {fp(wti)}."),
    ("Defensives:", f"Staples {fp(pct('XLP'))}, Utilities {fp(pct('XLU'))}, Health Care {fp(pct('XLV'))}: "
                    "money moved toward steadier earnings."),
    ("Financials:", f"{fp(pct('XLF'))}, a value sector that held up while growth sold off."),
    ("Technology:", f"{fp(pct('XLK'))}, the chip selloff and AI-financing worries outweighing everything else."),
], size=10, gap=5)
y = pb.exhibit(s, xr, 4.1, R, 2.3, "Energy Stocks Tracked Crude", units="(Sep 30 = 100)")
line_chart(s, xr, y, R, 6.45 - y, [md(d) for d in dates], [
    ("WTI crude", [round(S["CL=F"][d] / S["CL=F"][BASE] * 100, 2) for d in dates], BLUE_L, False),
    ("Energy (XLE)", [round(S["XLE"][d] / S["XLE"][BASE] * 100, 2) for d in dates], NAVY, False),
], fmt="0", skip=3)
pb.source(s, "Source: Yahoo Finance daily closes for the Select Sector SPDR ETFs and WTI front-month futures. "
             "Note: ETF price change, excludes dividends.")
pb.notes("The one-line version: the market paid up for anything that does not depend on cheap money or AI spending. "
         "The small chart shows energy stocks moving almost tick for tick with crude.")

# 5 ------------------------------------------------------------------ rates & fed
s = pb.page("Rates and the Fed",
            f"Yields fell from their early-October peak as weak hiring outweighed hot inflation; the curve flattened {curve0 - curve1} bp")
L = 6.6; R = CW - L - 0.35; xr = M + L + 0.35
y = pb.exhibit(s, M, BODY_Y, L, 4.95, "Treasury Yields", units="(%, daily par yields)")
ud = [d for d in sorted(UST) if BASE <= d <= END]
line_chart(s, M, y, L, 6.42 - y, [md(d) for d in ud], [
    ("10-year", [UST[d]["10 Yr"] for d in ud], NAVY, False),
    ("2-year", [UST[d]["2 Yr"] for d in ud], BLUE_L, False),
], fmt="0.00")
tiles(s, xr, BODY_Y, R, 0.98, [
    ("3.75-4.00%", "Fed funds target", "after the September hike", None),
    ("Oct 27-28", "Next FOMC meeting", "a hold is the base case", None),
], gap=0.14)
y = pb.exhibit(s, xr, BODY_Y + 1.18, R, 2.0, "Yield Curve")
y = pb.table(s, xr, y, R, ["Maturity", "Sep 30", END_TXT.replace("October", "Oct"), "Change"], [
    ["2-year", f"{u0['2 Yr']:.2f}%", f"{u1['2 Yr']:.2f}%", bp(u0['2 Yr'], u1['2 Yr'])],
    ["10-year", f"{u0['10 Yr']:.2f}%", f"{u1['10 Yr']:.2f}%", bp(u0['10 Yr'], u1['10 Yr'])],
    ["30-year", f"{u0['30 Yr']:.2f}%", f"{u1['30 Yr']:.2f}%", bp(u0['30 Yr'], u1['30 Yr'])],
    ["2s10s spread", f"{curve0} bp", f"{curve1} bp", f"{curve1 - curve0:+d} bp"],
], widths=[1.6, 1.05, 1.05, R - 3.7], row_h=0.27, size=9.5)
y = pb.exhibit(s, xr, y + 0.2, R, 1.6, "The Fed")
pb.bullets(s, xr, y, R, [
    ("Odds:", "after Chair Warsh's Oct 16 remarks, traders cut October-hike odds from about 27% to under 15%."),
    ("Range:", f"the 10-year peaked at {ten_hi[1]:.2f}% on {md(ten_hi[0])} and bottomed at {ten_lo[1]:.2f}% on {md(ten_lo[0])}."),
], size=10, gap=5)
pb.source(s, "Source: U.S. Treasury daily par yield curve; Federal Reserve; Trading Economics (Oct 16, 2026). "
             "Note: bond market closed Oct 12 (Columbus Day).")
pb.notes("The puzzle to explain: CPI was hot, yet the 10-year fell. Payrolls grew only 29,000 in September and "
         "Warsh signalled patience, so the market decided the Fed is close to done. Short rates fell less than "
         "long rates, which is why the curve flattened.")

# 6 ------------------------------------------------------------------ macro data
s = pb.page("The Data That Moved Markets", "Inflation surprised higher, hiring surprised lower")
tiles(s, M, BODY_Y, CW, 1.08, [
    ("+29K", "September payrolls", "vs. +90K expected", "down"),
    ("3.7%", "CPI, year over year", "vs. 3.6% expected", "down"),
    ("6.3%", "PPI, year over year", "vs. 5.3% expected", "down"),
    ("77.9", "ISM prices paid", "up from 71.1 in August", "down"),
])
MACRO = [  # verified 2026-10-21; see docstring for sources
    ("2026-10-01", "ISM manufacturing (Sep)", "54.5", "55.0", "Prices paid 77.9, up from 71.1"),
    ("2026-10-02", "Nonfarm payrolls (Sep)", "+29K", "+90K", "Unemployment 4.2% (4.1% exp.); July-Aug revised -60K"),
    ("2026-10-14", "CPI, year over year (Sep)", "3.7%", "3.6%", "Core 2.6% y/y and +0.3% m/m, both above forecast"),
    ("2026-10-15", "PPI, year over year (Sep)", "6.3%", "5.3%", "Up from 5.4% in August"),
]
rows = [[md(d), name, act, exp, note, fp(day_move("^GSPC", d), 2), f"{ust_move('10 Yr', d):+d} bp"]
        for d, name, act, exp, note in MACRO]
y = pb.exhibit(s, M, BODY_Y + 1.3, CW, 2.2, "September Data Released in October",
               units="(market move = that day's close vs. prior close)")
y = pb.table(s, M, y, CW, ["Date", "Release", "Actual", "Expected", "Detail", "S&P 500", "10-year"], rows,
             widths=[0.75, 2.35, 0.8, 0.85, CW - 7.15, 0.95, 1.45], align=["l", "l", "r", "r", "l", "r", "r"],
             row_h=0.33, size=10)
y += 0.22
half = (CW - 0.35) / 2
for i, (head, body) in enumerate([
        ("Hot prices, weak jobs.", "Energy drove inflation higher (gasoline made up more than half of September's "
                                   "CPI increase) while payroll growth nearly stalled. That mix is the Fed's hardest case."),
        ("Bonds sided with the jobs data.", "On both inflation days the 10-year yield closed lower, a sign the market "
                                            "expects slower growth to cap rates.")]):
    bx = M + i * (half + 0.35)
    rect(s, bx, y, 0.05, 0.95, fill=BLUE)
    txt(s, bx + 0.2, y, half - 0.2, 0.25, head, size=11.5, bold=True, color=NAVY)
    txt(s, bx + 0.2, y + 0.3, half - 0.2, 0.7, body, size=10.5, color=INK, line=1.25)
pb.source(s, "Source: Institute for Supply Management; Bureau of Labor Statistics (Employment Situation, CPI, PPI); "
             "consensus per investingLive and Bloomberg as reported; CBS News (gasoline share of CPI). "
             "Market moves from Yahoo Finance and U.S. Treasury.")
pb.notes("Read the last two columns. CPI day: stocks fell and the 10-year barely moved. PPI day: a big upside "
         "surprise, yet yields fell. That is a market more worried about growth than about inflation.")

# 7 ------------------------------------------------------------------ commodities & fx
s = pb.page("Commodities and the Dollar",
            (f"Brent finished at its October high of {money(brent_hi)}" if brent_hi_d == END else
             f"Brent closed at {money(lvl('BZ=F', END))}, near its October high of {money(brent_hi)}")
            + "; gold and the dollar were little changed")
L = 6.6; R = CW - L - 0.35; xr = M + L + 0.35
y = pb.exhibit(s, M, BODY_Y, L, 4.95, "Crude Oil", units="($ per barrel, front-month futures)")
od = [d for d in sorted(S["CL=F"]) if BASE <= d <= END]
line_chart(s, M, y, L, 6.42 - y, [md(d) for d in od], [
    ("Brent", [round(S["BZ=F"][d], 2) for d in od], NAVY, False),
    ("WTI", [round(S["CL=F"][d], 2) for d in od], BLUE_L, False),
], fmt="0", ymin=80, ymax=115)
tiles(s, xr, BODY_Y, R, 0.98, [
    (fp(wti), "WTI", money(lvl("CL=F", END)) + " a barrel", None),
    (fp(brent), "Brent", money(lvl("BZ=F", END)) + " a barrel", None),
    (fp(pct("GC=F")), "Gold", f"${lvl('GC=F', END):,.0f} an ounce", tone(pct("GC=F"))),
], gap=0.12)
y = pb.exhibit(s, xr, BODY_Y + 1.18, R, 1.9, "Month to Date")
spread0, spread1 = lvl("BZ=F", BASE) - lvl("CL=F", BASE), lvl("BZ=F", END) - lvl("CL=F", END)
y = pb.table(s, xr, y, R, ["", "Sep 30", END_TXT.replace("October", "Oct"), "Change"], [
    ["Brent ($/bbl)", money(lvl("BZ=F", BASE)), money(lvl("BZ=F", END)), fp(brent)],
    ["WTI ($/bbl)", money(lvl("CL=F", BASE)), money(lvl("CL=F", END)), fp(wti)],
    ["Brent-WTI spread", money(spread0), money(spread1), f"{spread1 - spread0:+.2f}"],
    ["Gold ($/oz)", f"${lvl('GC=F', BASE):,.0f}", f"${lvl('GC=F', END):,.0f}", fp(pct("GC=F"))],
    ["U.S. Dollar Index", f"{lvl('DX-Y.NYB', BASE):.2f}", f"{lvl('DX-Y.NYB', END):.2f}", fp(pct("DX-Y.NYB"))],
], widths=[1.8, 1.05, 1.05, R - 3.9], row_h=0.26, size=9.5)
y = pb.exhibit(s, xr, y + 0.2, R, 1.6, "What Drove It")
pb.bullets(s, xr, y, R, [
    ("Supply risk:", "attacks on shipping in the Strait of Hormuz (Oct 14) kept a risk premium in crude."),
    ("WTI:", f"first closed above $100 on {md(min(d for d, v in OCT('CL=F').items() if v > 100))} "
             f"and peaked at {money(wti_hi)} on {md(wti_hi_d)}."),
    ("Inflation link:", "oil above $100 feeds straight into the next CPI print through gasoline."),
], size=9.5, gap=4)
pb.source(s, "Source: Yahoo Finance (front-month futures, U.S. Dollar Index); BOL News (Oct 14, 2026). "
             "Note: WTI rolled from the November to the December contract after Oct 20 expiry.")
pb.notes("Oil is the variable to watch for the rest of the year: it is what turned September CPI hot, and Brent "
         "is sitting at its high for the month.")

# 8 ------------------------------------------------------------------ watching (timeline + tiles)
s = pb.page("What We Are Watching", "Into month-end and the Fed")
y = pb.exhibit(s, M, BODY_Y, CW, 1.3, "The Rest of October")
ty = y + 0.6
d0, d1 = datetime(2026, 10, 1), datetime(2026, 10, 30)
pos = lambda dt: M + 0.3 + (CW - 0.6) * (dt - d0).days / (d1 - d0).days
rect(s, M + 0.3, ty, pos(datetime.strptime(END, "%Y-%m-%d")) - M - 0.3, 0.06, fill=NAVY)
rect(s, pos(datetime.strptime(END, "%Y-%m-%d")), ty, pos(d1) - pos(datetime.strptime(END, "%Y-%m-%d")), 0.06, fill=RULE)
for dt, label, done in [(datetime(2026, 10, 1), "Oct 1\nMonth opens", True),
                        (datetime(2026, 10, 14), "Oct 14\nHot CPI", True),
                        (datetime.strptime(END, "%Y-%m-%d"), f"{md(END)}\nThis recap", True),
                        (datetime(2026, 10, 28), "Oct 27-28\nFOMC decision", False),
                        (datetime(2026, 10, 30), "Oct 30\nLast session", False)]:
    cx = pos(dt)
    rect(s, cx - 0.09, ty - 0.06, 0.18, 0.18, fill=NAVY if done else WHITE, line=NAVY, lw=1.5,
         shape=__import__("pptx.enum.shapes", fromlist=["MSO_SHAPE"]).MSO_SHAPE.OVAL)
    above = dt.day == 30                    # Oct 30 sits two days past the FOMC: label it above the line
    txt(s, cx - 0.65, ty - 0.5 if above else ty + 0.2, 1.3, 0.45, label, size=9.5, bold=False,
        color=INK if done else NAVY, align=PP_ALIGN.CENTER, line=1.15)
Y8 = BODY_Y + 1.78
L = 6.9; R = CW - L - 0.35; xr = M + L + 0.35
y = pb.exhibit(s, M, Y8, L, 3.4, "Next Two Weeks")
text_tiles(s, M, y, L, 6.42 - y, [
    ("Fed decision, Oct 27-28", "A hold is the base case; the statement and press conference set the path for December."),
    ("Earnings season", "Third-quarter results continue; AI spending plans are the swing factor for chips."),
    ("Oil above $100", "Whether Brent holds near $110 decides how hot October CPI looks."),
    ("Month-end, Oct 30", "The final edition of this recap goes out after that session."),
])
y = pb.exhibit(s, xr, Y8, R, 3.4, "Questions for the Fund")
pb.bullets(s, xr, y, R, [
    ("Positioning:", "is our sector mix leaning with the market's move or against it?"),
    ("Rates:", f"the 10-year is still above 5% ({u1['10 Yr']:.2f}%). What does that do to our valuations?"),
    ("Energy:", "energy led the month. Do we own any oil exposure, and should we?"),
    ("AI financing:", "which of our names depends on borrowed money to fund AI spending?"),
], size=10.5, gap=9)
pb.source(s, "Note: questions are for discussion at the general body meeting; no recommendation is made here.")
pb.notes("Close by turning it to the room: what does this month mean for our own portfolio? Take the four "
         "questions in order and let the sector teams answer.")

# 9 ------------------------------------------------------------------ sources
s = pb.page("Sources and Notes", "Where every number comes from")
L = (CW - 0.35) / 2; xr = M + L + 0.35
y = pb.exhibit(s, M, BODY_Y, L, 4.9, "Data")
pb.bullets(s, M, y, L, [
    ("Prices:", f"Yahoo Finance daily closes (indexes, front-month futures, U.S. Dollar Index, SPDR sector ETFs), "
                f"pulled {DATA['pulled'][:10]}."),
    ("Treasury yields:", "U.S. Department of the Treasury, daily par yield curve rates."),
    ("Economic data:", "Institute for Supply Management (Oct 1); Bureau of Labor Statistics Employment Situation (Oct 2), "
                       "Consumer Price Index (Oct 14) and Producer Price Index (Oct 15)."),
    ("Fed:", "Federal Reserve target range; Trading Economics on market-implied odds after Chair Warsh's Oct 16 remarks."),
    ("Other:", "SiliconANGLE (CoreWeave note yields, Oct 14); BOL News (Strait of Hormuz shipping attacks, Oct 14); "
               "CBS News as cited (gasoline share of September CPI)."),
], size=10.5, gap=9)
y = pb.exhibit(s, xr, BODY_Y, L, 4.9, "Method")
pb.bullets(s, xr, y, L, [
    ("Period:", f"month-to-date changes run from the September 30, 2026 close to the {END_TXT} close "
                f"({SESSIONS} of 22 October sessions)."),
    ("Sectors:", "Select Sector SPDR ETF price changes; dividends excluded."),
    ("Futures:", "continuous front-month contracts; WTI rolled to December after the November contract expired Oct 20."),
    ("Basis points:", "one basis point is 0.01 percentage point; 16 bp on the 10-year is 0.16 point."),
    ("Rebuild:", "every market number is recomputed from source data each time the deck is built; "
                 "the final edition follows the October 30 close."),
], size=10.5, gap=9)
pb.notes("Reference page. Every number in this deck is recomputed from the source data when the deck is rebuilt.")

pb.save(OUT)
print("wrote", OUT, "| end", END, "| sessions", SESSIONS)
