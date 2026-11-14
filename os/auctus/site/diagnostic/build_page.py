"""Build the proposed /diagnostic page from the LIVE homepage's shell (head styles, promo, nav, footer, scripts)
plus os/auctus/site/diagnostic/content.html, so the page is native to the site's design system.

  py -3.14 os/auctus/site/diagnostic/build_page.py [homepage.html]

Default source: https://auctussystemsops.com/ (fetched read-only). Writes os/auctus/site/diagnostic/diagnostic.proposed.html.
TORQUE never writes the site repo: ANVIL adds it as diagnostic.html (cleanUrls serves /diagnostic), plus nav/sitemap links.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = "https://auctussystemsops.com/diagnostic"
TITLE = "The Diagnostic: what AI is worth in one workflow | Auctus Systems &amp; Ops"
DESC = ("A one-week, fixed-fee AI Diagnostic for mid-market companies. One workflow, measured from your own records, "
        "with a ranked plan and a fixed price on the first build.")

FAQ = [  # must match the visible FAQ in content.html word for word
    ("What does it cost?", "It's a fixed fee, quoted on the free call before you commit to anything, and credited in full against a build you start within 30 days. The first three clients get it at 50% off."),
    ("What if our records are messy?", "Messy is fine. Send the last 30 days of the workflow exactly as it lives today, in whatever form it exists."),
    ("Do you need access to our systems?", "View access to the system the workflow runs in, or a screen-share if you'd rather. Nothing is installed or changed during the Diagnostic."),
    ("What happens after the readout?", "You decide. If the first build is worth it, its price is already fixed in the plan and the Diagnostic fee comes off it. If not, you keep the map, the model and the plan, and can use them with anyone."),
    ("Who does the work?", "Kenneth Lionel, the founder. The person who runs the Diagnostic is the person who would build what it recommends."),
]


def fetch(src):
    if src and Path(src).exists():
        return Path(src).read_text(encoding="utf-8")
    req = urllib.request.Request("https://auctussystemsops.com/", headers={"User-Agent": "torque-site-builder/1.0"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8")


def sub1(text, pattern, repl, flags=0):
    new, n = re.subn(pattern, repl, text, count=1, flags=flags)
    if n != 1:
        raise SystemExit(f"STOP: pattern not found in the live page: {pattern[:80]}")
    return new


def main():
    home = fetch(sys.argv[1] if len(sys.argv) > 1 else None).replace("\r\n", "\n")
    a = home.index('<main id="main" tabindex="-1">')
    b = home.index("</main>")
    head, tail = home[:a], home[b:]

    head = sub1(head, r"<title>.*?</title>", f"<title>{TITLE}</title>", re.S)
    head = sub1(head, r'<meta name="description" content="[^"]*" />', f'<meta name="description" content="{DESC}" />')
    head = sub1(head, r'<link rel="canonical" href="[^"]*" />', f'<link rel="canonical" href="{URL}" />')
    head = sub1(head, r'<meta property="og:url" content="[^"]*" />', f'<meta property="og:url" content="{URL}" />')
    head = sub1(head, r'<meta property="og:title" content="[^"]*" />', f'<meta property="og:title" content="{TITLE}" />')
    head = sub1(head, r'<meta property="og:description" content="[^"]*" />', f'<meta property="og:description" content="{DESC}" />')
    head = sub1(head, r'<meta name="twitter:title" content="[^"]*" />', f'<meta name="twitter:title" content="{TITLE}" />')
    head = sub1(head, r'<meta name="twitter:description" content="[^"]*" />', f'<meta name="twitter:description" content="{DESC}" />')
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": f"{URL}#page", "url": URL, "name": "The Diagnostic",
             "isPartOf": {"@id": "https://auctussystemsops.com/#site"}, "about": {"@id": f"{URL}#service"}},
            {"@type": "Service", "@id": f"{URL}#service", "name": "The Diagnostic", "serviceType": "AI consulting assessment",
             "provider": {"@id": "https://auctussystemsops.com/#org"}, "areaServed": {"@type": "Country", "name": "United States"},
             "description": DESC},
            {"@type": "FAQPage", "@id": f"{URL}#faq",
             "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]},
        ],
    }
    head = sub1(head, r'<script type="application/ld\+json">.*?</script>',
                '<script type="application/ld+json">\n' + json.dumps(ld, indent=2) + "\n</script>", re.S)
    # in-page anchors on the homepage become links back to it; this page has none of those sections
    head = re.sub(r'href="#(?!main\b)', 'href="/#', head)
    tail = re.sub(r'href="#', 'href="/#', tail)
    # homepage-only scripts: the Calendly loader (observes #book, retags #cal-widget) and the newsletter swap (#issues).
    # This page has neither element; left in, the loader throws on load. Shared scripts (nav, reveal, promo) stay.
    for marker in ("/* Attribution: carry the visit's utm_*", "/* Newsletter: replace the static fallback"):
        i = tail.find(marker)
        j = tail.find("})();", i)
        if i < 0 or j < 0:
            raise SystemExit(f"STOP: homepage script block not found: {marker}")
        tail = tail[:i] + tail[j + len("})();"):]

    body = (HERE / "content.html").read_text(encoding="utf-8")
    page = head + '<main id="main" tabindex="-1">\n\n' + body + "\n\n" + tail
    out = HERE / "diagnostic.proposed.html"
    out.write_text(page, encoding="utf-8", newline="\n")
    # the visible FAQ must equal the JSON-LD FAQ
    vis = re.findall(r"<summary>(.*?)</summary>\s*<p>(.*?)</p>", body, re.S)
    clean = lambda s: re.sub(r"&rsquo;", "'", s)
    assert [(q, clean(t)) for q, t in vis] == FAQ, "visible FAQ and JSON-LD FAQ differ"
    print(f"wrote {out} ({len(page):,} bytes); FAQ {len(FAQ)}/{len(vis)} match; home anchors rewritten to /#")


if __name__ == "__main__":
    main()
