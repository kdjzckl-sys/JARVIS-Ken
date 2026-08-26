"""Score candidate takes on the three measurements that decide a swap.

One command, one table, so a selection can never again be made on one number.
Each column is a defect this lane has actually shipped:

  genTop   platability top-band, measured on the GENERATED REGION only. The
           upward pad synthesises the band the shipped gate inspects, so the
           shipped number is always ~0 and always meaningless (ui-0018).
  band     what a phone actually shows above the reveal's meta panel --
           padded y 624-1080. BOTH mean and lit%>120 are printed because a
           broad haze and a small bright shape are two legitimate ways to be
           visible and each statistic misses one of them (ui-0026/ui-0027).
  warm     salience-weighted off-palette warm share, the gold-audit metric --
           share-of-frame cannot see a small bright crown (see gold-audit.py).

Usage: take-audit.py <image-or-dir> [...]
"""
import os, sys, importlib.util
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PAD = 608               # pad_to_23: 1216x1216 generated placed at y608 of 1824
BAND = (624, 1080)      # phone-visible strip, padded coords (wiring-notes.md)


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

    print(f"{'take':<28} {'genTop':>7} {'genBg':>6} {'bandMean':>9} {'bandLit':>8} {'warm':>6}  flags")
    print("-"*82)
    tmp = os.path.join(os.environ.get("TEMP", "."), "_take_gen.png")
    for p in paths:
        im = Image.open(p).convert("RGB")
        im.crop((0, PAD, im.width, im.height)).save(tmp)
        g = gate.analyse(tmp)
        m, lit = band_stats(p)
        w = gold.audit(p)
        label = os.path.join(os.path.basename(os.path.dirname(p)),
                             os.path.basename(p).rsplit(".", 1)[0])
        flags = [f for f in g["fails"]]
        if w["focal_warm"] >= gold.WARN:
            flags.append("gold")
        print(f"{label:<28} {g['intrusion']:6.1f}% {g['bgL']:6.1f} {m:9.2f} {lit:7.2f}% "
              f"{w['focal_warm']:5.1f}%  {', '.join(flags) or 'clean'}")


if __name__ == "__main__":
    main()
