"""Append slide 10 'Valuation Summary' (football field + recommendation box) in slide 5's style. Numbers come from facts.json (verified workbook)."""
import sys, copy, json
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

SRC, OUT, FACTS = sys.argv[1], sys.argv[2], sys.argv[3]
fx = json.load(open(FACTS))
NAVY, BODY, GREY, LINE, BLUE = RGBColor(0x1D, 0x2C, 0x3C), RGBColor(0x16, 0x20, 0x2B), RGBColor(0x6B, 0x72, 0x7B), RGBColor(0xD9, 0xD9, 0xD9), RGBColor(0x3A, 0x6E, 0xA5)

prs = Presentation(SRC)
src = prs.slides[4]
assert src.shapes[0].text_frame.text.strip() == "Our Early View"
new = prs.slides.add_slide(src.slide_layout)
for s in list(new.shapes):
    s._element.getparent().remove(s._element)
rid_map = {rid: new.part.relate_to(rel._target, rel.reltype) for rid, rel in src.part.rels.items() if rel.reltype.endswith("/image")}
tree = new.shapes._spTree
KEEP = {"TextBox 1", "Picture 3", "Rectangle 4", "Rectangle 5", "TextBox 6", "TextBox 7", "TextBox 8", "Rectangle 9", "TextBox 11", "Rectangle 12"}
for sh in src.shapes:
    if sh.name not in KEEP:
        continue
    e = copy.deepcopy(sh._element)
    for blip in e.iter(qn("a:blip")):
        if blip.get(qn("r:embed")) in rid_map:
            blip.set(qn("r:embed"), rid_map[blip.get(qn("r:embed"))])
    tree.append(e)
by = {s.name: s for s in new.shapes}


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


def place(shape, x, y, w, h):
    shape.left, shape.top, shape.width, shape.height = Inches(x), Inches(y), Inches(w), Inches(h)


set_text(by["TextBox 1"].text_frame, "Valuation Summary")
set_text(by["TextBox 7"].text_frame, "10")
set_text(by["TextBox 8"].text_frame, "Valuation Range ($ per share)")
place(by["TextBox 8"], 0.72, 1.42, 7.05, 0.22); place(by["Rectangle 9"], 0.72, 1.69, 7.05, 0.01)
set_text(by["TextBox 11"].text_frame, "Recommendation")
place(by["TextBox 11"], 8.05, 1.42, 4.56, 0.22); place(by["Rectangle 12"], 8.05, 1.69, 4.56, 0.01)


def text(x, y, w, h, s, size=9, bold=False, color=BODY, align=PP_ALIGN.LEFT, italic=False, anchor=MSO_ANCHOR.MIDDLE):
    tb = new.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap, tf.vertical_anchor = True, anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    lines = s if isinstance(s, list) else [(s, size, bold, color, italic)]
    for i, (t, sz, b, c, it) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = t
        f = r.font; f.name, f.size, f.bold, f.italic, f.color.rgb = "Arial", Pt(sz), b, it, c
    return tb


def rect(x, y, w, h, fill, line=None):
    r = new.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb = fill
    if line is None:
        r.line.fill.background()
    else:
        r.line.color.rgb = line; r.line.width = Pt(0.75)
    r.shadow.inherit = False
    return r


# ---------------- football field
VT = fx["valtable"]
rows = [
    ("11-yr DCF scenarios", "Bear / Base / Buy case, beta 0.75", VT["11-yr DCF scenarios, beta 0.75"]),
    ("11-yr DCF, probability-weighted", "Beta 1.00 / 0.85 / 0.75", VT["11-yr DCF, probability-weighted"]),
    ("5-yr DCF, exit multiple", "13.5x / 14.5x / 15.5x FY30 EBITDA, beta 1.00", VT["5-yr DCF, exit multiple (beta 1.00)"]),
    ("5-yr DCF, perpetuity growth", "2.0% / 2.5% / 3.0% growth, beta 1.00", VT["5-yr DCF, perpetuity growth (beta 1.00)"]),
    ("Broker price targets", "Barclays / median of 6 / UBS", VT["Broker 12-month price targets"]),
    ("52-week trading range", "Low / current / high", VT["52-week trading range"]),
]
LO, HI, XA, XB = 350.0, 800.0, 3.62, 7.62
X = lambda v: XA + (v - LO) / (HI - LO) * (XB - XA)
Y0, RH = 1.98, 0.6
P = fx["pnow"]
for i, (lab, sub, (lo, mid, hi, _)) in enumerate(rows):
    y = Y0 + i * RH
    text(0.72, y + 0.04, 2.8, 0.5, [(lab, 9.5, True, BODY, False), (sub, 7.5, False, GREY, False)])
    rect(X(lo), y + 0.17, X(hi) - X(lo), 0.26, NAVY)
    rect(X(mid) - 0.02, y + 0.13, 0.04, 0.34, RGBColor(0xFF, 0xFF, 0xFF), NAVY)
    text(X(lo) - 0.62, y + 0.17, 0.58, 0.26, f"${lo:,.0f}", 8, align=PP_ALIGN.RIGHT)
    text(X(hi) + 0.05, y + 0.17, 0.6, 0.26, f"${hi:,.0f}", 8)
