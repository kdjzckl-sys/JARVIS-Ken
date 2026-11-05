"""Split 'Catalysts and Risks' into two full-width slides: 'Catalysts: Next 12 Months' and 'Risks and Sell Signals' (Kenneth, 2026-11-05).
Same rows as before; the tables widen to the full page and each slide gets a one-line takeaway and its own bottom line and sources."""
import sys, copy
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.oxml.ns import qn

SRC, OUT = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
title_of = lambda s: next((sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
T = {title_of(s): s for s in prs.slides}
cr, ex = T["Catalysts and Risks"], T["Executive Summary"]


def shp(slide, name):
    return next(s for s in slide.shapes if s.name == name)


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


def drop(slide, *names):
    for n in names:
        e = shp(slide, n)._element
        e.getparent().remove(e)


def paste(slide, element, name):
    e = copy.deepcopy(element)
    slide.shapes._spTree.append(e)
    cn = e.find(".//" + qn("p:cNvPr"))
    cn.set("id", str(max(int(x.get("id")) for x in slide.shapes._spTree.iter(qn("p:cNvPr"))) + 1))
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


def layout(slide, table, title, takeaway, bottom, sources):
    set_text(shp(slide, "TextBox 1").text_frame, title)
    sub = paste(slide, shp(ex, "TextBox 9")._element, "TextBox 9")
    set_text(sub.text_frame, takeaway)
    gf = shp(slide, table)
    gf.left, gf.top = Pt(52), Pt(102)
    for i, w in enumerate([34, 250, 230, 342]):
        gf.table.columns[i].width = Pt(w)
    for i, r in enumerate(gf.table.rows):
        r.height = Pt(28 if i == 0 else 58)
    gf.width, gf.height = Pt(856), sum(r.height for r in gf.table.rows)
    for n, y in (("TextBox BottomLine", 318), ("Rectangle BottomLine", 337), ("TextBox BottomLineBody", 341)):
        shp(slide, n).top = Pt(y)
    set_text(shp(slide, "TextBox BottomLineBody").text_frame, bottom)
    set_text(shp(slide, "TextBox Sources").text_frame, sources)


rk = clone(cr)
drop(cr, "TextBox 8", "Rectangle 9", "TextBox 11", "Rectangle 12", "Table 13")
drop(rk, "TextBox 8", "Rectangle 9", "TextBox 11", "Rectangle 12", "Table 10")
layout(cr, "Table 10", "Catalysts: Next 12 Months",
       "Three dated events in the next 12 months can close the gap between the price and our value.",
       "The FY27 budget is the swing factor; a clean appropriation and an on-time Sentinel Milestone B support the thesis.",
       "Sources: DoW FY2027 budget request; Air Force and Northrop releases (Sentinel, B-21); Northrop Q3 2026 earnings release and call.")
layout(rk, "Table 13", "Risks and Sell Signals",
       "Each risk has a sell signal set in advance; if any one is hit, we re-run the whole thesis.",
       "Washington is the biggest risk; execution on fixed-price programs is second.",
       "Sources: DoW FY2027 budget request; Northrop Q2 and Q3 2026 earnings releases; Barclays, UBS and Deutsche Bank notes (Oct 20-21, 2026).")

lst = prs.slides._sldIdLst
ids = {prs.part.related_part(e.get(qn("r:id"))): e for e in list(lst)}
new_e = ids[rk.part]
lst.remove(new_e)
ids[cr.part].addnext(new_e)
for n, s in enumerate(prs.slides, 1):
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip().isdigit() and Emu(sh.left).inches > 11 and Emu(sh.top).inches > 6.6:
            set_text(sh.text_frame, str(n))
prs.save(OUT)
for n, s in enumerate(Presentation(OUT).slides, 1):
    print(n, title_of(s))
