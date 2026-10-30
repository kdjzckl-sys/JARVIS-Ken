"""Partner logos for the dark split-flap board (13): no white plates, each mark sits on the board itself.

    py prep_logos.py      ->  assets/logos/dark/*.png  (+ assets/logos/dark/_preview.png)

Kenneth 10-30: "the logos should blend in no white block in the background". Two treatments:
- single-ink marks (Hall Street Fund, High Finance Club) become one cream ink on transparent, so they
  read on navy. Coverage comes from un-matting against the mark's own background (white, or already alpha).
- marks drawn on a coloured square (Entrepreneurship Club, ALPFA) keep their colours; only the square
  is removed, by flood-filling the background from the edges, so blue fills INSIDE the mark survive.
  The anti-aliased fringe next to the removed area is un-matted against the background colour.
Every output is cropped to its visible pixels.
"""
import os

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "logos")
OUT = os.path.join(SRC, "dark")
CREAM = np.array([241, 236, 224], dtype=np.float32)   # the board's text colour (#F1ECE0)
NAVY = (14, 18, 28)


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


def ink_from_white(path):
    """A dark-ink mark flattened on white: coverage a = 1 - min(channel)/255, then cream ink."""
    p = np.asarray(Image.open(path).convert("RGB"), dtype=np.float32)
    a = 1 - p.min(axis=2) / 255
    a = np.clip((a - 0.04) / 0.96, 0, 1)                 # drop JPEG/screenshot haze on the white
    return one_ink(a)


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


JOBS = {
    "hsf": lambda: ink_from_alpha(os.path.join(SRC, "hsf.png")),
    "highfinance": lambda: ink_from_white(os.path.join(SRC, "highfinance.png")),
    "eclub": lambda: drop_square(os.path.join(SRC, "eclub.png")),
    "alpfa": lambda: drop_square(os.path.join(SRC, "alpfa.png")),
}


def main():
    os.makedirs(OUT, exist_ok=True)
    made = []
    for name, job in JOBS.items():
        im = crop(job())
        im.save(os.path.join(OUT, name + ".png"), optimize=True)
        made.append(im)
        print("  assets/logos/dark/%s.png  %dx%d" % (name, im.width, im.height))
    # Preview on the board's navy, each scaled to 180 px tall, for a quick eyeball.
    tiles = [m.resize((int(m.width * 180 / m.height), 180), Image.LANCZOS) for m in made]
    sheet = Image.new("RGB", (sum(t.width for t in tiles) + 40 * (len(tiles) + 1), 260), NAVY)
    x = 40
    for t in tiles:
        sheet.paste(t, (x, 40), t)
        x += t.width + 40
    sheet.save(os.path.join(OUT, "_preview.png"))
    print("  assets/logos/dark/_preview.png")


if __name__ == "__main__":
    main()
