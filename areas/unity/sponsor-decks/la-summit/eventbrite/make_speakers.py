"""Eventbrite speaker graphic (2160x1080, 2:1) for the LA Gathering, the companion to make_cover.py.

Left: John Gaiters. Right: Adam Fogelson. Centre: the same invitation crops the cover uses
(lockup, INVITATION, title, gold rule, date, venue, BY INVITATION ONLY), so the words are the
invitation's own, plus one typeset line "Security & Valet will be provided" (Kenneth 11-17: no street
address on this graphic). Same ink ground and gold frame as the cover.

Headshots are the ones Kenneth supplied on 11-17 (headshots/*-source.png):
  john-gaiters-source.png   = Downloads/John Gaiters Unity Founder .png (letterboxed screenshot, 597x640)
  adam-fogelson-source.png  = Downloads/adam-fogelson-lionsgate.jpg.avif (Lionsgate banner, 1200x675)
Adam's banner has the LIONSGATE wordmark beside his head and only ~15px over his hair, so the wordmark rows
are rebuilt from the plain background above and below it, and headroom is extended from the top rows.

Titles: "Founder, Unity" (Kenneth 11-17, applied across the LA materials) and
"Chairman, Lionsgate Motion Picture Group". Gold labels: WELCOME (Gaiters, 7:00 on the schedule) and
FIRESIDE CHAT (Fogelson, 8:00; Kenneth 11-17, replacing KEYNOTE).

    py make_speakers.py
"""
import os
import shutil
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LA = os.path.dirname(HERE)
INV = os.path.join(LA, "invitation", "Unity-Trendsetters-LA-Invitation.png")
FONTS = os.path.join(LA, "fonts")
SHOTS = os.path.join(HERE, "headshots")
OUT = os.path.join(HERE, "Unity-LA-Eventbrite-Speakers-2160x1080.jpg")
DL_COPY = os.path.join(os.path.expanduser("~"), "Downloads", "Unity-LA-Eventbrite-Speakers-2160x1080.jpg")

W, H = 2160, 1080
GOLD_FRAME = (122, 98, 30)
UNITY_GOLD = (255, 211, 0)
NAME_INK = (246, 243, 236)
ROLE_INK = (0xE8, 0xE3, 0xD9)
MUTE_INK = (0xA9, 0xA1, 0x95)

