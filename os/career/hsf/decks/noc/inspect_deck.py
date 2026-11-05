import sys
from pptx import Presentation
from pptx.util import Emu

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
prs = Presentation(sys.argv[1])
print("slide size", Emu(prs.slide_width).inches, "x", Emu(prs.slide_height).inches, "| slides", len(prs.slides))
for i, s in enumerate(prs.slides, 1):
    title = next((sh.text_frame.text for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
    print(f"\n=== slide {i}: layout={s.slide_layout.name!r} first text={title[:60]!r}")
    if i != int(sys.argv[2]):
        continue
    for sh in s.shapes:
        kind = sh.shape_type
        pos = f"x={Emu(sh.left).inches:.2f} y={Emu(sh.top).inches:.2f} w={Emu(sh.width).inches:.2f} h={Emu(sh.height).inches:.2f}" if sh.width else ""
        line = f"  [{sh.shape_id}] {sh.name!r} {kind} {pos}"
        if sh.has_text_frame:
            runs = [r for p in sh.text_frame.paragraphs for r in p.runs]
            f = runs[0].font if runs else None
            fi = f"font={f.name} size={f.size.pt if f and f.size else None} bold={f.bold}" if f else ""
            line += f" | {fi} | text={sh.text_frame.text[:90]!r}"
        if sh.has_table:
            t = sh.table
            line += f" | TABLE {len(t.rows)}x{len(t.columns)} colw=" + ",".join(f"{Emu(c.width).inches:.2f}" for c in t.columns)
            line += " rowh=" + ",".join(f"{Emu(r.height).inches:.2f}" for r in t.rows)
            for r in t.rows:
                cells = []
                for c in r.cells:
                    runs = [rr for p in c.text_frame.paragraphs for rr in p.runs]
                    f = runs[0].font if runs else None
                    cells.append(f"{c.text_frame.text[:28]!r}({f.size.pt if f and f.size else '-'}{'b' if f and f.bold else ''})")
                line += "\n      " + " | ".join(cells)
        print(line)
