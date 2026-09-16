#!/usr/bin/env python3
"""
Prepare web assets for the Du Bois event landing page.

Two jobs:
  1. Compress the film art for the web. The supplied art is 1080x1350 at ~900KB
     each -- fine for an Instagram upload, absurd for a hero image. The live site
     already ships a 2.56 MB PNG banner; we are not adding to that problem.
  2. Reconcile the two headshots. Rita is a 3/4 portrait against a light grey
     room; Wade is a background-removal job on a near-white field. Side by side
     at the same size they read as two different kinds of object. A circular
     mask plus a matched monochrome grade fixes both at once: the mask removes
     almost all remaining background, and the grade removes the colour-temperature
     mismatch. Mono also ties the portraits to the film's black-and-white art.
"""
import base64, io, os
from PIL import Image, ImageDraw, ImageOps, ImageEnhance

HERE   = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.normpath(os.path.join(HERE, "..", "..", "v4", "assets"))
OUT    = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

PAPER = (246, 241, 232)  # #F6F1E8 -- the page surface, used as mask matte


def save_jpg(im, name, w, quality=82):
    """Resize to width w, save progressive JPEG, report the saving."""
    if im.mode != "RGB":
        im = im.convert("RGB")
    h = round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    p = os.path.join(OUT, name)
    im.save(p, "JPEG", quality=quality, optimize=True, progressive=True)
    print(f"  {name:28s} {w}x{h:<5} {os.path.getsize(p)//1024:>4} KB")
    return p


def circle_portrait(src, name, size=560, crop_box=None, tone=True):
    """
    Square-crop to the head, apply a matched mono grade, mask to a circle.

    The circle is anti-aliased by drawing the mask at 4x and downsampling --
    a hard 1-bit mask at final size leaves visible stair-stepping on the arc.
    """
    im = Image.open(src).convert("RGB")
    if crop_box:
        im = im.crop(crop_box)
    # square crop, biased upward so the head sits in the visual centre of the circle
    s = min(im.size)
    left = (im.width - s) // 2
    top = int((im.height - s) * 0.10)
    im = im.crop((left, top, left + s, top + s)).resize((size, size), Image.LANCZOS)

    if tone:
        g = ImageOps.grayscale(im)
        g = ImageEnhance.Contrast(g).enhance(1.10)
        # duotone toward the warm paper: shadows stay neutral-cool, highlights warm
        im = ImageOps.colorize(g, black="#231F1B", white="#FBF7F0")

    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    mask = mask.resize((size, size), Image.LANCZOS)

    out = Image.new("RGB", (size, size), PAPER)
    out.paste(im, (0, 0), mask)
    p = os.path.join(OUT, name)
    out.save(p, "JPEG", quality=88, optimize=True, progressive=True)
    print(f"  {name:28s} {size}x{size:<5} {os.path.getsize(p)//1024:>4} KB")
    return p


print("film art ->")
save_jpg(Image.open(f"{ASSETS}/art/DuBois-Now-Streaming-1080x1350.jpg"), "poster.jpg", 900, 84)
save_jpg(Image.open(f"{ASSETS}/art/WEB-Du-Bois-1.jpg"),                  "quote.jpg",  1000, 82)

print("portraits ->")
# Rita's source is a seated 3/4 frame: crop to the head before squaring, or the
# circle fills with jacket. Wade is already head-and-shoulders and needs no pre-crop.
circle_portrait(f"{ASSETS}/photos/rita-coburn.jpg", "rita.jpg", 560, crop_box=(10, 0, 275, 300))
circle_portrait(f"{ASSETS}/photos/wade-davis.jpg",  "wade.jpg", 560, crop_box=(0, 0, 262, 290))

print("logos ->")
for src, name in [("logos/cmp.svg", "cmp.svg"), ("logos/netflix.svg", "netflix.svg")]:
    data = open(os.path.join(ASSETS, src), "rb").read()
    open(os.path.join(OUT, name), "wb").write(data)
    print(f"  {name:28s} {'vector':11s} {len(data)//1024:>4} KB")
cals = Image.open(f"{ASSETS}/logos/cals.png")  # keep alpha
cals.thumbnail((520, 520), Image.LANCZOS)
cals.save(os.path.join(OUT, "cals.png"), optimize=True)
print(f"  {'cals.png':28s} {cals.width}x{cals.height:<5} {os.path.getsize(os.path.join(OUT,'cals.png'))//1024:>4} KB")

total = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
print(f"\ntotal asset weight: {total/1024:.0f} KB "
      f"(the live homepage ships one 2,563 KB PNG banner)")
