"""Dump every text run of a deck with addresses: slide / shape / paragraph (or table cell). Bold runs are wrapped in **."""
import sys
from pptx import Presentation

sys.stdout.reconfigure(encoding="utf-8")
skip = {"Hall Street Fund Equity Research | Northrop Grumman (NYSE: NOC)"}
for i, s in enumerate(Presentation(sys.argv[1]).slides, 1):
    if len(sys.argv) > 2 and str(i) not in sys.argv[2].split(","):
        continue
    print(f"################ slide {i}")
    for sh in s.shapes:
        if sh.has_text_frame:
            t = sh.text_frame.text.strip()
            if not t or t in skip or t.isdigit():
                continue
            for pi, p in enumerate(sh.text_frame.paragraphs):
                if p.text.strip():
                    print(f"[{sh.name}] p{pi}: " + "".join(f"**{r.text}**" if r.font.bold else r.text for r in p.runs))
        if sh.has_table:
            for ri, row in enumerate(sh.table.rows):
                print(f"[{sh.name}] r{ri}: " + " | ".join(c.text.replace(chr(10), " / ") for c in row.cells))
