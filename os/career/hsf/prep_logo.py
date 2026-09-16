# -*- coding: utf-8 -*-
"""Recover a transparent HSF logo from the flattened one.

`assets/logo_paper.png` is the mark already composited onto the workshop template's
#F1F1F3. Drop it on any other background -- the Keynote template's #F5F5F7, say -- and
you get a visible pale rectangle around it.

Rather than re-flatten per template (one asset per background, forever), un-matte it
once. For a logo on a FLAT background, every pixel is

    p = a * c + (1 - a) * bg

Solving per pixel with `a = max_channel((bg - p) / bg)` recovers the coverage, and
`c = (p - (1 - a) * bg) / a` recovers the ink underneath. Anti-aliased edges come back
as partial alpha, so there is no halo at any size on any field.

Run:  py prep_logo.py      ->  assets/logo_alpha.png
"""
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets")

SRC = os.path.join(ASSET, "logo_paper.png")
DST = os.path.join(ASSET, "logo_alpha.png")
BG = (241, 241, 243)          # what logo_paper.png was flattened onto


def unmatte(src=SRC, dst=DST, bg=BG):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    px = im.load()

    # Pass 1 -- raw coverage. The darkest ink here is navy, not black, so the raw
    # maximum lands near 0.85, not 1.0. Using it as-is ships a logo permanently at 85%
    # opacity, which reads as a washed-out mark rather than a transparent one.
    cov = [[0.0] * w for _ in range(h)]
    amax = 0.0
    for y in range(h):
        row = cov[y]
        for x in range(w):
            r, g, b = px[x, y]
            a = max((bg[0] - r) / float(bg[0]),
                    (bg[1] - g) / float(bg[1]),
                    (bg[2] - b) / float(bg[2]))
            if a > 0.0:
                row[x] = a
                if a > amax:
                    amax = a
    if amax <= 0:
        raise ValueError("no ink found in %s -- wrong bg?" % src)

    # Pass 2 -- normalize so solid ink is fully opaque, then solve the colour under it.
    out = Image.new("RGBA", (w, h))
    op = out.load()
    for y in range(h):
        row = cov[y]
        for x in range(w):
            a = row[x] / amax
            if a <= 0.004:
                op[x, y] = (0, 0, 0, 0)
                continue
            a = min(1.0, a)
            r, g, b = px[x, y]
            c = []
            for i, v in enumerate((r, g, b)):
                ci = (v - (1.0 - a) * bg[i]) / a
                c.append(int(round(min(255.0, max(0.0, ci)))))
            op[x, y] = (c[0], c[1], c[2], int(round(a * 255)))
    out.save(dst)
    return dst, out.size


if __name__ == "__main__":
    p, size = unmatte()
    print("wrote %s  %dx%d" % (p, size[0], size[1]))
    sys.exit(0)
