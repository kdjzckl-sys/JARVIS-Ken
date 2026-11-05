"""Light redesign of the HSF NOC deck: cover with logos + key stats, executive summary with product exhibits,
house-style rebuild of the two off-template slides, valuation appendix, pitch order, renumbering.
Rules: os/career/hsf/learning/pitchbook/RULES.md (white pages, one navy, photos only as captioned exhibits, Source lines)."""
import sys, copy, json, io
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

SRC, OUT, FACTS, LOGO = sys.argv[1:5]
fx = json.load(open(FACTS))
NAVY, INK, MUTED = RGBColor(0x1D, 0x2C, 0x3C), RGBColor(0x16, 0x20, 0x2B), RGBColor(0x5B, 0x66, 0x72)
WHITE, BLUE_P = RGBColor(0xFF, 0xFF, 0xFF), RGBColor(0xE9, 0xEF, 0xF4)
HAIR = "E2E5E9"

prs = Presentation(SRC)
S = list(prs.slides)
assert len(S) == 10
s_cover, s_why, s_what, s_ind_old, s_early, s_differ, s_ind, s_chg, s_cat, s_val = S
assert s_early.shapes[0].text_frame.text.strip() == "Our Early View"
FR = {sh.name: sh for sh in s_early.shapes}
FRAME = ["TextBox 1", "Picture 3", "Rectangle 4", "Rectangle 5", "TextBox 6", "TextBox 7"]


def next_id(sl):
    return max(int(e.get("id")) for e in sl.shapes._spTree.iter(qn("p:cNvPr"))) + 1


def clone(sl, el, name, x=None, y=None, w=None, h=None, rid_map=None):
    e = copy.deepcopy(el)
    for blip in e.iter(qn("a:blip")):
        if rid_map and blip.get(qn("r:embed")) in rid_map:
            blip.set(qn("r:embed"), rid_map[blip.get(qn("r:embed"))])
    sl.shapes._spTree.append(e)
    c = e.find(".//" + qn("p:cNvPr"))
    c.set("id", str(next_id(sl))); c.set("name", name)
    shp = sl.shapes[-1]
    if x is not None:
        shp.left, shp.top, shp.width, shp.height = Inches(x), Inches(y), Inches(w), Inches(h)
    return shp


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


def new_frame(title):
    sl = prs.slides.add_slide(s_early.slide_layout)
    for shp in list(sl.shapes):
        shp._element.getparent().remove(shp._element)
    rid_map = {rid: sl.part.relate_to(rel._target, rel.reltype) for rid, rel in s_early.part.rels.items() if rel.reltype.endswith("/image")}
    for n in FRAME:
        clone(sl, FR[n]._element, n, rid_map=rid_map)
    set_text({s.name: s for s in sl.shapes}["TextBox 1"].text_frame, title)
    return sl


def label(sl, text, x, y, w):
    set_text(clone(sl, FR["TextBox 8"]._element, "Label " + text[:20], x, y, w, 0.22).text_frame, text)
    clone(sl, FR["Rectangle 9"]._element, "Rule " + text[:20], x, y + 0.27, w, 0.01)


def source(sl, text, y=6.47):
    set_text(clone(sl, FR["TextBox 6"]._element, "Sources", 0.72, y, 11.89, 0.22).text_frame, text)


def txt(sl, x, y, w, h, paras, size=10, color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space=4, italic=False):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap, tf.vertical_anchor = True, anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space)
        segs = para if isinstance(para, list) else [(para, False)]
        for t, b in segs:
            r = p.add_run(); r.text = t
            f = r.font; f.name, f.size, f.bold, f.italic, f.color.rgb = "Arial", Pt(size), b, italic, color
    return tb


