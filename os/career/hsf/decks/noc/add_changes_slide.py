"""Insert 'What Changed Since Our First Review' (Oct 1 -> Nov 4, 2026) after 'What Has Changed at Northrop in 2026', then renumber."""
import sys, copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

SRC, OUT = sys.argv[1], sys.argv[2]
NAVY, INK, MUTED, WHITE, BLUE_P, HAIR = RGBColor(0x1D, 0x2C, 0x3C), RGBColor(0x16, 0x20, 0x2B), RGBColor(0x5B, 0x66, 0x72), RGBColor(0xFF, 0xFF, 0xFF), RGBColor(0xE9, 0xEF, 0xF4), "E2E5E9"
prs = Presentation(SRC)
title_of = lambda s: next((sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
slides = list(prs.slides)
src = next(s for s in slides if title_of(s) == "Our Early View")
after = next(s for s in slides if title_of(s) == "What Has Changed at Northrop in 2026")
assert not any(title_of(s) == "What Changed Since Our First Review" for s in slides), "slide already present"
FR = {sh.name: sh for sh in src.shapes}


def next_id(sl):
    return max(int(e.get("id")) for e in sl.shapes._spTree.iter(qn("p:cNvPr"))) + 1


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


sl = prs.slides.add_slide(src.slide_layout)
for shp in list(sl.shapes):
    shp._element.getparent().remove(shp._element)
rid_map = {rid: sl.part.relate_to(rel._target, rel.reltype) for rid, rel in src.part.rels.items() if rel.reltype.endswith("/image")}
for n in ("TextBox 1", "Picture 3", "Rectangle 4", "Rectangle 5", "TextBox 6", "TextBox 7"):
    e = copy.deepcopy(FR[n]._element)
    for blip in e.iter(qn("a:blip")):
        if blip.get(qn("r:embed")) in rid_map:
            blip.set(qn("r:embed"), rid_map[blip.get(qn("r:embed"))])
    sl.shapes._spTree.append(e)
by = {s.name: s for s in sl.shapes}
set_text(by["TextBox 1"].text_frame, "What Changed Since Our First Review")

sub = sl.shapes.add_textbox(Inches(0.72), Inches(0.86), Inches(10.7), Inches(0.28))
p = sub.text_frame.paragraphs[0]; sub.text_frame.margin_left = sub.text_frame.margin_right = 0
r = p.add_run(); r.text = "Oct 1 to Nov 4, 2026: the stock rose 9%, guidance went up, rates fell, and our view moved from an early thesis to a BUY."
r.font.name, r.font.size, r.font.color.rgb = "Arial", Pt(12), MUTED

rows = [
    ["Item", "Oct 1, 2026 (first review)", "Nov 4, 2026 (now)", "What it means"],
    ["Share price / market value", "$482.00 / $68.5B", "$525.35 (+9.0%) / $74.8B; range since Oct 1: $473 to $565",
     "Rerated on the Q3 beat (+4.6% on Oct 20); still 32% below the 52-week high"],
    ["Latest quarter", "Q2: sales $10.9B (+5%); operating margin 10.1%; $159M of program charges",
     "Q3: sales $11.1B (+7%); segment margin 12.1%; EPS $7.89 vs. ~$7.16 consensus", "Margins beat in Aeronautics and Mission Systems"],
    ["Backlog", "$104.7B (June 30)", "$109.6B record (Sept 30); Q3 book-to-bill 1.5x", "All four segments above 1.1x trailing book-to-bill"],
    ["2026 guidance", "Sales $43.75-44.25B; EPS $28.60-29.10; segment OI $4.85-5.00B; FCF $3.1-3.5B",
     "Sales and FCF held; EPS raised to $29.35-29.75; segment OI raised to $4.94-5.04B", "Second EPS raise this year"],
    ["2027 outlook", "Not yet given", "Sales +5% to 7%; segment margin +10 to 20bp; FCF $3.3-3.7B; growth to accelerate in 2028",
     "First guide brackets consensus (~6%)"],
    ["B-21 Raider", "Q1 deal to raise production capacity 25%", "Palmdale final assembly line broke ground Oct 13; ~$2.1B of 2027 capex planned",
     "Capacity build supports growth past 2030"],
    ["Analyst views", "21 analysts: 2 Strong Buy, 11 Buy, 8 Hold; average target ~$660",
     "Bloomberg: 16 Buy, 9 Hold, 1 Sell; post-Q3 targets $430 to $698 (median $627)", "DB raised to $634, UBS to $698, Barclays to $430"],
    ["10-yr Treasury / BBB yield", "5.24% / 6.19%", "4.95% / 6.05%",
     "Adds ~$33 to our value; at Oct 1 rates it would be $557, a Hold"],
    ["Defense budget", "FY27 request of ~$1.5T total", "Appropriations and the $350B reconciliation request pushed past the Nov 3 midterms",
     "Main open risk (see Catalysts and Risks)"],
    ["Our view", "Early thesis; no rating or valuation", "BUY: intrinsic value $590; 12-month target $629 (+19.7%)", "See Valuation Summary"],
]
colw = [1.75, 3.05, 3.85, 3.24]
gf = sl.shapes.add_table(len(rows), 4, Inches(0.72), Inches(1.42), Inches(sum(colw)), Inches(0.4 * len(rows)))
tbl = gf.table
for a in ("firstRow", "bandRow"):
    tbl._tbl.tblPr.set(a, "0")
for ci, w in enumerate(colw):
    tbl.columns[ci].width = Inches(w)
last = len(rows) - 1
for ri, row in enumerate(rows):
    tbl.rows[ri].height = Inches(0.32 if ri == 0 else 0.4)
    for ci, val in enumerate(row):
        c = tbl.cell(ri, ci)
        head = ri == 0
        c.fill.solid(); c.fill.fore_color.rgb = NAVY if head else (BLUE_P if ri == last else WHITE)
        c.margin_left = c.margin_right = Emu(54864); c.margin_top = c.margin_bottom = Emu(22860)
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        run = c.text_frame.paragraphs[0].add_run(); run.text = val
        f = run.font; f.name, f.size = "Arial", Pt(10 if head else 9)
        f.bold = head or ci == 0 or ri == last
        f.color.rgb = WHITE if head else INK
        if not head:
            tcPr = c._tc.get_or_add_tcPr()
            lnB = etree.Element(qn("a:lnB"), w="6350")
            sf = etree.SubElement(lnB, qn("a:solidFill")); etree.SubElement(sf, qn("a:srgbClr"), val=HAIR)
            tcPr.insert(0, lnB)

foot = copy.deepcopy(FR["TextBox 6"]._element)
sl.shapes._spTree.append(foot)
cn = foot.find(".//" + qn("p:cNvPr")); cn.set("id", str(next_id(sl))); cn.set("name", "Sources")
sb = sl.shapes[-1]
sb.left, sb.top, sb.width, sb.height = Inches(0.72), Inches(6.42), Inches(11.89), Inches(0.3)
set_text(sb.text_frame, "Sources: first-review deck (Oct 1, 2026); Northrop Q2 (Jul 21) and Q3 (Oct 20, 2026) earnings releases; Yahoo Finance and FRED (Oct 1 and Nov 3-4, 2026); "
                        "Barclays, UBS, Deutsche Bank and JPM notes (Oct 20-21, 2026); The Aviationist (Oct 13, 2026); team valuation model.")
sb.text_frame.word_wrap = True

# move the new slide right after 'What Has Changed at Northrop in 2026', then renumber
lst = prs.slides._sldIdLst
ids = list(lst)
new_id = ids[-1]
after_id = next(e for e in ids if prs.part.related_part(e.get(qn("r:id"))) is after.part)
lst.remove(new_id)
after_id.addnext(new_id)
for n, s in enumerate(prs.slides, 1):
    for shp in s.shapes:
        if shp.has_text_frame and shp.text_frame.text.strip().isdigit() and Emu(shp.left).inches > 11 and Emu(shp.top).inches > 6.6:
            set_text(shp.text_frame, str(n))
prs.save(OUT)
for n, s in enumerate(prs.slides, 1):
    print(n, title_of(s)[:60])
