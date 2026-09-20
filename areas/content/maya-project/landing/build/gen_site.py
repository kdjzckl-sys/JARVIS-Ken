#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate the Celebrate! Maya Project site.

One shared layout, one stylesheet, one script. Every page's copy is the
organisation's own, taken from build/crawl/*.md, which was captured verbatim
rather than summarised -- see build/crawl.py for why.

Where the source copy has gone stale or contradicts itself, this generator does
NOT invent a correction. It either drops the stale clause (a deadline that has
passed), or carries the text with its real date attached (a letter written in
2022 reads as a letter written in 2022). Every such decision is listed in
SITE-NOTES.md so the client can rule on it.
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", "site"))
os.makedirs(SITE, exist_ok=True)

# ══════════════════════════════════════════════════════════════════════════════
# CONFIG — the only lines anyone should need to edit
# ══════════════════════════════════════════════════════════════════════════════
BASE       = "https://celebratemayaproject.org"
# Where site/assets/ ends up once this is deployed. og:image and
# twitter:image must be absolute, so they are the only place in the build
# that needs to know. If the images go into the WordPress media library
# instead of being served at the domain root (HANDOFF.md section 3), this
# is the one line to change, and it moves all 21 pages at once.
ASSET_BASE = f"{BASE}/assets"
EVENTBRITE = "https://www.eventbrite.com/e/1999852412400"
# The org's own live hosted PayPal button, verified. Off the site between
# 2026-09-19 and 2026-09-20; now the second donate button on every give card,
# under Givebutter. Two live destinations means two things that can rot --
# check both before a campaign push, not just the primary.
PAYPAL     = "https://www.paypal.com/donate/?hosted_button_id=L29J89SCVKQ5E"
GOFUNDME   = ("https://www.gofundme.com/f/help-build-the-dr-maya-angelou-home/donate"
              "?utm_source=customer&utm_medium=copy_link_all&utm_campaign=p_cp+share-sheet")
CASHAPP    = "https://cash.app/$CelebrateMaya"
# Supplied 2026-09-19. THE donate destination -- every give button on every
# page is a plain link to this one URL. The amount picker that used to build
# ?amount= deeplinks was removed the same day, so this string is no longer
# concatenated with anything: if it is ever wrong, it is wrong in exactly one
# place, and the button is a dead link rather than a broken URL.
GIVEBUTTER = "https://givebutter.com/support-celebrate-maya-project-24liw0"

# This build is a preview sitting beside the organisation's live WordPress
# site. PREVIEW_RIBBON puts a small fixed pill on every page saying so, with a
# link back to celebratemayaproject.org, so nobody who is handed the Vercel URL
# mistakes it for the live site. Flip this to False the day it becomes the
# live site -- one line, all 21 pages.
PREVIEW_RIBBON = True
LIVE_SITE      = "https://celebratemayaproject.org/"

EMAIL   = "celebratingmaya@gmail.com"
# 2026-09-19: Janis F. Kearney's direct line ((501) 772-2930) and her named
# address (janis@celebratemayaproject.org) were pulled from every page at her
# request. Every contact route now lands on EMAIL or the PO Box. Do not
# reintroduce them -- posts.py carries a PII scrub (its PII dict) that strips
# both out of the archived post copy as well, so putting them back here would
# only restore them on half the site.
# RESOLVED 2026-09-20: Kenneth confirmed 241792. The live capital-campaign page was
# the single outlier at 241972 -- a digit transposition -- and was corrected on the live
# site the same day (page 989468, in both _elementor_data and post_content). Every other
# live surface already said 241792. This is a cheque address: do not "tidy" these digits.
ADDRESS = "PO Box 241792, Little Rock, AR 72223"
EIN     = "35&#8209;2547694"

