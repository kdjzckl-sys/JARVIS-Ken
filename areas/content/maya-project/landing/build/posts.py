#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Individual news post pages.

SITE-NOTES.md section 7 left the news cards pointing back at the live
/news-page/, because rebuilding the posts was a separate pass. This is that
pass.

Ten of the fourteen posts on the news page were captured in full by crawl.py.
Those ten get a real page here. The other four exist on the live site only as
summaries -- no body was ever published -- so they keep the outbound link
rather than getting a page invented for them.

Every word below is the organisation's own, carried over from build/crawl/*.md.
The only edits are the paste-artifact typos listed in TYPOS and the contact
details listed in PII, both of which are reported on each run so nothing is
changed silently.

Run: py -3.14 build/posts.py   (or it runs as part of build/pages2.py)
"""
import html as _html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_site import layout, SITE   # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CRAWL = os.path.join(HERE, "crawl")

# -- the ten posts with a real body ------------------------------------------
# card title (must match POSTS in pages2.py) -> source file, output file,
#                                               page title, meta description
SOURCES = [
    ("We're Celebrating Maya Angelou's 98th Birthday!",
     "2026-03-09-2026-awards-luncheon.md", "post-2026-luncheon.html",
     "We're Celebrating Maya Angelou's 98th Birthday!",
     "The 2026 “Still We Rise” Spirit of Maya Awards Luncheon and a commissioned "
     "children's play adapted from Life Doesn't Frighten Me."),

    ("2026 New Year Message",
     "2026-01-02-2026-new-year-message.md", "post-2026-new-year.html",
     "2026 New Year Message",
     "Janis Kearney on claiming 2026 as another “Phenomenal” year, and the five "
     "ways supporters can help."),

    ("FriendRaiser 2025",
     "2025-10-05-friend-raiser-2025.md", "post-friendraiser-2025.html",
     "FriendRaiser 2025",
     "The Celebrate! Maya Project's annual FriendRaiser and Scholarship Drive at "
     "Trapnall Hall, Little Rock."),

    ("2025 &ldquo;Still We Rise&rdquo; &mdash; Celebrating Maya @ 97",
     "2025-03-24-celebratingmaya97.md", "post-maya-97.html",
     "2025 “Still We Rise” — Celebrating Maya @ 97",
     "Southern Poetry, the Spirit of Maya Awards Luncheon and the full 2025 schedule "
     "for Maya Angelou's 97th."),

    ("Ten Years of Growing Dreams in Arkansas Communities",
     "2024-03-10-were-celebrating-10-years-of-growing-dreams-in-arkansas-communities.md",
     "post-ten-years.html",
     "Ten Years of Growing Dreams in Arkansas Communities",
     "A letter to friends and supporters marking ten years, and an update on the Maya "
     "House renovation."),

    ("CelebratingMaya@96: 10-Year Anniversary",
     "2024-03-05-10-year-anniversary.md", "post-maya-96.html",
     "CelebratingMaya@96: 10-Year Anniversary",
     "A month-long series of statewide celebrations, awards and a screening for the "
     "Project's tenth year."),

    ("Help Build the Dr. Maya Angelou Home",
     "2023-07-13-help-build-the-dr-maya-angelou-home.md", "post-build-the-home.html",
     "Help Build the Dr. Maya Angelou Home",
     "A capital campaign update from founder Janis F. Kearney, and what the renovated "
     "home will hold."),

    ("Welcoming Advisory Board Member Tracy Chiles McGhee",
     "2023-07-13-celebrate-maya-project-welcomes-its-newest-advisory-board-member-trac.md",
     "post-tracy-chiles-mcghee.html",
     "Welcoming Advisory Board Member Tracy Chiles McGhee",
     "Author and advocate Tracy Chiles McGhee of Washington, DC joins the Celebrate! "
     "Maya Project advisory board."),

    ("A Message from our Capital Campaign Chair, Carolyn Allen",
     "2022-06-25-a-message-from-our-capital-campaign-chair-carolyn-allen.md",
     "post-campaign-chair.html",
     "A Message from our Capital Campaign Chair, Carolyn Allen",
     "The launch of the Project's first capital campaign, for Arkansas' own Dr. Maya "
     "Angelou House, Museum and Education Center."),

    ("President's 2021 Giving Season Message",
     "2021-12-22-presidents-2021-giving-season-message.md",
     "post-2021-giving-season.html",
     "President's 2021 Giving Season Message",
     "“Dear Arkansas — 2021 is about to come to an end, but we don't want this "
     "year to close without saying thank you.”"),
]

# card title -> output file. Imported by pages2.py to wire the news cards.
POST_URL = {card: out for card, _src, out, _title, _desc in SOURCES}

# -- hero images -------------------------------------------------------------
# Added 2026-09-17. SITE-NOTES section 8 shipped these ten posts without their
# hero images because the images had never been downloaded.
#
# Each entry below is bound to its post by WordPress's own records, not by
# resemblance -- see build/prep_post_images.py, which does the fetching and
# documents the join. That script writes the assets; this table only says what
# each one is. A post missing from this table gets no image and no placeholder.
#
# The alt text is written from the post's own body: for the four event flyers it
# carries the dates, venues and honorees printed on the flyer, because for a
# flyer that text IS the content and a sighted reader gets it for free.
#
# (asset, width, height, alt)  |  a list of those = a multi-image figure
HEROES = {
    "post-2026-luncheon.html": [
        ("daisy.jpg", 384, 540,
         "Daisy L. Gatson Bates, the civil rights leader honoured posthumously "
         "at the 2026 Spirit of Maya Awards Luncheon."),
        ("phyllis.jpg", 388, 540,
         "Phyllis Yvonne Stickney, the actress and comedian honoured at the "
         "2026 Spirit of Maya Awards Luncheon."),
    ],
    "post-2026-new-year.html": [
        ("post-new-year-2026.jpg", 874, 492,
         "A “Happy New Year 2026” greeting over a snow-covered forest."),
    ],
    "post-friendraiser-2025.html": [
        ("post-friendraiser-2025.jpg", 1080, 1080,
         "Flyer for the 2025 FriendRaiser and Scholarship Drive: October 9, 2025 "
         "from 6–8pm at Trapnall Hall, 423 E. Capitol Avenue, Little Rock, "
         "AR 72202."),
    ],
    "post-maya-97.html": [
        ("post-maya-97.jpg", 864, 1100,
         "Flyer for the 2025 Annual Spirit of Maya Awards Luncheon, themed "
         "“Still We Rise” and celebrating Maya at 97: April 24 at "
         "11:30am in the Great Hall of the Clinton Presidential Center, 1200 "
         "President Clinton Avenue, Little Rock. Award recipients Korto Momolu "
         "and Florence Price."),
    ],
    "post-ten-years.html": [
        ("post-ten-years.jpg", 1100, 783,
         "A Celebrate! Maya Project card reading “We’re Celebrating 10 "
         "Years of Growing Dreams in Arkansas Communities”, over a "
         "photograph of Maya Angelou laughing."),
    ],
    "post-maya-96.html": [
        ("post-maya-96.jpg", 1100, 783,
         "A Celebrate! Maya Project card reading “April is… 10-Year "
         "Anniversary Celebration! Celebrating Maya@96, 1928–2024”, "
         "over a photograph of Maya Angelou laughing."),
    ],
    "post-build-the-home.html": [
        ("post-maya-house.jpg", 1100, 621,
         "An architectural rendering captioned “Future Home of the "
         "Celebrate! Maya Project of Arkansas — Planting Seeds and Growing "
         "Dreams”, showing the renovated two-storey house on the corner of "
         "Wolfe Street, with a school bus, a cyclist and families on the street."),
    ],
    "post-tracy-chiles-mcghee.html": [
        ("post-tracy.jpg", 474, 474,
         "Tracy Chiles McGhee, the author and advocate joining the Celebrate! "
         "Maya Project advisory board."),
    ],
    "post-campaign-chair.html": [
        ("post-rendering-2022.jpg", 1100, 558,
         "An architectural rendering of the planned Dr. Maya Angelou House, "
         "Museum and Education Center — the 99-year-old home in the Little "
         "Rock Central High School district as it would look renovated."),
    ],
    # The sitter is not named anywhere in the source: the post carries no
    # caption, and the media library entry has an empty title, alt and caption.
    # So the alt describes the photograph and stops there. Naming her on a guess
    # would put a wrong name under a real face. Flagged in SITE-NOTES for Janis.
    "post-2021-giving-season.html": [
        ("post-giving-2021.jpg", 366, 512,
         "A black-and-white studio portrait of a woman, published with the "
         "Project’s 2021 end-of-year letter."),
    ],
}

# The 2026 luncheon post's body carries its own photo caption as a bare
# paragraph. With no photos on the page it was an orphan sentence pointing at
# nothing; with the photos restored it belongs under them. Moved, not rewritten
# -- the words are the Project's own and are reported on each build.
CAPTION_LINES = {
    "post-2026-luncheon.html":
        "Pictured Left: Daisy L. Gatson Bates. Pictured Right: "
        "Phyllis Yvonne Stickney",
}

# -- what news.html and the social scrapers read -----------------------------
# Added 2026-09-18, the two items SITE-NOTES section 9 listed as not done.
#
# BOTH read HEROES above and nothing else. That matters: HEROES is the table
# prep_post_images.py fills from WordPress's own featured_media / wp_posts rows,
# so a thumbnail on the news page and a social card on a shared link can only
# ever be an image WordPress itself bound to that post. Neither was re-derived
# by looking at the pictures, and there is no second list to drift.
#
# Where a post has two heroes, the card and the OG image take the first, which
# is the order they appear in that post's own stored row -- the same order its
# own caption reads them in ("Pictured Left... Pictured Right..."). A document
# order, not a preference between two women.
#
# card title -> (asset, width, height, alt)
CARD_IMAGE = {card: HEROES[out][0]
              for card, _s, out, _t, _d in SOURCES if out in HEROES}

# output file -> (asset, width, height) for og:image / twitter:image.
OG_IMAGE = {out: HEROES[out][0][:3] for _c, _s, out, _t, _d in SOURCES
            if out in HEROES}

# -- paste-artifact typos, per SITE-NOTES section 2 ---------------------------
TYPOS = {
    "ofour own": "of our own",
    "ceriﬁed": "certified",
    "edcuate": "educate",
    "coversations": "conversations",
    "conciousness": "consciousness",
    "Welcomes It’s Newest": "Welcomes Its Newest",
    "opportunity announce": "opportunity to announce",
}

# -- Janis's personal contact details, removed 2026-09-19 at her request -----
# These posts are archived newsletters and the copy is otherwise carried
# verbatim, but her direct line and named address are the same PII that came
# off the live pages, and leaving them in a 2024 post would have put them
# straight back on the site. Her name, byline and authorship are untouched --
# only the routes that reach her personally are redirected to the org address.
PII = {
    "janis@celebratemayaproject.org": "celebratingmaya@gmail.com",
    ", or call us at: (501) 772-2930": "",
}

DATE_RE = re.compile(r"^[A-Z][a-z]+ \d{1,2}, \d{4}$")
TIME_RE = re.compile(r"^\d{1,2}:\d{2} ?[ap]m$", re.I)
MAIL_RE = re.compile(r"\b([\w.+-]+@[\w-]+\.[\w.]+)\b")
WWW_RE = re.compile(r"\b(www\.[\w.-]+\.[a-z]{2,})\b")


MONTHS = ("January February March April May June July August September "
          "October November December").split()


def datestamp(src):
    """'2022-06-25-a-message...md' -> 'June 25, 2022'. From the post's own URL."""
    y, m, d = src[:10].split("-")
    return "%s %d, %s" % (MONTHS[int(m) - 1], int(d), y)


