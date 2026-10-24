"""Build the five v2 Journey (Mon Nov 9) posters: print-process directions.

    py prep.py        # once: halftone / engraving / duotone / grain assets from _source
    py build.py       # RSVP slot renders as "link pending"
    py build.py --only 7      # one poster, for iteration
    uv run --with segno --with pillow --with numpy python build.py --rsvp https://forms.office.com/r/XXXX

Writes posters.html, out/poster-NN.png (2160x2700, Instagram 4:5 @2x), out/contact-sheet.png,
then copies the review set to Downloads/Unity-Journey-Posters/v2/.

Facts, fonts, the logo, the QR and Chrome handling are reused from ../journey-posters/build.py so the
two sets can never disagree on a date or a time. Change FACTS there, never here.
"""
import argparse
import math
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "journey-posters"))
import build as v1  # noqa: E402  (FACTS, fonts_css, qr_block, run_chrome, file_url)

SHIP = os.path.join(v1.SHIP, "v2")
NAMES = ["06-riso", "07-broadsheet", "08-the-packet", "09-the-certificate", "10-the-crop"]
NAVY, GOLD = "#0E1526", "#FFC426"


def logo(text, dot):
    rev = open(os.path.join(v1.UNITY, "nasdaq", "_logo.svg.html"), encoding="utf-8").read()
    return rev.replace('fill="#FFFFFF"', 'fill="%s"' % text).replace('fill="#FFC426"', 'fill="%s"' % dot)


def reg_mark(size=46, col=NAVY):
    """Printer's registration target."""
    h = size / 2
    return ('<svg width="%d" height="%d" viewBox="0 0 %d %d"><g fill="none" stroke="%s" stroke-width="1.6">'
            '<circle cx="%g" cy="%g" r="%g"/><line x1="0" y1="%g" x2="%d" y2="%g"/>'
            '<line x1="%g" y1="0" x2="%g" y2="%d"/></g><circle cx="%g" cy="%g" r="%g" fill="%s"/></svg>'
            % (size, size, size, size, col, h, h, h * .62, h, size, h, h, h, size, h, h, h * .28, col))


def rosette(r_out, R=96, r=37, d=58, turns=37, n=2400, col=NAVY, sw=.7, rings=6):
    """Hypotrochoid guilloche rosette, several phase-shifted rings. Pure geometry."""
    paths = []
    scale = r_out / (R - r + d)
    for k in range(rings):
        dk = d * (1 - k * .07)
        ph = k * math.pi / rings / 3
        pts = []
        for i in range(n + 1):
            t = i / n * 2 * math.pi * turns / 10
            x = (R - r) * math.cos(t + ph) + dk * math.cos((R - r) / r * t + ph)
            y = (R - r) * math.sin(t + ph) - dk * math.sin((R - r) / r * t + ph)
            pts.append("%.1f,%.1f" % (x * scale, y * scale))
        paths.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-opacity="%.2f"/>'
                     % (" ".join(pts), col, sw, .9 - k * .1))
    s = r_out * 2 + 4
    return ('<svg width="%d" height="%d" viewBox="%g %g %g %g">%s</svg>'
            % (s, s, -s / 2, -s / 2, s, s, "".join(paths)))


def guilloche_band(w, h, col=NAVY, lines=9, period=64.0, sw=.8):
    """A woven sine band (banknote border) of width w, height h."""
    out = []
    for k in range(lines):
        ph = k / lines * 2 * math.pi
        for sgn in (1, -1):
            pts = []
            x = 0.0
            while x <= w + 1:
                env = .55 + .45 * math.cos(x / period * math.pi + ph)
                y = h / 2 + sgn * (h / 2 - 2) * math.sin(x / period * 2 * math.pi + ph) * env
                pts.append("%.1f,%.1f" % (x, y))
                x += 2
            out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (" ".join(pts), col, sw))
    return ('<svg width="%d" height="%d" viewBox="0 0 %d %d" preserveAspectRatio="none">%s</svg>'
            % (w, h, w, h, "".join(out)))


def oval_guilloche(rx, ry, col=NAVY, waves=72, lines=7, amp=9, sw=.8):
    """Wavy rings around the portrait oval."""
    out = []
    for k in range(lines):
        ph = k / lines * 2 * math.pi
        pts = []
        for i in range(1441):
            t = i / 1440 * 2 * math.pi
            m = amp * math.sin(waves * t + ph)
            pts.append("%.1f,%.1f" % ((rx + m) * math.cos(t), (ry + m) * math.sin(t)))
        out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (" ".join(pts), col, sw))
    W, H = (rx + amp + 2) * 2, (ry + amp + 2) * 2
    return '<svg width="%d" height="%d" viewBox="%g %g %g %g">%s</svg>' % (W, H, -W / 2, -H / 2, W, H, "".join(out))


