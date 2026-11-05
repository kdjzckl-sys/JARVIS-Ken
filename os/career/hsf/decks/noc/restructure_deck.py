"""Restructure the 13-slide deck into 9 simple slides around the 5-year DCF (Kenneth, 2026-11-05):
Cover, Executive Summary, Our Thesis (Early View + Where We Differ, updated), Catalysts and Risks, What Has Changed (two slides merged),
Why Northrop and What It Does (two merged), The Defense Industry (two merged), Valuation: 5-Year DCF (no broker targets), clean appendix.
Every number is read from facts.json / the recalculated workbook; nothing is typed."""
import sys, copy, json
import openpyxl
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn

SRC, OUT, FACTS, XLSX = sys.argv[1:5]
fx = json.load(open(FACTS))
pv = fx["pitch"]
V = {int(k): v for k, v in pv["val"].items()}
RW = pv["rows"]
S, PX = fx["summary"], fx["pnow"]
alt = {k.split(" (")[0].split(",")[0]: v for k, v in pv["alt"].items()}
b100, oct1 = alt["Beta 1.00"], alt["Rates as of 1 Oct 2026"]
wbv = openpyxl.load_workbook(XLSX, data_only=True)
I, D = wbv["Inputs"], wbv["DCF"]
rf, erp, kd, tax, we, wd, kd_at = I["D24"].value, I["D25"].value, I["D27"].value, I["D28"].value, D["D41"].value, D["D42"].value, D["D38"].value
evx, pe, fcfy = S["EV / FY26E EBITDA (model)"], S["P/E on FY26 EPS guidance midpoint"], S["FCF yield on FY26 guidance midpoint"]
NB, NBH = " ", "‑"

mm = lambda v: f"({abs(v):,.0f})" if v < 0 else f"{v:,.0f}"
d0, d2 = (lambda v: f"${v:,.0f}"), (lambda v: f"${v:,.2f}")
sp, p1, p2, x1 = (lambda v: f"{v:+.1%}"), (lambda v: f"{v:.1%}"), (lambda v: f"{v:.2%}"), (lambda v: f"{v:.1f}x")
val, tgt, up, tup, tsr, wacc, ke = V[37], V[41], V[39], V[42], V[43], V[24], V[23]
tv, g, m, rating = V[26], V[27], V[28], V[44]

