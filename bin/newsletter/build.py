#!/usr/bin/env python3
"""Render The Bottleneck into the Auctus marketing site.

The site (C:\\Users\\lionelke\\Downloads\\Auctus Website New) is deliberately a
no-build-step static site: hand-written HTML, deployed to Vercel, no toolchain.
This generator lives HERE, in JARVIS, and writes finished HTML over there — so the
site stays buildless and shipping a weekly issue stays one command instead of
three files hand-edited every Tuesday.

    python bin/newsletter/build.py            # render, using today's date
    python bin/newsletter/build.py --date 2026-09-08
    python bin/newsletter/build.py --check    # render to a temp dir and diff only

An issue is PUBLISHED when its send date is on or before the run date. Published
issues are indexed, listed as links, and carried in the sitemap and JSON-LD.
Future issues render too — with `noindex` and a preview banner — so Kenneth can
read the whole run locally before any of it is public. They are listed on the hub
as plain scheduled rows, not links.

Nothing here deploys. It writes files; `git push` from the site repo is a separate,
deliberate act.
"""

import argparse
import datetime as dt
import json
import pathlib
import re
import sys

import figures

# The booking link + CTA copy + analytics tag live in ONE place (bin/auctus/booking.py).
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "auctus"))
import booking  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
BODIES = HERE / "bodies"
SITE = pathlib.Path(r"C:\Users\lionelke\Downloads\Auctus Website New")
OUT = SITE / "newsletter"

BASE = "https://auctussystemsops.com"

# The publication name carries its vertical. "The Bottleneck" is the format;
# "Real Estate" is this edition of it, which is what makes a second edition
# possible later without renaming this one. Everything that prints the name
# reads it from here.
NL = chr(10)
PUBLICATION = "The Bottleneck: Real Estate"
SERIES = "The Bottleneck"

# Hero photography. Sourced from Wikimedia Commons with the licence recorded
# per file in newsletter/img/manifest.json -- the images are cited to the same
# standard as the numbers. bin/newsletter/images.py refreshes them.
IMG = "img"
# Booking link: see bin/auctus/booking.py (free 20-min call, ratified 2026-10-07).

# ---------------------------------------------------------------------------
# The run. `date` is the Tuesday it sends; it must BE a Tuesday (asserted below).
# `title` is the plain-text name; `h1` may carry <br> and <em> for the page head.
# `card` is the hub blurb. `blurb` is the meta/OG description (plain text, ~155ch).
# ---------------------------------------------------------------------------
def load_images():
    """slug -> {file, caption, licence, artist, page}, from the manifest written
    by images.py. Missing manifest is not fatal: the pages render without heroes
    rather than failing the whole build over artwork."""
    f = OUT / IMG / "manifest.json"
    if not f.exists():
        print("build: no image manifest -- rendering without hero photography")
        return {}
    return {e["slug"]: e for e in json.loads(f.read_text(encoding="utf-8"))}


