#!/usr/bin/env python3
"""
Prepare site imagery from the org's own media library.

The live site serves a single 2,563 KB PNG banner. Everything here is resized to
the largest size it is actually displayed at, saved as progressive JPEG, and
reported so the saving is visible rather than asserted.
"""
import os
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
RAW  = os.path.join(HERE, "raw")
OUT  = os.path.join(HERE, "..", "site", "assets")
os.makedirs(OUT, exist_ok=True)

# src, dest, target width, crop-to-aspect (w/h) or None
JOBS = [
    ("about-hero.jpg",     "janis.jpg",      900,  None),
    # 2026-09-17, Janis: the three-young-poets photo and the photograph of the
    # architect's rendering are both retired. The rendering depicts a house that
    # has since been destroyed -- the Project is now building from the ground up
    # -- so leaving either in assets/ only invites a future edit to reach for
    # them. prep_update_images.py brings in the replacements.
    ("ev4.jpg",            "luncheon.jpg",   1400, 16/9),
    ("ev1.jpg",            "award.jpg",      900,  4/3),
    ("ev5.jpg",            "banner.jpg",     900,  4/3),
    ("ev6.jpg",            "archive.jpg",    900,  4/3),
    ("ev2.jpg",            "book.jpg",       900,  4/3),
    ("daisy.jpg",          "daisy.jpg",      520,  None),
    ("phyllis.jpg",        "phyllis.jpg",    520,  None),
    ("play.png",           "play.jpg",       760,  None),
]

before = after = 0
for src, dst, w, aspect in JOBS:
    p = os.path.join(RAW, src)
    if not os.path.exists(p):
        print(f"  SKIP {src} (missing)")
        continue
    before += os.path.getsize(p)
    im = Image.open(p).convert("RGB")
    im = ImageOps.exif_transpose(im)
    if aspect:
        # centre-crop to the aspect the layout actually uses, so the browser is
        # never handed pixels it will letterbox or throw away
        cur = im.width / im.height
        if cur > aspect:
            nw = int(im.height * aspect)
            im = im.crop(((im.width - nw) // 2, 0, (im.width - nw) // 2 + nw, im.height))
        else:
            nh = int(im.width / aspect)
            top = int((im.height - nh) * 0.35)   # bias up: faces sit above centre
            im = im.crop((0, top, im.width, top + nh))
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    o = os.path.join(OUT, dst)
    im.save(o, "JPEG", quality=82, optimize=True, progressive=True)
    after += os.path.getsize(o)
    print(f"  {dst:18s} {im.width}x{im.height:<5} "
          f"{os.path.getsize(p)//1024:>5} KB -> {os.path.getsize(o)//1024:>4} KB")

# carry over the Du Bois assets already built
for f in ("poster.jpg", "quote.jpg", "rita.jpg", "wade.jpg",
          "cmp.svg", "cals.png", "netflix.svg", "dubois-og.jpg"):
    s = os.path.join(HERE, "assets", f)
    if os.path.exists(s):
        d = os.path.join(OUT, f)
        open(d, "wb").write(open(s, "rb").read())
        after += os.path.getsize(d)

total = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
print(f"\n  source photos {before/1024/1024:.1f} MB -> {after/1024:.0f} KB")
print(f"  full asset dir: {total/1024:.0f} KB across {len(os.listdir(OUT))} files")
print(f"  (the live homepage ships ONE 2,563 KB banner)")
