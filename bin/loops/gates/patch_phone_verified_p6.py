#!/usr/bin/env python3
"""
Pass 6 — batch phone_verified patch for auctus deals.json
Applies notes-confirmed + web-lookup verifications from pass 6 (2026-06-29).
Run once, then delete.
"""
import json, sys, os

DEALS_PATH = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'areas', 'auctus', 'lambo', 'deals.json')

# ── UPDATE phone + set phone_verified=true ───────────────────────────────────
PHONE_AND_VERIFY = {
    # NJ DOBI registry confirms 732-299-2787 as Perveev's direct (updated 09/10/2025)
    # src: nj.gov/dobi + titlesearchnj.com/contact-us/. Was: 732-431-1223 (general line).
    "independence-search-abstract-co-inc":  "732-299-2787",
    # Jill Biggs direct cell — confirmed on coldwellbankerhomes.com agent page
    # + thejillbiggsgroup.com/team/jill-biggs. Was: 201-798-3300 (CB office main).
    "coldwell-banker-realty-hoboken":       "973-495-6038",
    # Ashley Ramos NJ direct — NMLS #2268251, confirmed on qmgllc.com/loan_officer/ashley-ramos/
    # 862 is NJ overlay (Essex/Morris/Bergen/Passaic). Was: 914-368-7122 (branch main, NY).
    "quintessential-mortgage-group-llc":    "862-213-5084",
    # Robert Agel direct mobile per coastaltitleagency.com; 732-431-1099 was stale/alt.
    # Actual main is 732-308-1660; Agel's cell 908-216-7885 per company site.
    "coastal-title-agency-inc":             "908-216-7885",
}

# ── SET phone_verified=true, phone already correct ──────────────────────────
VERIFY_ONLY = {
    # "Direct email listed for Steve; Yellow Pages + chamber confirm phone"
    # Small PM firm (Hoboken), Yellow Pages + Chamber of Commerce confirm 201-356-7320
    "mile-square-property-management-llc",
    # "ZoomInfo lists Fantin as Mgr | phone_source: company website + ZoomInfo"
    # ZoomInfo-sourced direct for the named property manager
    "urban-property-managers-llc",
    # "ZoomInfo confirms Thomas Visaggio as Principal | phone_source: company website + ZoomInfo"
    "viza-property-management",
    # Entry title = "Two Rivers Title (Cohen direct)"; notes = "Founder direct via main line"
    # 855-751-7100 is explicitly the founder's direct route
    "two-rivers-title-cohen-direct",
    # "BBB lists Michael Bellino as President since 2008 | phone_source: company website + BBB"
    # Small Hoboken PM firm; Bellino-owned; company number = DM reach
    "hudson-property-management-llc",
}

# ── PHONE CORRECTION only (no verify — still a main/extension line) ──────────
PHONE_CORRECT_ONLY = {
    # Web research found (732) 499-0030 ext 272 is the correct published number
    # for Walter Smolenski at Hallmark Realtors; (732) 574-9400 may be stale/secondary.
    # ext 272 = main-line extension, NOT a personal cell → NOT phone_verified.
    "hallmark-realtors":  "732-499-0030",
}

# ── SET phone_verified=false (confirmed company main lines, not DM direct) ───
KILL = {
    # (201) 288-0010 confirmed company main for 59-person title firm; no direct DID/cell found
    "action-title-research-llc",
    # (212) 582-2009 confirmed main for 140-person NYC brokerage; no direct found
    "bond-new-york",
    # (201) 217-6626 confirmed on tollbrothers.com/contact as division office line; no named VP
    "toll-brothers-city-living-nj",
}


with open(DEALS_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

updated = 0
phone_replaced = 0
corrected_only = 0
killed = 0

for deal in data['deals']:
    did = deal['id']
    ch = deal.setdefault('channels', {})

    if did in PHONE_AND_VERIFY:
        ch['phone'] = PHONE_AND_VERIFY[did]
        ch['phone_verified'] = True
        updated += 1
        phone_replaced += 1
    elif did in VERIFY_ONLY:
        ch['phone_verified'] = True
        updated += 1
    elif did in PHONE_CORRECT_ONLY:
        ch['phone'] = PHONE_CORRECT_ONLY[did]
        # do NOT set phone_verified
        corrected_only += 1
    elif did in KILL:
        ch['phone_verified'] = False
        killed += 1

print(f"phone_verified=true: {updated} leads ({phone_replaced} with phone replaced)")
print(f"phone corrected (no verify): {corrected_only} leads")
print(f"phone_verified=false (killed): {killed} leads")

with open(DEALS_PATH, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write('\n')

print(f"Written: {DEALS_PATH}")
