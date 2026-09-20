#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prepare the photographs Janis supplied on 2026-09-18.

WHAT CHANGED, AND WHY THIS FILE SUPERSEDES prep_update_images.py
----------------------------------------------------------------
In the 2026-09-17 revision pass Janis asked for *subjects* and attached nothing,
so `prep_update_images.py` picked five photos out of the organisation's own
WordPress media library, selected strictly by the caption the organisation had
written on each one. That was the best available provenance at the time. Two of
her seven notes could not be honoured at all:

  * note 3 -- a photo of the FIRST Day of Remembrance, Stamps AR, October 2014.
    The library's eighteen "Day of Remembrance" photographs are Dumas, not
    Stamps; one has "Dumas Bobcats" on the wall. See SITE-NOTES section 10.2.
  * note 4 -- a new photograph of Janis F. Kearney. See SITE-NOTES section 10.3.

On 2026-09-18 she sent twenty-one photographs and named every file herself.
**Her filename is now the provenance**, and it outranks a library caption for
the same reason the library caption outranked the rendered page: it is the
organisation describing its own photograph, one step closer to the source. Two
of those filenames are exactly the two blocked notes:

    "2014 Day of Remembrance Planning Committee in Stamps.jpg"
    "Janis F. Kearney, founder and President, CMP.jpg"

So the five library picks are replaced where her own photograph answers the note
better, and the two blocked notes are now answered.

WHAT IS STILL NOT CLAIMED
-------------------------
The Stamps 2014 photograph is captioned **"the planning committee for the first
Day of Remembrance"**, because that is what her filename says -- a planning
committee, not the event. The site does not upgrade it to "the first Day of
Remembrance" and does not add "October 18, 2014" to the caption. Her own words,
and no more, is the same rule section 10.2 was written under.

One file, `IMG_0809 (6).JPG`, carries no provenance at all -- a camera filename.
It is deliberately NOT published. A photograph of identifiable children with
nothing saying what event it is, is the one thing this whole pass refuses to
guess at.

Originals are vendored in build/raw/janis-2026-09-17/ alongside the rest of
build/raw/, so the build is reproducible without her Downloads folder. Every
output records the sha256 of the original it came from, in
build/janis-photos-manifest.json, so a swapped source file is detectable.