SOCIAL = [
    ("Facebook",  "https://www.facebook.com/celebratemaya/",
     "M22 12a10 10 0 10-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.4v7A10 10 0 0022 12z"),
    ("Instagram", "https://www.instagram.com/celebratemayaproject/",
     "M12 2.2c3.2 0 3.6 0 4.9.1 1.2.1 1.8.2 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1 .4 2.2.1 1.3.1 1.7.1 4.9s0 3.6-.1 4.9c-.1 1.2-.2 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1 .4-2.2.4-1.3.1-1.7.1-4.9.1s-3.6 0-4.9-.1c-1.2-.1-1.8-.2-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.9c.1-1.2.2-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1-.4 2.2-.4C8.4 2.2 8.8 2.2 12 2.2zm0 1.8c-3.1 0-3.5 0-4.7.1-1.1.1-1.7.2-2.1.4-.5.2-.9.4-1.2.8-.4.3-.6.7-.8 1.2-.2.4-.3 1-.4 2.1C2.8 8.5 2.8 8.9 2.8 12s0 3.5.1 4.7c.1 1.1.2 1.7.4 2.1.2.5.4.9.8 1.2.3.4.7.6 1.2.8.4.2 1 .3 2.1.4 1.2.1 1.6.1 4.7.1s3.5 0 4.7-.1c1.1-.1 1.7-.2 2.1-.4.5-.2.9-.4 1.2-.8.4-.3.6-.7.8-1.2.2-.4.3-1 .4-2.1.1-1.2.1-1.6.1-4.7s0-3.5-.1-4.7c-.1-1.1-.2-1.7-.4-2.1-.2-.5-.4-.9-.8-1.2-.3-.4-.7-.6-1.2-.8-.4-.2-1-.3-2.1-.4-1.2-.1-1.6-.1-4.7-.1zm0 3.1a5 5 0 110 10 5 5 0 010-10zm0 8.2a3.2 3.2 0 100-6.4 3.2 3.2 0 000 6.4zm6.4-8.4a1.2 1.2 0 11-2.4 0 1.2 1.2 0 012.4 0z"),
    ("X (Twitter)", "https://twitter.com/celebratemaya",
     "M17.5 3h3.2l-7 8 8.2 10h-6.4l-5-6.1L4.7 21H1.5l7.5-8.6L1.2 3h6.6l4.5 5.6L17.5 3zm-1.1 16.2h1.8L7.7 4.7H5.8l10.6 14.5z"),
    ("LinkedIn",  "https://www.linkedin.com/company/celebrate-maya",
     "M4.98 3.5a2.5 2.5 0 11-.02 5 2.5 2.5 0 01.02-5zM3 8.98h4v12H3v-12zm6.5 0h3.8v1.64h.05c.53-.95 1.83-1.96 3.77-1.96 4.03 0 4.78 2.5 4.78 5.76v6.56h-4v-5.82c0-1.39-.03-3.17-1.94-3.17-1.94 0-2.24 1.51-2.24 3.07v5.92h-4v-12z"),
]

NAV = [
    ("index.html",    "Home"),
    ("dubois.html",   "Screening"),
    ("events.html",   "Events"),
    ("about.html",    "About"),
    ("campaign.html", "Campaign"),
    ("news.html",     "News"),
    ("contact.html",  "Contact"),
]


def social_svg(path):
    return ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<path d="{path}"/></svg>')


