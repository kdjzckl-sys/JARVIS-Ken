"""Bentonville cover for the Unity Summit video card on the landing page (Kenneth 11-15).
Source: Wikimedia Commons, "Downtown Bentonville at Blue Hour.jpg" by Brandonrush, CC0 (no attribution required).
https://commons.wikimedia.org/wiki/File:Downtown_Bentonville_at_Blue_Hour.jpg
Crops the 4:3 original to 16:9 around the Terry Block / Walmart Museum / Walton's 5&10 frontage and writes
1920w + 960w JPEGs. PIL drops the EXIF block (the original carries phone GPS), so nothing location-tagged ships.

    py make_bentonville_cover.py <path-to-original.jpg>
"""
import os, sys
from PIL import Image, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
src = Image.open(sys.argv[1]).convert("RGB")
W, H = src.size                      # 3592 x 2694
ch = round(W * 9 / 16)               # 2020
top = round(H * 0.085)               # keeps the cornice and a band of sky, street at the bottom for the caption
im = src.crop((0, top, W, top + ch))
im = ImageEnhance.Brightness(im).enhance(1.06)
for w in (1920, 960):
    out = im.resize((w, round(w * 9 / 16)), Image.LANCZOS)
    p = os.path.join(HERE, "assets", f"bentonville-blue-hour-{w}.jpg")
    out.save(p, "JPEG", quality=80, optimize=True, progressive=True)
    chk = Image.open(p)
    print(os.path.basename(p), out.size, os.path.getsize(p) // 1024, "KB", "exif bytes:", len(chk.info.get("exif", b"")))
