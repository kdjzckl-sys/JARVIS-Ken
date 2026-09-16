#!/usr/bin/env python3
"""
Reconcile the two headshots so they can sit side by side.

The problem, restated precisely after inspecting the source pixels:

  Rita  345x518 JPEG, seated 3/4 portrait against a soft light-grey room.
  Wade  293x343 PNG, RGBA but alpha is 255 everywhere -- the transparency was
        flattened onto a SOLID BLACK field before it was saved. The light region
        in the lower left is not background; it is his sweater reaching the edge.

So the pair mismatches on ground (light room vs black field), not just on scale.
Grading both to mono does not fix it -- a black field stays black.

Fix: find Wade's black field BY CONNECTIVITY (flood-fill inward from border
seeds), not by brightness. Brightness alone also selects his scarf and the
shadow under his jaw, and filling those punches holes through the portrait --
the same trap build.py's defringe() documented. Then replace that field with the
tone sampled from Rita's own wall, so the two portraits share a ground.
"""
import os
from PIL import Image, ImageDraw, ImageOps, ImageEnhance, ImageFilter

HERE   = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.normpath(os.path.join(HERE, "..", "..", "v4", "assets"))
SRC    = ("C:/Users/lionelke/Downloads/webduboisimages-20260909T032525Z-1-001/"
          "webduboisimages/extracted")
OUT    = os.path.join(HERE, "assets")
PAPER  = (246, 241, 232)


def mono(im, contrast=1.10):
    g = ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(contrast)
    return ImageOps.colorize(g, black="#231F1B", white="#FBF7F0")


def background_mask(im, seeds, thresh=48):
    """
    Flood-fill from border seeds through pixels darker than `thresh`.
    Returns an L mask where 255 = background. Iterative scanline fill, so it
    does not depend on PIL's floodfill semantics or recursion limits.
    """
    w, h = im.size
    px = im.load()
    mask = Image.new("L", (w, h), 0)
    mpx = mask.load()
    def dark(x, y):
        r, g, b = px[x, y][:3]
        return max(r, g, b) < thresh
    stack = [s for s in seeds if 0 <= s[0] < w and 0 <= s[1] < h and dark(*s)]
    while stack:
        x, y = stack.pop()
        if mpx[x, y]:
            continue
        # walk left/right along the scanline
        xl = x
        while xl > 0 and dark(xl - 1, y) and not mpx[xl - 1, y]:
            xl -= 1
        xr = x
        while xr < w - 1 and dark(xr + 1, y) and not mpx[xr + 1, y]:
            xr += 1
        for xi in range(xl, xr + 1):
            mpx[xi, y] = 255
            for yy in (y - 1, y + 1):
                if 0 <= yy < h and dark(xi, yy) and not mpx[xi, yy]:
                    stack.append((xi, yy))
    return mask


def circle(im, size):
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, int((im.height - s) * 0.06),
                  (im.width - s) // 2 + s, int((im.height - s) * 0.06) + s))
    im = im.resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    m = m.resize((size, size), Image.LANCZOS)
    out = Image.new("RGB", (size, size), PAPER)
    out.paste(im, (0, 0), m)
    return out


# ---- Rita: crop to the head, grade, and sample her wall for Wade's ground ----
rita = Image.open(f"{SRC}/Rita-Coburn-headshot.jpg").convert("RGB")
rita = rita.crop((8, 10, 340, 350))          # head + shoulders out of the 3/4 frame
rita_m = mono(rita)
GROUND = rita_m.getpixel((6, 6))             # her wall, already graded
print(f"ground tone sampled from Rita's wall: {GROUND}")

# ---- Wade: lift the black field off by connectivity, then lay in that ground --
wade = Image.open(f"{SRC}/Wade-Davis-headshot.png").convert("RGB")
w, h = wade.size
seeds = ([(x, 0) for x in range(0, w, 6)] + [(x, h - 1) for x in range(0, w, 6)] +
         [(0, y) for y in range(0, h, 6)] + [(w - 1, y) for y in range(0, h, 6)])
bg = background_mask(wade, seeds, thresh=48)
filled = sum(bg.histogram()[255:])
print(f"wade background: {filled} px of {w*h} ({100*filled/(w*h):.0f}%) removed by connectivity")

# Grow the mask 4px and feather it. The background-removal left a dark speckled
# halo just inside the silhouette; it was invisible on the original black field
# and obvious the moment a light ground goes behind it. Growing the mask past the
# halo trims a hair-thin edge off the silhouette, which at 560px is not visible.
# MaxFilter(5) left the halo; MaxFilter(9) clears it. Verified by eye, both ways.
bg = bg.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.4))
wade_m = mono(wade)
ground = Image.new("RGB", wade.size, GROUND)
wade_m = Image.composite(ground, wade_m, bg)

print("writing ->")
for im, name in [(rita_m, "rita.jpg"), (wade_m, "wade.jpg")]:
    c = circle(im, 560)
    p = os.path.join(OUT, name)
    c.save(p, "JPEG", quality=88, optimize=True, progressive=True)
    print(f"  {name:12s} 560x560  {os.path.getsize(p)//1024:>3} KB")