ISSUES = [
    dict(
        n=1, slug="the-46-percent", date="2026-09-01", read=7,
        title="The 46%",
        h1="82% of agents use AI.<br>46% say it <em>changed nothing.</em>",
        standfirst="Adoption is effectively finished and half the users report no impact at all. The reason is visible in what the industry actually bought it for — and one industry over, the same eighteen months produced the opposite result.",
        blurb="82% of real estate agents use AI. 46% report no noticeable impact. The split tracks what the AI was pointed at, not which model was used.",
        card="Adoption in real estate is effectively finished and half the users report no impact at all. The reason is visible in what the industry actually bought it for, and one industry over, the same eighteen months produced the opposite result.",
    ),
    dict(
        n=2, slug="the-179", date="2026-09-08", read=6,
        title="The 179",
        h1="179 tasks.<br>59 after somebody <em>says yes.</em>",
        standfirst="NAR publishes a numbered list of every task an agent may perform in a transaction. The numbering says something the total doesn't — and the count per file doesn't fall when sides per agent do.",
        blurb="NAR's own list runs to 179 numbered tasks. Items 121 to 179 — fifty-nine of them — happen after the contract is already signed.",
        card="NAR publishes a numbered list of every task an agent may perform in a residential transaction. Items 121 to 179, fifty-nine of them, happen after somebody already said yes. The typical Realtor closed nine sides last year, down from ten. Sides fall; the list doesn't.",
    ),
    dict(
        n=3, slug="the-filing-clock", date="2026-09-15", read=7,
        title="The Filing Clock",
        h1="June 30 in Hoboken.<br>April 1 in <em>New Brunswick.</em>",
        standfirst="More than a hundred New Jersey municipalities run their own rent-control ordinance, and the resale certificate changes at every town line. The work with a date and a penalty attached is the work worth systematising — and nobody sells software for it.",
        blurb="Rent-control registration is June 30 in Hoboken, April 1 in New Brunswick, and different again in a hundred other New Jersey municipalities.",
        card="Hoboken's rent-control registration deadline is June 30. New Brunswick's is April 1. More than a hundred New Jersey municipalities run their own ordinance, and the resale certificate changes at every town line. The work with a date and a penalty attached is the work worth systematising, and nobody sells software for it.",
    ),
    dict(
        n=4, slug="the-fare-act-year", date="2026-09-22", read=6,
        title="The FARE Act Year",
        h1="Everyone predicted a wreck.<br>Leases went <em>up 22%.</em>",
        standfirst="A law nobody in the industry could stop turned into an advantage for whoever rebuilt their process fastest. Fifteen months of market data, and what it says about the next rule.",
        blurb="The FARE Act was supposed to wreck the NYC rental market. Renters saved $5,454 up front, rents moved about 1.1%, and signed leases rose 22% year over year.",
        card="Everyone predicted the law would wreck the New York rental market. Fifteen months of data say otherwise: rents up about 1.1%, renters saving $5,454 up front, and signed leases up 22% year-over-year in November. Nobody votes on the rule. Everybody votes on how fast their process changes.",
    ),
    dict(
        n=5, slug="shadow-ai", date="2026-09-29", read=7,
        title="Shadow AI",
        h1="40% bought it.<br>90% are <em>using it.</em>",
        standfirst="MIT measured a fifty-point gap between what leadership thinks is deployed and what is actually running. In a Fair-Housing-exposed business, that gap is the risk — and a ban is not what closes it.",
        blurb="MIT found only 40% of companies had bought an AI subscription while staff at more than 90% were using personal tools for work anyway.",
        card="MIT found only 40% of companies had bought an AI subscription while staff at more than 90% were using personal tools for work anyway. In a Fair-Housing-exposed business that gap is the actual risk, and banning it is not what closes it.",
    ),
    dict(
        n=6, slug="nineteen-days", date="2026-10-06", read=7,
        title="Nineteen Days",
        h1="It took effect March 1st.<br>It was gone by <em>March 19th.</em>",
        standfirst="A federal reporting rule landed on residential closings, was vacated nationwide eighteen days later, and is now on appeal. What it demands, where it actually stands, and why the shops preparing during the pause are the only ones who won't scramble.",
        blurb="FinCEN's residential reporting rule took effect March 1 2026 and was vacated nationwide on March 19. It is on appeal, and the deadline attached to it is 30 days.",
        card="A federal reporting rule for residential closings took effect on March 1st and was vacated nationwide on the 19th. It's now before the Fifth Circuit. If it returns, the filing window is thirty days, which is not enough time to invent a way to collect beneficial-ownership data you have never asked anyone for.",
    ),
    dict(
        n=7, slug="the-275-million", date="2026-10-13", read=6,
        title="The $275 Million",
        h1="&ldquo;We always call&rdquo;<br>is <em>not a control.</em>",
        standfirst="The FBI logged $275.1 million in real estate fraud last year and $3.04 billion in business email compromise. The advice that used to work — spot the red flags — stopped working, and what replaced it is duller than anyone wants it to be.",
        blurb="FBI IC3 2025: real estate fraud, 12,368 complaints and $275.1M. Business email compromise, $3.04B. 86% of it moved by wire or ACH.",
        card="The FBI logged 12,368 real estate fraud complaints and $275.1 million in losses last year. Business email compromise came second across all internet crime at $3.04 billion, 86% of it moving by wire. The old advice was to spot the red flags. That advice is dead, and what replaces it is a step most shops have never written down.",
    ),
    dict(
        n=8, slug="the-12-percent", date="2026-10-20", read=6,
        title="The 12%",
        h1="One file in eight settles late.<br>Appraisals explain <em>six of a hundred.</em>",
        standfirst="NAR asks the same question every month, measures exactly one cause, and that cause accounts for six percent of the delays. The unexplained ninety-four percent is a handoff inside your own shop that nobody owns.",
        blurb="12% of contracts settle late. NAR's one published cause explains 6% of those delays — read the denominator — and nothing accounts for the rest.",
        card="NAR asks the same question every month and gets the same answer: around 12% of contracts settle late. It measures exactly one cause, and read carefully, that cause explains six delays in every hundred. Nothing accounts for the other ninety-four. That isn't the market, it's a handoff nobody owns.",
    ),
    dict(
        n=9, slug="the-71-percent", date="2026-10-27", read=6,
        title="The 71%",
        h1="Your agents already ran<br>the comparison. <em>Yours lost.</em>",
        standfirst="71% of agents use their own AI tools over the ones their brokerage provides — and report roughly double the rate of significant gains doing it. That is not an adoption problem, and treating it as one is why the second rollout goes worse than the first.",
        blurb="Inman surveyed 435 agents: 71% prefer their own AI tools to the brokerage's, and report significant gains at 33% against 17%.",
        card="Inman surveyed 435 agents in April. 71% use their own AI tools more than the ones their brokerage provides, and report significant gains at 33% against 17% for brokerage tools. That's not an adoption problem, and treating it as one is why the second rollout goes worse than the first.",
    ),
    dict(
        n=10, slug="the-5-percent", date="2026-11-03", read=7,
        title="The 5%",
        h1="95% of AI projects returned nothing.<br>The other 5% did <em>three things.</em>",
        standfirst="The famous number travelled as proof that AI is oversold. The useful half of the finding is what the survivors had in common — and not one of the three is a technology decision.",
        blurb="MIT found 95% of enterprise AI pilots produced no measurable return. The surviving 5% shared three traits, none of them technological.",
        card="The famous MIT number travelled as proof that AI is oversold. The useful half is what the surviving 5% had in common: they bought rather than built, attacked back-office friction rather than customer-facing flash, and measured whether a workflow actually changed. None of those is a technology decision.",
    ),
    dict(
        n=11, slug="the-10936", date="2026-11-10", read=6,
        title="The $10,936",
        h1="$10,936 to make a loan.<br>$973 left <em>at the end.</em>",
        standfirst="MBA's latest numbers put the cost of producing a mortgage at eleven times the profit on it. Two-thirds of that cost is people, the published data stops before it reaches the post-application desk, and the shops that control it run roughly $2,500 a loan cheaper.",
        blurb="Lenders spent $10,936 to produce each loan in Q2 2026 and kept $973. Two-thirds of the cost is people, and nobody publishes where those hours go.",
        card="MBA's Q2 2026 report: lenders spent $10,936 to produce each loan they closed and kept $973. The denominator is closed loans, so the files that died are in the cost. Personnel is about two-thirds of it, and nobody publishes how the post-application hours split. You can count them yourself in an afternoon.",
    ),
    # Issue 12: staged 2026-10-08 (staging/12-the-43149.json, every figure re-derived from HMDA loan-level files);
    # it missed its Tuesday. Shipped 2026-11-21 on Kenneth's "ship tuesday's issue that haven't been shipped".
    dict(
        n=12, slug="the-43149", date="2026-11-17", read=6,
        title="The 43,149",
        h1="43,149 New Jersey files.<br>Nobody <em>said no.</em>",
        standfirst="A quarter of New Jersey's first-mortgage applications last year ended with the borrower withdrawing or the file closed for missing paperwork. Not denied. Federal data counts every one, the cost per loan hides them, and in the same state one lender in five loses a sixth of its files this way while another fifth loses a third.",
        blurb="HMDA 2025: 43,149 New Jersey first-mortgage applications, 26.5%, were withdrawn or closed incomplete. None were denied. The cost per loan hides them.",
        card="Federal HMDA data for 2025: of 162,839 first-lien purchase and refinance applications on New Jersey homes, 43,149 ended with the borrower withdrawing or the file closed for incompleteness. Nobody turned them down. For every 100 loans that closed, 44 files died this way. The lowest fifth of lenders lost 16.5% or less; the highest fifth, 31.7% or more.",
    ),
    # Issue 13: staged 2026-10-08 (staging/13-the-59-percent.json; both PDFs read by TORQUE). Queued 2026-11-21 on
    # Kenneth's "issue 13"; JARVIS-Newsletter-Ship publishes it Tue 11-24. "new survey" -> "September survey" (10 weeks on).
    dict(
        n=13, slug="the-59-percent", date="2026-11-24", read=6,
        title="The 59%",
        h1="59% of title firms saw a fake seller.<br>Two years earlier, <em>28%.</em>",
        standfirst="ALTA's September survey says more than half of title firms had a seller impersonation attempt in 2025. New Jersey has the second-most FBI-reported cases in the State's own count, and requires no license of a settlement agent. The red flags need no search to spot. Twice as many firms say they catch it later.",
        blurb="ALTA 2026: 59% of title firms saw a seller impersonation attempt in 2025, up from 28%. NJ has about 135 FBI-reported cases since 2020.",
        card="ALTA's September study: 59% of title firms reported at least one seller impersonation attempt in 2025, against 28% two years earlier. New Jersey's State Commission of Investigation counts about 135 FBI-reported cases here since 2020; only Florida has more. The two most common red flags need no title search to spot, yet twice as many firms say they catch it at curative as at intake.",
    ),
]

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def d(iso):
    return dt.date.fromisoformat(iso)


