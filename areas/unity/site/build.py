#!/usr/bin/env python3
"""Build index.html for the Unity Trendsetters programme page.

    python build.py

Splices two things into `_index.tpl.html`:

  1. The route-03 lockup from ../nasdaq/_logo.svg.html, recoloured to
     `currentColor` + `var(--gold-mark)` so the mark takes the page's ink
     rather than carrying its own white.

  2. Photographic plates, from whatever is sitting in `photos/`.
     Sorted by filename. The first becomes the full-width plate after
     the order of proceedings; the next two become a paired plate after
     the offices. Nothing else is used.

     If `photos/` is empty the plate markers are removed entirely — the
     page ships complete without them. It never renders a placeholder.

     Captions are optional: put `photos/captions.txt` alongside, one
     line per photo in the same sorted order. A blank line means no
     caption for that plate. Missing lines fall back to a plain,
     true caption.

Prints the `files` map the Artifact publish needs for the plates.
Never hand-edit index.html — it is generated.
"""

import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, "_index.tpl.html")
OUT = os.path.join(HERE, "index.html")
LOGO = os.path.join(HERE, "..", "nasdaq", "_logo.svg.html")
PHOTOS = os.path.join(HERE, "photos")

EXTS = (".jpg", ".jpeg", ".png", ".webp", ".avif")
FALLBACK_CAPTION = "The Journey. Ludlow House, 14 September 2026."


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def load_logo():
    svg = io.open(LOGO, encoding="utf-8").read()
    # The reversed cut hardcodes white + Signal. Drive both from the page so
    # the mark sits in the programme's ink instead of punching a hole in it.
    svg = svg.replace('fill="#FFFFFF"', 'fill="currentColor"')
    svg = svg.replace('fill="#FFC426"', 'fill="var(--gold)"')
    svg = svg.replace('width="100%" height="100%"', 'width="100%" height="auto"')
    return svg


def photos():
    if not os.path.isdir(PHOTOS):
        return [], []
    names = sorted(f for f in os.listdir(PHOTOS)
                   if f.lower().endswith(EXTS))
    caps = []
    cap_file = os.path.join(PHOTOS, "captions.txt")
    if os.path.isfile(cap_file):
        caps = [l.rstrip("\n") for l in io.open(cap_file, encoding="utf-8")]
    return names, caps


def caption_for(i, caps):
    if i < len(caps):
        c = caps[i].strip()
        return c  # a deliberately blank line means: no caption
    return FALLBACK_CAPTION


def figure(names, caps, idxs, duo=False):
    cls = "plate duo" if duo else "plate"
    imgs = []
    for i in idxs:
        imgs.append(
            '      <img src="photos/%s" alt="%s" loading="lazy" decoding="async">'
            % (esc(names[i]), esc(caption_for(i, caps) or
                                  "Unity Trendsetters at Ludlow House"))
        )
    cap = caption_for(idxs[0], caps)
    capline = ("    <figcaption>%s</figcaption>\n" % esc(cap)) if cap else ""
    return ('<div class="plate-wrap">\n  <figure class="%s">\n%s\n%s  </figure>\n</div>'
            % (cls, "\n".join(imgs), capline))


def main():
    tpl = io.open(TPL, encoding="utf-8").read()
    out = tpl.replace("<!--LOGO-->", load_logo())

    names, caps = photos()
    plate_a = plate_b = ""
    if len(names) >= 1:
        plate_a = figure(names, caps, [0])
    if len(names) >= 3:
        plate_b = figure(names, caps, [1, 2], duo=True)
    elif len(names) == 2:
        plate_b = figure(names, caps, [1])

    out = out.replace("<!--PLATE-A-->", plate_a).replace("<!--PLATE-B-->", plate_b)
    # collapse the blank lines an empty marker leaves behind
    out = re.sub(r"\n{3,}", "\n\n", out)

    io.open(OUT, "w", encoding="utf-8").write(out)

    used = names[:3]
    print("index.html written  (%d bytes)" % len(out))
    print("plates: %d photo(s) used of %d in photos/" % (len(used), len(names)))
    if used:
        print("\nPublish with files =")
        print(json.dumps({("photos/" + n): ("areas/unity/site/photos/" + n)
                          for n in used}, indent=2))
    else:
        print("\nphotos/ is empty - the page ships without plates, which is")
        print("complete but weaker. Drop JPGs in and re-run.")


if __name__ == "__main__":
    main()
