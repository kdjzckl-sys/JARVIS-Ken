"""Derive the deck's Unity Trendsetters lockup from the brand system's selected route-04 file.

    py make_lockup.py

Source: Downloads/unity-trendsetters-brand/svg/04-current-lockup-reversed.svg (BRAND.md: the
reversed cut is the one for ink grounds). Two edits, nothing else touched:
  1. drop its baked-in #101014 background rect, so it sits on photos and ink alike,
  2. crop the viewBox to the mark itself. The source pads its clear space into the canvas;
     the deck places clear space with CSS instead, so the brand's 1.75in minimum width
     applies to the mark, not to empty canvas.
Writes assets/ut-lockup-reversed.svg. The bbox below was measured by rendering the source
at 4x and finding the non-ink pixels (40.2, 38.0, 516.5 x 299.8), padded 2 units a side.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.expanduser("~"), "Downloads", "unity-trendsetters-brand", "svg",
                   "04-current-lockup-reversed.svg")
BOX = (38.2, 36.0, 520.5, 303.8)  # x, y, w, h in source units

svg = open(SRC, encoding="utf-8").read()
svg, n = re.subn(r'<rect width="597" height="396" fill="#101014"/>', "", svg)
assert n == 1, "background rect not found: the brand file changed, re-measure"
x, y, w, h = BOX
svg, n = re.subn(r'viewBox="0 0 597 396" width="597" height="396"',
                 f'viewBox="{x} {y} {w} {h}" width="{w}" height="{h}"', svg)
assert n == 1, "viewBox not found: the brand file changed, re-measure"
os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
out = os.path.join(HERE, "assets", "ut-lockup-reversed.svg")
open(out, "w", encoding="utf-8", newline="").write(svg)
print(f"{out}  aspect {w / h:.3f}")
