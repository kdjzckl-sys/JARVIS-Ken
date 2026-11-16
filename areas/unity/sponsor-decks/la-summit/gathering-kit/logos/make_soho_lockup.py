"""Build the Soho House West Hollywood lockup used on the LA Gathering deck and program (Kenneth 11-15).

    py make_soho_lockup.py

Soho House's own parts, from sohohouse.com's West Hollywood page (11-15): the 3x3 grid mark (their soho-logo.png is
kept beside this file; drawn here as filled paths at the header icon's rule weight, see mark_path) and the
SOHO HOUSE wordmark (soho-house-wordmark.svg, their inline header SVG, unchanged). "WEST HOLLYWOOD" is set under
the wordmark in Poppins 500, tracked to the wordmark's exact ink width, and converted to outlines so the lockup is
pure paths: no live text, nothing for a font to swap, nothing for the editable PDF's design-layer check to trip on.

Writes soho-house-west-hollywood-ink.svg (pamphlet, white paper) and soho-house-west-hollywood-reversed.svg
(deck, dark ground).
"""
import os, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "..", "fonts", "poppins-500.ttf")
HOUSE = "WEST HOLLYWOOD"
COLORS = {"ink": "#0F0E0D", "reversed": "#EFE8DC"}

# wordmark geometry, its own units (measured by rendering: ink x 0.275-116.15, caps 1.18-12.70)
WM_INK_X0, WM_INK_X1 = 0.275, 116.15
CAP_TOP, WM_BASE = 1.18, 12.70
HOUSE_CAP = 4.6          # house-name cap height, ~40% of the wordmark's
HOUSE_GAP = 4.4          # wordmark baseline to house-name cap top
MARK_GAP = 7.0           # mark to wordmark


def wordmark_paths():
    svg = open(os.path.join(HERE, "soho-house-wordmark.svg"), encoding="utf-8").read()
    ds = re.findall(r'<path d="([^"]+)"', svg)
    assert ds and not re.search(r"<(script|text|image|foreignObject)|href=|on\w+=", svg, re.I), "unexpected SVG content"
    return ds


def house_path(x_ink0, base_y):
    f = TTFont(FONT)
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    upm = f["head"].unitsPerEm
    cap = getattr(f["OS/2"], "sCapHeight", 0) or 700
    s = HOUSE_CAP / cap
    names = [cmap[ord(c)] for c in HOUSE]

    def bounds(n):
        bp = BoundsPen(gs)
        gs[n].draw(bp)
        return bp.bounds  # None for the space

    natural = sum(hmtx[n][0] for n in names)
    lsb = bounds(names[0])[0]
    rsb = hmtx[names[-1]][0] - bounds(names[-1])[2]
    ink_natural = (natural - lsb - rsb) * s
    track = ((WM_INK_X1 - WM_INK_X0) - ink_natural) / (len(names) - 1)
    pen = SVGPathPen(gs)
    x = x_ink0 - lsb * s
    for n in names:
        gs[n].draw(TransformPen(pen, (s, 0, 0, -s, x, base_y)))
        x += hmtx[n][0] * s + track
    print(f"  house name: {HOUSE_CAP} cap, tracking {track / (upm * s):.3f} em")
    return pen.getCommands()


def mark_path(x, y, size):
    # rule weight of the header icon that sits beside the wordmark on sohohouse.com (a 28-unit square stroked 1.5,
    # 29.5 outside), which matches the wordmark's stems; the large PNG's 25/682 reads too thin at lockup size
    t = size * 1.5 / 29.5
    cell = (size - 4 * t) / 3
    d = [f"M{x:.3f} {y:.3f}h{size:.3f}v{size:.3f}h{-size:.3f}Z"]
    for r in range(3):
        for c in range(3):
            cx, cy = x + t + c * (cell + t), y + t + r * (cell + t)
            d.append(f"M{cx:.3f} {cy:.3f}v{cell:.3f}h{cell:.3f}v{-cell:.3f}Z")
    return "".join(d)


def main():
    house_base = WM_BASE + HOUSE_GAP + HOUSE_CAP
    size = house_base - CAP_TOP
    wm_dx = size + MARK_GAP - WM_INK_X0
    width = wm_dx + WM_INK_X1
    house = house_path(wm_dx + WM_INK_X0, house_base)
    mark = mark_path(0, CAP_TOP, size)
    vb = f"0 {CAP_TOP:.3f} {width:.3f} {size:.3f}"
    for name, col in COLORS.items():
        parts = "".join(f'<path d="{d}"/>' for d in wordmark_paths())
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{width * 10:.0f}" height="{size * 10:.0f}" '
               f'role="img" aria-label="Soho House West Hollywood"><g fill="{col}">'
               f'<path fill-rule="evenodd" d="{mark}"/><g transform="translate({wm_dx:.3f} 0)">{parts}</g>'
               f'<path d="{house}"/></g></svg>\n')
        out = os.path.join(HERE, f"soho-house-west-hollywood-{name}.svg")
        open(out, "w", encoding="utf-8", newline="\n").write(svg)
        print(f"  {os.path.basename(out)}: {width:.1f} x {size:.1f} units, {len(svg)} B")


if __name__ == "__main__":
    main()
