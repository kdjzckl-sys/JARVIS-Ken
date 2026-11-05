"""Geometry and table styling of selected slides (points)."""
import sys
from pptx import Presentation
from pptx.util import Emu

sys.stdout.reconfigure(encoding="utf-8")
pt = lambda e: round(Emu(e).pt)
for i, s in enumerate(Presentation(sys.argv[1]).slides, 1):
    if str(i) not in sys.argv[2].split(","):
        continue
    print(f"######## slide {i}")
    for sh in s.shapes:
        kind = "TABLE" if sh.has_table else ("PIC" if sh.shape_type == 13 else ("TEXT" if sh.has_text_frame else str(sh.shape_type)))
        t = sh.text_frame.text.strip().replace("\n", " / ")[:40] if sh.has_text_frame else ""
        print(f"  {sh.name:28s} {kind:5s} x{pt(sh.left):4d} y{pt(sh.top):4d} w{pt(sh.width):4d} h{pt(sh.height):4d}  {t}")
        if sh.has_table:
            tb = sh.table
            cw = [pt(c.width) for c in tb.columns]
            rh = [pt(r.height) for r in tb.rows]
            def f(c):
                r = next((r for p in c.text_frame.paragraphs for r in p.runs), None)
                return (r.font.size.pt if r is not None and r.font.size else None, r.font.bold if r is not None else None)
            print(f"      rows {len(tb.rows)} cols {len(tb.columns)} colw {cw} rowh {rh}")
            print(f"      header font {f(tb.cell(0, 0))} body font {f(tb.cell(1, min(1, len(tb.columns) - 1)))} first-col {f(tb.cell(1, 0))}")
