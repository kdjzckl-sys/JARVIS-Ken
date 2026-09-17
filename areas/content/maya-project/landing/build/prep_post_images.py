#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Download and prepare each news post's hero image from the WordPress media library.

SITE-NOTES.md section 8 left the ten rebuilt posts without their hero images:
they lived in the media library at full size and had never been downloaded. This
is that download. It is deliberately NOT a "pick a photo that fits" pass.

HOW EACH POST IS BOUND TO ITS IMAGE
-----------------------------------
crawl.py scraped the rendered page, which is the wrong place to ask. The rendered
markup reuses one 2023 photo across three different posts, so "the img on the
page" is not "this post's hero". WordPress itself knows the answer, so it is
asked directly:

  1. /wp-json/wp/v2/posts?slug=<slug>&_embed=wp:featuredmedia
     `featured_media` is the post's hero in WordPress's own database. Eight of the
     ten have one. That is a primary-key join, not a resemblance.

  2. Two posts have `featured_media: 0`. For those, the image is taken from the
     post's OWN stored content (`content.rendered` from the REST API, i.e. the
     row in wp_posts) rather than from the rendered theme output, so a sidebar or
     related-posts widget can never leak in. Both were checked by hand and both
     carry exactly one such image; provenance is recorded per row below.

Nothing here was matched by eye, by filename, or by "this looks about right". A
post whose image could not be established this way would appear below with
src=None and simply get no image -- an approximately-right photo on a dated
article about a real person is how a caption becomes a lie.

The images are resized but NEVER cropped. Four of the ten are event flyers whose
whole payload is the text on them (dates, addresses, honorees), and three are
portraits. A centre-crop would cut a date off a flyer or a shoulder off a person,
so every image keeps its own aspect ratio and is only bounded by a box.

Originals are cached in build/raw/posts/ so a rebuild does not re-hit the client's
server. Delete that folder to force a fresh fetch.

Run: py -3.14 build/prep_post_images.py   (or it runs as part of build/pages2.py)
"""
import os
import sys

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw", "posts")
OUT = os.path.normpath(os.path.join(HERE, "..", "site", "assets"))

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")

# The box every hero is fitted inside. Wide enough that a flyer's small print
# survives on a 2x display at the 720px content column; bounded in height so a
# 2011x2560 poster does not push the article three screens down.
BOX = (1100, 1100)
QUALITY = 84

# post page, media id, source URL, dest asset, provenance
#
# provenance is the reason this image is on this post, and it is either
# "featured_media" (WordPress's own hero field) or "post content" (the image
# stored in that post's row, for the two posts with no featured image set).
JOBS = [
    ("post-2026-new-year.html", 991786,
     "https://celebratemayaproject.org/wp-content/uploads/2025/12/Picture1.png",
     "post-new-year-2026.jpg", "featured_media"),

    ("post-friendraiser-2025.html", 991744,
     "https://celebratemayaproject.org/wp-content/uploads/2025/10/"
     "Orange-Tips-Carousel-Instagram-Post.png",
     "post-friendraiser-2025.jpg", "featured_media"),

    ("post-maya-97.html", 991656,
     "https://celebratemayaproject.org/wp-content/uploads/2025/03/"
     "Spirit-of-Maya-Luncheon-Flyer-1-scaled.jpg",
     "post-maya-97.jpg", "featured_media"),

    ("post-ten-years.html", 991505,
     "https://celebratemayaproject.org/wp-content/uploads/2024/03/888.png",
     "post-ten-years.jpg", "featured_media"),

    ("post-maya-96.html", 991461,
     "https://celebratemayaproject.org/wp-content/uploads/2024/03/webn.png",
     "post-maya-96.jpg", "featured_media"),

    ("post-build-the-home.html", 991221,
     "https://celebratemayaproject.org/wp-content/uploads/2023/07/"
     "73077009_16848837004238_r-scaled.jpeg",
     "post-maya-house.jpg", "featured_media"),

    ("post-tracy-chiles-mcghee.html", 991218,
     "https://celebratemayaproject.org/wp-content/uploads/2023/07/tracy.jpg",
     "post-tracy.jpg", "featured_media"),

    # featured_media is 0. wp_posts row 989529 contains exactly one image, the
    # bare rendering; the file is also datestamped the post's own publication day
    # (Screen Shot 2022-06-25, post published 2022-06-25).
    ("post-campaign-chair.html", 989496,
     "https://celebratemayaproject.org/wp-content/uploads/2022/06/"
     "Screen-Shot-2022-06-25-at-12.50.24-1.png",
     "post-rendering-2022.jpg", "post content"),

    ("post-2021-giving-season.html", 988648,
     "https://celebratemayaproject.org/wp-content/uploads/2021/12/unnamed.jpeg",
     "post-giving-2021.jpg", "featured_media"),
]

# post-2026-luncheon.html is deliberately absent. featured_media is 0 and its
# wp_posts row carries TWO images, which the post's own body then captions:
# "Pictured Left: Daisy L. Gatson Bates. Pictured Right: Phyllis Yvonne Stickney".
# Both are already in site/assets as daisy.jpg and phyllis.jpg, prepared by
# prep_site_images.py -- verified byte-for-byte identical to Classic-Daisy.jpg
# and Phyllis-Yvonne-Stickney-Headshot-002.jpeg in the media library. Showing one
# of the two would leave that "Pictured Right" sentence pointing at nothing, so
# posts.py renders both and reuses the existing assets rather than shipping the
# same two photographs twice.


def fetch(url, dest):
    """Download once, then serve from build/raw/posts/ forever after."""
    if os.path.exists(dest):
        return "cached"
    import requests  # imported here so an offline rebuild off the cache works
    r = requests.get(url, headers={"User-Agent": UA}, timeout=90)
    r.raise_for_status()
    with open(dest, "wb") as f:
        f.write(r.content)
    return "fetched"


def build():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    before = after = 0
    made = []

    for page, mid, url, dst, why in JOBS:
        src = os.path.join(RAW, "%d-%s" % (mid, url.rsplit("/", 1)[-1]))
        try:
            how = fetch(url, src)
        except Exception as e:
            # A post that cannot be sourced gets NO image rather than a stand-in.
            print("  FAIL %-30s %s" % (dst, e), file=sys.stderr)
            continue

        before += os.path.getsize(src)
        im = Image.open(src)
        im = ImageOps.exif_transpose(im)
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            flat = Image.new("RGB", im.size, (255, 255, 255))
            flat.paste(im, mask=im.split()[-1])
            im = flat
        else:
            im = im.convert("RGB")

        # Fit inside the box. No crop: see the module docstring.
        im.thumbnail(BOX, Image.LANCZOS)

        o = os.path.join(OUT, dst)
        im.save(o, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        after += os.path.getsize(o)
        made.append((page, dst, im.width, im.height))
        print("  %-26s %4dx%-4d %6d KB -> %4d KB  %-14s %s"
              % (dst, im.width, im.height, os.path.getsize(src) // 1024,
                 os.path.getsize(o) // 1024, why, how))

    print("\n  %d hero images   %.1f MB of originals -> %d KB served"
          % (len(made), before / 1024 / 1024, after / 1024))
    print("  post-2026-luncheon.html reuses daisy.jpg + phyllis.jpg "
          "(both named in that post's own body)")
    return made


if __name__ == "__main__":
    build()