def esc(s):
    return _html.escape(s, quote=False)


def linkify(s):
    """mailto: and www. only. No other markup is added to the client's words."""
    s = MAIL_RE.sub(r'<a href="mailto:\1">\1</a>', s)
    s = WWW_RE.sub(r'<a href="https://\1" rel="noopener">\1</a>', s)
    return s


def parse(path, report):
    """Return (title, byline_bits, [(kind, payload), ...]) from a crawled post."""
    raw = open(path, encoding="utf-8").read()
    for bad, good in TYPOS.items():
        if bad in raw:
            raw = raw.replace(bad, good)
            report.append("%s: '%s' -> '%s'" % (os.path.basename(path), bad, good))
    for personal, public in PII.items():
        if personal in raw:
            raw = raw.replace(personal, public)
            report.append("%s: PII removed -- '%s' -> '%s'"
                          % (os.path.basename(path), personal, public or "(dropped)"))

    # everything after the IMAGES marker is crawler bookkeeping, not content
    raw = raw.split("<!-- IMAGES -->")[0]
    lines = [l.rstrip() for l in raw.splitlines()]
    lines = [l for l in lines if not l.startswith("<!--")]

    title, byline, blocks, i = None, [], [], 0

    # title: the first heading of any level
    while i < len(lines):
        l = lines[i].strip()
        i += 1
        if l.startswith("#"):
            title = l.lstrip("#").strip()
            break

    # byline: the short bullet run WordPress emits under the title
    meta, j = [], i
    while j < len(lines):
        l = lines[j].strip()
        if not l:
            j += 1
            continue
        if l.startswith("- ") and len(l) < 44 and len(meta) < 3:
            meta.append(l[2:].strip())
            j += 1
            continue
        break
    if any(DATE_RE.match(m) or TIME_RE.match(m) for m in meta):
        byline = [m for m in meta if not TIME_RE.match(m)]   # the clock time is noise
        i = j

    # body
    bullets = []

    def flush():
        if bullets:
            blocks.append(("ul", list(bullets)))
            bullets.clear()

    while i < len(lines):
        l = lines[i].strip()
        i += 1
        if not l:
            continue
        if l.startswith("###"):
            flush()
            blocks.append(("h3", l.lstrip("#").strip()))
        elif l.startswith("##"):
            flush()
            blocks.append(("h2", l.lstrip("#").strip()))
        elif l.startswith("- "):
            bullets.append(l[2:].strip())
        else:
            flush()
            blocks.append(("p", l))
    flush()

    # strip the trailing related-posts widget: headings with nothing under them
    while blocks and blocks[-1][0] in ("h2", "h3"):
        blocks.pop()

    # Several authors used H3 as the first subheading with no H2 above it, which
    # reads as an H1 -> H3 skip to a screen reader. The post title is the page's
    # H1, so when a body has no H2 at all, its H3s are promoted. Relative depth
    # is preserved; a body that already mixes the two is left alone.
    if not any(k == "h2" for k, _ in blocks):
        blocks = [("h2", v) if k == "h3" else (k, v) for k, v in blocks]

    return title, byline, blocks