def long_date(iso):
    x = d(iso)
    return f"{x.day} {MONTHS[x.month - 1]} {x.year}"


def short_date(iso):
    x = d(iso)
    return f"{x.day} {MONTHS[x.month - 1][:3]} {x.year}"


def nav(current_is_hub, campaign):
    # One primary nav across the site (masterpiece pass 2026-10-18), same links and
    # order as the homepage. The markup keeps the classes article.css already
    # styles, so a build against an older checkout still renders cleanly. Course
    # appears only when the site being built actually has /course, so a build from
    # a checkout without it never ships a link that 404s.
    hub = ' aria-current="page"' if current_is_hub else ""
    course = '      <a href="/course/">Course</a>' + NL if has_course() else ""
    return f"""<nav class="top" aria-label="Primary">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Auctus Systems and Ops, home"><img class="brand-logo" src="/logo.svg" width="339" height="154" decoding="async" alt="Auctus Systems &amp; Ops"></a>
    <div class="navlinks">
      <a href="/#services">What I do</a>
      <a href="/#how">How it works</a>
{course}      <a href="/newsletter/"{hub}>Newsletter</a>
    </div>
    <a href="{booking.book(campaign, content="nav")}" target="_blank" rel="noopener noreferrer" class="cta">Book a call</a>
  </div>
</nav>"""


