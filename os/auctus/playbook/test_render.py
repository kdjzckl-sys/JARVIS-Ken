"""Matcher and assembler checks for render.py. py -3 -I os/auctus/playbook/test_render.py"""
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
    ({"primary": "Material Supply Co bmw:2026-11-12-njny-10mm-hudson wholesale distribution", "secondary": "Owner"}, "professional-services-distribution"),
    # a contact's job title must never make a company a title company
    ({"primary": "Some Co bmw:master", "secondary": "Chief Title Officer"}, None),
    # "Ariana" or "material" must not read as an RIA
    ({"primary": "Ariana Materials LLC", "secondary": ""}, None),
    ({"primary": "Brooklyn Realty bmw:master", "secondary": "Principal Broker"}, "real-estate"),
]

bad = 0
for lead, want in CASES:
    got = R.match_sector(lead)
    got = got["slug"] if got else None
    if got != want:
        bad += 1
        print("FAIL", lead["primary"][:50], "| want", want, "got", got)

# assembly: every marker filled for every edition, generic leaves none behind, sources carried through
for s in [None] + R.sectors():
    md = R.assemble(s)
    if "<!-- sector:" in md:
        bad += 1
        print("FAIL markers left in", s and s["slug"])
    if s and not all(s["parts"].get(k) for k in R.MARKERS):
        bad += 1
        print("FAIL empty part in", s["slug"], [k for k in R.MARKERS if not s["parts"].get(k)])
    if "Legal disclaimer" not in md:
        bad += 1
        print("FAIL legal disclaimer missing", s and s["slug"])
    if "Dropped-claims" in md:
        bad += 1
        print("FAIL internal note leaked", s and s["slug"])
print(f"render tests: {'ok' if not bad else str(bad) + ' failed'} ({len(CASES)} match cases, {len(R.sectors()) + 1} editions)")
sys.exit(1 if bad else 0)