Run: py -3.14 build/prep_janis_photos.py  (or it runs as part of build/pages2.py)
"""
import hashlib
import json
import os

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "raw", "janis-2026-09-17")
OUT = os.path.normpath(os.path.join(HERE, "..", "site", "assets"))
MANIFEST = os.path.join(HERE, "janis-photos-manifest.json")

# her filename (= the provenance) -> dest, target width, crop aspect or None,
# and which of her seven notes it answers. Nothing here was chosen by eye.
JOBS = [
    # ── note 2: "students working" + "a public/community program with adults" ──
    ("Youth writing project.JPG", "students.jpg", 1400, 16 / 9,
     "note 2a - students working"),
    ("1st Annual CMP FriendRaiser - 2015.jpg", "friendraiser.jpg", 1400, 16 / 9,
     "note 2a - a public/community program with adults"),

    # ── note 3: the first Day of Remembrance, Stamps AR -- PREVIOUSLY BLOCKED ──
    # Not cropped. It is a wide group photograph and a hero crop would cut
    # people out of a committee portrait.
    ("2014 Day of Remembrance Planning Committee in Stamps.jpg",
     "remembrance.jpg", 1200, None,
     "note 3 - Stamps 2014, was blocked, now answered"),

    # ── note 4: a new photograph of the founder -- PREVIOUSLY BLOCKED ──
    # Near-square (1227x1220) and a studio portrait, so it keeps its own shape.
    ("Janis F. Kearney, founder and President, CMP.jpg", "janis.jpg", 800, None,
     "note 4 - founder portrait, was blocked, now answered"),

    # ── note 6: a photo under each What-we-do theme ──
    ("Chicot Co Youth writing project.JPG", "writing.jpg", 900, 4 / 3,
     "note 6a - students from the Writing History project"),
    ("Poetry winners and Elliott.jpg", "scholars.jpg", 900, 4 / 3,
     "note 6b - student scholarship and poetry awardees"),

    # ── the volunteer page photo she sent unprompted ──
    ("new photo for Volunteer page.JPG", "volunteer.jpg", 900, 4 / 3,
     "her filename - the volunteer page"),

    # ── the rest, published in the gallery on photos.html ──
    ("Students and staff at Poetry and Prose Retreat.jpg", "jp-retreat.jpg", 1100, None,
     "gallery"),
    ("2023 Celebrate Maya Project Poetry and Prose Retreat.jpeg",
     "jp-retreat-2023.jpg", 1100, None, "gallery"),
    ("Maya Angelou_s childhood church, Stamps, AR.jpeg", "jp-church.jpg", 1100, None,
     "gallery"),
    ("Life Doesn_t Frighten Me play.JPG", "jp-play.jpg", 1100, None, "gallery"),
    ("Living Artist Joelle Storet.jpeg", "jp-artist.jpg", 900, None, "gallery"),
    ("Arts in the Schools project.jpg", "jp-arts-schools.jpg", 900, None, "gallery"),
    ("Mayor Bright, Elliot Jones - grandson of Maya Angelou + Janis F. Kearney.jpg",
     "jp-mayor-elliott.jpg", 1100, None, "gallery"),
    ("Youth Writing and History Workshop.jpg", "jp-workshop.jpg", 900, None, "gallery"),
    ("Elliott Jones and Janis F. Kearney.jpg", "jp-elliott-janis.jpg", 1100, None,
     "gallery"),
    ("Stamps Mayor David Bright, Janis F Kearney back -right.jpg",
     "jp-mayor-bright.jpg", 1100, None, "gallery"),
    ("Chicot County Writing History Project.jpeg", "jp-chicot.jpg", 635, None, "gallery"),
    ("Poetry and Prose Retreat.jpeg", "jp-retreat-room.jpg", 1100, None, "gallery"),
    ("Elliott-Mayor_ imagining.jpg", "jp-elliott-mayor.jpg", 1100, None, "gallery"),
]

# Sent, and deliberately not published. A camera filename is not provenance.
WITHHELD = {
    "IMG_0809 (6).JPG":
        "no provenance -- a camera filename. Children are identifiable and "
        "nothing in the source says what event this is. Ask Janis."
}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.isdir(SRC):
        print(f"  !! {SRC} missing -- keeping the assets already on disk")
        return
    os.makedirs(OUT, exist_ok=True)
    before = after = 0
    manifest = []
    for src, dst, w, aspect, why in JOBS:
        p = os.path.join(SRC, src)
        if not os.path.exists(p):
            print(f"  !! MISSING source: {src}")
            continue
        before += os.path.getsize(p)
        im = ImageOps.exif_transpose(Image.open(p).convert("RGB"))
        ow, oh = im.size
        if aspect:
            cur = im.width / im.height
            if cur > aspect:
                nw = int(im.height * aspect)
                im = im.crop(((im.width - nw) // 2, 0,
                              (im.width - nw) // 2 + nw, im.height))
            else:
                nh = int(im.width / aspect)
                # bias up: in a group photograph the faces sit above centre
                top = int((im.height - nh) * 0.35)
                im = im.crop((0, top, im.width, top + nh))
        if im.width > w:
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        o = os.path.join(OUT, dst)
        im.save(o, "JPEG", quality=82, optimize=True, progressive=True)
        # Four of these are already-compressed small JPEGs the web pass cannot
        # improve on -- re-encoding them only adds bytes and a generation of
        # loss. If nothing was cropped or resized and the result is bigger,
        # ship the original file instead.
        if (im.size == (ow, oh) and os.path.getsize(o) > os.path.getsize(p)
                and p.lower().endswith((".jpg", ".jpeg"))):
            with open(p, "rb") as a, open(o, "wb") as b:
                b.write(a.read())
        after += os.path.getsize(o)
        manifest.append({
            "dest": dst, "source_filename": src, "answers": why,
            "source_sha256": sha(p), "source_px": [ow, oh],
            "out_px": [im.width, im.height],
            "out_bytes": os.path.getsize(o),
        })
        print(f"  {dst:22s} {im.width}x{im.height:<5} "
              f"{os.path.getsize(p)//1024:>5} KB -> {os.path.getsize(o)//1024:>4} KB   "
              f"<- {src}")

    for f, why in WITHHELD.items():
        print(f"\n  WITHHELD  {f}\n            {why}")

    json.dump({"supplied": "2026-09-18", "source_dir": SRC,
               "withheld": WITHHELD, "images": manifest},
              open(MANIFEST, "w", encoding="utf-8"), indent=1)
    print(f"\n  source photos {before/1024/1024:.1f} MB -> {after/1024:.0f} KB "
          f"across {len(manifest)} files")
    print(f"  manifest -> build/{os.path.basename(MANIFEST)}")


if __name__ == "__main__":
    main()