def table(sl, x, y, colw, rows, size=10, hsize=10, row_h=0.28, right=(), bold_rows=(), shade_rows=(), bold_cols=(), center=False):
    nr, nc = len(rows), len(colw)
    gf = sl.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(sum(colw)), Inches(row_h * nr))
    tbl = gf.table
    for a in ("firstRow", "bandRow"):
        tbl._tbl.tblPr.set(a, "0")
    for ci, w in enumerate(colw):
        tbl.columns[ci].width = Inches(w)
    for ri, row in enumerate(rows):
        tbl.rows[ri].height = Inches(row_h)
        head = ri == 0
        for ci in range(nc):
            c = tbl.cell(ri, ci)
            c.fill.solid(); c.fill.fore_color.rgb = NAVY if head else (BLUE_P if ri in shade_rows else WHITE)
            c.margin_left = c.margin_right = Emu(54864); c.margin_top = c.margin_bottom = Emu(27432)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = c.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if center else (PP_ALIGN.RIGHT if ci in right else PP_ALIGN.LEFT)
            r = p.add_run(); r.text = str(row[ci])
            f = r.font; f.name, f.size = "Arial", Pt(hsize if head else size)
            f.bold = head or ri in bold_rows or ci in bold_cols
            f.color.rgb = WHITE if head else INK
            if not head:
                tcPr = c._tc.get_or_add_tcPr()
                lnB = etree.Element(qn("a:lnB"), w="6350")
                sf = etree.SubElement(lnB, qn("a:solidFill")); etree.SubElement(sf, qn("a:srgbClr"), val=HAIR)
                tcPr.insert(0, lnB)
    return gf


def subtitle(sl, text):
    txt(sl, 0.72, 0.86, 10.7, 0.28, [text], size=12, color=MUTED, anchor=MSO_ANCHOR.MIDDLE)


def pics(sl):
    return {sh.name: sh for sh in sl.shapes if sh.shape_type == 13}


SM, P = fx["summary"], fx["pnow"]
pt, wv, bear = SM["12-month price target"], SM["Intrinsic value today (probability-weighted, beta 0.75)"], SM["Bear-case value (beta 0.75)"]
pct = lambda v: f"{v:+.1%}"

# ------------------------------------------------------------------ 1. cover (edited in place)
cv = {s.name: s for s in s_cover.shapes}
cv["TextBox 2"].top = Inches(2.0)
cv["TextBox 3"].top = Inches(2.8)
set_text(cv["TextBox 3"].text_frame, "Company Review, Valuation and Recommendation")
cv["Rectangle 4"].top = Inches(3.42)
tb5 = cv["TextBox 5"].text_frame
for p in tb5.paragraphs:
    for r in p.runs:
        if "October 2026" in r.text:
            r.text = r.text.replace("October 2026", "November 2026")
cv["TextBox 5"].top = Inches(4.85)
s_cover.shapes.add_picture(LOGO, Inches(10.11), Inches(0.62), Inches(2.5))
table(s_cover, 0.72, 3.68, [1.98, 1.98, 1.98, 1.98, 1.98, 1.99],
      [["Rating", "Price (Nov 4, 2026)", "12-Month Target", "Upside to Target", "Market Cap", "Backlog (Q3 2026)"],
       [SM["Rating (rule: BUY if intrinsic value >= 10% above price)"], f"${P:,.2f}", f"${pt:,.0f}", pct(pt / P - 1),
        f"${SM['Market capitalisation ($mm)'] / 1000:,.1f}B", f"${SM['Backlog, Q3 2026 ($bn)']:,.1f}B"]],
      size=16, hsize=10, row_h=0.42, bold_rows=(1,), center=True)
txt(s_cover, 0.72, 6.62, 11.89, 0.4,
    ["Source: Yahoo Finance (price); Hall Street Fund valuation model; Northrop Grumman Q3 2026 earnings release (backlog). "
     "The Northrop Grumman logo is a trademark of Northrop Grumman Corporation, shown for identification only."], size=8, color=MUTED)

