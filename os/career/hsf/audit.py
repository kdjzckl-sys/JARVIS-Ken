# -*- coding: utf-8 -*-
"""Layout audit for an HSF deck. Catches the failures the eye misses on slide 19.

python-pptx will happily place a textbox whose CONTENT is taller than the box, and
PowerPoint renders the overflow. So a shape's declared height proves nothing -- this
re-measures every run against the real Arial metrics and reports where the rendered
text actually ends.

Checks, per slide:
  OVERFLOW  rendered text crosses the footer rule (y = FOOT_Y - 0.16)
  BLEED     any shape or rendered text crosses the canvas edge
  COLLIDE   two text blocks in the same column overlap vertically
  TINY      a run below the 7.5pt legibility floor

Run:  py audit.py "<path to .pptx>"
Exit code is the number of OVERFLOW + BLEED findings, so it gates a build.
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pptx import Presentation
from pptx.util import Emu

from hsftheme import W, H, FOOT_Y, text_h, _font, smart

EMU = 914400.0
FLOOR = 7.5          # pt
SAFE_BOTTOM = FOOT_Y - 0.16
EPS = 0.02


def runs_of(shape):
    """[(text, size_pt, bold, italic, track)] for every run in a shape."""
    out = []
    if not shape.has_text_frame:
        return out
    for p in shape.text_frame.paragraphs:
        line = p.line_spacing if isinstance(p.line_spacing, float) else 1.2
        for r in p.runs:
            sz = r.font.size.pt if r.font.size is not None else 18.0
            spc = r.font._rPr.get('spc')
            out.append((r.text, sz, bool(r.font.bold), bool(r.font.italic),
                        int(spc) if spc else 0, line))
    return out


def rendered_bottom(shape):
    """Where the text in this shape actually ends, in inches from the slide top."""
    rs = runs_of(shape)
    if not rs:
        return None
    top = shape.top / EMU
    wid = shape.width / EMU
    total = 0.0
    # paragraphs are the unit of stacking; group runs by paragraph
    if shape.has_text_frame:
        for p in shape.text_frame.paragraphs:
            line = p.line_spacing if isinstance(p.line_spacing, float) else 1.2
            txt_ = "".join(r.text for r in p.runs)
            if not txt_:
                continue
            r0 = p.runs[0]
            sz = r0.font.size.pt if r0.font.size is not None else 18.0
            spc = r0.font._rPr.get('spc')
            total += text_h(txt_, wid, sz, line, bool(r0.font.bold),
                            bool(r0.font.italic), int(spc) if spc else 0)
            if p.space_after is not None:
                total += p.space_after.pt / 72.0
    return top + total


def audit(path):
    prs = Presentation(path)
    findings = []
    for i, slide in enumerate(prs.slides, start=1):
        boxes = []
        # Title, divider and closer slides carry no footer rule, so the footer limit
        # does not apply to them -- only the canvas edge does.
        footered = any(
            sh.has_text_frame and abs(sh.top / EMU - FOOT_Y) < 0.05
            for sh in slide.shapes if sh.top is not None)
        for sh in slide.shapes:
            try:
                left, top = sh.left / EMU, sh.top / EMU
                wd, ht = sh.width / EMU, sh.height / EMU
            except TypeError:
                continue

            # BLEED -- shape geometry outside the canvas
            if left < -EPS or top < -EPS or left + wd > W + EPS or top + ht > H + EPS:
                findings.append((i, "BLEED", "shape at (%.2f,%.2f) %.2fx%.2f" %
                                 (left, top, wd, ht)))

            rb = rendered_bottom(sh)
            if rb is None:
                continue

            txt_preview = "".join(r[0] for r in runs_of(sh))[:52]

            # TINY -- below the legibility floor
            for t, sz, b, it, tr, ln in runs_of(sh):
                if t.strip() and sz < FLOOR - 0.01:
                    findings.append((i, "TINY", "%.1fpt  %r" % (sz, t[:40])))
                    break

            # OVERFLOW -- rendered text crosses the footer rule
            is_footer = abs(top - FOOT_Y) < 0.05
            if footered and not is_footer and rb > SAFE_BOTTOM + EPS:
                findings.append((i, "OVERFLOW", "ends y=%.2f (limit %.2f)  %r" %
                                 (rb, SAFE_BOTTOM, txt_preview)))

            if rb > H + EPS:
                findings.append((i, "BLEED", "text ends y=%.2f off-canvas  %r" %
                                 (rb, txt_preview)))

            boxes.append((left, top, wd, rb, txt_preview))

        # COLLIDE -- overlapping text in the same column
        for a in range(len(boxes)):
            for b in range(a + 1, len(boxes)):
                x1, y1, w1, b1, t1 = boxes[a]
                x2, y2, w2, b2, t2 = boxes[b]
                if not t1.strip() or not t2.strip():
                    continue
                # horizontal overlap > 60% of the narrower box
                ox = min(x1 + w1, x2 + w2) - max(x1, x2)
                if ox < 0.6 * min(w1, w2):
                    continue
                oy = min(b1, b2) - max(y1, y2)
                if oy > 0.06:
                    findings.append((i, "COLLIDE", "%.2f\" overlap  %r  vs  %r" %
                                     (oy, t1[:26], t2[:26])))

    hard = [f for f in findings if f[1] in ("OVERFLOW", "BLEED")]
    if not findings:
        print("clean: %d slides, no findings" % len(prs.slides.__iter__.__self__._sldIdLst))
    for i, kind, msg in findings:
        print("s%02d  %-8s  %s" % (i, kind, msg))
    print("\n%d finding(s): %d hard (overflow/bleed), %d soft" %
          (len(findings), len(hard), len(findings) - len(hard)))
    return len(hard)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else \
        r"C:\Users\lionelke\Downloads\HSF - How to Research a Company.pptx"
    sys.exit(min(audit(src), 120))
