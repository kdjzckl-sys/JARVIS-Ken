"""Matcher, assembly and layout checks for render.py. py -3 -I os/auctus/playbook/test_render.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render as R  # noqa: E402

CASES = [
    ({"primary": "Pacific Coast Escrow bmw:2026-11-16-ca-focus Independent escrow (DFPI)", "secondary": "Jane Roe · President"}, "title-escrow"),
    ({"primary": "Lighthouse Property Management bmw:2026-07-11-property-manage", "secondary": "CEO"}, "property-management"),
    ({"primary": "Capital Realty Group bmw:master", "secondary": "Sam Lee · Principal Broker"}, "real-estate"),
    ({"primary": "Acme Builders Inc bmw:2026-11-17-contractors-ca Contractor: General Building (B)", "secondary": ""}, "construction"),
    ({"primary": "Harbor Wealth Partners bmw:2026-11-16-advisers-nj-ny Investment adviser", "secondary": ""}, "wealth-advisory"),
    ({"primary": "Material Supply Co bmw:2026-11-12-njny-10mm-hudson wholesale distribution", "secondary": "Owner"}, "distribution"),
    ({"primary": "Comfort Air HVAC bmw:2026-11-17-contractors heating and cooling", "secondary": "Owner"}, "home-services"),
    ({"primary": "Smith & Jones LLP law firm", "secondary": "Managing Partner"}, "law-firms"),
    ({"primary": "Garden State CPAs accounting", "secondary": "Managing Partner"}, "accounting-firms"),
    # a contact's job title must never make a company a title company
    ({"primary": "Some Co bmw:master", "secondary": "Chief Title Officer"}, None),
    # "Ariana" or "material" must not read as an RIA
    ({"primary": "Ariana Materials LLC", "secondary": ""}, None),
    ({"primary": "Brooklyn Realty bmw:master", "secondary": "Principal Broker"}, "real-estate"),
]

bad = 0


def fail(msg):
    global bad
    bad += 1
    print("FAIL", msg)


for lead, want in CASES:
    got = R.match_sector(lead)
    got = got["slug"] if got else None
    if got != want:
        fail(f"{lead['primary'][:50]} | want {want} got {got}")

# the generalist edition: no sector inserts left, the legal disclaimer kept, the internal note never shown
core = R.assemble(None)
if "<!-- sector:" in core:
    fail("markers left in the generalist edition")
if "Legal disclaimer" not in core:
    fail("legal disclaimer missing from the generalist edition")
if "Dropped-claims" in core:
    fail("internal note leaked into the generalist edition")

# every industry edition stands alone: its own title, the four leak chapters, a scorecard, a worksheet, sources,
# known callout labels only, no tier price in writing, no frontmatter in the body
eds = R.editions()
for e in eds:
    md = R.assemble_edition(e)
    s = e["slug"]
    if not (e.get("title") or re.search(r"(?m)^# \S", md)):
        fail(f"{s}: no title (frontmatter title: or a # heading)")
    if not e.get("match"):
        fail(f"{s}: no match line (--lead can't route to it)")
    if md.lstrip().startswith("---"):
        fail(f"{s}: frontmatter in body")
    if not re.search(r"(?mi)^## .*sources", md):
        fail(f"{s}: no Sources section")
    if not re.search(r"(?m)^\|.*\|\s*Score", md):
        fail(f"{s}: no scorecard table")
    if "____" not in md:
        fail(f"{s}: no worksheet blanks")
    if re.search(r"\$\s?(2,500|7,500|15,000)\b", md):
        fail(f"{s}: a diagnostic price is written in")
    for lab in re.findall(r"(?m)^>\s*\*\*([^*]+?)\.?\*\*", md):
        if lab.strip().rstrip(".").lower() not in R.CALLOUTS:
            fail(f"{s}: unknown callout label {lab!r}")
    html = R.to_html(md, e.get("title", s), False, e)
    for part in ("coverpage", "backpage", "Draft"):
        if part not in html:
            fail(f"{s}: {part} missing from the page")

# layout pieces render
h = R.md_html("> **Quick win this week.** Do the thing.\n\n!! 61% | same day | Buildium\n\n<!-- pagebreak -->\n\n"
              "| Question | Leak | Score (0-2) |\n|---|---|---|\n| Do you? | 1 | |\n\n| Input | Yours |\n|---|---|\n| Leads | ____ |")
for part in ('class="callout c-win"', 'class="stat"', 'class="pb"', "class='score'", 'class="box"', 'class="blank"'):
    if part not in h:
        fail(f"layout: {part} not rendered")

print(f"render tests: {'ok' if not bad else str(bad) + ' failed'} ({len(CASES)} match cases, generalist + {len(eds)} industry editions)")
sys.exit(1 if bad else 0)