# axis and current price
yb = Y0 + len(rows) * RH + 0.02
ax = new.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(XA), Inches(yb), Inches(XB), Inches(yb))
ax.line.color.rgb, ax.line.width = GREY, Pt(0.75)
for v in (400, 500, 600, 700, 800):
    text(X(v) - 0.3, yb + 0.03, 0.6, 0.18, f"${v}", 7.5, color=GREY, align=PP_ALIGN.CENTER)
cp = new.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(X(P)), Inches(Y0 - 0.05), Inches(X(P)), Inches(yb))
cp.line.color.rgb, cp.line.width = BLUE, Pt(1.25)
cp.line._get_or_add_ln().append(etree.fromstring('<a:prstDash xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" val="dash"/>'))
text(X(P) - 0.9, Y0 - 0.27, 1.8, 0.2, f"Current price ${P:,.2f}", 8, bold=True, color=BLUE, align=PP_ALIGN.CENTER)
text(0.72, yb + 0.26, 7.05, 0.2, "White tick = midpoint of each range. Navy bar = low to high.", 7.5, color=GREY, italic=True)

# ---------------- recommendation table
S = fx["summary"]
pt, wv, bear = S["12-month price target"], S["Intrinsic value today (probability-weighted, beta 0.75)"], S["Bear-case value (beta 0.75)"]
data = [
    ("Rating", S["Rating (rule: BUY if intrinsic value >= 10% above price)"]),
    ("12-month price target", f"${pt:,.0f} ({pt / P - 1:+.1%})"),
    ("Intrinsic value, probability-weighted", f"${wv:,.0f} ({wv / P - 1:+.1%})"),
    ("Current price (Nov 4, 2026)", f"${P:,.2f}"),
    ("Bear case", f"${bear:,.0f} ({bear / P - 1:+.1%})"),
    ("Reward / risk", f"{S['Reward / risk (target upside / bear downside)']:.1f}x"),
    ("WACC / perpetual growth", f"{fx['wacc']['0.75']:.1%} / 2.5%"),
    ("EV / FY26E EBITDA", f"{S['EV / FY26E EBITDA (model)']:.1f}x"),
    ("P/E on FY26 EPS guidance", f"{S['P/E on FY26 EPS guidance midpoint']:.1f}x"),
    ("FCF yield on FY26 guidance", f"{S['FCF yield on FY26 guidance midpoint']:.1%}"),
    ("Broker median target (6 brokers)", f"${S['Broker price targets: median (6 brokers)']:,.0f}"),
]
gf = new.shapes.add_table(len(data), 2, Inches(8.05), Inches(1.85), Inches(4.56), Inches(0.31 * len(data)))
tbl = gf.table
tbl.columns[0].width, tbl.columns[1].width = Inches(2.86), Inches(1.70)
tblPr = tbl._tbl.tblPr
for a in ("firstRow", "bandRow"):
    tblPr.set(a, "0")
for ri, (k, v) in enumerate(data):
    tbl.rows[ri].height = Inches(0.31)
    head = ri == 0
    for ci, val in enumerate((k, v)):
        c = tbl.cell(ri, ci)
        c.fill.solid(); c.fill.fore_color.rgb = NAVY if head else RGBColor(0xFF, 0xFF, 0xFF)
        c.margin_left = c.margin_right = Emu(54864); c.margin_top = c.margin_bottom = Emu(18288)
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = c.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if ci == 1 else PP_ALIGN.LEFT
        r = p.add_run(); r.text = val
        f = r.font; f.name, f.size = "Arial", Pt(11 if head else 10)
        f.bold = head or (ci == 1 and ri in (1, 2))
        f.color.rgb = RGBColor(0xFF, 0xFF, 0xFF) if head else BODY
        if not head:
            tcPr = c._tc.get_or_add_tcPr()
            lnB = etree.SubElement(tcPr, qn("a:lnB"), w="6350")
            sf = etree.SubElement(lnB, qn("a:solidFill")); etree.SubElement(sf, qn("a:srgbClr"), val="D9D9D9")
            tcPr.insert(0, lnB)
yt = 1.85 + 0.31 * len(data) + 0.08
text(8.05, yt, 4.56, 0.62, "Rating rule: BUY if intrinsic value is 10%+ above the price. The Buy rests on a beta of 0.75 "
                           f"(NOC's published beta, Blume-adjusted); at 0.85 the value is ${fx['weighted']['0.85']:,.0f} and at 1.00 "
                           f"${fx['weighted']['1.0']:,.0f}, both a Hold.", 8, color=GREY, italic=True, anchor=MSO_ANCHOR.TOP)

# source line in the footer style
foot = copy.deepcopy(by["TextBox 6"]._element)
tree.append(foot)
c = foot.find(".//" + qn("p:cNvPr"))
c.set("id", str(max(int(z.get("id")) for z in tree.iter(qn("p:cNvPr"))) + 1)); c.set("name", "TextBox Sources")
sb = new.shapes[-1]
place(sb, 0.72, 6.47, 11.89, 0.22)
set_text(sb.text_frame, "Sources: team model NOC_Valuation_Pitch_2026-11-04.xlsx (SEC XBRL; FRED 10-yr and BBB yields; Damodaran ERP, Nov 2026; Yahoo prices); "
                        "Barclays, UBS, Deutsche Bank, JPM, Wells Fargo and Cestrian notes (Oct 20-21, 2026).")
prs.save(OUT)
print("saved", OUT, "slides", len(prs.slides))