# ------------------------------------------------------------------ 2. executive summary (new)
ex = new_frame("Executive Summary")
subtitle(ex, "We rate NOC a BUY: the market prices a 2030 growth cliff that the B-21 and Sentinel ramps make unlikely.")
label(ex, "Recommendation", 0.72, 1.42, 3.95)
table(ex, 0.72, 1.80, [2.45, 1.50],
      [["Rating", SM["Rating (rule: BUY if intrinsic value >= 10% above price)"]],
       ["12-month price target", f"${pt:,.0f} ({pct(pt / P - 1)})"],
       ["Intrinsic value (weighted)", f"${wv:,.0f} ({pct(wv / P - 1)})"],
       ["Current price (Nov 4, 2026)", f"${P:,.2f}"],
       ["Expected 12-month return", pct(SM["Expected 12-month total return (incl. dividends)"])],
       ["Bear case", f"${bear:,.0f} ({pct(bear / P - 1)})"],
       ["Reward / risk", f"{SM['Reward / risk (target upside / bear downside)']:.1f}x"],
       ["Street median target", f"${SM['Broker price targets: median (6 brokers)']:,.0f}"]],
      right=(1,), row_h=0.33)
label(ex, "Investment Thesis: What the Market Misprices", 4.95, 1.42, 7.66)
table(ex, 4.95, 1.80, [0.35, 1.85, 5.46],
      [["#", "Thesis", "Evidence"],
       ["1", "Cheaper, not weaker", f"Stock is {abs(SM['Price vs 52-week high']):.0%} below its 52-week high, yet 2026 EBIT and EPS guidance was raised in "
                                    "October and backlog hit a record $109.6B (Q3 book-to-bill 1.5x)."],
       ["2", "Growth runs past 2030", "B-21 production capacity +25% (Feb 2026 deal, new Palmdale line); Sentinel Milestone B targeted by end-2026 "
                                      "and service in the early 2030s; NATO allies committed to 5% of GDP by 2035."],
       ["3", "No multiple expansion needed", f"Our scenarios imply 10.9x to 11.7x terminal EV/EBITDA vs. {SM['EV / FY26E EBITDA (model)']:.1f}x today. "
                                             "Street targets at 22x FCF imply a ~7% cost of equity, below the 8.3% we use."]],
      row_h=0.62, bold_cols=(1,))
label(ex, "Programs Behind the Thesis", 0.72, 4.85, 11.89)
wp = pics(s_what)
strip = [("Picture 17", "B-21 Raider: production capacity +25%"), ("Picture 21", "Sentinel ICBM: Milestone B targeted end-2026"),
         ("Picture 19", "E-2D Hawkeye: Navy airborne early warning"), ("Picture 23", "Cygnus: Space Systems, 24% of 2025 sales")]
for i, (nm, cap) in enumerate(strip):
    x = 0.72 + i * (2.5 + 0.63)
    im = wp[nm].image
    ex.shapes.add_picture(io.BytesIO(im.blob), Inches(x), Inches(5.2), Inches(2.5), Inches(0.97))
    txt(ex, x, 6.2, 2.5, 0.2, [cap], size=8, color=INK)
source(ex, "Sources: Northrop Q3 2026 earnings release; Air Force and Northrop releases (B-21, Sentinel); NATO; Hall Street Fund valuation model. "
           "Photos: U.S. Air Force, U.S. Navy, NASA (public domain).")

# ------------------------------------------------------------------ helpers to lift content off the off-template slides
def cells(gf):
    return [[" ".join(p.text.strip() for p in c.text_frame.paragraphs if p.text.strip()) for c in r.cells] for r in gf.table.rows]


def paras_of(sh):
    out = []
    for p in sh.text_frame.paragraphs:
        t = p.text.strip()
        if not t:
            continue
        if ":" in t[:40]:
            a, b = t.split(":", 1)
            out.append([(a + ":", True), (b, False)])
        else:
            out.append([(t, False)])
    return out


def by_name(sl):
    return {s.name: s for s in sl.shapes}


# ------------------------------------------------------------------ 5. defense industry (house style)
oi = by_name(s_ind)
ind = new_frame("The Defense Industry")
subtitle(ind, "A concentrated market with high barriers; Northrop is the third-largest arms producer globally.")
label(ind, "Size and Growth", 0.72, 1.42, 5.65)
table(ind, 0.72, 1.80, [2.55, 1.35, 1.75], cells(oi["Table 0"]), right=(1,), row_h=0.3)
label(ind, "How the Industry Works", 6.62, 1.42, 5.99)
txt(ind, 6.62, 1.82, 5.99, 1.9, paras_of(oi["Text 6"]), size=10, space=6)
label(ind, "How Northrop Compares ($ in billions)", 0.72, 3.92, 11.89)
comp = cells(oi["Table 1"])
comp[-1] = [c.replace("(highlight this row)", "Subject company") for c in comp[-1]]
table(ind, 0.72, 4.30, [2.25, 0.85, 1.35, 3.7, 3.74], comp, right=(2,), row_h=0.3, shade_rows=(len(comp) - 1,), bold_rows=(len(comp) - 1,))
source(ind, oi["Text 9"].text_frame.text.replace("\n", " ").strip())

