"""Raise every font to a presentable size by role. A size map applied to all runs, text boxes and table cells."""
import sys
from pptx import Presentation
from pptx.util import Pt

SRC, OUT = sys.argv[1], sys.argv[2]
MAP = {7.5: 9, 8: 9, 8.5: 10, 9: 11, 9.5: 11.5, 10: 12, 10.5: 12, 11: 13, 11.5: 13, 12: 14, 20: 24}
prs = Presentation(SRC)
n = 0
for sl in prs.slides:
    for sh in sl.shapes:
        frames = []
        if sh.has_text_frame:
            frames.append(sh.text_frame)
        if getattr(sh, "has_table", False) and sh.has_table:
            frames += [c.text_frame for r in sh.table.rows for c in r.cells]
        for tf in frames:
            for p in tf.paragraphs:
                for r in p.runs:
                    if r.font.size is not None:
                        new = MAP.get(round(r.font.size.pt * 2) / 2)
                        if new:
                            r.font.size = Pt(new); n += 1
prs.save(OUT)
print("runs resized:", n)
