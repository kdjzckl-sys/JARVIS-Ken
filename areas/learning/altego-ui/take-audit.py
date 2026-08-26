"""Score candidate takes on the measurements that decide a swap.

One command, one table, so a selection can never again be made on one number.

GEOMETRY, settled 2026-08-25 by reading pad_to_23 and measuring the live app.
`pad_to_23` resizes the 1024 square to 1216x1216 FIRST, so the pad is
1824-1216 = **608 rows**, not the 800 that wiring-notes derived from the raw
square. Browser-measured at 414x686: the art layer is the full viewport with
`background-size: auto 152%` bottom-anchored, and the meta panel starts at
y=250.4 (not 264 -- the Fraunces migration moved it up 14px). That makes the
phone-visible strip image fractions 0.342-0.582, i.e. **raw square y13-381 --
the top 36% of the generated image**, not the 96px strip the lane spent four
`explorer` takes and a generator feature designing against.

WHY plateTop IS NOT A SHIP BLOCKER. The gate's top-band check asks whether the
top 30% of the image is empty enough to become a parallax BACKGROUND plate --
raw y0-307. The phone shows raw y13-381. They are the same pixels, and the two
requirements have opposite signs: the gate calls content there "subject
intrusion" and fails it; the phone-panel requirement calls the same content
"visible" and demands it. On the shipped set the two measurements correlate
**+0.42** -- not because they agree, but because both read the same region, so
no image can satisfy both. Plating is a P2 technique that has never shipped;
the phone reveal ships today. So plateTop is REPORTED, never blocking.

  plateTop platability top-band, on the GENERATED REGION only -- the upward pad
           synthesises the band the shipped gate inspects (ui-0018). Advisory.
  padEdge  std of the top 8 rows of the generated region. THIS is what
           pad_to_23 actually needs, and it adapts: `lover` pads cleanly at
           25.5. A clean top 30% was never a pad requirement.
  band     what a phone shows above the panel. BOTH mean and lit%>120, because
           a broad haze and a small bright shape are two legitimate ways to be
           visible and each statistic misses one (ui-0026/ui-0027).
  warm     salience-weighted off-palette warm share (gold-audit.py). Known
           blind to a single small bright object -- ui-0033. Advisory too.

Usage: take-audit.py <image-or-dir> [...]
"""
import os, sys, importlib.util
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PAD = 608               # pad_to_23: 1216x1216 generated placed at y608 of 1824
BAND = (624, 1061)      # phone-visible strip, padded coords -- measured, not derived


def _load(mod, fn):
    spec = importlib.util.spec_from_file_location(mod, os.path.join(HERE, fn))
    m = importlib.util.module_from_spec(spec)
    sys.argv = sys.argv[:1]          # the loaded modules parse argv at import
    spec.loader.exec_module(m)
    return m


def band_stats(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    L = 0.2126*a[..., 0] + 0.7152*a[..., 1] + 0.0722*a[..., 2]
    b = L[BAND[0]:BAND[1]]
    return float(b.mean()), float((b > 120).mean()*100)


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    paths = []
    for a in args:
        if os.path.isdir(a):
            paths += [os.path.join(a, f) for f in sorted(os.listdir(a))
                      if f.lower().endswith((".jpg", ".png"))]
        else:
            paths.append(a)

    gate = _load("platability_gate", "platability-gate.py")
    gold = _load("gold_audit", "gold-audit.py")

    print(f"{'take':<28} {'plateTop':>9} {'padEdge':>8} {'bandMean':>9} {'bandLit':>8} {'warm':>6}  flags")
    print("-"*84)
    tmp = os.path.join(os.environ.get("TEMP", "."), "_take_gen.png")
    for p in paths:
        im = Image.open(p).convert("RGB")
        im.crop((0, PAD, im.width, im.height)).save(tmp)
        g = gate.analyse(tmp)
        edge = float(np.asarray(Image.open(tmp).convert("L")).astype(np.float32)[:8].std())
        m, lit = band_stats(p)
        w = gold.audit(p)
        label = os.path.join(os.path.basename(os.path.dirname(p)),
                             os.path.basename(p).rsplit(".", 1)[0])
        # Blocking flags only. A subject in the plate band is advisory (see the
        # header); an image that cannot be padded, or is not dark, cannot ship.
        flags = [f for f in g["fails"] if f != "subject in bg band"]
        if w["focal_warm"] >= gold.WARN:
            flags.append("gold")
        note = "" if not any(f == "subject in bg band" for f in g["fails"]) else " (plate-only)"
        print(f"{label:<28} {g['intrusion']:8.1f}% {edge:8.2f} {m:9.2f} {lit:7.2f}% "
              f"{w['focal_warm']:5.1f}%  {', '.join(flags) or 'clean'}{note}")


if __name__ == "__main__":
    main()
