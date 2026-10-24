"""Make the print-process image assets for the v2 posters (run once; outputs in assets/).

    py prep.py

Sources live outside git in Downloads/Unity-Journey-Posters/_source/ (Nasdaq's official headshot
and the Photoshop select-subject cut-out). Everything here is a deterministic transform of those two
files: halftone, line engraving, duotone, the photo print, and paper grain. Seeded, so re-runs match.
"""
import os
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = "C:/Users/lionelke/Downloads/Unity-Journey-Posters/_source"
OUT = os.path.join(HERE, "assets")
NAVY = (14, 21, 38)
INK = (16, 16, 20)
GOLD = (255, 196, 38)


def load():
    photo = Image.open(os.path.join(SRC, "jeff-thomas-nasdaq.jpg")).convert("RGB")
    cut = Image.open(os.path.join(SRC, "jeff-cutout.png")).convert("RGBA")
    return photo, cut


def lum(img):
    return np.asarray(ImageOps.grayscale(img), dtype=np.float32) / 255.0


def subject(cut, width):
    """Cut-out scaled to width; returns (luminance with light background, alpha)."""
    h = round(cut.height * width / cut.width)
    c = cut.resize((width, h), Image.LANCZOS)
    a = np.asarray(c.split()[3], dtype=np.float32) / 255.0
    rgb = Image.new("RGB", c.size, (255, 255, 255))
    rgb.paste(c, mask=c.split()[3])
    return lum(rgb), a


def tone(L, gamma=1.0, lo=0.0, hi=1.0):
    L = np.clip((L - lo) / (hi - lo), 0, 1)
    return L ** gamma


