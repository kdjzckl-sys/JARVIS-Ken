"""Partner logos for the dark split-flap board (13): no white plates, each mark sits on the board itself.

    py prep_logos.py      ->  assets/logos/dark/*.png  (+ assets/logos/dark/_preview.png)

Kenneth 10-30: "the logos should blend in no white block in the background". Two treatments:
- single-ink marks (Hall Street Fund, High Finance Club) become one cream ink on transparent, so they
  read on navy. Coverage comes from un-matting against the mark's own background (white, or already alpha).
- marks drawn on a coloured square (Entrepreneurship Club, ALPFA) keep their colours; only the square
  is removed, by flood-filling the background from the edges, so blue fills INSIDE the mark survive.
  The anti-aliased fringe next to the removed area is un-matted against the background colour.
Every output is cropped to its visible pixels.

r7 (Kenneth 10-30: "make the club sponsors crisper so you can read it clearly and a little bit bigger"):
- each mark is resampled to exactly 3x the size it is placed at on the board (MARK_BOX, from the #p13 .mark
  CSS), premultiplied, then lightly sharpened, so a 3x render draws it 1:1. A source smaller than that is
  left at source size and reported; build.py's layout check flags it as upscaled.
- single-ink marks get a contrast curve on coverage: faint watermark ink (the "HFC" ghost) drops out and
  thin serif strokes print solid.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "logos")
OUT = os.path.join(SRC, "dark")
CREAM = np.array([241, 236, 224], dtype=np.float32)   # the board's text colour (#F1ECE0)
NAVY = (14, 18, 28)
# Placed box per mark in CSS px: (928 / 4 cells) - 2 x 14 padding wide, max-height 116 (108 for .wide).
# Content box of one #p13 .mark: partners row 928 px (left/right 76) split over N flex marks, minus 1 px
# divider and 2 x 14 px padding. r7 had 4 marks -> 204 wide. r8 (2026-11-05) has 5 -> (928 - 4) / 5 - 28 = 156.
MARK_BOX = {"default": (156, 116), "wide": (156, 108)}
CELL_W = 186   # one mark's full cell in CSS px, for the _preview sheet
RENDER_SCALE = 3


def crop(im, pad=6):
    box = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if not box:
        raise SystemExit("logo came out empty")
    l, t, r, b = box
    return im.crop((max(0, l - pad), max(0, t - pad), min(im.width, r + pad), min(im.height, b + pad)))


def one_ink(alpha):
    """Cream ink at the given coverage (float array 0..1)."""
    h, w = alpha.shape
    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    rgba[..., :3] = CREAM.astype(np.uint8)
    rgba[..., 3] = np.clip(alpha * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


def ink_from_alpha(path):
    """A mark that already has true alpha: keep the coverage, change the ink to cream."""
    a = np.asarray(Image.open(path).convert("RGBA"), dtype=np.float32)[..., 3] / 255
    return one_ink(a)


def ink_from_white(path, lo=0.04, hi=1.0):
    """A dark-ink mark flattened on white: coverage a = 1 - min(channel)/255, then cream ink.
    Coverage below lo drops out (screenshot haze, watermark ghosts); coverage above hi prints solid."""
    p = np.asarray(Image.open(path).convert("RGB"), dtype=np.float32)
    a = 1 - p.min(axis=2) / 255
    a = np.clip((a - lo) / (hi - lo), 0, 1)
    return one_ink(a)


def two_tone_from_white(path, lo=0.06, v0=0.55, v1=0.80):
    """A navy-plus-accent mark flattened on white (the 2026 Entrepreneurship Club "EC" mark).
    Coverage comes from un-matting against white; the ink colour is recovered per pixel. Dark ink (navy,
    max channel below v0) would vanish on the navy board, so it becomes cream; bright ink (the blue arrow
    and its gold glow, max channel above v1) keeps its own colour. Between the two, a smooth blend."""
    p = np.asarray(Image.open(path).convert("RGB"), dtype=np.float32)
    a = 1 - p.min(axis=2) / 255
    a = np.clip((a - lo) / (1 - lo), 0, 1)
    a3 = np.maximum(a[..., None], 1e-3)
    ink = np.clip((p - (1 - a3) * 255) / a3, 0, 255)
    v = ink.max(axis=2) / 255
    keep = np.clip((v - v0) / (v1 - v0), 0, 1)[..., None]
    col = keep * ink + (1 - keep) * CREAM
    return Image.fromarray(np.dstack([col, a * 255]).astype(np.uint8), "RGBA")


def ink_from_badge(path, lo=0.15, hi=0.75, inset=4, margin=12):
    """A round badge: dark ink printed on a white disc that sits on a dark square (Black Men of Standard,
    BMSlogo.JPG from Mazaiah Brown-Height's 11-03 co-sponsor reply). The ink inside the disc becomes cream
    and both the disc and the square drop out, so no white block reaches the board (Kenneth 10-30).
    The disc is found from its white pixels (ignoring a frame `margin`), and the mask is pulled in by
    `inset` px so the disc's anti-aliased rim against the black square doesn't print as a ring."""
    g = np.asarray(Image.open(path).convert("L"), dtype=np.float32)
    h, w = g.shape
    ys, xs = np.nonzero(g[margin:h - margin, margin:w - margin] > 200)
    cx, cy = (xs.min() + xs.max()) / 2 + margin, (ys.min() + ys.max()) / 2 + margin
    r = ((xs.max() - xs.min()) + (ys.max() - ys.min())) / 4 - inset
    print("    badge disc: centre (%.0f, %.0f), radius %.0f px in a %dx%d source" % (cx, cy, r, w, h))
    yy, xx = np.mgrid[0:h, 0:w]
    inside = (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r
    a = np.clip(((1 - g / 255) - lo) / (hi - lo), 0, 1) * inside
    return one_ink(a)


def fit_to_box(im, box):
    """Resample to RENDER_SCALE x the size the mark is placed at inside box (contain), premultiplied."""
    bw, bh = box
    k = min(bw / im.width, bh / im.height)
    tw, th = round(im.width * k * RENDER_SCALE), round(im.height * k * RENDER_SCALE)
    if tw > im.width:
        print("    source %dx%d is smaller than %dx%d: it will be upscaled at %dx" % (
            im.width, im.height, tw, th, RENDER_SCALE))
        return im
    out = im.convert("RGBa").resize((tw, th), Image.LANCZOS).convert("RGBA")
    a = out.getchannel("A").filter(ImageFilter.UnsharpMask(radius=1.2, percent=70, threshold=1))
    rgb = out.convert("RGB")
    # Sharpen colour only inside the mark: transparent pixels carry black RGB, and sharpening across
    # that edge would ring a light halo onto the board.
    solid = np.asarray(a)[..., None] > 230
    sharp = np.asarray(rgb.filter(ImageFilter.UnsharpMask(radius=1.2, percent=50, threshold=2)))
    rgb = np.where(solid, sharp, np.asarray(rgb))
    return Image.fromarray(np.dstack([rgb, np.asarray(a)]).astype(np.uint8), "RGBA")


def drop_square(path, thresh=48, lo=18.0, hi=120.0):
    """Remove the coloured square a mark is drawn on, keep everything the square doesn't touch."""
    rgb = Image.open(path).convert("RGB")
    # Screen captures carry a few px of white page around the square: trim to the non-white box first.
    box = Image.fromarray((np.asarray(rgb).min(axis=2) < 235).astype(np.uint8) * 255).getbbox()
    if box:
        l, t, r, b = box
        rgb = rgb.crop((l + 1, t + 1, r - 1, b - 1))
    arr = np.asarray(rgb, dtype=np.float32)
    h, w = arr.shape[:2]
    corners = np.array([arr[2, 2], arr[2, w - 3], arr[h - 3, 2], arr[h - 3, w - 3]])
    bg = corners.mean(axis=0)

    # Flood the background from every border pixel that looks like it, onto a sentinel colour.
    work = rgb.copy()
    sentinel = (255, 0, 255)
    edge = [(x, 0) for x in range(w)] + [(x, h - 1) for x in range(w)] + \
           [(0, y) for y in range(h)] + [(w - 1, y) for y in range(h)]
    for x, y in edge[::3]:
        px = np.asarray(work.getpixel((x, y)), dtype=np.float32)
        if tuple(int(v) for v in px) != sentinel and np.abs(px - bg).max() <= thresh:
            ImageDraw.floodfill(work, (x, y), sentinel, thresh=thresh)
    gone = np.all(np.asarray(work) == sentinel, axis=2)

    # Fringe: pixels within 3 px of the removed area get partial alpha by distance from bg.
    near = gone.copy()
    for _ in range(3):
        n = near.copy()
        n[1:, :] |= near[:-1, :]; n[:-1, :] |= near[1:, :]; n[:, 1:] |= near[:, :-1]; n[:, :-1] |= near[:, 1:]
        near = n
    fringe = near & ~gone
    dist = np.sqrt(((arr - bg) ** 2).sum(axis=2))
    alpha = np.ones((h, w), dtype=np.float32)
    alpha[gone] = 0
    alpha[fringe] = np.clip((dist[fringe] - lo) / (hi - lo), 0, 1)
    # Un-matte the fringe colour so no halo of the square's blue is left behind.
    a3 = np.maximum(alpha[..., None], 1e-3)
    col = np.where(fringe[..., None], (arr - (1 - a3) * bg) / a3, arr)
    out = np.dstack([np.clip(col, 0, 255), alpha * 255]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


WIDE = {"hsf"}
JOBS = {
    "hsf": lambda: ink_from_alpha(os.path.join(SRC, "hsf.png")),
    # The serif lettering is thin and an "HFC" watermark sits behind it at ~15% coverage: drop that, firm the strokes.
    "highfinance": lambda: ink_from_white(os.path.join(SRC, "highfinance.png"), lo=0.30, hi=0.72),
    # Kenneth 10-30: the light bulb was the old mark (kept as eclub-old-bulb.png). Current one is the "EC"
    # wordmark from @setonhallentrepreneurs on Instagram, 1000 px source captured at 900.
    "eclub": lambda: two_tone_from_white(os.path.join(SRC, "eclub.png")),
    "alpfa": lambda: drop_square(os.path.join(SRC, "alpfa.png")),
    # r8, 2026-11-05: Black Men of Standard, the fifth co-sponsor (Kenneth: "we are using the clubs that we
    # were suppose to cosponsor the event for marketing"). 768 px JPG, saved by Kenneth from the 11-03 email.
    "bms": lambda: ink_from_badge(os.path.join(SRC, "bms.jpg")),
}


def main():
    os.makedirs(OUT, exist_ok=True)
    made = []
    for name, job in JOBS.items():
        im = fit_to_box(crop(job()), MARK_BOX["wide" if name in WIDE else "default"])
        im.save(os.path.join(OUT, name + ".png"), optimize=True)
        made.append(im)
        print("  assets/logos/dark/%s.png  %dx%d" % (name, im.width, im.height))
    # Proof of the whole set at placed size (3x), one CELL_W x 124 CSS px cell each, on the board's navy.
    cw, ch = CELL_W * RENDER_SCALE, 124 * RENDER_SCALE
    sheet = Image.new("RGB", (cw * len(made), ch), NAVY)
    for i, m in enumerate(made):
        sheet.paste(m, (i * cw + (cw - m.width) // 2, (ch - m.height) // 2), m)
    sheet.save(os.path.join(OUT, "_preview.png"))
    print("  assets/logos/dark/_preview.png  (placed size, %dx)" % RENDER_SCALE)


if __name__ == "__main__":
    main()
