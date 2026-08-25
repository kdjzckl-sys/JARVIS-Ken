"""Measure off-palette warm colour ("gold") per archetype portrait.

Gold #E8B84B is Brotherhood's accent. Inside Astra's cast it is another world's
colour, so it is a brand defect, not a taste note.

WHY THIS IS NOT A PIXEL COUNT (2026-08-24). The first version of this script
reported warm pixels as a share of lit pixels and scored `rebel` at 0.4% -
effectively clean. `rebel` has a large copper crown that is the first thing the
eye lands on. The frame is ~97% black, so ANY object is a small pixel share;
share-of-frame measures how much of the image a colour covers, not whether the
image reads as that colour.

So the metric is SALIENCE-WEIGHTED: build the focal set (the most chromatic,
brightest pixels - where the eye actually goes) and ask what colour that set is.
A small bright saturated crown dominates its focal set; a dim warm edge does not.

Usage: gold-audit.py <dir> [<dir> ...]
"""
import os, sys, colorsys
from PIL import Image

WARM_LO, WARM_HI = 10/360.0, 62/360.0     # copper .. gold .. amber
VIOLET_LO, VIOLET_HI = 245/360.0, 300/360.0
FOCAL_FRAC = 0.02          # top 2% by salience = "where the eye goes"
FOCAL_MIN_SAL = 0.05       # ignore near-black frames with no focal object
WARN = 12.0                # % of focal set that is warm before it reads as gold

def audit(path):
    im = Image.open(path).convert("RGB")
    im.thumbnail((400, 600))
    px = list(im.getdata())
    scored = []
    for (r, g, b) in px:
        h, s, v = colorsys.rgb_to_hsv(r/255, g/255, b/255)
        scored.append((s * v, h, s, v, (r, g, b)))
    scored.sort(key=lambda t: -t[0])
    n_focal = max(1, int(len(scored) * FOCAL_FRAC))
    focal = [t for t in scored[:n_focal] if t[0] >= FOCAL_MIN_SAL]
    if not focal:
        return {"focal_warm": 0.0, "focal_violet": 0.0, "peak": None, "empty": True}
    warm = violet = 0
    peak = None
    for sal, h, s, v, rgb in focal:
        if WARM_LO <= h <= WARM_HI:
            warm += 1
            if peak is None:
                peak = rgb                      # focal set is sorted, so this is the brightest warm pixel
        elif VIOLET_LO <= h <= VIOLET_HI:
            violet += 1
    return {"focal_warm": 100.0*warm/len(focal),
            "focal_violet": 100.0*violet/len(focal),
            "peak": peak, "empty": False}

for d in sys.argv[1:]:
    print(f"\n{d}")
    print(f"  {'archetype':<12} {'focal warm':>11} {'focal violet':>13}  peak      verdict")
    print("  " + "-"*62)
    rows = []
    for fn in sorted(os.listdir(d)):
        if fn.lower().endswith((".jpg", ".png")):
            rows.append((fn.rsplit(".",1)[0], audit(os.path.join(d, fn))))
    for name, r in sorted(rows, key=lambda x: -x[1]["focal_warm"]):
        peak = ("#%02X%02X%02X" % r["peak"]) if r["peak"] else "-      "
        verdict = "GOLD - off-world" if r["focal_warm"] >= WARN else "ok"
        print(f"  {name:<12} {r['focal_warm']:10.1f}% {r['focal_violet']:12.1f}%  {peak}  {verdict}")
