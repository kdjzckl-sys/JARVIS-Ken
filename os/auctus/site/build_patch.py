"""Build the 2026-11-13 site patch: AI-consultancy framing + the revenue-leak & time-savings calculator.

  py -3.14 os/auctus/site/build_patch.py [path/to/site/index.html]

Reads the live site's index.html (read-only; default: the site repo), applies exact replacements (each must match the
expected number of times or the build stops), inserts os/auctus/site/calculator/section.html before #services, and writes:
  os/auctus/site/index.proposed.html
  os/auctus/site/2026-11-13-ai-consultancy-calculator.patch   (git apply-able in the site repo)
TORQUE never writes the site repo: ANVIL applies the patch, verifies and pushes.
Positioning source: os/auctus/positioning/2026-11-13-ai-consultancy.md.
"""
import difflib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("C:/Users/lionelke/Downloads/Auctus Website New/index.html")
SECTION = (HERE / "calculator" / "section.html").read_text(encoding="utf-8")

FAQ_Q = "What does an AI consultancy actually do here?"
FAQ_A = ("It finds where AI saves your team hours or recovers revenue, then builds it into the tools you already use and "
         "measures the result. You get working systems, not a strategy deck. The free call tells you whether there is "
         "something worth building.")

R = [  # (old, new, expected count)
    ("<title>Growth operator for owner-run businesses | Auctus Systems &amp; Ops</title>",
     "<title>AI consultancy for owner-run businesses | Auctus Systems &amp; Ops</title>", 1),
    ('<meta name="description" content="AI workflows and proprietary software that cut cost and time and grow the top line. '
     'Tri-State first, nationwide. Book a free 20-minute call." />',
     '<meta name="description" content="Auctus is an AI consultancy for owner-run businesses. We find where AI saves hours and '
     'recovers lost revenue, then build it into your tools. Book a free 20-minute call." />', 1),
    ('content="Growth operator for owner-run businesses | Auctus Systems &amp; Ops"',
     'content="AI consultancy for owner-run businesses | Auctus Systems &amp; Ops"', 2),
    ('content="Take back the hours. Grow the top line. A free 20-minute call, weekday afternoons or Saturdays."',
     'content="An AI consultancy for owner-run businesses. Take back the hours and grow the top line. A free 20-minute call, '
     'weekday afternoons or Saturdays."', 2),
    ("  Positioning: growth operator, any industry, US-wide, Tri-State primary.",
     "  Positioning: AI consultancy (2026-11-13; was growth operator), any industry, US-wide, Tri-State primary.\n"
     "  2026-11-13: #calculator (revenue leak + time savings) added; source JARVIS os/auctus/site/calculator/.", 1),
    ('"name": "Growth operator for owner-run businesses",', '"name": "AI consultancy for owner-run businesses",', 1),
    ('"description": "Auctus is a growth operator for owner-run businesses in any industry. It installs AI workflows, automations '
     'and proprietary software to cut cost and time and to grow the top line.',
     '"description": "Auctus is an AI consultancy for owner-run businesses in any industry. It finds where AI saves time and '
     'recovers revenue, then installs AI workflows, automations and proprietary software inside the tools the team already '
     'uses, measured against a number the owner already tracks.', 1),
    ('      "mainEntity": [\n',
     '      "mainEntity": [\n        { "@type": "Question", "name": ' + json.dumps(FAQ_Q) +
     ', "acceptedAnswer": { "@type": "Answer", "text": ' + json.dumps(FAQ_A) + ' } },\n', 1),
    ('<p class="kicker">AI that does the work &middot; Tri-State first, nationwide</p>',
     '<p class="kicker">AI consultancy &middot; Tri-State first, nationwide</p>', 1),
    ('<p class="sub" data-drift="-32">I put AI to work on the jobs that eat your week, like answering new leads and building '
     'the Monday report. Each install is tied to a number you already track, so you can see whether it worked.</p>',
     '<p class="sub" data-drift="-32">Auctus is an AI consultancy for owner-run businesses. I find the jobs that eat your week, '
     'like answering new leads and building the Monday report, put AI to work on them inside your own tools, and tie each one '
     'to a number you already track.</p>', 1),
    ('<a href="#newsletter" class="cta ghost">Read The Bottleneck</a>',
     '<a href="#calculator" class="cta ghost">Run your numbers</a>', 1),
    ("<div><strong>Fri &amp; Sat</strong>Call days</div>", "<div><strong>Weekdays &amp; Sat</strong>Call days</div>", 1),
    ("<h3>An operator, not a vendor.</h3>", "<h3>A consultancy that builds, not a deck.</h3>", 1),
    ("<p>A vendor ships a tool and leaves. An operator starts from one number, such as hours per week or revenue per lead, "
     "then installs what moves it and measures that same number again after it ships.</p>",
     "<p>Most AI consultants hand you a strategy deck and leave. I start from one number, such as hours per week or revenue "
     "per lead, then build what moves it into the tools you already use and measure that same number again after it ships.</p>", 1),
    ('<h2 id="who-h" class="serif">One operator, start to finish.</h2>',
     '<h2 id="who-h" class="serif">One consultant, start to finish.</h2>', 1),
    ('<p class="tagline">Growth operator. Tri-State first, nationwide remote.</p>',
     '<p class="tagline">AI consultancy. Tri-State first, nationwide remote.</p>', 1),
    ('      <a href="#services">What we install</a>\n',
     '      <a href="#calculator">Calculator</a>\n      <a href="#services">What we install</a>\n', 1),
    ('      <a href="/#services">What we install</a>\n',
     '      <a href="/#calculator">Calculator</a>\n      <a href="/#services">What we install</a>\n', 1),
    ('      <details>\n        <summary>Is the call actually free?</summary>',
     '      <details>\n        <summary>' + FAQ_Q + '</summary>\n        <p>' + FAQ_A + '</p>\n      </details>\n'
     '      <details>\n        <summary>Is the call actually free?</summary>', 1),
    ('<section class="band" id="services" aria-labelledby="what-h">',
     SECTION.rstrip() + '\n\n<section class="band" id="services" aria-labelledby="what-h">', 1),
]