def render(blocks):
    out = []
    for kind, payload in blocks:
        if kind == "ul":
            items = "".join("<li>%s</li>" % linkify(esc(x)) for x in payload)
            out.append("<ul>%s</ul>" % items)
        else:
            out.append("<%s>%s</%s>" % (kind, linkify(esc(payload)), kind))
    return "\n    ".join(out)


def hero(out, caption):
    """The post's own hero image(s), above the article.

    Not lazy-loaded: this is the first thing under the H1 and so is the page's
    likely LCP element -- deferring it would be a pessimisation, not a saving.
    Every img carries width/height so the browser reserves the box before the
    bytes land and the text below never jumps.
    """
    imgs = HEROES.get(out)
    if not imgs:
        return ""
    tags = "".join(
        '<img src="assets/%s" width="%d" height="%d" decoding="async" alt="%s"'
        ' style="border-radius:12px;width:100%%">' % (a, w, h, _html.escape(alt))
        for a, w, h, alt in imgs)
    if len(imgs) > 1:
        tags = ('<div style="display:grid;grid-template-columns:1fr 1fr;'
                'gap:16px">%s</div>' % tags)
    cap = "<figcaption>%s</figcaption>" % esc(caption) if caption else ""
    return ('<figure class="figure rv" style="margin:0 0 34px">%s%s</figure>'
            % (tags, cap))


