"""booking -- the ONE place the Auctus booking link lives.

Every page builder (bin/newsletter/build.py, the closing-leak calculator, the
site patch in os/auctus/inbound/site-patch/) asks this module for the link, so
when the free-call Calendly event exists, the swap is one line: BOOK_BASE.

Ratified 2026-10-07: the free 20-min call is the front door; the $2,500
Diagnostic is sold on it (os/auctus/2026-10-07-free-call-and-reminders.md).

Every link carries UTM so a booking can be traced to the page and the spot on
the page it came from (os/auctus/inbound/ reads utm_campaign as the asset id).
"""
from urllib.parse import urlencode

# 2026-10-23: strategy-call was DELETED in Calendly (public API: event_type_deleted).
# The live event is "Free 20-minute call" (uuid d7ee681c-bb0b-4829-a3ef-667642cf9a4d).
BOOK_BASE = "https://calendly.com/kenneth-lionel73/free-20-minute-call"

CTA_NAV = "Free 20-min call &rarr;"
CTA_BODY = "Book a free 20-minute call &rarr;"

# Vercel Web Analytics: cookieless, no consent banner needed. Only reports once
# Web Analytics is switched on for the project in the Vercel dashboard.
ANALYTICS = '<script defer src="/_vercel/insights/script.js"></script>'


def book(campaign: str, medium: str = "cta", content: str | None = None) -> str:
    q = {"utm_source": "site", "utm_medium": medium, "utm_campaign": campaign}
    if content:
        q["utm_content"] = content
    return f"{BOOK_BASE}?{urlencode(q)}".replace("&", "&amp;")


SITE = "https://auctussystemsops.com"


def post_links(asset_id: str, issue_slug: str | None = None,
               source: str = "linkedin-personal", medium: str = "post") -> dict:
    """Plain-text links for a social post's first comment (NOT HTML-escaped).

    utm_campaign is the asset id, so os/auctus/inbound/inbound.py can join a
    visit or a booking back to the exact post. Same tail on both links.
    """
    tail = urlencode({"utm_source": source, "utm_medium": medium, "utm_campaign": asset_id})
    out = {"utm": tail, "book": f"{BOOK_BASE}?{tail}"}
    if issue_slug:
        out["issue"] = f"{SITE}/newsletter/{issue_slug}?{tail}"
    return out


if __name__ == "__main__":
    print(book("site-home", content="hero"))