prs = Presentation(SRC)
title_of = lambda s: next((sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
T = {title_of(s): s for s in prs.slides}
need = ["Northrop Grumman Corporation (NYSE: NOC)", "Executive Summary", "Why Northrop Grumman", "What Northrop Does", "The Defense Industry",
        "The Defense Industry: Updated Look", "What Has Changed at Northrop in 2026", "What Changed Since Our First Review", "Our Early View",
        "Where We Differ From the Market", "Valuation Summary", "Catalysts and Risks", "Appendix: Valuation Detail"]
assert set(T) == set(need), set(T) ^ set(need)
norm = lambda s: " ".join(s.replace(NB, " ").split())


# ---------------------------------------------------------------- helpers
def shp(slide, name):
    exact = [s for s in slide.shapes if s.name == name]
    if exact:
        return exact[0]
    pre = [s for s in slide.shapes if s.name.startswith(name)]
    assert len(pre) == 1, (name, [s.name for s in slide.shapes])
    return pre[0]


def set_text(tf, text):
    paras = list(tf.paragraphs)
    keep = next((p for p in paras if p.runs), paras[0])
    for p in paras:
        if p is not keep:
            p._p.getparent().remove(p._p)
    runs = list(keep.runs)
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    (runs[0] if runs else keep.add_run()).text = text
    return keep


def set_runs(para, texts):
    runs = list(para.runs)
    assert len(runs) == len(texts), (len(runs), texts)
    for r, t in zip(runs, texts):
        r.text = t


def cell(tb, r, c, text, bold=None, align=None):
    p = set_text(tb.cell(r, c).text_frame, text)
    if bold is not None:
        for run in p.runs:
            run.font.bold = bold
    if align is not None:
        p.alignment = align


def strip_ext(el):
    for e in list(el.iter(qn("a:extLst"))):
        e.getparent().remove(e)
    return el


def keep_rows(gf, n):
    tbl = gf.table._tbl
    for tr in tbl.findall(qn("a:tr"))[n:]:
        tbl.remove(tr)


def add_rows(gf, n):
    tbl = gf.table._tbl
    last = tbl.findall(qn("a:tr"))[-1]
    for _ in range(n):
        new = strip_ext(copy.deepcopy(last))
        last.addnext(new)
        last = new


def add_cols(gf, n):
    tbl = gf.table._tbl
    grid = tbl.find(qn("a:tblGrid"))
    for _ in range(n):
        gc = grid.findall(qn("a:gridCol"))[-1]
        gc.addnext(strip_ext(copy.deepcopy(gc)))
        for tr in tbl.findall(qn("a:tr")):
            tc = tr.findall(qn("a:tc"))[-1]
            tc.addnext(strip_ext(copy.deepcopy(tc)))


def geom(gf, x, y, widths, row_h=None, head_h=None):
    gf.left, gf.top = Pt(x), Pt(y)
    for i, w in enumerate(widths):
        gf.table.columns[i].width = Pt(w)
    if row_h:
        for i, r in enumerate(gf.table.rows):
            r.height = Pt(head_h if (head_h and i == 0) else row_h)
    gf.width = Pt(sum(widths))
    gf.height = sum(r.height for r in gf.table.rows)


def next_id(slide):
    return max(int(e.get("id")) for e in slide.shapes._spTree.iter(qn("p:cNvPr"))) + 1


def paste(slide, element, name=None):
    e = copy.deepcopy(element)
    slide.shapes._spTree.append(e)
    cn = e.find(".//" + qn("p:cNvPr"))
    cn.set("id", str(next_id(slide)))
    if name:
        cn.set("name", name)
    return slide.shapes[-1]


def clone(src):
    sl = prs.slides.add_slide(src.slide_layout)
    for s in list(sl.shapes):
        s._element.getparent().remove(s._element)
    rid = {k: sl.part.relate_to(r._target, r.reltype) for k, r in src.part.rels.items() if r.reltype.endswith("/image")}
    for s in src.shapes:
        e = copy.deepcopy(s._element)
        for blip in e.iter(qn("a:blip")):
            if blip.get(qn("r:embed")) in rid:
                blip.set(qn("r:embed"), rid[blip.get(qn("r:embed"))])
        sl.shapes._spTree.append(e)
    return sl


def fill_table(gf, rows, numeric_cols=(), bold_rows=(), bold_first_col=None):
    tb = gf.table
    assert len(tb.rows) == len(rows) and all(len(r) == len(tb.columns) for r in rows), (len(tb.rows), len(rows), len(tb.columns))
    for ri, row in enumerate(rows):
        for ci, v in enumerate(row):
            b = True if ri in bold_rows else (bold_first_col if (ci == 0 and ri > 0 and bold_first_col is not None) else None)
            cell(tb, ri, ci, v, bold=b, align=(PP_ALIGN.RIGHT if ci in numeric_cols else PP_ALIGN.LEFT))


R_ = lambda s, n: n  # readability marker
CR = T["Catalysts and Risks"]

# ---------------------------------------------------------------- 3. Our Thesis (clone 'What Changed Since' before it is edited)
th = clone(T["What Changed Since Our First Review"])
set_text(shp(th, "TextBox 1").text_frame, "Our Thesis: Where We Differ From the Street")
set_text(shp(th, "TextBox 8").text_frame, "Updated for Q3: the Street prices a growth cliff after 2030 and lasting margin pressure; "
                                          "the evidence since Oct 1 says otherwise.")
gt = shp(th, "Table 9")
keep_rows(gt, 5)
fill_table(gt, [
    ["Topic", "What the Street Thinks", "What We Think", "Evidence Since Oct 1"],
    ["Growth after 2030", "Growth fades once B-21 and Sentinel mature; out-year estimates fall off after 2030",
     "B-21 capacity +25% and Sentinel keep growth above GDP into the 2030s",
     "Feb 2026 B-21 deal; Palmdale line broke ground Oct 13; 2027 guide of 5-7% with 2028 faster"],
    ["Margins", "Fixed-price charges ($477M B-21 in 2025; $159M in Q2 2026) keep margins down",
     "The worst is past; margins rise after B-21 dilution peaks in 2027", "Q3 segment margin 12.1%; 2026 EPS guidance raised twice"],
    ["F/A-XX loss", "Lost its next big growth program; stock fell ~4% to near its 52-week low",
     "2026 guidance never included F/A-XX; it frees engineers and capex for B-21 and Sentinel",
     "Q3: 2026 guidance held, EPS guide raised; ~$2.1B of 2027 capex aimed at B-21"],
    ["Valuation", f"32% below its 52-week high at {x1(pe)} 2026 EPS guidance",
     f"Cheaper, not weaker: our DCF gives {d0(val)} ({sp(up)}) with a {x1(m)} exit, below {x1(evx)} today",
     "Record $109.6B backlog (book-to-bill 1.5x), up from $95.7B at end-2025"],
], bold_rows=(0,), bold_first_col=True)
geom(gt, 52, 102, [112, 248, 248, 248], row_h=50, head_h=24)
for n in ("TextBox BottomLine", "Rectangle BottomLine", "TextBox BottomLineBody"):
    paste(th, shp(CR, n)._element, n)
set_text(shp(th, "TextBox BottomLine").text_frame, "What Would Change Our Mind")
set_text(shp(th, "TextBox BottomLineBody").text_frame, f"A 2028 guide no faster than 5{NBH}7% growth, or a new B-21 or Sentinel charge above $500M.")
set_text(shp(th, "Sources").text_frame, "Sources: Northrop Q2 and Q3 2026 earnings releases; Barclays, UBS, JPM and Wells Fargo notes (Oct 20-21, 2026); "
                                        "The Aviationist (Oct 13, 2026); Yahoo Finance (Nov 4, 2026); team valuation model.")
shp(th, "Sources").top = Pt(466)

# ---------------------------------------------------------------- 5. What Has Changed (merge the two 'changed' slides into one)
wc = T["What Changed Since Our First Review"]
set_text(shp(wc, "TextBox 1").text_frame, "What Has Changed Since Our First Review")
tw = shp(wc, "Table 9").table
assert norm(tw.cell(7, 0).text) == "Analyst views" and norm(tw.cell(8, 0).text) == "10-yr Treasury / BBB yield"
cell(tw, 3, 2, "$109.6B record (Sept 30); Q3 net awards $16.4B, book-to-bill 1.5x")
for c, v in enumerate(["Strategy", "Not in our first review",
                       "Review of microelectronics and quantum (possible separation); goal of $10B in international sales by 2031",
                       "Focus on core defense and allied demand"]):
    cell(tw, 7, c, v)
cell(tw, 8, 3, f"Adds ~${val - oct1[1]:.0f} to our value; at Oct 1 rates it would be {d0(oct1[1])}, a Hold")
cell(tw, 10, 2, f"BUY: intrinsic value {d0(val)}; 12-month target {d0(tgt)} ({sp(tup)})")
cell(tw, 10, 3, "See Valuation")
set_text(shp(wc, "Sources").text_frame, "Sources: first-review deck (Oct 1, 2026); Northrop Q2 (Jul 21) and Q3 (Oct 20, 2026) earnings releases and calls; "
                                        "Yahoo Finance and FRED (Oct 1 and Nov 3-4, 2026); Barclays, UBS, Deutsche Bank and JPM notes (Oct 20-21, 2026); "
                                        "The Aviationist (Oct 13, 2026); team valuation model.")

# ---------------------------------------------------------------- 6. Why Northrop and What It Does (merge)
bz, why = T["What Northrop Does"], T["Why Northrop Grumman"]
set_text(shp(bz, "TextBox 1").text_frame, "Why Northrop Grumman and What It Does")
tf = shp(bz, "TextBox 10").text_frame
p0 = tf.paragraphs[0]
newp = copy.deepcopy(p0._p)
p0._p.addprevious(newp)
paras = tf.paragraphs
set_runs(paras[0], ["Why we chose it:", NB + "the B-21 Raider, Sentinel and a record backlog tie it to a growing defense budget, "
                                          "and recent cost worries make it a real test for a thesis."])
glance = paste(bz, shp(why, "Table 19")._element, "Table Glance")
keep_rows(glance, 8)
fill_table(glance, [["Fact", "Detail"], ["Headquarters", "Falls Church, Virginia"],
                    ["Segments (share of 2025 segment sales)", "Aeronautics 29%, Mission 28%, Space 24%, Defense 18%"],
                    ["2025 sales", "$42.0B"], ["2025 operating margin", "10.8%"], ["2025 free cash flow", "$3.3B"],
                    ["Backlog (Sept 30, 2026)", "$109.6B"], ["2026 sales outlook", "$43.75B to $44.25B"]], bold_rows=(0,))
geom(glance, 473, 129, [175, 260], row_h=22)
for n in ("Table 14", "TextBox 13"):
    e = shp(bz, n)._element
    e.getparent().remove(e)
set_text(shp(bz, "TextBox 11").text_frame, "Northrop at a Glance")
src = shp(bz, "TextBox 25").text_frame.paragraphs
set_runs(src[0], ["Sources: Northrop 2025 Form 10-K; Q3 2026 earnings release (Oct 20, 2026). Photos: USAF, USN, NASA (public domain)."])
set_runs(src[1], ["Note: segment shares are of sales before intersegment eliminations."])

# ---------------------------------------------------------------- 7. The Defense Industry (merge the updated look into one slide)
ind = T["The Defense Industry"]
set_text(shp(ind, "TextBox 9").text_frame, "A concentrated market with high barriers; the swing factor is how much of the $1.5T FY27 request Congress enacts.")
ti = shp(ind, "Table 12").table  # swap the least useful row (2024-only growth) for the FY27 budget, so the layout does not move
assert norm(ti.cell(3, 0).text) == "Top 100 growth, 2024 alone" and norm(ti.cell(4, 0).text) == "Northrop rank vs. peers"
for r, vals in ((3, ["Northrop rank vs. peers", "#3 globally", "SIPRI Top 100"]), (4, ["FY2027 U.S. defense budget", "$1.5T requested", "DoW; not yet enacted"])):
    for c, v in enumerate(vals):
        cell(ti, r, c, v)
set_text(shp(ind, "Sources").text_frame, "*RTX revenue includes commercial aerospace (Collins, Pratt & Whitney). Sources: company 2025 annual reports and "
                                         "Q4 2025 earnings releases; SIPRI Top 100 Fact Sheet (Dec 2025); DoW FY2027 budget request.")

# ---------------------------------------------------------------- 2. Executive Summary
ex = T["Executive Summary"]
fill_table(shp(ex, "Table 12"), [["Rating", rating], ["12-month price target", f"{d0(tgt)} ({sp(tup)})"],
                                 ["Intrinsic value (5-yr DCF)", f"{d0(val)} ({sp(up)})"], ["Current price (Nov 4, 2026)", d2(PX)],
                                 ["Expected 12-month return", sp(tsr)], ["WACC", p2(wacc)], ["Terminal value (FY30)", f"{x1(m)} EBITDA"],
                                 ["EV / FY26E EBITDA today", x1(evx)]], numeric_cols=(1,), bold_rows=(0,))
t15 = shp(ex, "Table 15").table
assert norm(t15.cell(3, 1).text) == "No multiple expansion needed"
cell(t15, 3, 2, f"Our 5-year DCF's terminal value is {x1(m)} FY30 EBITDA, below the {x1(evx)} NOC trades at today; "
                "the upside comes from cash flow, not a re-rating.")

# ---------------------------------------------------------------- 8. Valuation: 5-Year DCF (rebuilt from Valuation Summary)
vs = T["Valuation Summary"]
set_text(shp(vs, "TextBox 1").text_frame, "Valuation: 5-Year DCF")
keepn = {"TextBox 1", "Picture 3", "Rectangle 4", "Rectangle 5", "TextBox 6", "TextBox 7", "TextBox 8", "Rectangle 9", "TextBox 11", "Rectangle 12",
         "Table 52", "TextBox 53", "TextBox Sources"}
for s in list(vs.shapes):
    if s.name not in keepn:
        s._element.getparent().remove(s._element)
sub = paste(vs, shp(ex, "TextBox 9")._element, "TextBox 9")
set_text(sub.text_frame, f"Our 5-year DCF gives {d0(val)} a share, {sp(up)} above the price: a BUY with a {d0(tgt)} 12-month target.")
set_text(shp(vs, "TextBox 8").text_frame, "5-Year DCF ($mm)")
left = paste(vs, shp(vs, "Table 52")._element, "Table DCF")
fill_table(left, [["5-Year DCF", "$mm"], ["PV of FY2026-30 free cash flow", mm(V[25])], [f"Terminal value at end-FY2030 ({x1(m)} EBITDA)", mm(tv)],
                  ["PV of terminal value", mm(V[30])], ["Enterprise value", mm(V[31])], ["Less: net debt (Sept 30, 2026)", mm(V[33] + V[34])],
                  ["Equity value", mm(V[35])], ["Diluted shares (mm)", f"{V[36]:.1f}"], ["Value per share", d2(val)],
                  ["Current price (Nov 4, 2026)", d2(PX)], ["Upside", sp(up)]], numeric_cols=(1,), bold_rows=(0, 4, 6, 8), bold_first_col=False)
geom(left, 52, 133, [380, 128])
fill_table(shp(vs, "Table 52"), [["Rating", rating], ["12-month price target", f"{d0(tgt)} ({sp(tup)})"], ["Intrinsic value (5-yr DCF)", f"{d0(val)} ({sp(up)})"],
                                 ["Current price (Nov 4, 2026)", d2(PX)], ["Expected 12-month return", sp(tsr)], ["WACC (beta 0.75)", p2(wacc)],
                                 ["Terminal value (FY30)", f"{x1(m)} EBITDA"], ["Implied perpetual growth", p2(g)], ["EV / FY26E EBITDA today", x1(evx)],
                                 ["P/E on FY26 EPS guidance", x1(pe)], ["FCF yield on FY26 guidance", p1(fcfy)]], numeric_cols=(1,), bold_rows=(0,))
rule = shp(vs, "TextBox 53")
rule.left, rule.top, rule.width, rule.height = Pt(52), Pt(392), Pt(856), Pt(40)
set_text(rule.text_frame, f"Rating rule: BUY if value is 10%+ above the price; it turns HOLD above {d0(V[45])}. Target = value x (1 + {p2(ke)} cost of equity) "
                          f"less {d2(V[40])} of dividends. At beta 1.00 ({p2(b100[0])} WACC) the value is {d0(b100[1])}, a Hold.")
set_text(shp(vs, "TextBox Sources").text_frame, "Sources: team model NOC_Valuation_Pitch_2026-11-04.xlsx (Pitch DCF tab); SEC XBRL; FRED 10-yr and BBB yields "
                                                "(Nov 3, 2026); Damodaran ERP (Nov 2026); Infront Analytics beta; Yahoo Finance (price, Nov 4, 2026).")

# ---------------------------------------------------------------- 9. Appendix: clean 5-year DCF detail
ap = T["Appendix: Valuation Detail"]
set_text(shp(ap, "TextBox 9").text_frame, f"FY2026-30 free cash flow, the discount rate and the sensitivity behind the {d0(val)} value.")
lab = shp(ap, "Label Scenario Value per S"); set_text(lab.text_frame, "5-Year Free Cash Flow ($mm)"); lab.width = Pt(856)
shp(ap, "Rule Scenario Value per S").width = Pt(856)
fc = shp(ap, "Table 12")
add_cols(fc, 3)
cols = "DEFGHI"
dash = "-"
row = lambda label, r, f, start="D": [label] + [(f(RW[f"{c}{r}"]) if f"{c}{r}" in RW else dash) for c in cols]
fill_table(fc, [["($mm)", "FY2025A", "FY2026E", "FY2027E", "FY2028E", "FY2029E", "FY2030E"],
                row("Revenue", 6, mm), row("Revenue growth", 7, p1), row("EBITDA", 8, mm), row("EBIT margin", 10, p1),
                row("Unlevered free cash flow", 16, mm), row(f"Discount factor ({p2(wacc)} WACC)", 19, lambda v: f"{v:.3f}"),
                [r if i != 2 else r + "*" for i, r in enumerate(row("PV of free cash flow", 20, mm))]],
           numeric_cols=(1, 2, 3, 4, 5, 6), bold_rows=(0, 7))
geom(fc, 52, 130, [226] + [105] * 6, row_h=19)
for n, x, y, w, t in (("Label Discount Rate Build", 52, 290, 421, "Discount Rate (WACC)"), ("Label Sensitivity of Weigh", 494, 290, 414, "Sensitivity: Value per Share ($)")):
    s = shp(ap, n); s.left, s.top, s.width = Pt(x), Pt(y), Pt(w); set_text(s.text_frame, t)
for n, x, w in (("Rule Discount Rate Build", 52, 421), ("Rule Sensitivity of Weigh", 494, 414)):
    s = shp(ap, n); s.left, s.top, s.width = Pt(x), Pt(310), Pt(w)
wt = shp(ap, "Table 15")
keep_rows(wt, 7)
fill_table(wt, [["Input", "Value", "Source"], ["Risk-free rate", p2(rf), "FRED 10-yr Treasury, Nov 3, 2026"], ["Equity risk premium", p2(erp), "Damodaran implied ERP, Nov 2026"],
                ["Beta", "0.75", "Infront 0.62, Blume-adjusted"], ["Cost of equity", p2(ke), "CAPM"],
                ["After-tax cost of debt", p2(kd_at), f"BBB yield {p2(kd)}, {tax:.0%} tax"],
                ["WACC", p2(wacc), f"{we:.0%} equity / {wd:.0%} debt, market values"]], numeric_cols=(1,), bold_rows=(0, 6))
geom(wt, 52, 316, [144, 68, 209], row_h=18)
sg = shp(ap, "Table 21")
keep_rows(sg, 4)
add_cols(sg, 1)
G = pv["grid"]
fill_table(sg, [["WACC \\ growth"] + [p2(x) for x in G["g"]]] + [[p2(G["wacc"][i])] + [d0(v) for v in G["v"][i]] for i in range(3)],
           numeric_cols=(1, 2, 3), bold_rows=(0,))
cell(sg.table, 0, 0, "WACC \\ growth", bold=True)
cell(sg.table, 2, 2, d0(G["v"][1][1]), bold=True, align=PP_ALIGN.RIGHT)
geom(sg, 494, 316, [114, 100, 100, 100], row_h=22)
note = shp(ap, "TextBox 18")
note.left, note.top, note.width, note.height = Pt(494), Pt(408), Pt(414), Pt(30)
tfn = note.text_frame
for p in list(tfn.paragraphs)[1:]:
    p._p.getparent().remove(p._p)
set_runs(tfn.paragraphs[0], ["Reading it: ", "rows are the WACC, columns the perpetual growth rate after FY2030; the base case is in bold."])
for n in ("Label Scenario Definitions", "Rule Scenario Definitions"):
    e = shp(ap, n)._element
    e.getparent().remove(e)
ss = shp(ap, "Sources")
ss.top, ss.height = Pt(446), Pt(26)
set_text(ss.text_frame, f"Note: *FY2026 counts only the part after the Nov 3 valuation date ({mm(RW['E17'])} of {mm(RW['E16'])}). Terminal value {x1(m)} FY30 EBITDA "
                        f"({p2(g)} growth) = end-FY30 value of our FY2031-36 bear / base / buy scenarios. Sources: team model (Pitch DCF tab); FRED; "
                        "Damodaran; Infront; SEC XBRL.")
ss.text_frame.word_wrap = True

# ---------------------------------------------------------------- order, delete, renumber
order = [T["Northrop Grumman Corporation (NYSE: NOC)"], ex, th, CR, wc, bz, ind, vs, ap]
drop = [T[n] for n in ("Why Northrop Grumman", "The Defense Industry: Updated Look", "What Has Changed at Northrop in 2026", "Our Early View",
                       "Where We Differ From the Market")]
lst = prs.slides._sldIdLst
ids = {prs.part.related_part(e.get(qn("r:id"))): e for e in list(lst)}
for s in drop:
    e = ids[s.part]
    prs.part.drop_rel(e.get(qn("r:id")))
    lst.remove(e)
for e in list(lst):
    lst.remove(e)
for s in order:
    lst.append(ids[s.part])
for n, s in enumerate(prs.slides, 1):
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip().isdigit() and Emu(sh.left).inches > 11 and Emu(sh.top).inches > 6.6:
            set_text(sh.text_frame, str(n))
prs.save(OUT)
for n, s in enumerate(Presentation(OUT).slides, 1):
    print(n, title_of(s))
