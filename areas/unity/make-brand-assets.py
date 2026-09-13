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


def mark_bbox():
    """Tight bbox of the 'unity.' mark inside the 300x300 logo artboard.
    ONE definition of the geometry - the PNG and the SVG both derive from this,
    so the two formats cannot drift apart the way they did on the first cut."""
    img = Image.open(os.path.join(ASSETS, "unity-linkedin-logo-paper-300.png")).convert("RGB")
    bg = img.getpixel((2, 2))
    px = img.load()
    xs, ys = [], []
    for y in range(img.height):
        for x in range(img.width):
            r, g, b = px[x, y]
            if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) > 24:
                xs.append(x); ys.append(y)
    return min(xs), min(ys), max(xs) + 1, max(ys) + 1


SIZE = 688.0          # 43 modules x scale 16
MARK_W = SIZE * 0.18  # H recovers 30%; the decode check is what proves it, not this
PAD_F = 0.16          # quiet pad around the mark, as a fraction of MARK_W


def plate_geometry():
    x0, y0, x1, y1 = mark_bbox()
    bw, bh = x1 - x0, y1 - y0
    scale = MARK_W / bw
    mark_h = bh * scale
    pad = MARK_W * PAD_F
    return dict(x0=x0, y0=y0, bw=bw, bh=bh, scale=scale,
                mark_w=MARK_W, mark_h=mark_h, pad=pad,
                plate_w=MARK_W + 2 * pad, plate_h=mark_h + 2 * pad)


def build_qr(url):
    g = plate_geometry()
    qr = segno.make(url, error="h")

    buf = io.BytesIO()
    qr.save(buf, kind="png", scale=16, border=3, dark=INK, light=PAPER)
    buf.seek(0)
    canvas = Image.open(buf).convert("RGBA")

    mark = load_mark("paper").resize(
        (int(round(g["mark_w"])), int(round(g["mark_h"]))), Image.LANCZOS)
    plate = Image.new("RGBA",
                      (int(round(g["plate_w"])), int(round(g["plate_h"]))), PAPER)
    plate.paste(mark, (int(round(g["pad"])), int(round(g["pad"]))), mark)
    canvas.alpha_composite(plate, ((canvas.width - plate.width) // 2,
                                   (canvas.height - plate.height) // 2))
    png = os.path.join(HERE, "the-journey-survey-qr.png")
    canvas.convert("RGB").save(png)

    # --- vector, same geometry, logo as real paths (this is what prints at size)
    svg = os.path.join(HERE, "the-journey-survey-qr.svg")
    qr.save(svg, scale=16, border=3, dark=INK, light=PAPER)
    doc = io.open(svg, encoding="utf-8").read().rstrip()

    logo = io.open(os.path.join(ASSETS, "linkedin-logo-paper-300.svg"),
                   encoding="utf-8").read()
    inner = logo[logo.index(">", logo.index("<svg")) + 1: logo.rindex("</svg>")]
    # drop the logo's own full-artboard background or it covers the whole code
    i = inner.index("<rect")
    inner = inner[:i] + inner[inner.index(">", i) + 1:]

    c = SIZE / 2.0
    tx = c - g["scale"] * (g["x0"] + g["bw"] / 2.0)
    ty = c - g["scale"] * (g["y0"] + g["bh"] / 2.0)
    overlay = (
        '<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s"/>'
        '<g transform="translate(%.3f,%.3f) scale(%.5f)">%s</g>'
    ) % (c - g["plate_w"] / 2, c - g["plate_h"] / 2, g["plate_w"], g["plate_h"],
         PAPER, tx, ty, g["scale"], inner)
    io.open(svg, "w", encoding="utf-8", newline="").write(
        doc[:-len("</svg>")] + overlay + "</svg>")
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
