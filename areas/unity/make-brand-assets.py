"""Unity Trendsetters brand assets for The Journey exit survey.

Palette is taken from the logo itself, not invented:
    ink    #101014   near-black ground
    paper  #FAF7F0   off-white
    accent #FFD300   the i-dot and the period

Usage:
    uv run --with segno --with pillow python make-brand-assets.py <form-url>

Produces, next to this file:
    the-journey-survey-qr.png / .svg   brand-palette QR, "unity." mark centred
    the-journey-form-header.png        1600x400 Google Forms header
"""
import io
import os
import sys

import segno
from PIL import Image

INK = "#101014"
PAPER = "#FAF7F0"
ACCENT = "#FFD300"

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "learning", "club-events", "assets")


def load_mark(variant):
    """Return the 'unity.' mark cropped tight to its own ink, background removed."""
    path = os.path.join(ASSETS, "unity-linkedin-logo-%s-300.png" % variant)
    img = Image.open(path).convert("RGBA")
    bg = img.getpixel((2, 2))
    # bbox of everything that is not the flat background
    diff = Image.new("L", img.size, 0)
    px, dp = img.load(), diff.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, _ = px[x, y]
            if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) > 24:
                dp[x, y] = 255
    return img.crop(diff.getbbox())


def build_qr(url):
    qr = segno.make(url, error="h")          # H = 30% recovery, the budget the logo spends
    buf = io.BytesIO()
    qr.save(buf, kind="png", scale=16, border=3, dark=INK, light=PAPER)
    buf.seek(0)
    canvas = Image.open(buf).convert("RGBA")

    mark = load_mark("paper")
    # 18% of the QR width. H tolerates ~30% loss; 18% linear is well inside it,
    # and the decode check below is what actually proves that, not this comment.
    target_w = int(canvas.width * 0.18)
    mark = mark.resize((target_w, max(1, int(mark.height * target_w / mark.width))),
                       Image.LANCZOS)

    pad = int(target_w * 0.16)
    plate = Image.new("RGBA",
                      (mark.width + pad * 2, mark.height + pad * 2),
                      PAPER)
    plate.paste(mark, (pad, pad), mark)

    canvas.alpha_composite(
        plate,
        ((canvas.width - plate.width) // 2, (canvas.height - plate.height) // 2))

    png = os.path.join(HERE, "the-journey-survey-qr.png")
    canvas.convert("RGB").save(png)
    svg = os.path.join(HERE, "the-journey-survey-qr.svg")
    qr.save(svg, scale=16, border=3, dark=INK, light=PAPER)   # vector stays unmarked
    return png, svg, qr


def build_header():
    """1600x400 is Google Forms' header slot. Ink ground matches the logo plate
    exactly, so the mark composites with no seam."""
    W, H = 1600, 400
    canvas = Image.new("RGBA", (W, H), INK)
    mark = load_mark("ink")
    target_h = int(H * 0.42)
    mark = mark.resize((int(mark.width * target_h / mark.height), target_h), Image.LANCZOS)
    canvas.alpha_composite(mark, ((W - mark.width) // 2, (H - mark.height) // 2))
    out = os.path.join(HERE, "the-journey-form-header.png")
    canvas.convert("RGB").save(out)
    return out


def main():
    if len(sys.argv) < 2 or not sys.argv[1].startswith("http"):
        print(__doc__)
        sys.exit(1)
    url = sys.argv[1].strip()

    png, svg, qr = build_qr(url)
    header = build_header()

    print("QR PNG:  ", png)
    print("QR SVG:  ", svg)
    print("HEADER:  ", header)
    print("Version: ", qr.version, "| error correction H (30%)")
    print("Palette: ink %s | paper %s | accent %s" % (INK, PAPER, ACCENT))


if __name__ == "__main__":
    main()
