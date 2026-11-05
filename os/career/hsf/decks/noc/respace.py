"""Re-space slides after the font upsizing so nothing collides. Geometry in inches; every target shape is asserted."""
import sys
from pptx import Presentation
from pptx.util import Inches, Pt

SRC, OUT = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
title_of = lambda s: next((sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
S = {title_of(s): s for s in prs.slides}


def sh(slide_title, name):
    s = S[slide_title]
    for x in s.shapes:
        if x.name == name:
            return x
    raise SystemExit(f"missing {slide_title} / {name}")


def geo(shape, x=None, y=None, w=None, h=None):
    if x is not None: shape.left = Inches(x)
    if y is not None: shape.top = Inches(y)
    if w is not None: shape.width = Inches(w)
    if h is not None: shape.height = Inches(h)


def size(shape, pt):
    frames = [shape.text_frame] if shape.has_text_frame else []
    if getattr(shape, "has_table", False) and shape.has_table:
        frames = [c.text_frame for r in shape.table.rows for c in r.cells]
    for tf in frames:
        for p in tf.paragraphs:
            for r in p.runs:
                r.font.size = Pt(pt)


def set_text(shape, text):
    tf = shape.text_frame
    paras = list(tf.paragraphs)
    keep = next((p for p in paras if p.runs), paras[0])
    for p in paras:
        if p is not keep:
            p._p.getparent().remove(p._p)
    runs = list(keep.runs)
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    runs[0].text = text


def drop_empty_paras(shape):
    for p in list(shape.text_frame.paragraphs):
        if not p.text.strip() and len(shape.text_frame.paragraphs) > 1:
            p._p.getparent().remove(p._p)


# cover: source line up (no footer on the cover)
cover = next(t for t in S if t.startswith("Northrop Grumman Corporation"))
geo(sh(cover, "TextBox 8"), y=6.4)

# executive summary: one-line captions
ex = S["Executive Summary"]
caps = {"B-21 Raider:": "B-21 Raider: capacity +25%", "Sentinel ICBM:": "Sentinel: Milestone B by end-2026",
        "E-2D Hawkeye:": "E-2D Hawkeye: Navy early warning", "Cygnus:": "Cygnus: Space Systems, 24% of sales"}
hit = 0
for x in ex.shapes:
    if x.has_text_frame:
        for k, v in caps.items():
            if x.text_frame.text.startswith(k):
                set_text(x, v); hit += 1
assert hit == 4, hit

# why northrop grumman: wide reasoning column, photo up, captions apart
t = "Why Northrop Grumman"
geo(sh(t, "TextBox 10"), w=6.35, h=1.5)
geo(sh(t, "Rectangle 15"), y=3.42)
geo(sh(t, "Picture 11"), y=3.58)
geo(sh(t, "TextBox 12"), y=5.2, h=0.22, w=2.9)
geo(sh(t, "TextBox 13"), y=5.45, h=0.22, w=2.9)
geo(sh(t, "TextBox 20"), y=6.47)

# what northrop does: body 12pt, programs row down, one-line source and note
t = "What Northrop Does"
size(sh(t, "TextBox 10"), 12)
geo(sh(t, "TextBox 15"), y=4.62); geo(sh(t, "Rectangle 16"), y=4.89)
for p, c in (("Picture 17", "TextBox 18"), ("Picture 19", "TextBox 20"), ("Picture 21", "TextBox 22"), ("Picture 23", "TextBox 24")):
    geo(sh(t, p), y=4.98); geo(sh(t, c), y=6.12)
src = sh(t, "TextBox 25")
paras = [p for p in src.text_frame.paragraphs if p.text.strip()]
paras[0].runs[0].text = ("Source: Northrop 2025 Form 10-K; Q3 2026 earnings release (Oct 20, 2026); segment margins per Barclays and Wells Fargo. "
                         "Photos: USAF, USN, NASA (public domain).")
paras[1].runs[0].text = "Note: Intersegment sales are removed from the total. Total margin is GAAP operating margin; Q3 segment margin was 12.1%."
geo(src, y=6.38)

# defense industry: two-line source sits higher
geo(sh("The Defense Industry", "Sources"), y=6.38)

# our early view: questions block and photo move below the taller tables
t = "Our Early View"
geo(sh(t, "TextBox 14"), y=5.0); geo(sh(t, "Rectangle 15"), y=5.27)
geo(sh(t, "TextBox 21"), y=5.35, h=1.05)
pic = sh(t, "Picture 16")
geo(pic, y=5.0, h=1.2)
pic.crop_top, pic.crop_bottom = 0.1, 0.1
set_text(sh(t, "TextBox 17"), "B-21 refueling from a KC-135, Apr 2026")
geo(sh(t, "TextBox 17"), y=6.22)
geo(sh(t, "TextBox 18"), y=6.42)

# where we differ: lower blocks up, no spacer paragraphs, 12pt body
t = "Where We Differ From the Market"
for n, y in (("TextBox 11", 3.42), ("Rectangle 12", 3.69), ("TextBox 14", 3.42), ("Rectangle 15", 3.69)):
    geo(sh(t, n), y=y)
mk = sh(t, "TextBox 19")
drop_empty_paras(mk)
size(mk, 12)
for p in mk.text_frame.paragraphs:
    p.space_after = Pt(6)
geo(mk, y=3.8, w=5.82, h=2.5)
rep = sh(t, "TextBox 16")
size(rep, 12)
geo(rep, y=3.8, h=2.5)
geo(sh(t, "TextBox 17"), y=6.4)

# catalysts and risks: bottom line below the taller risk table
t = "Catalysts and Risks"
geo(sh(t, "TextBox BottomLine"), y=5.8); geo(sh(t, "Rectangle BottomLine"), y=6.07)
set_text(sh(t, "TextBox BottomLineBody"), "The FY27 budget is the swing factor; a clean appropriation and an on-time Sentinel Milestone B support the thesis.")
size(sh(t, "TextBox BottomLineBody"), 12)
geo(sh(t, "TextBox BottomLineBody"), y=6.13, h=0.26)

# appendix: the two dense tables at 11pt
t = "Appendix: Valuation Detail"
for n in ("Table 15", "Table 21"):
    size(sh(t, n), 11)
for r in sh(t, "Table 21").table.rows:
    r.height = Inches(0.24)

prs.save(OUT)
print("saved", OUT)
