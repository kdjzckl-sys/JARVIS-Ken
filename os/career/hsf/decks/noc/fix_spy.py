"""Correct the S&P 500 YTD figure on the deck: SPY 31 Dec 2025 close 681.92 -> 4 Nov 2026 close 766.81 = +12.4% (deck said 12.5%)."""
import sys
from pptx import Presentation

src, dst = sys.argv[1], sys.argv[2]
OLD, NEW = "(SPY) up 12.5%", "(SPY) up 12.4%"
p = Presentation(src)
hits = 0
for i, s in enumerate(p.slides, 1):
    for sh in s.shapes:
        frames = [sh.text_frame] if sh.has_text_frame else []
        if sh.has_table:
            frames += [c.text_frame for r in sh.table.rows for c in r.cells]
        for tf in frames:
            for para in tf.paragraphs:
                for r in para.runs:
                    if OLD in r.text:
                        r.text = r.text.replace(OLD, NEW)
                        hits += 1
                        print(f"slide {i}: fixed in one run")
                if OLD in "".join(r.text for r in para.runs):
                    sys.exit(f"slide {i}: text split across runs, not fixed")
assert hits == 1, hits
p.save(dst)
print("saved", dst)
