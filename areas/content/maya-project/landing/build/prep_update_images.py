#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Download and prepare the photos Janis asked for in the 2026-09-17 revision pass.

WHY THIS FILE EXISTS
--------------------
Janis's notes ask for specific *subjects* -- "students working", "one of our
public/community programs with adults", "students from our Writing History
project", "student scholarship and poetry awardees", "one from that first Day of
Remembrance in Stamps, AR". She did not attach photos. The rebuild already
shipped nine site photos, none of which are those subjects.

The organisation's own WordPress media library turns out to caption a large part
of its 2021 bulk upload -- "Writing it Right Youth Writing Workshop", "2018 CMP
Scholars", "First FriendRaiser", "Day of Remembrance", "Pfeifer 6". Those
captions are the organisation describing its own photographs, so every image
below is selected by the ORG'S OWN CAPTION, never by what the photo looks like.
The caption is recorded in the table and printed on every build, so a wrong pick
is visible rather than buried.

ONE OF THEM IS NOT WHAT WAS ASKED FOR, AND IT SAYS SO
-----------------------------------------------------
Janis asked for a photo of the FIRST Day of Remembrance, Stamps, Arkansas,
October 2014. The library holds eighteen photographs captioned "Day of
Remembrance" -- and one of them (988463) has "Dumas Bobcats" on the wall behind
the subjects. That batch is Dumas, not Stamps. No photo in the library is bound
to the 2014 Stamps event by anything the organisation itself wrote.

So the Day of Remembrance photo below carries the org's own caption and NOTHING
MORE: no town, no year. If Janis sends a Stamps 2014 photograph it is a one-line
change here. Putting a Dumas photo under a Stamps caption is the exact failure
SITE-NOTES section 9 was written to avoid.

Originals are cached in build/raw/updates/ so a rebuild does not re-hit the
client's server. Delete that folder to force a fresh fetch.

Run: py -3.14 build/prep_update_images.py  (or it runs as part of build/pages2.py)
"""
import os
import requests
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw", "updates")
OUT = os.path.normpath(os.path.join(HERE, "..", "site", "assets"))
API = "https://celebratemayaproject.org/wp-json/wp/v2/media/{}"

# media id, dest filename, the ORG'S OWN caption on that library item, target
# width, crop-to-aspect (w/h) or None to keep the photograph's own shape
JOBS = [
    (988471, "students.jpg",    "Pfeifer 6",                                1400, 16 / 9),
    (988424, "friendraiser.jpg", "First FriendRaiser",                      1400, 16 / 9),
    # 640x480 is the LARGEST any of the eighteen "Day of Remembrance" photos
    # gets -- they are early phone photographs. So it is not upscaled and not
    # cropped to a hero shape; it keeps 4:3 and sits in a column narrow enough
    # to carry it. A soft, honest photo beats a sharp, wrong one.
    (988454, "remembrance.jpg", "Day of Remembrance",                        640, None),
    (988052, "writing.jpg",     "Writing it Right Youth Writing Workshop",   900, 4 / 3),
    (988410, "scholars.jpg",    "2018 CMP Scholars",                         900, 4 / 3),
]


def fetch(mid):
    """Download the full-size original once, cache it, return the local path."""
    os.makedirs(RAW, exist_ok=True)
    for ext in (".jpg", ".png", ".jpeg"):
        p = os.path.join(RAW, f"{mid}{ext}")
        if os.path.exists(p) and os.path.getsize(p) > 2000:
            return p
    r = requests.get(API.format(mid), timeout=60)
    r.raise_for_status()
    meta = r.json()
    url = meta["source_url"]
    # the library's own caption, re-read on every fetch rather than trusted from
    # the table above -- if the org edits a caption, the build says so
    import re, html as _h
    cap = _h.unescape(re.sub("<[^>]+>", "", (meta.get("caption") or {}).get("rendered", ""))).strip()
    ext = os.path.splitext(url)[1].lower() or ".jpg"
    p = os.path.join(RAW, f"{mid}{ext}")
    img = requests.get(url, timeout=120)
    img.raise_for_status()
    with open(p, "wb") as f:
        f.write(img.content)
    return p, cap


def main():
    os.makedirs(OUT, exist_ok=True)
    before = after = 0
    for mid, dst, expect, w, aspect in JOBS:
        got = fetch(mid)
        if isinstance(got, tuple):
            p, cap = got
            if cap != expect:
                print(f"  !! {mid} caption changed: {cap!r} (table says {expect!r})")
        else:
            p, cap = got, expect
        before += os.path.getsize(p)
        im = ImageOps.exif_transpose(Image.open(p).convert("RGB"))
        if aspect:
            cur = im.width / im.height
            if cur > aspect:
                nw = int(im.height * aspect)
                im = im.crop(((im.width - nw) // 2, 0, (im.width - nw) // 2 + nw, im.height))
            else:
                nh = int(im.width / aspect)
                top = int((im.height - nh) * 0.35)   # bias up: faces sit above centre
                im = im.crop((0, top, im.width, top + nh))
        if im.width > w:
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        o = os.path.join(OUT, dst)
        im.save(o, "JPEG", quality=82, optimize=True, progressive=True)
        after += os.path.getsize(o)
        print(f"  {dst:18s} {im.width}x{im.height:<5} "
              f"{os.path.getsize(p)//1024:>5} KB -> {os.path.getsize(o)//1024:>4} KB   "
              f"library caption: {cap!r}")

    # The house is gone. Janis: "The photo of the house we've used before is no
    # longer relevant because the house has been destroyed." rendering.jpg is a
    # photograph of the architect's rendering of that house, so it is removed
    # from the site rather than left orphaned in assets/.
    gone = os.path.join(OUT, "rendering.jpg")
    if os.path.exists(gone):
        os.remove(gone)
        print("  rendering.jpg      REMOVED -- the house it renders no longer exists")

    print(f"\n  source photos {before/1024/1024:.1f} MB -> {after/1024:.0f} KB")


if __name__ == "__main__":
    main()
