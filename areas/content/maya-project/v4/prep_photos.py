#!/usr/bin/env python3
"""
Prepare the two headshots for the Post 2 duo card.

Source of truth: the client's own attachments, which arrived embedded inside
`Rita Coburn press release and social media post.docx` and
`Wade Davis press release and social media posts.docx` -- Word-compressed
derivatives, not the originals named in the email. Rita is 345x518 on a light
grey wall; Wade is 293x343 on a solid black field.

Two problems the duo card cannot absorb untreated:
  1. Different backgrounds (light room vs black field). Neither can be masked
     out -- Wade's scarf and jacket are as dark as his backdrop.
  2. Different subject scale (Rita is a seated 3/4 portrait, Wade is
     head-and-shoulders).

Both are solved the same way: crop each to the same 4:5 head-and-shoulders
frame. The subject then fills the frame in both, background is reduced to an
edge detail, and the shared grayscale+contrast grade in build.py does the rest.

Run once; build.py picks the output up automatically.
"""

import os
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = ("C:/Users/lionelke/Downloads/webduboisimages-20260909T032525Z-1-001/"
       "webduboisimages/extracted")
OUT = os.path.join(HERE, "assets", "photos")

ASPECT = 4 / 5  # w/h -- matches the duo card's figure slot


def crop_to(im, box, label):
    """Crop to `box`, then trim that crop to exactly 4:5."""
    im = im.crop(box)
    w, h = im.size
    if w / h > ASPECT:                 # too wide -> trim sides
        nw = round(h * ASPECT)
        x = (w - nw) // 2
        im = im.crop((x, 0, x + nw, h))
    else:                              # too tall -> trim from the bottom
        nh = round(w / ASPECT)
        im = im.crop((0, 0, w, nh))
    print(f"  {label}: {im.size[0]}x{im.size[1]}  ({im.size[0]/im.size[1]:.3f})")
    return im


def defringe(im, thresh=34, grow=3):
    """Kill the halo on Wade's cutout.

    His file is a background-removal job: the subject sits on pure black with a
    one-to-two pixel light fringe left over from the matte. Grayscale plus the
    card's contrast grade makes that fringe read as a bad cut-out, worst against
    the light sweater.

    The background has to be found by CONNECTIVITY, not by brightness. A plain
    "darker than 34" mask also catches his eyes, the shadow under his jaw and
    most of the scarf -- growing that mask punches black holes through his face.
    So: threshold, flood-fill inward from the four corners to keep only the
    black field that actually touches the edge, grow THAT outward by a couple of
    pixels to swallow the fringe, and paint it black.

    It eats ~2px of real silhouette along with the halo. That is the trade a
    defringe always makes; at card scale it is invisible, and the halo is not.
    """
    w, h = im.size
    dark = im.convert("L").point(lambda v: 255 if v < thresh else 0)

    # Flood from every corner; keep only dark pixels connected to the border.
    work = dark.copy()
    for seed in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if work.getpixel(seed) == 255:
            ImageDraw.floodfill(work, seed, 128)
    bg = work.point(lambda v: 255 if v == 128 else 0)

    grown = bg.filter(ImageFilter.MaxFilter(2 * grow + 1))
    out = im.copy()
    out.paste((0, 0, 0), (0, 0), grown)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)

    # Rita: 345x518 seated portrait. Take head through upper torso.
    rita = Image.open(os.path.join(SRC, "Rita-Coburn-headshot.jpg")).convert("RGB")
    rita = crop_to(rita, (40, 0, 325, 400), "rita")
    rita.save(os.path.join(OUT, "rita-coburn.jpg"), quality=95, subsampling=0)

    # Wade: 293x343 on black. Already head-and-shoulders; crop the black margin,
    # then defringe -- see below.
    wade = Image.open(os.path.join(SRC, "Wade-Davis-headshot.png")).convert("RGB")
    wade = crop_to(wade, (18, 8, 280, 343), "wade")
    wade = defringe(wade)
    wade.save(os.path.join(OUT, "wade-davis.jpg"), quality=95, subsampling=0)

    print(f"\n-> {OUT}")


if __name__ == "__main__":
    main()