def main():
    base = SITE.read_text(encoding="utf-8")
    nl = "\r\n" if "\r\n" in base else "\n"
    text = base.replace("\r\n", "\n")
    bad = []
    for old, new, want in R:
        got = text.count(old)
        if got != want:
            bad.append(f"expected {want}, found {got}: {old[:90]!r}")
            continue
        text = text.replace(old, new)
    if bad:
        print("STOP: the live page changed; nothing written.")
        for b in bad:
            print("  ", b)
        sys.exit(1)
    # JSON-LD must still parse
    ld = re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', text, re.S)
    graph = json.loads(ld.group(1))["@graph"]
    faq = next(g for g in graph if g.get("@type") == "FAQPage")
    assert faq["mainEntity"][0]["name"] == FAQ_Q
    left = [w for w in ("Growth operator", "growth operator for", "Fri &amp; Sat") if w in text]
    out = text.replace("\n", nl)
    (HERE / "index.proposed.html").write_text(out, encoding="utf-8", newline="")
    diff = difflib.unified_diff(base.replace("\r\n", "\n").splitlines(True), text.splitlines(True),
                                fromfile="a/index.html", tofile="b/index.html", n=3)
    (HERE / "2026-11-13-ai-consultancy-calculator.patch").write_text("".join(diff), encoding="utf-8", newline="\n")
    print(f"ok: {len(R)} edits, JSON-LD parses ({len(faq['mainEntity'])} FAQ entries), leftover old phrases: {left or 'none'}")
    print(f"wrote {HERE / 'index.proposed.html'} and the .patch (line endings: {'CRLF' if nl == chr(13) + chr(10) else 'LF'})")


if __name__ == "__main__":
    main()