def has_course():
    return (SITE / "course" / "index.html").exists()


def footer():
    course = '      <a href="/course/">Course</a>' + NL if has_course() else ""
    return f"""<footer>
  <div class="wrap">
    <img class="brand-logo brand-logo-foot" src="/logo.svg" width="339" height="154" loading="lazy" decoding="async" alt="Auctus Systems &amp; Ops">
    <div class="fnav">
      <a href="/#services">What I do</a>
      <a href="/#how">How it works</a>
{course}      <a href="/newsletter/">Newsletter</a>
      <a href="/insights/">Insights</a>
      <a href="/#contact">Contact</a>
      <a href="/portal">Client login</a>
    </div>
    <div class="copy">&copy; 2026 Auctus Systems &amp; Ops &middot; <a href="mailto:lionelke@shu.edu">lionelke@shu.edu</a></div>
  </div>
</footer>"""

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..500,50;1,9..144,400..500,50&family=Instrument+Sans:ital,wght@0,400;0,500;1,400&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/article.css">"""

ICON = """<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230d0d0b'/%3E%3Cg fill='%2316b36a'%3E%3Crect x='17' y='38' width='8' height='12' rx='2'/%3E%3Crect x='28' y='28' width='8' height='22' rx='2'/%3E%3Crect x='39' y='16' width='8' height='34' rx='2'/%3E%3C/g%3E%3C/svg%3E" />"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


IMAGES = {}   # slug -> manifest entry; filled in main()


def social_image(slug):
    """(url, extra meta) for the share card. The issue's own photograph when it
    has one, the house card when it doesn't."""
    e = IMAGES.get(slug)
    if not e:
        return (f"{BASE}/og-image.png",
                '<meta property="og:image:width" content="1200" />' + NL +
                '<meta property="og:image:height" content="630" />',
                "Auctus Systems &amp; Ops")
    return (f"{BASE}/newsletter/{IMG}/{e['file']}", "", esc(e["caption"]))