# ------------------------------------------------------------------ 6. what has changed (house style)
oc = by_name(s_chg)
chg = new_frame("What Has Changed at Northrop in 2026")
subtitle(chg, "Q3 beat on margins, 2026 EPS guidance raised twice, and a first 2027 outlook of 5% to 7% sales growth.")
label(chg, "Q3 2026 Results (Reported Oct 20, 2026)", 0.72, 1.42, 3.95)
table(chg, 0.72, 1.80, [1.2, 1.05, 1.7], cells(oc["Table 0"]), row_h=0.42)
label(chg, "Guidance Path for 2026", 4.87, 1.42, 3.95)
table(chg, 4.87, 1.80, [1.0, 0.98, 0.98, 0.99], cells(oc["Table 1"]), row_h=0.5)
label(chg, "What Changed in the Story", 9.02, 1.42, 3.59)
txt(chg, 9.02, 1.82, 3.59, 4.4, paras_of(oc["Text 8"]), size=10, space=6)
source(chg, oc["Text 9"].text_frame.text.replace("\n", " ").strip())

# ------------------------------------------------------------------ 11. valuation detail (new appendix)
va = new_frame("Appendix: Valuation Detail")
subtitle(va, f"Scenario values, the discount-rate build and the sensitivities behind the ${pt:,.0f} target.")
sc, wt = fx["scen"], fx["weighted"]
B = ("0.75", "0.85", "1.0")
rows = [["Scenario (weight)", "Beta 0.75", "Beta 0.85", "Beta 1.00"]]
for nm, w in (("Bear", "25%"), ("Base", "50%"), ("Buy case", "25%")):
    rows.append([f"{nm} ({w})"] + [f"${sc[nm][b]['vps']:,.0f}" for b in B])
rows.append(["Probability-weighted value"] + [f"${wt[b]:,.0f}" for b in B])
rows.append(["Upside vs. current price"] + [pct(wt[b] / P - 1) for b in B])
rows.append(["12-month price target"] + [f"${fx['pt'][b]:,.0f}" for b in B])
rows.append(["Rating (BUY if value 10%+ above price)"] + [fx["rating"][b] for b in B])
label(va, "Scenario Value per Share by Beta ($)", 0.72, 1.42, 5.85)
table(va, 0.72, 1.80, [2.85, 1.0, 1.0, 1.0], rows, right=(1, 2, 3), row_h=0.3, shade_rows=(4,), bold_rows=(4,))
label(va, "Discount Rate Build (Beta 0.75)", 6.86, 1.42, 5.75)
table(va, 6.86, 1.80, [2.0, 0.95, 2.8],
      [["Input", "Value", "Source"],
       ["Risk-free rate", "4.95%", "FRED 10-yr Treasury, Nov 3, 2026"],
       ["Equity risk premium", "4.41%", "Damodaran implied ERP, Nov 2026"],
       ["Beta", "0.75", "Infront 0.62, Blume-adjusted"],
       ["Cost of equity", f"{fx['ke']['0.75']:.2%}", "CAPM"],
       ["Pre-tax cost of debt", "6.05%", "FRED BBB yield, Nov 3, 2026"],
       ["Weights (equity / debt)", "84% / 16%", "Market values"],
       ["WACC", f"{fx['wacc']['0.75']:.2%}", "After-tax cost of debt 4.78%"],
       ["Perpetual growth", "2.5%", "After FY2036"]],
      right=(1,), row_h=0.28, shade_rows=(7,), bold_rows=(7,))
