"""Append a 'Catalysts and Risks' slide to NOC_First_Review.pptx by cloning slide 5's layout (tables, rules, footer, logo)."""
import sys, copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.oxml.ns import qn

SRC, OUT = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
src = prs.slides[4]
assert src.shapes[0].text_frame.text.strip() == "Our Early View", "slide 5 is not 'Our Early View'"

new = prs.slides.add_slide(src.slide_layout)
for shp in list(new.shapes):
    shp._element.getparent().remove(shp._element)

# copy image relationships, then every shape
rid_map = {}
for rid, rel in src.part.rels.items():
    if rel.reltype.endswith("/image"):
        rid_map[rid] = new.part.relate_to(rel._target, rel.reltype)
tree = new.shapes._spTree
for el in src.shapes._spTree.iterchildren():
    if el.tag in (qn("p:nvGrpSpPr"), qn("p:grpSpPr")):
        continue
    e = copy.deepcopy(el)
    for blip in e.iter(qn("a:blip")):
        old = blip.get(qn("r:embed"))
        if old in rid_map:
            blip.set(qn("r:embed"), rid_map[old])
    tree.append(e)

by = {s.name: s for s in new.shapes}

# drop the photo, its captions and the questions block
for name in ("Picture 16", "TextBox 17", "TextBox 18", "TextBox 14", "Rectangle 15", "TextBox 21"):
    el = by[name]._element
    el.getparent().remove(el)


def set_text(tf, text):
    """Replace a text frame's text, keeping the first run's formatting."""
    paras = list(tf.paragraphs)
    keep = next((p for p in paras if p.runs), paras[0])
    for p in paras:
        if p is not keep:
            p._p.getparent().remove(p._p)
    runs = list(keep.runs)
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    if runs:
        runs[0].text = text
    else:
        keep.add_run().text = text


set_text(by["TextBox 1"].text_frame, "Catalysts and Risks")
set_text(by["TextBox 8"].text_frame, "Catalysts: Next 12 Months")
set_text(by["TextBox 11"].text_frame, "Risks and Sell Signals")
set_text(by["TextBox 7"].text_frame, "9")

CAT = [("#", "Catalyst", "Timing", "What We Watch"),
       ("1", "FY27 defense budget passes", "Dec 2026 to early 2027, after the midterms", "Enacted total vs. the $1.5T request; B-21 and Sentinel fully funded"),
       ("2", "Sentinel Milestone B and first flight", "Milestone B by end of 2026; first flight in 2027", "Decision on schedule with no new cost growth"),
       ("3", "Q4 2026 earnings and the 2028 outlook", "Late January 2027", "2027 guide held at 5‑7% sales growth; signs 2028 growth speeds up")]
RISK = [("#", "Risk", "Evidence So Far", "Sell Signal"),
        ("1", "Budget delay or cuts", "FY27 spending and the $350B reconciliation bill pushed past the midterms", "FY27 enacted below FY26, or a stopgap budget for most of 2027"),
        ("2", "Fixed-price program charges", "$477M B-21 charge (2025); $159M SiAW and GEM 63XL charges (Q2 2026)", "Any new B-21 or Sentinel charge above $500M"),
        ("3", "Losing the next growth programs", "Boeing won F/A-XX (Sept 29, 2026); least missile exposure of the primes (Barclays)", "2028 growth guide that does not speed up past 5‑7%")]

for name, data in (("Table 10", CAT), ("Table 13", RISK)):
    gf = by[name]
    tbl = gf.table
    trs = tbl._tbl.findall(qn("a:tr"))
    # the 4th row is empty: replace it with a copy of the 3rd (formatted) row
    filled = copy.deepcopy(trs[2])
    trs[3].addprevious(filled)
    trs[3].getparent().remove(trs[3])
    for ri, row in enumerate(data):
        for ci, val in enumerate(row):
            set_text(tbl.cell(ri, ci).text_frame, val)
    heights = [Inches(0.40), Inches(1.00), Inches(0.92), Inches(1.00)]
    for r, h in zip(tbl.rows, heights):
        r.height = h
    gf.height = sum(heights)

    for row in tbl.rows:
        for cell in row.cells:
            for p in cell.text_frame.paragraphs:
                for r in p.runs:
                    r.font.name = "Arial"


def add_copy(el, name, x, y, w, h):
    e = copy.deepcopy(el)
    tree.append(e)
    c = e.find(".//" + qn("p:cNvPr"))
    c.set("id", str(max(int(z.get("id")) for z in tree.iter(qn("p:cNvPr"))) + 1))
    c.set("name", name)
    shp = new.shapes[-1]
    shp.left, shp.top, shp.width, shp.height = Inches(x), Inches(y), Inches(w), Inches(h)
    return shp


lbl = add_copy(by["TextBox 8"]._element, "TextBox BottomLine", 0.72, 5.30, 11.89, 0.22)
set_text(lbl.text_frame, "Bottom Line")
add_copy(by["Rectangle 9"]._element, "Rectangle BottomLine", 0.72, 5.57, 11.89, 0.01)
body = add_copy(by["TextBox 8"]._element, "TextBox BottomLineBody", 0.72, 5.68, 11.89, 0.62)
set_text(body.text_frame, "The FY27 budget is the swing factor for the next 12 months. A clean appropriation and an on-time Sentinel "
                          "Milestone B would support the long thesis; any sell signal above triggers a full thesis review.")
body.text_frame.word_wrap = True
for p in body.text_frame.paragraphs:
    for r in p.runs:
        r.font.bold, r.font.size, r.font.name = False, Pt(11), "Arial"

# source line, styled like the footer text
foot = by["TextBox 6"]._element
srcbox = copy.deepcopy(foot)
tree.append(srcbox)
sb = new.shapes[-1]
cnv = srcbox.find(qn("p:nvSpPr")).find(qn("p:cNvPr"))
cnv.set("id", str(max(int(e.get("id")) for e in tree.iter(qn("p:cNvPr"))) + 1))
cnv.set("name", "TextBox Sources")
sb.left, sb.top, sb.width, sb.height = Inches(0.72), Inches(6.47), Inches(11.89), Inches(0.22)
set_text(sb.text_frame, "Sources: DoW FY2027 budget request; Air Force and Northrop releases; Northrop Q2 and Q3 2026 earnings releases; "
                        "Barclays, UBS and Deutsche Bank notes (Oct 20-21, 2026).")
prs.save(OUT)
print("saved", OUT, "slides", len(prs.slides))