inv = Image.open(INV).convert("RGB")
samples = [inv.getpixel((x, y)) for x in (120, 200, 1300, 1380) for y in (500, 700, 1000)]
ground = tuple(sorted(c[i] for c in samples)[len(samples) // 2] for i in range(3))
canvas = Image.new("RGB", (W, H), ground)
draw = ImageDraw.Draw(canvas)


def font(name, px):
    return ImageFont.truetype(os.path.join(FONTS, name), round(px))


def lift(p):
    """Keep only what is brighter than the invitation's own ground (same as make_cover.py)."""
    border = [p.getpixel((x, yy)) for x in range(0, p.width, 6) for yy in (0, 1, p.height - 2, p.height - 1)]
    border += [p.getpixel((xx, yy)) for yy in range(0, p.height, 6) for xx in (0, 1, p.width - 2, p.width - 1)]
    g = tuple(sorted(c[i] for c in border)[int(len(border) * 0.95)] + 3 for i in range(3))
    return ImageChops.subtract(p, Image.new("RGB", p.size, g))


# ---------------------------------------------------------------- centre block (invitation crops)
S = 0.66
crops = [
    (250, 80, 1250, 760),     # lockup, INVITATION, title, gold rule
    (300, 1100, 1200, 1232),  # Thursday, November 19 | 6:30-9:30 p.m. / Soho House . West Hollywood
    (500, 1978, 1000, 2032),  # BY INVITATION ONLY
]
parts = []
for box in crops:
    c = inv.crop(box)
    parts.append(c.resize((round(c.width * S), round(c.height * S)), Image.LANCZOS))

# Kenneth 11-17: no street address on this graphic; one logistics line instead.
LINES = ["Security & Valet will be provided"]
addr_font = ImageFont.truetype(os.path.join(FONTS, "inter-400.ttf"), 6.8 / 72 * 300 * S)
ascent, descent = addr_font.getmetrics()
for k, text in enumerate(LINES):
    tw = round(addr_font.getlength(text))
    line = Image.new("RGB", (tw + 8, ascent + descent + 4), ground)
    ImageDraw.Draw(line).text((4, 2), text, font=addr_font, fill=MUTE_INK)
    parts.insert(2 + k, line)
# after crop 1, after crop 2 (-10: it carries slack under the venue line), between typeset lines, before BY INVITATION ONLY
gaps = [round(g * S / 0.9) for g in [26, -10] + [1] * (len(LINES) - 1) + [22]]
total_h = sum(p.height for p in parts) + sum(gaps)
CX = W // 2
y = (H - total_h) // 2
centre_left = CX - max(p.width for p in parts) // 2
for i, p in enumerate(parts):
    x0 = CX - p.width // 2
    region = canvas.crop((x0, y, x0 + p.width, y + p.height))
    canvas.paste(ImageChops.add(region, lift(p)), (x0, y))
    y += p.height + (gaps[i] if i < len(gaps) else 0)


# ---------------------------------------------------------------- portraits
CARD_W, CARD_H = 440, 550  # 4:5


def john_card():
    src = Image.open(os.path.join(SHOTS, "john-gaiters-source.png")).convert("RGB")
    top, bottom = 53, 586          # letterbox bars measured: content rows 53..585
    h = bottom - top               # use the full content height
    w = round(h * CARD_W / CARD_H)
    x0 = 74                        # clears the grey suit shoulder at the bottom-left (x < ~78, y > 515)
    im = src.crop((x0, top, x0 + w, bottom))
    im = ImageEnhance.Brightness(im).enhance(0.9)  # tame the white seamless so it sits on the ink
    return im


def adam_card():
    src = Image.open(os.path.join(SHOTS, "adam-fogelson-source.png")).convert("RGB")
    a = src.copy()
    # 1) rebuild the LIONSGATE wordmark rows (x 496-1164, y 281-364) from plain background above/below
    y_a, y_b = 274, 371
    x_a, x_b = 474, 1180  # feather (10px) must finish before the L's left edge at x 496
    above = a.crop((x_a, y_a - 3, x_b, y_a)).resize((x_b - x_a, 1), Image.BOX).filter(ImageFilter.BoxBlur(6))
    below = a.crop((x_a, y_b, x_b, y_b + 3)).resize((x_b - x_a, 1), Image.BOX).filter(ImageFilter.BoxBlur(6))
    patch = Image.new("RGB", (x_b - x_a, y_b - y_a))
    for yy in range(y_b - y_a):
        t = yy / (y_b - y_a - 1)
        patch.paste(Image.blend(above, below, t), (0, yy))
    # feather the patch's left edge so it meets the real background without a seam
    m = Image.new("L", patch.size, 255)
    md = ImageDraw.Draw(m)
    for xx in range(10):
        md.line([(xx, 0), (xx, patch.height)], fill=round(255 * xx / 10))
    a.paste(patch, (x_a, y_a), m)
    # 2) headroom: his hair sits ~15px from the top, so extend the plain top rows upward
    PAD = 90
    ext = Image.new("RGB", (a.width, a.height + PAD))
    strip = a.crop((0, 0, a.width, 4)).resize((a.width, 1), Image.BOX).filter(ImageFilter.BoxBlur(12))
    ext.paste(strip.resize((a.width, PAD)), (0, 0))
    ext.paste(a, (0, PAD))
    # 3) frame to match John: head ~55% of card height, hair top ~14% down
    hair_top, chin = 15 + PAD, 395 + PAD
    h = round((chin - hair_top) / 0.55)
    w = round(h * CARD_W / CARD_H)
    top = round(hair_top - 0.145 * h)
    face_cx = 292
    x0 = face_cx - w // 2
    return ext.crop((x0, top, x0 + w, top + h))


def finish(im):
    im = im.resize((CARD_W, CARD_H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.92)
    return im


def tracked(cx, y, text, f, fill, track):
    widths = [f.getlength(ch) for ch in text]
    total = sum(widths) + track * (len(text) - 1)
    x = cx - total / 2
    for ch, wd in zip(text, widths):
        draw.text((x, y), ch, font=f, fill=fill)
        x += wd + track


def centred(cx, y, text, f, fill):
    draw.text((cx - f.getlength(text) / 2, y), text, font=f, fill=fill)


label_f = font("inter-600.ttf", 21)
name_f = font("cormorant-600.ttf", 66)
role_f = font("inter-500.ttf", 27)
org_f = font("inter-400.ttf", 27)

speakers = [
    (john_card(), "WELCOME", "John Gaiters", "Founder", "Unity"),
    (adam_card(), "FIRESIDE CHAT", "Adam Fogelson", "Chairman", "Lionsgate Motion Picture Group"),
]

# block: card, 36, label, 18, name, 14, role, 8, org
BLOCK_H = CARD_H + 36 + 21 + 18 + 66 + 14 + 27 + 8 + 27
top = (H - BLOCK_H) // 2 + 6
col_cx = [(28 + centre_left) // 2, W - (28 + centre_left) // 2]

for cx, (im, label, name, role, org) in zip(col_cx, speakers):
    card = finish(im)
    x0 = cx - CARD_W // 2
    canvas.paste(card, (x0, top))
    draw.rectangle([x0 - 1, top - 1, x0 + CARD_W, top + CARD_H], outline=GOLD_FRAME, width=2)
    yy = top + CARD_H + 36
    tracked(cx, yy, label, label_f, UNITY_GOLD, 6)
    yy += 21 + 18
    centred(cx, yy - 14, name, name_f, NAME_INK)  # Cormorant's ascent sits high; -14 sets the cap line
    yy += 66 + 14
    centred(cx, yy, role, role_f, ROLE_INK)
    yy += 27 + 8
    centred(cx, yy, org, org_f, MUTE_INK)

# thin gold frame like the invitation's (same as the cover)
draw.rectangle([28, 28, W - 29, H - 29], outline=GOLD_FRAME, width=3)

canvas.save(OUT, "JPEG", quality=90, optimize=True, progressive=True)
shutil.copyfile(OUT, DL_COPY)
print(OUT, canvas.size, os.path.getsize(OUT), "bytes; ground", ground, "; centre_left", centre_left, "; cols", col_cx)
