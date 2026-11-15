"""Eventbrite cover (2160x1080, 2:1) for the LA Gathering.

Left: Unity's own Soho House panel photo, fading into ink.
Right: pixel crops of the real invitation art (invitation/Unity-Trendsetters-LA-Invitation.png),
so every word and the lockup are the invitation's own, not re-typeset.

    py make_cover.py
"""
import os
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LA = os.path.dirname(HERE)
INV = os.path.join(LA, "invitation", "Unity-Trendsetters-LA-Invitation.png")
PHOTO = os.path.join(LA, "photos", "unity-soho-panel.jpg")
OUT = os.path.join(HERE, "Unity-LA-Eventbrite-Cover-2160x1080.jpg")

W, H = 2160, 1080
inv = Image.open(INV).convert("RGB")

# ground colour = median of the invitation's plain ink around the title block
samples = [inv.getpixel((x, y)) for x in (120, 200, 1300, 1380) for y in (500, 700, 1000)]
ground = tuple(sorted(c[i] for c in samples)[len(samples) // 2] for i in range(3))
canvas = Image.new("RGB", (W, H), ground)

# left: photo, cover-cropped into a 1180x1080 box, object-position 50% 40%
PW = 1180
ph = Image.open(PHOTO).convert("RGB")
scale = max(PW / ph.width, H / ph.height)
ph = ph.resize((round(ph.width * scale), round(ph.height * scale)), Image.LANCZOS)
ox = round((ph.width - PW) * 0.5)
oy = round((ph.height - H) * 0.4)
ph = ph.crop((ox, oy, ox + PW, oy + H))
ph = ImageEnhance.Brightness(ph).enhance(0.82)
ph = ImageEnhance.Color(ph).enhance(0.85)
# horizontal fade: fully photo until x=600, ink by x=1180
FADE0 = 600
mask = Image.new("L", (PW, H), 255)
md = ImageDraw.Draw(mask)
for x in range(FADE0, PW):
    t = (x - FADE0) / (PW - FADE0)
    md.line([(x, 0), (x, H)], fill=round(255 * (1 - t) ** 2.0))
canvas.paste(ph, (0, 0), mask)

# right: crops from the invitation (original pixel coordinates)
crops = [
    (250, 80, 1250, 760),    # lockup, INVITATION, title, gold rule
    (300, 1100, 1200, 1232), # Thursday, November 19 | 6:30-9:30 p.m. / Soho House · West Hollywood
    (500, 1978, 1000, 2032), # BY INVITATION ONLY (starts below the tagline's descenders)
]
s = 0.9
parts = []
for box in crops:
    c = inv.crop(box)
    parts.append(c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS))

# Street address under "Soho House · West Hollywood" (Kenneth 11-15). It isn't on the invitation, so it is
# typeset in the venue line's own style: Inter 400, 6.8pt at the card's 300 dpi, x0.9 like the crops, cream-mute.
# Kenneth 11-15 also: "valet will be presented. *N Corey Ave will be the street". The street is spelled Cory
# (Soho House WeHo FAQ on Tock: valet on P1, entrance on Cory Ave).
LINES = ["9200 Sunset Boulevard, West Hollywood, CA 90069", "Valet will be provided on N Cory Ave"]
font = ImageFont.truetype(os.path.join(LA, "fonts", "inter-400.ttf"), 6.8 / 72 * 300 * s)
ascent, descent = font.getmetrics()
for k, text in enumerate(LINES):
    tw = round(font.getlength(text))
    line = Image.new("RGB", (tw + 8, ascent + descent + 4), ground)
    ImageDraw.Draw(line).text((4, 2), text, font=font, fill=(0xA9, 0xA1, 0x95))
    parts.insert(2 + k, line)
gaps = [26, -10, 1, 22]  # -10: crop 2 carries slack under the venue line; this sets the address at its line-height
total_h = sum(p.height for p in parts) + sum(gaps)
cx = 1180 + (W - 1180) // 2 - 10
y = (H - total_h) // 2


def lift(p):
    """Keep only what is brighter than the invitation's own ground (the lettering, logo and
    gold), so no rectangle of the invitation's slightly lighter ground comes with it."""
    border = [p.getpixel((x, yy)) for x in range(0, p.width, 6) for yy in (0, 1, p.height - 2, p.height - 1)]
    border += [p.getpixel((xx, yy)) for yy in range(0, p.height, 6) for xx in (0, 1, p.width - 2, p.width - 1)]
    g = tuple(sorted(c[i] for c in border)[int(len(border) * 0.95)] + 3 for i in range(3))
    return ImageChops.subtract(p, Image.new("RGB", p.size, g))


for i, p in enumerate(parts):
    x0 = cx - p.width // 2
    region = canvas.crop((x0, y, x0 + p.width, y + p.height))
    canvas.paste(ImageChops.add(region, lift(p)), (x0, y))
    y += p.height + (gaps[i] if i < len(gaps) else 0)

# thin gold frame like the invitation's
d = ImageDraw.Draw(canvas)
d.rectangle([28, 28, W - 29, H - 29], outline=(122, 98, 30), width=3)

canvas.save(OUT, "JPEG", quality=90, optimize=True, progressive=True)
print(OUT, canvas.size, os.path.getsize(OUT), "bytes; ground", ground)
