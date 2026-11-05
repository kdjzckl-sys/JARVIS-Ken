"""Bigger type on the Catalysts and Risks slides: table header 16pt, table body 15pt, takeaway and bottom line 15pt.
The bottom line is then placed just under the table's estimated height (Arial metrics from layout_check)."""
import sys
from pptx import Presentation
from pptx.util import Pt, Emu
import layout_check as L

SRC, OUT = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
title_of = lambda s: next((sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
for s in prs.slides:
    if title_of(s) not in ("Catalysts: Next 12 Months", "Risks and Sell Signals"):
        continue
    by = {sh.name: sh for sh in s.shapes}
    gf = next(sh for sh in s.shapes if sh.has_table)
    for ri, row in enumerate(gf.table.rows):
        for c in row.cells:
            for p in c.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(16 if ri == 0 else 15)
        row.height = Pt(30 if ri == 0 else 64)
    for n in ("TextBox 9", "TextBox BottomLineBody"):
        for p in by[n].text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(15)
    for p in by["TextBox BottomLine"].text_frame.paragraphs:
        for r in p.runs:
            r.font.size = Pt(16)
    gf.height = sum(r.height for r in gf.table.rows)
    bottom = next(b for b in L.boxes(s) if b[0] == gf.name)[2] * 72  # estimated bottom of the table, pt
    y = bottom + 22
    by["TextBox BottomLine"].top = Pt(y)
    by["TextBox BottomLine"].height = Pt(20)
    by["Rectangle BottomLine"].top = Pt(y + 22)
    by["TextBox BottomLineBody"].top = Pt(y + 27)
    by["TextBox BottomLineBody"].height = Pt(22)
    print(f"{title_of(s)}: table ends ~{bottom:.0f}pt, bottom line at {y:.0f}pt")
prs.save(OUT)
