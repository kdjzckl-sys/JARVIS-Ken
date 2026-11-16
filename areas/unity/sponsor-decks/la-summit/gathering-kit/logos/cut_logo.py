"""Cut a logo off a flat white ground: py -P cut_logo.py in.jpg out.png [threshold]

Background = near-white components that touch the border, plus enclosed near-white counters (the O, A, the
registered mark) big enough not to be a bevel highlight. Letters stay fully opaque; only a 2px band at the
letter edge is unmixed from white (GIMP colour-to-alpha) so the anti-aliasing survives on any ground.
"""
import sys
from collections import deque
import numpy as np
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
T = int(sys.argv[3]) if len(sys.argv) > 3 else 232
COUNTER_MIN = 60  # px; enclosed white areas at least this big are counters, smaller ones are highlights

rgb = np.asarray(Image.open(src).convert("RGB")).astype(np.float64)
H, W, _ = rgb.shape
m = rgb.min(axis=2)
cand = m >= T

label = np.zeros((H, W), np.int32)
comps = []
for y0 in range(H):
    for x0 in range(W):
        if not cand[y0, x0] or label[y0, x0]:
            continue
        n = len(comps) + 1
        label[y0, x0] = n
        q = deque([(y0, x0)])
        area, border = 0, False
        ys, xs = [], []
        while q:
            y, x = q.popleft()
            area += 1
            ys.append(y); xs.append(x)
            if y in (0, H - 1) or x in (0, W - 1):
                border = True
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < H and 0 <= xx < W and cand[yy, xx] and not label[yy, xx]:
                    label[yy, xx] = n
                    q.append((yy, xx))
        comps.append((n, area, border, (min(xs), min(ys), max(xs), max(ys))))

def is_bg(c):
    # counters are compact; bevel highlights are thin strips a few px wide
    _, area, border, (x0, y0, x1, y1) = c
    return border or (area >= COUNTER_MIN_AREA and x1 - x0 >= 5 and y1 - y0 >= 5)


COUNTER_MIN_AREA = 20
bg_ids = [c[0] for c in comps if is_bg(c)]
kept = [c for c in comps if not is_bg(c)]
print(f"components {len(comps)}; background {len(bg_ids)}; kept as highlight {len(kept)} "
      f"(largest {max([c[1] for c in kept], default=0)} px)")
for c in sorted(comps, key=lambda c: -c[1])[:8]:
    print("  comp", c)

bg = np.isin(label, bg_ids)
fg = ~bg
# band: background pixels within 2px of the letters
near = fg.copy()
for _ in range(2):
    g = near.copy()
    g[1:, :] |= near[:-1, :]; g[:-1, :] |= near[1:, :]; g[:, 1:] |= near[:, :-1]; g[:, :-1] |= near[:, 1:]
    near = g
band = near & bg

alpha = np.where(fg, 1.0, 0.0)
a_band = (255.0 - m) / 255.0
alpha = np.where(band, a_band, alpha)
# unmix the band from white: c = 255 - (255 - c_obs) / a
safe = np.maximum(alpha, 1e-6)[..., None]
unmixed = 255.0 - (255.0 - rgb) / safe
color = np.where(band[..., None], np.clip(unmixed, 0, 255), rgb)

rgba = np.dstack([color, alpha * 255.0]).round().astype(np.uint8)
ys, xs = np.nonzero(rgba[..., 3] > 10)
pad = 2
box = (max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad + 1, W), min(ys.max() + pad + 1, H))
img = Image.fromarray(rgba, "RGBA").crop(box)
img.save(out, optimize=True)
print("crop", box, "->", img.size)