def hero(slug, eager=False):
    """The photograph at the top of a page. Credit rides with the image, in the
    figure, not in a footnote nobody reads -- same rule as the figures: whoever
    published it gets named where the thing appears."""
    e = IMAGES.get(slug)
    if not e:
        return ""
    credit = f'{esc(e["artist"])}, {esc(e["licence"])}'
    return f"""<figure class="hero">
  <img src="/newsletter/{IMG}/{e['file']}" alt="{esc(e['caption'])}"
       loading="{'eager' if eager else 'lazy'}" decoding="async" />
  <figcaption><a href="{e['page']}" rel="noopener noreferrer" target="_blank">{credit}</a></figcaption>
</figure>"""


def image_credits():
    """One block on the hub listing every photograph and its licence."""
    if not IMAGES:
        return ""
    rows = NL.join(
        f'    <li>{esc(e["caption"])} Source: '
        f'<a href="{e["page"]}" rel="noopener noreferrer" target="_blank">{esc(e["commons"].replace("File:", ""))}</a>, '
        f'{esc(e["artist"])}, {esc(e["licence"])}.</li>'
        for e in IMAGES.values())
    return f"""  <div class="sources idx-credits">
    <h2>Photography</h2>
    <p>Every photograph here is a real place in the territory this newsletter covers, sourced from Wikimedia Commons and credited to whoever took it. Same standard as the numbers: if it cannot be checked, it does not run.</p>
    <ol>
{rows}
    </ol>
  </div>
"""


def render_issue(iss, published, prev_iss, next_pub):
    url = f"{BASE}/newsletter/{iss['slug']}"
    robots = "index, follow" if published else "noindex, nofollow"
    body = (BODIES / f"{iss['n']:02d}-{iss['slug']}.html").read_text(encoding="utf-8").strip()
    # {{fig:name}} markers expand to inline-SVG data figures (see figures.py).
    # An unknown name raises here rather than rendering a hole in the page.
    body = re.sub(r'\{\{fig:([a-z0-9-]+)\}\}', lambda m: figures.render(m.group(1)), body)

    banner = ""
    if iss.get("hold"):
        banner = f"""
<div class="callout">
  <span class="label">On hold &mdash; failed source audit</span>
  <p>This issue does <strong>not</strong> publish on its date. It failed the source audit of 2026-08-27 and is blocked in the build until it is rewritten.</p>
  <p><strong>Reason:</strong> {esc(iss['hold'])}</p>
</div>
"""
    elif not published:
        banner = f"""
<div class="callout">
  <span class="label">Not published yet</span>
  <p>This issue is scheduled for <strong>Tuesday {long_date(iss['date'])}</strong>. You are reading a preview — it is not linked from the hub and it is marked <code>noindex</code> until its date.</p>
</div>
"""

    ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": iss["title"],
        "description": iss["blurb"],
        "datePublished": f"{iss['date']}T07:00:00-04:00",
        "author": {"@type": "Person", "name": "Kenneth Lionel", "url": f"{BASE}/#kenneth"},
        "publisher": {"@type": "Organization", "name": "Auctus Systems & Ops", "url": f"{BASE}/"},
        "image": social_image(iss["slug"])[0],
        "mainEntityOfPage": url,
        "isPartOf": {"@type": "CreativeWorkSeries", "name": PUBLICATION, "url": f"{BASE}/newsletter"},
        "isAccessibleForFree": True,
    }

    # Foot navigation between issues — only ever points at published issues, so a
    # reader can't walk forward into an unpublished one from a live page.
    links = []
    if prev_iss:
        links.append(f'<a class="cta ghost" href="/newsletter/{prev_iss["slug"]}">&larr; Issue {prev_iss["n"]:02d}: {esc(prev_iss["title"])}</a>')
    links.append('<a class="cta ghost" href="/newsletter/">All issues</a>')
    if next_pub:
        links.append(f'<a class="cta ghost" href="/newsletter/{next_pub["slug"]}">Issue {next_pub["n"]:02d}: {esc(next_pub["title"])} &rarr;</a>')
    issue_nav = "\n      ".join(links)

    og_url, og_dims, og_alt = social_image(iss["slug"])

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(iss['title'])} — {PUBLICATION}, Issue {iss['n']:02d}</title>
<meta name="description" content="{esc(iss['blurb'])}" />
<link rel="canonical" href="{url}" />
<meta name="robots" content="{robots}" />
<meta name="theme-color" content="#0d0d0b" />
<meta name="color-scheme" content="dark" />
<meta name="author" content="Kenneth Lionel" />

{ICON}