def layout(slug, title, desc, body, og_image="dubois-og.jpg", extra_head="",
           og_w=1200, og_h=630):
    """One head, one nav, one footer, for every page.

    og_image/og_w/og_h: the social card. The eleven site pages share the
    rendered 1200x630 dubois-og.jpg; each news post passes its OWN hero instead
    (see build/posts.py), so a shared post link previews that post. The
    dimensions travel with the image because declaring 1200x630 over a 366x512
    portrait would be a plain falsehood in the markup, and some scrapers reserve
    the box from those two numbers before the bytes arrive.

    twitter:card follows from the shape. summary_large_image is a ~1.91:1
    frame and every platform centre-crops an image that is not that shape; four
    of these heroes are event flyers whose margins carry the date and the street
    address, and a 1.91:1 crop of a square flyer takes both off. So a wide image
    gets the large card and a square or upright one gets `summary`, whose
    thumbnail is 1:1 and therefore discards less. No file is cropped on disk --
    the rule from SITE-NOTES section 9 still holds.
    """
    og_card = "summary_large_image" if og_w / og_h >= 1.4 else "summary"
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == slug else ""}>{t}</a>'
        for h, t in NAV)
    social = "".join(
        f'<a href="{u}" aria-label="{n}" rel="noopener">{social_svg(p)}</a>'
        for n, u, p in SOCIAL)
    # The preview pill. It is deliberately a plain link with no script behind
    # it: a dismiss button would need state, and a preview notice that the
    # reviewer can permanently hide is a preview notice that stops working.
    ribbon = (f'<a class="preview-pill" href="{LIVE_SITE}" rel="noopener">'
              f'<span class="preview-pill-k">Preview</span>'
              f'<span class="preview-pill-t">of the redesigned site</span>'
              f'<span class="preview-pill-a">Current site &#8594;</span></a>'
              if PREVIEW_RIBBON else "")
    return f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}/{slug}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Celebrate! Maya Project">
<meta property="og:url" content="{BASE}/{slug}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{ASSET_BASE}/{og_image}">
<meta property="og:image:width" content="{og_w}">
<meta property="og:image:height" content="{og_h}">
<meta name="twitter:card" content="{og_card}">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ASSET_BASE}/{og_image}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>

<header class="nav">
  <div class="nav-in">
    <a class="nav-logo" href="index.html" aria-label="Celebrate! Maya Project home">
      <img src="assets/cmp.svg" alt="Celebrate! Maya Project" width="162" height="50">
    </a>
    <button class="nav-toggle" id="navToggle" type="button" aria-expanded="false" aria-controls="navLinks">
      <svg width="16" height="12" viewBox="0 0 16 12" aria-hidden="true" focusable="false">
        <path d="M0 1h16M0 6h16M0 11h16" stroke="currentColor" stroke-width="1.8" fill="none"/>
      </svg>Menu</button>
    <nav class="nav-links" id="navLinks" aria-label="Main">
      {nav}
      <a class="nav-cta" href="donate.html">Donate</a>
    </nav>
  </div>
</header>

<main id="main">
{body}
</main>

<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-col" style="max-width:32ch">
        <img src="assets/cmp.svg" alt="Celebrate! Maya Project" width="162" height="50" style="height:30px;width:auto;margin-bottom:14px">
        <p style="line-height:1.6">Promoting the life, contributions and history of Dr.&nbsp;Maya Angelou through work with the children and communities of Arkansas. Since 2014.</p>
        <div class="foot-social">{social}</div>
      </div>
      <nav class="foot-col" aria-label="Explore">
        <p class="h">Explore</p>
        <ul>
          <li><a href="dubois.html">Oct 9 screening</a></li>
          <li><a href="events.html">Events</a></li>
          <li><a href="news.html">News</a></li>
          <li><a href="photos.html">Photos</a></li>
        </ul>
      </nav>
      <nav class="foot-col" aria-label="About us">
        <p class="h">About us</p>
        <ul>
          <li><a href="about.html">Our story</a></li>
          <li><a href="about.html#board">Our board</a></li>
          <li><a href="partners.html">Funders &amp; supporters</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </nav>
      <nav class="foot-col" aria-label="Support">
        <p class="h">Support</p>
        <ul>
          <li><a href="donate.html">Donate</a></li>
          <li><a href="campaign.html">Capital campaign</a></li>
          <li><a href="contact.html#involved">Get involved</a></li>
          <li><a href="privacy.html">Privacy</a></li>
        </ul>
      </nav>
    </div>
    <p class="foot-legal">
      Celebrate! Maya Project is a 501(c)(3) nonprofit organization. EIN {EIN}. {ADDRESS}.<br>
      <a href="mailto:{EMAIL}">{EMAIL}</a><br>
      &copy; <span id="yr">2026</span> Celebrate! Maya Project. All rights reserved.
    </p>
  </div>
