"""Grade the deck photography to one look, so stock and Unity's own frames read as one shoot.

    py prep_photos.py <raw-dir>

Reads the raw downloads named in PHOTOS, writes graded JPEGs to photos/. The grade is mild on
purpose (matte blacks, 10% desaturation, cool shadows, warm highlights): it unifies white
balance across sources without making real people look filtered. Needs Pillow + numpy (`py`).
"""
import os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
# out name -> (raw file, crop box as fractions l,t,r,b or None). Sources and licences:
# photos/SOURCES.md. A crop is only for frames where object-fit can't reach the subject
# (cover can trim a frame, never zoom into it).
PHOTOS = {
    "student-portrait": ("109.jpg", None),
    "students-rail": ("17.jpg", None),
    "students-phone": ("3.jpg", None),
    "mentor-table": ("66.jpg", (0.08, 0.20, 1.00, 0.84)),
    "film-crew": ("141.jpg", None),
    "networking-portrait": ("40.jpg", None),
    "graduate-silhouette": ("152.jpg", (0.22, 0.10, 0.86, 0.80)),
    "unity-soho-networking": ("unity-soho-networking.jpg", None),
    "unity-soho-panel": ("unity-soho-panel.jpg", None),
}
MAX_W = 1900


def grade(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255.0
    lum = (a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32))[..., None]
    a = lum + (a - lum) * 0.90                                   # desaturate 10%
    sh, hi = (1 - lum) ** 2, lum ** 2
    a = a + sh * np.array([-0.010, 0.000, 0.022]) + hi * np.array([0.028, 0.006, -0.030])
    a = 0.5 + (a - 0.5) * 1.06                                   # gentle contrast
    a = 0.022 + a * 0.968                                        # matte blacks
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))


if __name__ == "__main__":
    raw = sys.argv[1]
    for name, (src, box) in PHOTOS.items():
        im = Image.open(os.path.join(raw, src))
        if box:
            l, t, r, b = box
            im = im.crop((round(l * im.width), round(t * im.height), round(r * im.width), round(b * im.height)))
        if im.width > MAX_W:
            im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
        out = os.path.join(HERE, "photos", name + ".jpg")
        grade(im).save(out, quality=84, optimize=True, progressive=True)
        print(f"{name:24s} {im.width}x{im.height}  {os.path.getsize(out)//1024} KB")
