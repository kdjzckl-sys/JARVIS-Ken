"""
Alt. Ego archetype-art platability gate.

Answers one question per portrait: can it be split into 3 parallax plates
without visible artifacts? Deterministic, no model, ~1s for a whole set.
Thresholds and rationale: areas/learning/altego-ui/art-spec.md

Usage:  python platability-gate.py [--dir PATH]
"""
import os, sys, colorsys, argparse
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
DEFAULT = os.path.join(REPO, "areas", "alt-ego", "archetype-art", "portraits")

BG_LUM_MAX = 60      # dark ground
TOP_BAND_MAX = 18.0  # % of top 30% deviating from bg -> subject intrusion
BG_DETAIL_MAX = 18.0 # corner sigma
HUE_TOL = 40         # degrees from nearest brand accent

# Corrected 2026-08-22 by reading the running app. The earlier hexes were the ones
# this lane assumed; alt-ego-app.html ships different values under different
# names (--violet / --cyan / --gold, no --aurora). See tokens-actual.md.
ACCENTS = {"violet": (0x9d, 0x7f, 0xff), "cyan": (0x6f, 0xe2, 0xff),
           "gold": (0xe8, 0xb8, 0x4b)}


def hue_of(rgb):
    r, g, b = [c / 255 for c in rgb]
    return colorsys.rgb_to_hsv(r, g, b)[0] * 360


ACC_HUES = {k: hue_of(v) for k, v in ACCENTS.items()}


def analyse(path):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    L = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    h, w = L.shape
    bs = max(8, int(min(h, w) * 0.12))
    corners = np.concatenate([L[:bs, :bs].ravel(), L[:bs, -bs:].ravel()])
    bgL = float(corners.mean())
    detail = float(corners.std())
    top = L[:int(h * 0.30), :]
    intrusion = float((np.abs(top - bgL) > 25).mean() * 100)

    mx, mn = a.max(2), a.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    m = (sat > 0.25) & (mx > 40)
    if m.sum() > 500:
        px = a[m]
        idx = np.random.default_rng(0).choice(len(px), min(4000, len(px)), replace=False)
        hs = np.array([colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)[0] * 360
                       for r, g, b in px[idx]])
        dom = float(np.degrees(np.arctan2(np.sin(np.radians(hs)).mean(),
                                          np.cos(np.radians(hs)).mean())) % 360)
    else:
        dom = float("nan")
    best, bd = None, 999.0
    for k, bh in ACC_HUES.items():
        d = abs((dom - bh + 180) % 360 - 180) if dom == dom else 999.0
        if d < bd:
            bd, best = d, k

    fails = []
    if bgL >= BG_LUM_MAX:      fails.append("bg not dark")
    if intrusion > TOP_BAND_MAX: fails.append("subject in bg band")
    if detail > BG_DETAIL_MAX: fails.append("bg too detailed")
    if bd > HUE_TOL:           fails.append(f"off-palette ({bd:.0f}deg)")
    return dict(size=f"{w}x{h}", bgL=bgL, intrusion=intrusion, detail=detail,
                hue=dom, accent=best, hued=bd, fails=fails)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=DEFAULT)
    a = ap.parse_args()
    names = sorted(f for f in os.listdir(a.dir) if f.lower().endswith((".jpg", ".png")))
    if not names:
        sys.exit("no images in " + a.dir)

    print(f"PLATABILITY GATE  ({a.dir})")
    print(f"thresholds: bgL<{BG_LUM_MAX} · topBand<{TOP_BAND_MAX}% · detail<{BG_DETAIL_MAX} · hue<{HUE_TOL}deg\n")
    print(f"{'archetype':<12} {'size':>10} {'bgL':>5} {'topBand':>8} {'detail':>7} {'accent':>7} {'dHue':>5} {'verdict':>7}  reason")
    print("-" * 92)
    rows = []
    for n in names:
        r = analyse(os.path.join(a.dir, n))
        v = "PASS" if not r["fails"] else "FAIL"
        rows.append((n, v))
        print(f"{n.rsplit('.',1)[0]:<12} {r['size']:>10} {r['bgL']:5.0f} {r['intrusion']:7.1f}% "
              f"{r['detail']:7.1f} {str(r['accent']):>7} {r['hued']:5.0f} {v:>7}  "
              f"{', '.join(r['fails']) or 'clean'}")
    p = [n for n, v in rows if v == "PASS"]
    print(f"\nPASS {len(p)}/{len(rows)}")
    if len(p) < len(rows):
        print("FAIL -> " + ", ".join(n.rsplit('.', 1)[0] for n, v in rows if v == "FAIL"))


if __name__ == "__main__":
    main()