</footer>
{ribbon}
<script src="assets/site.js"></script>
</body>
</html>
"""


# ══════════════════════════════════════════════════════════════════════════════
# Shared fragments
# ══════════════════════════════════════════════════════════════════════════════

DUBOIS_FACTS = """
<section class="facts" aria-label="Screening details at a glance">
  <div class="facts-grid">
    <div class="fact"><div class="k">Date</div><div class="v">Friday, Oct 9</div><div class="n">2026</div></div>
    <div class="fact"><div class="k">Time</div><div class="v">2&ndash;5 p.m.</div><div class="n">Doors at 1:30</div></div>
    <div class="fact"><div class="k">Where</div><div class="v">Ron Robinson Theater</div><div class="n">100 River Market Ave, Little Rock</div></div>
    <div class="fact"><div class="k">Admission</div><div class="v">Free</div><div class="n">315 seats &middot; registration encouraged</div></div>
  </div>
</section>
"""


def give_card(min_amt=0, heading="Choose your gift", fine_extra=""):
    """Two destinations, ranked: Givebutter first, PayPal as the alternative.

    2026-09-19 replaced a four-tier amount picker (which deep-linked ?amount=
    into Givebutter) with a single plain Givebutter button; the amount is chosen
    on Givebutter's own page, which is the only place it could be changed after
    the click anyway. 2026-09-20 put PayPal back alongside it at Kenneth's
    request -- not as a hidden backup link this time but as a real second
    button, because a donor who already has a PayPal account and does not want
    to hand card details to a service they have never heard of will otherwise
    just leave. Givebutter stays the filled/primary button; PayPal is outlined.

    Neither URL is concatenated with anything, so a wrong one is a dead link
    rather than a malformed URL. The blurb below is the one job the picker did
    that a plain button cannot -- it is where a page-specific minimum (the $100
    reception) still has to be stated before the click.
    """
    blurb = (f"Admission to the reception begins at ${min_amt}. You choose your "
             "amount on the next screen."
             if min_amt else
             "Any amount helps. You choose your amount on the next screen.")
    return f"""
    <div class="give-card rv">
      <p class="tier-label">{heading}</p>
      <p class="give-blurb">{blurb}</p>
      <div class="give-cta">
        <a class="btn btn-give" id="giveBtn" href="{GIVEBUTTER}" rel="noopener">Donate via Givebutter</a>
        <a class="btn btn-alt" href="{PAYPAL}" rel="noopener">Donate via PayPal</a>
      </div>
      <p class="give-fine">
        Celebrate! Maya Project is a 501(c)(3) nonprofit. EIN {EIN} &mdash; your gift is
        tax&#8209;deductible to the extent allowed by law. {fine_extra}
        Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.
      </p>
    </div>"""


def signup(context="site"):
    """A link to the real sign-up form, NOT a form.

    Until 2026-09-20 this rendered a working-looking email field that POSTed to
    "celebratemayaproject.org/#newsletter" -- an anchor, not an endpoint. It sat
    on four pages (index, news, events, contact) and every address typed into it
    went nowhere, silently, with the page appearing to succeed. A form that eats
    submissions is worse than no form, because the visitor believes they
    subscribed and stops trying.

    The organisation already HAS a working newsletter capture: an Elementor Pro
    form on the live WordPress site. So this sends people there instead of
    faking a second one. If this build ever becomes the live site, replace this
    with the real Elementor form embed -- do not reinstate an input that posts
    to an anchor.

    `context` is retained for call-site compatibility; it no longer needs to
    disambiguate a field id, because there is no longer a field.
    """
    return f"""
  <div class="signup-wrap">
    <a class="btn btn-primary" href="{LIVE_SITE}contact-us/">Subscribe to updates</a>
    <p class="note">Opens our sign-up form. We hate spam, and we respect your privacy.</p>
  </div>"""
