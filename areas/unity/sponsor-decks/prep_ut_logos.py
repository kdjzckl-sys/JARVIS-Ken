"""Copy the Unity Trendsetters route-04 logo cuts from the brand folder into assets/.

    python prep_ut_logos.py

Re-run this if the brand lockup is ever re-cut (render-04.sh in the brand folder). Two changes are
made to the brand SVGs, and nothing else:
  1. The viewBox is cropped to the artwork. The brand files carry their own clear space, and here
     the bands' padding supplies it. Crop boxes were measured from the opaque pixels of the
     matching brand PNGs (lockups at 2x the SVG, wordmark at 6x), plus about one unit of slack.
  2. The reversed lockup's full-bleed #101014 background rect is removed, so the deck's own dark
     band shows through instead of a box in a different black.
The script stays live Kaushan text with its font embedded in the SVG; never re-typeset it.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.join(os.path.expanduser("~"), "Downloads", "unity-trendsetters-brand", "svg")

CUTS = {
    # out name: (brand file, cropped viewBox)
    "ut-lockup-ink.svg": ("04-current-lockup-inkscript.svg", "39 37 519 302"),
    "ut-lockup-reversed.svg": ("04-current-lockup-reversed.svg", "39 37 519 302"),
    "ut-wordmark.svg": ("04-current-wordmark.svg", "11 10.5 174 67"),
}

for out, (src, vb) in CUTS.items():
    svg = open(os.path.join(BRAND, src), encoding="utf-8").read()
    head = re.search(r"<svg\b[^>]*>", svg).group(0)
    w, h = vb.split()[2:]
    new_head = re.sub(r'viewBox="[^"]*"', f'viewBox="{vb}"', head)
    new_head = re.sub(r'\swidth="[^"]*"', f' width="{w}"', new_head)
    new_head = re.sub(r'\sheight="[^"]*"', f' height="{h}"', new_head)
    svg = svg.replace(head, new_head, 1)
    svg, n = re.subn(r'<rect width="597" height="396" fill="#101014"\s*/>', "", svg)
    assert n == (1 if "reversed" in out else 0), (out, n)
    open(os.path.join(HERE, "assets", out), "w", encoding="utf-8", newline="\n").write(svg)
    print(f"{out}: viewBox {vb}, {len(svg) // 1024} KB")