def halftone(L, alpha, cell, angle_deg, ink, dot_gain=1.0):
    """Round-dot AM screen. Darkness -> dot area. Supersampled 1x; cell in px."""
    h, w = L.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.deg2rad(angle_deg)
    u = xx * np.cos(t) + yy * np.sin(t)
    v = -xx * np.sin(t) + yy * np.cos(t)
    # Sample darkness at each cell centre so each dot is a clean circle
    cu = (np.floor(u / cell) + .5) * cell
    cv = (np.floor(v / cell) + .5) * cell
    sx = np.clip(cu * np.cos(t) - cv * np.sin(t), 0, w - 1).astype(int)
    sy = np.clip(cu * np.sin(t) + cv * np.cos(t), 0, h - 1).astype(int)
    blur = np.asarray(Image.fromarray((L * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(cell * .35)), dtype=np.float32) / 255
    dark = (1 - blur[sy, sx]) * alpha[sy, sx]
    r = np.sqrt(np.clip(dark * dot_gain, 0, 1)) * cell * .62
    d = np.sqrt((u - cu) ** 2 + (v - cv) ** 2)
    cov = np.clip(r - d + .5, 0, 1)  # 1px anti-aliased edge
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = ink
    out[..., 3] = (cov * 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def engrave(L, alpha, pitch, ink, wave=7.0, period=180.0):
    """Banknote-style line engraving: wavy parallel lines whose weight follows darkness,
    plus a crossing set in the deep shadows."""
    h, w = L.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    blur = np.asarray(Image.fromarray((L * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(pitch * .5)), dtype=np.float32) / 255
    dark = np.clip(1 - blur, 0, 1) * alpha
    # Lines bend with the form: follow a slow sine plus a little of the tone itself
    ph = (yy + wave * np.sin(xx / period * 2 * np.pi) + blur * pitch * .22) % pitch
    half = dark * pitch * .5
    cov1 = np.clip(half - np.abs(ph - pitch / 2) + .5, 0, 1)
    ph2 = ((xx * .5 + yy * .87) + wave * np.cos(yy / period * 2 * np.pi)) % (pitch * 1.1)
    deep = np.clip((dark - .55) / .45, 0, 1)
    cov2 = np.clip(deep * pitch * .45 - np.abs(ph2 - pitch * .55) + .5, 0, 1)
    cov = np.maximum(cov1, cov2) * (alpha > .02)
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = ink
    out[..., 3] = (cov * 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def duotone(img, dark, light, gamma=1.0, contrast=1.15):
    L = lum(ImageEnhance.Contrast(img).enhance(contrast))
    L = tone(L, gamma)[..., None]
    d = np.array(dark, np.float32)
    l = np.array(light, np.float32)
    return Image.fromarray((d + (l - d) * L).astype(np.uint8), "RGB")


def grain(w, h, seed, amount=18, fibers=900):
    """Uncoated paper: fine noise + mottling + faint fibres. Grey around 128 for overlay/multiply use."""
    rnd = np.random.default_rng(seed)
    fine = rnd.normal(0, amount, (h, w))
    mott = np.asarray(Image.fromarray(rnd.normal(128, 40, (h // 24, w // 24)).clip(0, 255).astype(np.uint8))
                      .resize((w, h), Image.BICUBIC), dtype=np.float32) - 128
    g = 128 + fine + mott * .12
    img = Image.fromarray(g.clip(0, 255).astype(np.uint8), "L")
    from PIL import ImageDraw
    dr = ImageDraw.Draw(img)
    for _ in range(fibers):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        ang, ln = rnd.uniform(0, np.pi), rnd.uniform(8, 40)
        pts = [(x + np.cos(ang + k * .08) * k * ln / 6, y + np.sin(ang + k * .08) * k * ln / 6) for k in range(7)]
        dr.line(pts, fill=int(rnd.choice([96, 160])), width=1)
    return img.filter(ImageFilter.GaussianBlur(.6))


def ink_dropout(w, h, seed):
    """Riso ink is never solid: a speckle mask (white = ink holds, black = paper shows)."""
    rnd = np.random.default_rng(seed)
    n = rnd.random((h, w))
    coarse = np.asarray(Image.fromarray((rnd.random((h // 6, w // 6)) * 255).astype(np.uint8))
                        .resize((w, h), Image.BICUBIC), dtype=np.float32) / 255
    keep = (n > .025 + (coarse > .9) * .18).astype(np.float32)
    m = Image.fromarray((keep * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(.5))
    out = Image.new("RGBA", m.size, (0, 0, 0, 0))
    out.putalpha(m)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    photo, cut = load()

    # 06 riso: navy halftone of the cut-out, 1500 px wide (shown ~750 px at 2x export)
    L, a = subject(cut, 1500)
    L = tone(L, .5, .05, .86)
    halftone(L, a, 13, 22, NAVY, 1.05).save(os.path.join(OUT, "jeff-riso-navy.png"), optimize=True)

    # 07 broadsheet: black halftone of the full rectangular photo (newspaper repro), 4:5 crop
    W, H = photo.size
    crop = photo.crop((0, int(H * .02), W, int(H * .02) + int(W * 1.18)))
    crop = crop.resize((1400, round(1400 * crop.height / crop.width)), Image.LANCZOS)
    Lp = tone(lum(crop), .8, .06, .98)
    halftone(Lp, np.ones_like(Lp), 9, 45, INK, 1.0).save(os.path.join(OUT, "jeff-news.png"), optimize=True)

    # 08 the photo print: the real photograph, 4:5, a touch warm with film grain
    pr = photo.crop((int(W * .04), int(H * .03), int(W * .96), int(H * .03) + int(W * .92 * 1.25)))
    pr = pr.resize((1000, 1250), Image.LANCZOS)
    arr = np.asarray(pr, np.float32)
    arr = arr * np.array([1.03, 1.0, .95]) + np.random.default_rng(3).normal(0, 5, arr.shape[:2])[..., None]
    Image.fromarray(arr.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, "jeff-print.jpg"), quality=90)

    # 09 certificate: line-engraved portrait in navy, oval vignette applied in CSS
    Le, ae = subject(cut, 1500)
    Le = tone(Le, .62, .04, .9)
    engrave(Le, ae, 8, NAVY).save(os.path.join(OUT, "jeff-engraved.png"), optimize=True)

    # 10 the crop: full-bleed duotone (navy shadows -> paper highlights)
    duotone(photo.resize((1600, 2400), Image.LANCZOS), NAVY, (237, 234, 225), 1.05, 1.2) \
        .save(os.path.join(OUT, "jeff-duo.jpg"), quality=90)

    g = grain(1080, 1350, 7)
    g.save(os.path.join(OUT, "grain.png"), optimize=True)
    # Multiply-safe version: paper white with only the darker half of the grain left in
    gl = np.asarray(g, np.float32)
    gm = (255 - np.clip(128 - gl, 0, 255) * 1.6).clip(0, 255).astype(np.uint8)
    Image.fromarray(gm, "L").save(os.path.join(OUT, "grain-mult.png"), optimize=True)
    ink_dropout(1080, 1350, 9).save(os.path.join(OUT, "dropout.png"), optimize=True)
    for f in sorted(os.listdir(OUT)):
        print("  %-22s %6.0f KB" % (f, os.path.getsize(os.path.join(OUT, f)) / 1024))


if __name__ == "__main__":
    main()