label(va, "Scenario Definitions", 0.72, 4.55, 5.85)
txt(va, 0.72, 4.93, 5.85, 1.4, [
    [("Bear: ", True), ("budget slows after FY27; FY28-30 growth 5.0%, 4.0%, 3.5%, margins flat at 10.8%, tax rising to 21%.", False)],
    [("Base: ", True), ("guidance, JPM and UBS for FY26-30; growth fades to 2.5% by FY35; margin +15bp a year.", False)],
    [("Buy case: ", True), ("6% growth held through FY32 on the B-21 and Sentinel ramps, then fades to 2.5% by FY36.", False)]],
    size=9.5, space=5)
label(va, "Sensitivity of Weighted Value (Beta 0.75)", 6.86, 4.55, 5.75)
# values from build_qa.py on the verified engine
sens = [("WACC -50bp", 664.13), ("WACC +50bp", 529.62), ("Perpetual growth 2.0%", 551.18), ("Perpetual growth 3.0%", 637.82), ("Working capital 39% of revenue growth", 504.49)]
table(va, 6.86, 4.93, [3.35, 1.2, 1.2], [["Change", "Value", "vs. Price"]] + [[a, f"${v:,.0f}", pct(v / P - 1)] for a, v in sens],
      right=(1, 2), row_h=0.25, size=9.5)
source(va, "Sources: Hall Street Fund valuation model (NOC_Valuation_Pitch_2026-11-04.xlsx); FRED; Damodaran; Infront Analytics; SEC XBRL. "
           "Note: current price $525.35 (Nov 4, 2026 close); model inputs as of Nov 3, 2026.")

# ------------------------------------------------------------------ order, delete, renumber
lst = prs.slides._sldIdLst
part_to_id = {prs.part.related_part(e.get(qn("r:id"))): e for e in list(lst)}
order = [s_cover, ex, s_why, s_what, ind, chg, s_early, s_differ, s_val, s_cat, va]
drop = [s_ind_old, s_ind, s_chg]
for sl in drop:
    e = part_to_id[sl.part]
    lst.remove(e)
    prs.part.drop_rel(e.get(qn("r:id")))
for e in list(lst):
    lst.remove(e)
for sl in order:
    lst.append(part_to_id[sl.part])
for n, sl in enumerate(prs.slides, 1):
    for sh in sl.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip().isdigit() and Emu(sh.left).inches > 11 and Emu(sh.top).inches > 6.6:
            set_text(sh.text_frame, str(n))

# ------------------------------------------------------------------ alignment: pull stray text boxes onto the 0.72in margin; tame tall header rows
for sl in list(prs.slides)[1:]:
    for sh in sl.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip() and Emu(sh.left).inches < 0.6:
            shift = Inches(0.72) - sh.left
            sh.left, sh.width = Inches(0.72), max(sh.width - shift, Inches(1))
        if getattr(sh, "has_table", False) and sh.has_table and sh.table.cell(0, 0).text_frame.text.strip() == "Topic":
            sh.table.rows[0].height = Inches(0.42)

# ------------------------------------------------------------------ font clean-up: Arial everywhere; off-style serif body text to 11pt
def runs_of(sh):
    if sh.has_text_frame:
        for p in sh.text_frame.paragraphs:
            yield from p.runs
    if getattr(sh, "has_table", False) and sh.has_table:
        for row in sh.table.rows:
            for c in row.cells:
                for p in c.text_frame.paragraphs:
                    yield from p.runs


fixed = 0
for sl in prs.slides:
    for sh in sl.shapes:
        for r in runs_of(sh):
            nm = r.font.name
            if nm != "Arial":
                if nm and nm not in ("Arial",) and r.font.size and r.font.size.pt >= 13 and not r.font.bold:
                    r.font.size = Pt(11)
                    r.font.color.rgb = INK
                r.font.name = "Arial"
                fixed += 1
print("runs set to Arial:", fixed)
prs.save(OUT)
print("saved", OUT, "slides", len(prs.slides))
for n, sl in enumerate(prs.slides, 1):
    t = next((s.text_frame.text for s in sl.shapes if s.has_text_frame and s.text_frame.text.strip()), "")
    print(n, t[:60].replace("\n", " "))
