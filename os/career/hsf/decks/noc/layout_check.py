"""Estimate laid-out text heights with real Arial metrics (no PowerPoint), and report overflow / collisions per slide."""
import sys
from pptx import Presentation
from pptx.util import Emu
from PIL import ImageFont

FONTS = {False: "C:/Windows/Fonts/arial.ttf", True: "C:/Windows/Fonts/arialbd.ttf"}
_cache = {}


def font(sz, b):
    k = (round(sz * 4), b)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(FONTS[b], size=max(1, round(sz * 4)))  # 4x for precision; divide widths by 4
    return _cache[k]


def para_height(p, width_pt, default_sz=18):
    runs = p.runs
    sz = next((r.font.size.pt for r in runs if r.font.size), default_sz)
    if not p.text.strip():
        return sz * 1.2
    words = []
    for r in runs:
        b = bool(r.font.bold)
        s = r.font.size.pt if r.font.size else sz
        for w in r.text.replace("\n", " ").split(" "):
            if w:
                words.append((w, s, b))
    lines, cur = 1, 0.0
    for w, s, b in words:
        wl = font(s, b).getlength(w + " ") / 4
        if cur + wl > width_pt and cur > 0:
            lines += 1; cur = wl
        else:
            cur += wl
    space = (p.space_after.pt if p.space_after is not None else 0)
    return lines * sz * 1.2 + space


def frame_height(tf, width_in, insets=None):
    bp = tf._txBody.find("{http://schemas.openxmlformats.org/drawingml/2006/main}bodyPr")
    get = lambda a, d: Emu(int(bp.get(a))).inches if bp is not None and bp.get(a) is not None else d
    l, r, t, b = get("lIns", .1), get("rIns", .1), get("tIns", .05), get("bIns", .05)
    if insets:
        l, r, t, b = insets
    w = max(0.2, width_in - l - r) * 72
    return sum(para_height(p, w) for p in tf.paragraphs) / 72 + t + b


def boxes(slide):
    out = []
    for sh in slide.shapes:
        L, T, W, H = (Emu(v).inches for v in (sh.left, sh.top, sh.width, sh.height))
        if getattr(sh, "has_table", False) and sh.has_table:
            tot = 0
            cols = [Emu(c.width).inches for c in sh.table.columns]
            for row in sh.table.rows:
                need = Emu(row.height).inches
                for ci, c in enumerate(row.cells):
                    ml = Emu(c.margin_left).inches; mr = Emu(c.margin_right).inches
                    mt = Emu(c.margin_top).inches; mb = Emu(c.margin_bottom).inches
                    need = max(need, frame_height(c.text_frame, cols[ci], (ml, mr, mt, mb)))
                tot += need
            out.append((sh.name, T, T + tot, L, L + W, "TABLE"))
        elif sh.has_text_frame and sh.text_frame.text.strip():
            h = frame_height(sh.text_frame, W)
            out.append((sh.name, T, T + max(h, 0), L, L + W, sh.text_frame.text.strip().replace("\n", " ")[:40]))
        elif H >= 0.05:
            out.append((sh.name, T, T + H, L, L + W, "PIC/SHAPE"))
    return out


def check(path):
    prs = Presentation(path)
    total = 0
    for i, sl in enumerate(prs.slides, 1):
        bx = boxes(sl)
        issues = []
        for n, t, b, l, r, txt in bx:
            foot = t > 6.75 or txt.startswith(("Source", "Note", "Hall Street Fund Equity", "The Northrop Grumman logo", "Photo:", "*RTX"))
            if not foot and b > 6.42:
                issues.append(f"  LOW  {n} bottom={b:.2f} '{txt}'")
            if foot and t < 6.75 and b > 6.78:
                issues.append(f"  SRC  {n} runs into footer (bottom={b:.2f}) '{txt}'")
        for a in range(len(bx)):
            for c in range(a + 1, len(bx)):
                A, C = bx[a], bx[c]
                ov = min(A[2], C[2]) - max(A[1], C[1]); oh = min(A[4], C[4]) - max(A[3], C[3])
                if ov > 0.04 and oh > 0.1 and not (A[5] == "PIC/SHAPE" and C[5] == "PIC/SHAPE"):
                    issues.append(f"  OVER {A[0]} x {C[0]} by {ov:.2f}in: '{A[5]}' / '{C[5]}'")
        total += len(issues)
        print(f"slide {i}: {'ok' if not issues else str(len(issues)) + ' issue(s)'}")
        for x in issues:
            print(x)
    print("TOTAL ISSUES", total)


if __name__ == "__main__":
    check(sys.argv[1])