def more_news(current):
    """Three other posts, newest first, skipping the one being read."""
    rows = [(c, o) for c, _s, o, _t, _d in SOURCES if o != current][:3]
    cards = "".join(
        '<article class="card rv"><div class="card-body"><h3>%s</h3>'
        '<p class="more"><a class="btn btn-ghost" href="%s">Read this post</a></p>'
        "</div></article>" % (c, o) for c, o in rows)
    return """
<section class="band band-2">
  <div class="wrap">
    <h2 style="font-size:clamp(24px,3.2vw,32px)">More from the Project</h2>
    <div class="cards">%s</div>
    <p class="mt-l"><a class="btn btn-ghost" href="news.html">All news</a></p>
  </div>
</section>""" % cards


def build():
    report, written, copy_chars = [], 0, 0
    heroed, no_hero = 0, []
    for card, src, out, page_title, desc in SOURCES:
        title, byline, blocks = parse(os.path.join(CRAWL, src), report)
        if not byline:
            # No WordPress byline on this one. Fall back to the publication date
            # carried in the post's own URL -- taken, not guessed.
            byline = [datestamp(src)]
        meta = " &middot; ".join(esc(b) for b in byline) if byline else ""
        credit = '<p class="credit">%s</p>' % meta if meta else ""

        # A body paragraph that is really this post's photo caption moves under
        # the photo it describes. Only ever moved, never reworded, and only for
        # the exact line named in CAPTION_LINES.
        caption = None
        want = CAPTION_LINES.get(out)
        if want:
            keep = [b for b in blocks if not (b[0] == "p" and b[1].strip() == want)]
            if len(keep) != len(blocks):
                caption, blocks = want, keep
                report.append("%s: photo caption moved from body to <figcaption> "
                              "(%r)" % (out, want[:48] + "…"))

        chars = sum(len(b[1]) if isinstance(b[1], str) else sum(map(len, b[1]))
                    for b in blocks)
        copy_chars += chars
        art = hero(out, caption)
        if art:
            heroed += len(HEROES[out])
        else:
            no_hero.append(out)
        body = """
<section class="page-head">
  <div class="wrap narrow">
    <p class="eyebrow"><a class="lnk" href="news.html">News</a></p>
    <h1>%s</h1>
    %s
  </div>
</section>
<section class="band-sm">
  <div class="wrap narrow prose rv">
    %s%s
    <p class="mt-l"><a class="btn btn-ghost" href="news.html">&larr; Back to news</a></p>
  </div>
</section>
%s
""" % (esc(title or page_title), credit, art, render(blocks), more_news(out))

        # The social card is this post's own hero, at its own real size, rather
        # than the shared dubois-og.jpg every page carried before. A post with
        # no hero keeps the shared card -- all ten have one today.
        og = OG_IMAGE.get(out)
        kw = dict(zip(("og_image", "og_w", "og_h"), og)) if og else {}
        html = layout(out, "%s | Celebrate! Maya Project" % page_title, desc,
                      body, **kw)
        p = os.path.join(SITE, out)
        open(p, "w", encoding="utf-8").write(html)
        written += os.path.getsize(p)
        print("  %-28s %6.1f KB  %5d chars of copy"
              % (out, os.path.getsize(p) / 1024, chars))

    print("\n  %d post pages   %.0f KB   %d characters of the client's own words"
          % (len(SOURCES), written / 1024, copy_chars))
    print("  %d of %d posts carry their own hero image (%d images total)"
          % (len(SOURCES) - len(no_hero), len(SOURCES), heroed))
    print("  %d of %d posts carry their own og:image; %d still share dubois-og.jpg"
          % (len(OG_IMAGE), len(SOURCES), len(SOURCES) - len(OG_IMAGE)))
    if no_hero:
        # Loud on purpose: a post with no image should be a visible gap in the
        # build log, not something you notice six months later on the live site.
        print("  NO IMAGE: " + ", ".join(no_hero))
    if report:
        print("\n  typo corrections applied (SITE-NOTES section 2):")
        for r in report:
            print("    " + r)
    else:
        print("\n  no typo corrections fired")


if __name__ == "__main__":
    build()
