"""Bring the team's new online slide 'The Defense Industry: Updated Look' (SharePoint version of 5 Nov 2026, 09:13 ET) into our deck,
rebuilt in the deck's own style from 'The Defense Industry', placed right after it, then renumber.
Also fix slide 'What Has Changed at Northrop in 2026': Q3 EPS consensus was $7.16 (Bloomberg, per Barclays and Wells Fargo); $7.18 was Wells Fargo's own estimate."""
import sys, copy
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn

SRC, OUT = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
title_of = lambda s: next((sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
slides = list(prs.slides)
assert not any(title_of(s) == "The Defense Industry: Updated Look" for s in slides), "slide already present"
src = next(s for s in slides if title_of(s) == "The Defense Industry")


def set_runs(para, texts):
    """Put texts into the paragraph's existing runs in order (keeps each run's formatting); drop extra runs."""
    runs = list(para.runs)
    assert len(runs) >= len(texts), (len(runs), texts)
    for r, t in zip(runs, texts):
        r.text = t
    for r in runs[len(texts):]:
        r._r.getparent().remove(r._r)


def set_text(tf, text):
    paras = list(tf.paragraphs)
    keep = next((p for p in paras if p.runs), paras[0])
    for p in paras:
        if p is not keep:
            p._p.getparent().remove(p._p)
    set_runs(keep, [text]) if keep.runs else setattr(keep.add_run(), "text", text)


def set_cell(cell, text, align=None):
    set_text(cell.text_frame, text)
    if align is not None:
        cell.text_frame.paragraphs[0].alignment = align


# ---- 1. fix the consensus figure on 'What Has Changed at Northrop in 2026'
chg = next(s for s in slides if title_of(s) == "What Has Changed at Northrop in 2026")
hits = 0
for sh in chg.shapes:
    if sh.has_table:
        for row in sh.table.rows:
            for c in row.cells:
                for p in c.text_frame.paragraphs:
                    for r in p.runs:
                        if "about $7.18" in r.text:
                            r.text = r.text.replace("about $7.18", "about $7.16"); hits += 1
assert hits == 1, hits

# ---- 2. clone 'The Defense Industry' (every shape, images re-linked)
sl = prs.slides.add_slide(src.slide_layout)
for shp in list(sl.shapes):
    shp._element.getparent().remove(shp._element)
rid_map = {rid: sl.part.relate_to(rel._target, rel.reltype) for rid, rel in src.part.rels.items() if rel.reltype.endswith("/image")}
for shp in src.shapes:
    e = copy.deepcopy(shp._element)
    for blip in e.iter(qn("a:blip")):
        if blip.get(qn("r:embed")) in rid_map:
            blip.set(qn("r:embed"), rid_map[blip.get(qn("r:embed"))])
    sl.shapes._spTree.append(e)
by = {s.name: s for s in sl.shapes}

set_text(by["TextBox 1"].text_frame, "The Defense Industry: Updated Look")
set_text(by["TextBox 9"].text_frame, "Demand is visible in a record backlog; the open question is how much of the $1.5T request Congress enacts.")
lab = {s.text_frame.text.strip(): s for s in sl.shapes if s.has_text_frame}
set_text(lab["Size and Growth"].text_frame, "Industry Developments")
set_text(lab["How the Industry Works"].text_frame, "Potential Catalysts and Key Risks")
set_text(lab["How Northrop Compares ($ in billions)"].text_frame, "What Could Move Northrop Grumman?")

# left table: Metric | Latest Update | Why It Matters (same 3 x 5 shape as Size and Growth)
t12 = by["Table 12"].table
dev = [["Metric", "Latest Update", "Why It Matters"],
       ["Northrop Q3 backlog", "$109.6B (record)", "Demand visibility"],
       ["Q3 new awards", "$16.4B", "New contract activity"],
       ["FY2027 defense budget", "$1.5T proposed", "Not yet approved"],
       ["U.S. customer exposure", "84% of 2025 sales", "Budget sensitivity"]]
assert len(t12.rows) == 5 and len(t12.columns) == 3
for ri, row in enumerate(dev):
    for ci, v in enumerate(row):
        set_cell(t12.cell(ri, ci), v)

# right text: two paragraphs with bold lead-ins, team's wording
tf = by["TextBox 15"].text_frame
paras = list(tf.paragraphs)
assert len(paras) == 3 and all(len(p.runs) >= 2 for p in paras), [len(p.runs) for p in paras]
set_runs(paras[0], ["Potential catalysts:", " the B-21 production ramp could support future revenue growth; Sentinel milestones reinforce "
                     "nuclear modernization; higher approved defense spending could create new awards."])
set_runs(paras[1], ["Key risks:", " Congress may approve less than the proposed budget; fixed-price program costs can pressure margins; "
                     "funding delays may slow contract awards and schedules."])
paras[2]._p.getparent().remove(paras[2]._p)

# bottom table: drop the Ticker column and the highlighted Northrop row, refill with the team's four items
gf = by["Table 18"]
tbl = gf.table._tbl
grid = tbl.find(qn("a:tblGrid"))
grid.remove(list(grid)[1])
for tr in tbl.findall(qn("a:tr")):
    tr.remove(tr.findall(qn("a:tc"))[1])
trs = tbl.findall(qn("a:tr"))
tbl.remove(trs[-1])
t18 = gf.table
widths = [230, 346, 140, 140]
for ci, w in enumerate(widths):
    t18.columns[ci].width = Pt(w)
move = [["Catalyst / Risk", "Why It Matters to NOC", "Potential Stock Impact", "Timing"],
        ["B-21 production acceleration", "Higher production volume and improved execution", "Potential positive", "2027 onward"],
        ["Sentinel development milestones", "Progress toward planned testing and modernization", "Potential positive", "Milestone B end-2026; first flight 2027"],
        ["FY2027 budget outcome", "Determines funding available for new and existing programs", "Positive or negative", "Budget negotiations, after the midterms"],
        ["Program cost / schedule pressure", "Could reduce margins and delay expected cash generation", "Negative", "Ongoing"]]
assert len(t18.rows) == 5 and len(t18.columns) == 4
for ri, row in enumerate(move):
    for ci, v in enumerate(row):
        set_cell(t18.cell(ri, ci), v, PP_ALIGN.LEFT)
gf.width = Pt(sum(widths))
gf.height = sum(r.height for r in t18.rows)

set_text(by["Sources"].text_frame, "Sources: Northrop Grumman Q3 2026 earnings release (Oct 20, 2026); FY2027 defense budget request (proposed, not enacted spending); "
                                    "Northrop and Air Force program updates; Cestrian and UBS notes (Oct 2026) for Sentinel timing.")

# ---- 3. place it right after 'The Defense Industry', renumber page numbers
lst = prs.slides._sldIdLst
ids = list(lst)
new_id = ids[-1]
src_id = next(e for e in ids if prs.part.related_part(e.get(qn("r:id"))) is src.part)
lst.remove(new_id)
src_id.addnext(new_id)
for n, s in enumerate(prs.slides, 1):
    for shp in s.shapes:
        if shp.has_text_frame and shp.text_frame.text.strip().isdigit() and Emu(shp.left).inches > 11 and Emu(shp.top).inches > 6.6:
            set_text(shp.text_frame, str(n))
prs.save(OUT)
for n, s in enumerate(prs.slides, 1):
    print(n, title_of(s)[:60])