<meta property="og:type" content="article" />
<meta property="og:site_name" content="Auctus Systems &amp; Ops" />
<meta property="og:title" content="{esc(iss['title'])}" />
<meta property="og:description" content="{esc(iss['blurb'])}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{og_url}" />
{og_dims}
<meta property="og:image:alt" content="{og_alt}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{esc(iss['title'])}" />
<meta name="twitter:description" content="{esc(iss['blurb'])}" />
<meta name="twitter:image" content="{og_url}" />

{FONTS}

<script type="application/ld+json">
{json.dumps(ld, indent=2)}
</script>
{booking.ANALYTICS}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

{nav(False, 'nl-' + iss['slug'])}

<main id="main">
<header class="art-head">
  <div class="wrap">
    <div class="meta">
      <span class="eyebrow">{PUBLICATION} &middot; Issue {iss['n']:02d}</span>
      <span class="label">{long_date(iss['date'])}</span>
      <span class="label">{iss['read']} min read</span>
    </div>
    <h1>{iss['h1']}</h1>
    <p class="standfirst">{iss['standfirst']}</p>
  </div>
</header>

{hero(iss['slug'], eager=True)}

<div class="wrap">
<article class="body">
{banner}
{body}

</article>
</div>

<section class="art-cta">
  <div class="wrap">
    <h2>Or have it <em>measured.</em></h2>
    <p>The issues give you the thinking. A free 20-minute call tells you whether your operation has something worth fixing. If it does, the diagnostic measures it: one week, scoped and priced on the call, credited against the build if you go forward. If it doesn't, I'll say so on the call.</p>
    <div class="actions">
      <a href="{booking.book('nl-' + iss['slug'], content="end")}" target="_blank" rel="noopener noreferrer" class="cta">{booking.CTA_BODY}</a>
      {issue_nav}
    </div>
  </div>
</section>

</main>

{footer()}