def seal_text(r, text, size=17):
    """Text set on a circle, for the foil seal."""
    box = 2 * r + 60
    return ('<svg viewBox="%d %d %d %d" width="%d" height="%d"><defs><path id="sealc" '
            'd="M 0,%g a %g,%g 0 1,1 0,%g a %g,%g 0 1,1 0,%g"/></defs>'
            '<text font-family="Source Sans 3" font-weight="700" font-size="%d" letter-spacing="4" fill="#5E4100" '
            'fill-opacity=".72"><textPath href="#sealc">%s</textPath></text></svg>'
            % (-box / 2, -box / 2, box, box, box, box, -r, r, r, 2 * r, r, r, -2 * r, size, text))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rsvp", default="")
    ap.add_argument("--no-ship", action="store_true")
    ap.add_argument("--only", type=int, default=0, help="render one poster (6-10) for iteration")
    a = ap.parse_args()
    if a.rsvp and not a.rsvp.startswith("https://"):
        raise SystemExit("refusing: --rsvp must be an https URL")

    subs = dict(v1.FACTS, FONTS=v1.fonts_css(), QR=v1.qr_block(a.rsvp),
                LOGO_NAVY=logo(NAVY, NAVY), LOGO_NAVY_GOLD=logo(NAVY, "#E0A400"),
                LOGO_PAPER=logo("#EDEAE1", GOLD), LOGO_INK=logo("#16161A", "#16161A"),
                REG=reg_mark(), REG_INK=reg_mark(col="#16161A"),
                MEDAL=oval_guilloche(40, 40, waves=28, lines=6, amp=7, sw=.45),
                BAND_H=guilloche_band(920, 26), BAND_V=guilloche_band(1190, 26),
                OVAL=oval_guilloche(212, 264),
                # mask-image is fetched in CORS mode, so a file:// mask silently hides the element; inline it
                DROPOUT="data:image/png;base64," + v1.b64(os.path.join(HERE, "assets", "dropout.png")),
                SEAL=seal_text(98, "UNITY TRENDSETTERS &#183; THE JOURNEY &#183; MMXXVI &#183; "))
    html = open(os.path.join(HERE, "posters.tpl.html"), encoding="utf-8").read()
    for k, v in subs.items():
        html = html.replace("{{%s}}" % k, v)
    rest = html.replace("{{BODYCLASS}}", "")
    if "{{" in rest:
        raise SystemExit("unfilled placeholder: " + rest[rest.index("{{"):][:40])

    out = os.path.join(HERE, "out")
    os.makedirs(out, exist_ok=True)
    full = os.path.join(HERE, "posters.html")
    open(full, "w", encoding="utf-8").write(rest)

    nums = [a.only] if a.only else list(range(6, 11))
    pngs = []
    for n in nums:
        solo = os.path.join(HERE, "_solo.html")
        hide = "<style>.poster{display:none}#p%d{display:block}</style></head>" % n
        open(solo, "w", encoding="utf-8").write(html.replace("{{BODYCLASS}}", "solo").replace("</head>", hide, 1))
        png = os.path.join(out, "poster-%02d.png" % n)
        if os.path.exists(png):
            os.remove(png)
        v1.run_chrome(["--force-device-scale-factor=2", "--window-size=1080,1350",
                       "--virtual-time-budget=5000", "--screenshot=" + png, v1.file_url(solo)])
        if not os.path.exists(png):
            raise SystemExit("render failed: poster %d" % n)
        pngs.append(png)
        print("  poster %d -> out/poster-%02d.png" % (n, n))
    os.remove(os.path.join(HERE, "_solo.html"))
    if a.only:
        return

    from PIL import Image
    thumbs = [Image.open(p).convert("RGB").resize((540, 675), Image.LANCZOS) for p in pngs]
    sheet = Image.new("RGB", (540 * 5 + 24 * 6, 675 + 48), (34, 38, 46))
    for i, t in enumerate(thumbs):
        sheet.paste(t, (24 + i * (540 + 24), 24))
    sheet.save(os.path.join(out, "contact-sheet.png"))
    print("  sheet  -> out/contact-sheet.png")

    pdf = os.path.join(HERE, "posters.pdf")
    v1.run_chrome(["--no-pdf-header-footer", "--virtual-time-budget=5000",
                   "--print-to-pdf=" + pdf + ".tmp.pdf", v1.file_url(full)])
    if os.path.exists(pdf + ".tmp.pdf"):
        os.replace(pdf + ".tmp.pdf", pdf)
        print("  pdf    -> posters.pdf")

    if not a.rsvp:
        print("WARNING: no --rsvp URL; every poster shows 'RSVP link pending'. Do not post these.")
    if not a.no_ship:
        os.makedirs(SHIP, exist_ok=True)
        for p, nm in zip(pngs, NAMES):
            shutil.copy(p, os.path.join(SHIP, "journey-%s.png" % nm))
        shutil.copy(os.path.join(out, "contact-sheet.png"), os.path.join(SHIP, "journey-v2-contact-sheet.png"))
        if os.path.exists(pdf):
            shutil.copy(pdf, os.path.join(SHIP, "Unity-Journey-Posters-v2.pdf"))
        print("  shipped -> " + SHIP)


if __name__ == "__main__":
    main()