</body>
</html>
"""


def render_hub(pub, sched, preview_links=False):
    parts = []
    for iss in reversed(pub):  # newest first
        parts.append(f"""    <a class="idx-item" href="/newsletter/{iss['slug']}">
      <span class="when"><span class="num">Issue {iss['n']:02d}</span>{short_date(iss['date'])}</span>
      <span>
        <h2>{iss['h1'].replace('<br>', ' ').replace('<em>', '').replace('</em>', '')}</h2>
        <p>{iss['card']}</p>
      </span>
    </a>""")
    for iss in sched:
        # --preview-links makes unpublished rows clickable for local reading. The
        # pages stay noindex either way; this only affects the hub, and the next
        # ship-tuesday run re-renders without it, so a stray preview hub self-heals.
        tag = "a" if preview_links else "div"
        href = f' href="/newsletter/{iss["slug"]}"' if preview_links else ""
        note = " &middot; preview" if preview_links else ""
        if iss.get("hold"):
            note = " &middot; ON HOLD" + (" &middot; preview" if preview_links else "")
        parts.append(f"""    <{tag} class="sched-item"{href}>
      <span class="when"><span class="num">Issue {iss['n']:02d} &middot; scheduled{note}</span>{short_date(iss['date'])}</span>
      <span>
        <h3>{esc(iss['title'])}</h3>
        <p>{iss['card']}</p>
      </span>
    </{tag}>""")
    listing = "\n\n".join(parts)
    if preview_links:
        listing = ("    <!-- LOCAL PREVIEW BUILD - scheduled issues are linked. "
                   "Do not commit this hub. -->\n" + listing)

    latest = pub[-1] if pub else None
    read_current = (f'<a class="cta ghost" href="/newsletter/{latest["slug"]}">Read the current issue</a>'
                    if latest else "")

    og_url, og_dims, og_alt = social_image("bottleneck")

    ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": PUBLICATION,
        "description": "A newsletter from Auctus Systems & Ops. One idea an issue, every Tuesday, argued from published research.",
        "url": f"{BASE}/newsletter",
        "publisher": {"@type": "Organization", "name": "Auctus Systems & Ops", "url": f"{BASE}/"},
        "hasPart": [
            {"@type": "Article", "headline": i["title"],
             "url": f"{BASE}/newsletter/{i['slug']}",
             "datePublished": f"{i['date']}T07:00:00-04:00"}
            for i in reversed(pub)
        ],
    }

    desc = "One idea an issue, every Tuesday. Where operators lose time and money, proved with published research, and how to check it in your own shop this week."

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{PUBLICATION} — a newsletter from Auctus Systems &amp; Ops</title>
<meta name="description" content="{desc}" />
<link rel="canonical" href="{BASE}/newsletter" />
<meta name="robots" content="index, follow" />
<meta name="theme-color" content="#0d0d0b" />
<meta name="color-scheme" content="dark" />
<meta name="author" content="Kenneth Lionel" />

{ICON}

<meta property="og:type" content="website" />
<meta property="og:site_name" content="Auctus Systems &amp; Ops" />
<meta property="og:title" content="{PUBLICATION} — a newsletter from Auctus Systems &amp; Ops" />
<meta property="og:description" content="One idea an issue, every Tuesday. Where operators lose time and money, proved with published research." />
<meta property="og:url" content="{BASE}/newsletter" />
<meta property="og:image" content="{og_url}" />
{og_dims}
<meta property="og:image:alt" content="{og_alt}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{PUBLICATION} — a newsletter from Auctus Systems &amp; Ops" />
<meta name="twitter:description" content="One idea an issue, every Tuesday. Where operators lose time and money, proved with published research." />
<meta name="twitter:image" content="{BASE}/og-image.png" />

{FONTS}

<script type="application/ld+json">
{json.dumps(ld, indent=2)}
</script>
{booking.ANALYTICS}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

{nav(True, 'nl-hub')}

<main id="main">
<header class="idx-head">
  <div class="wrap">
    <span class="eyebrow">Newsletter</span>
    <h1>The <em>Bottleneck:</em><br>Real Estate.</h1>
    <p>One idea an issue, every Tuesday at 7am. Each one names a place operators lose time or money, proves it with published research, and gives you a way to check it in your own shop that week, without hiring anyone.</p>
  </div>
</header>

{hero("bottleneck", eager=True)}

<div class="wrap">

  <div class="sub-box">
    <h2>Every number in it is <em>checkable.</em></h2>
    <p>I have no client case studies to show you, so I don't use any. Every figure in every issue is third-party published research with a named source, a date, and a sample size where one exists. You can verify the whole argument in ten minutes, which is rather the point.</p>
    <p>Nothing is gated, and there's no drip sequence. One email on Tuesday, and every issue is published here in full whether you subscribe or not.</p>
    <div class="actions">
      <a class="cta" href="mailto:lionelke@shu.edu?subject=Subscribe%20%E2%80%94%20The%20Bottleneck&amp;body=Add%20me%20to%20The%20Bottleneck.%0A%0AName%3A%0ACompany%3A%0AWhat%20you%20run%3A%0A%0A(Optional%2C%20but%20it%20shapes%20what%20I%20write%3A%20the%20one%20recurring%20task%20that%20most%20often%20costs%20you%20a%20day.)">Subscribe &rarr;</a>
      {read_current}
    </div>
    <p class="fineprint">Opens your mail client. I add you by hand. Your address never goes to a list broker or anyone else. Reply "stop" to any issue and you're off it the same day.</p>
  </div>

  <div class="idx-list">
{listing}
  </div>

{image_credits()}

</div>

<section class="art-cta">
  <div class="wrap">
    <h2>Or skip the reading and have it <em>measured.</em></h2>
    <p>The issues give you the thinking. A free 20-minute call tells you whether your operation has something worth fixing. If it does, the diagnostic measures it: one week, scoped and priced on the call, credited against the build if you go forward. If it doesn't, I'll say so on the call.</p>
    <div class="actions">
      <a href="{booking.book('nl-hub', content="end")}" target="_blank" rel="noopener noreferrer" class="cta">{booking.CTA_BODY}</a>
      <a href="/insights/" class="cta ghost">Longer writing</a>
    </div>
  </div>
</section>

</main>

{footer()}

</body>
</html>
"""


def update_sitemap(pub):
    """Rewrite only the newsletter block of sitemap.xml, in place.

    The sitemap also carries the homepage, /insights and its articles; those are
    hand-maintained and must survive untouched, so this rewrites between markers
    rather than regenerating the file.
    """
    path = SITE / "sitemap.xml"
    xml = path.read_text(encoding="utf-8")
    entries = [f"""  <url>
    <loc>{BASE}/newsletter</loc>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>"""]
    for i in reversed(pub):
        entries.append(f"""  <url>
    <loc>{BASE}/newsletter/{i['slug']}</loc>
    <lastmod>{i['date']}</lastmod>
    <changefreq>yearly</changefreq>
    <priority>0.6</priority>
  </url>""")
    block = "  <!-- newsletter:start -->\n" + "\n".join(entries) + "\n  <!-- newsletter:end -->"

    if "<!-- newsletter:start -->" in xml:
        xml = re.sub(r"  <!-- newsletter:start -->.*?  <!-- newsletter:end -->",
                     block.replace("\\", "\\\\"), xml, flags=re.S)
    else:
        # Strip any hand-written newsletter urls, then insert before </urlset>.
        xml = re.sub(r"\s*<url>\s*<loc>[^<]*/newsletter[^<]*</loc>.*?</url>", "", xml, flags=re.S)
        xml = xml.replace("</urlset>", block + "\n</urlset>")
    path.write_text(xml, encoding="utf-8", newline="\n")
    return len(pub) + 1


def main():
    global SITE, OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=dt.date.today().isoformat(),
                    help="treat this as today (YYYY-MM-DD)")
    ap.add_argument("--all-published", action="store_true",
                    help="render every issue as published — LOCAL PREVIEW ONLY, never commit the result")
    ap.add_argument("--preview-links", action="store_true",
                    help="make scheduled issues clickable on the hub, for reading the run locally")
    ap.add_argument("--site", default=str(SITE),
                    help="site checkout to write into (default: the main checkout ship-tuesday uses)")
    args = ap.parse_args()
    SITE = pathlib.Path(args.site)
    OUT = SITE / "newsletter"
    today = d(args.date)

    for i in ISSUES:
        if d(i["date"]).weekday() != 1:
            sys.exit(f"Issue {i['n']:02d} ({i['date']}) is a "
                     f"{['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][d(i['date']).weekday()]}. "
                     f"The Bottleneck ships Tuesdays.")
        f = BODIES / f"{i['n']:02d}-{i['slug']}.html"
        if not f.exists():
            sys.exit(f"missing body: {f}")

    if not SITE.exists():
        sys.exit(f"site repo not found: {SITE}")

    IMAGES.update(load_images())
    OUT.mkdir(parents=True, exist_ok=True)

    held = [i for i in ISSUES if i.get("hold")]
    # A held issue NEVER publishes, whatever its date says and whatever flags are
    # passed. Source audit failures are the one thing that must not be overridable
    # from a scheduled job - see areas/auctus/newsletter/FACT-CHECK.md.
    pub = [i for i in ISSUES
           if not i.get("hold") and (args.all_published or d(i["date"]) <= today)]
    sched = [i for i in ISSUES if i not in pub]

    for idx, iss in enumerate(ISSUES):
        published = iss in pub
        prev_iss = ISSUES[idx - 1] if idx > 0 and ISSUES[idx - 1] in pub else None
        nxt = ISSUES[idx + 1] if idx + 1 < len(ISSUES) else None
        next_pub = nxt if (nxt and nxt in pub) else None
        (OUT / f"{iss['slug']}.html").write_text(
            render_issue(iss, published, prev_iss, next_pub), encoding="utf-8", newline="\n")

    (OUT / "index.html").write_text(render_hub(pub, sched, args.preview_links),
                                    encoding="utf-8", newline="\n")
    n = update_sitemap(pub)

    print(f"rendered {len(ISSUES)} issues -> {OUT}")
    if held:
        print(f"  ON HOLD:   {len(held)}  " + ", ".join(f"{i['n']:02d}" for i in held)
              + "   (blocked from publishing regardless of date)")
        for i in held:
            print(f"    {i['n']:02d} {i['title']}: {i['hold'][:90]}")
    print(f"  published: {len(pub)}  " + (", ".join(f"{i['n']:02d}" for i in pub) or "none"))
    print(f"  scheduled: {len(sched)}  " + (", ".join(f"{i['n']:02d}@{i['date']}" for i in sched) or "none"))
    print(f"  sitemap:   {n} newsletter urls")
    upcoming = [i for i in sched if not i.get("hold")]
    if upcoming:
        nxt = upcoming[0]
        print(f"\nnext up: Issue {nxt['n']:02d} \u2014 {nxt['title']} \u2014 {long_date(nxt['date'])}")
    if args.all_published:
        print("\n!! --all-published: every issue rendered as live. Do NOT commit this output.")
    if args.preview_links:
        print("\n!! --preview-links: scheduled issues are linked on the hub. Local reading only;")
        print("   re-run without the flag (ship-tuesday.ps1 always does) before committing.")


if __name__ == "__main__":
    main()
