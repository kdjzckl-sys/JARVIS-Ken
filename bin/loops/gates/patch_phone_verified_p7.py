#!/usr/bin/env python3
"""
Pass 7 — batch phone_verified patch for auctus deals.json
Web lookups on 6 next-tier leads (2026-06-29).
Run once, then delete.
"""
import json, sys, os

DEALS_PATH = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'areas', 'auctus', 'lambo', 'deals.json')

# ── UPDATE phone + set phone_verified=true ───────────────────────────────────
PHONE_AND_VERIFY = {
    # Sanjeev Aneja direct per ontrackrealty.com/agent/7cb3643e... agent profile.
    # Was: (732) 549-9000 (office main). Direct: 732-261-7650 labeled personal contact.
    "on-track-realty": "732-261-7650",
    # James M. Di Piazza direct per bondstreetloans.com/james-m-di-piazza ("Call James Now").
    # Was: (201) 740-6363 (provenance unknown). CEO profile page lists 201-523-0026 as his line.
    "bond-street-mortgage-llc": "201-523-0026",
}

# ── SET phone_verified=false (confirmed company main lines, not DM direct) ───
KILL = {
    # (732) 741-8600 confirmed office main via brokers3.com/contact; no direct found for Judy Martinelly.
    "brokers-3-realtors-inc",
    # (201) 868-6300 confirmed main business line via realestatenj.com + Yelp; no cell found.
    "cervelli-real-estate-property-management",
}

# ── BLOCKED-PENDING (not actioned this pass) ─────────────────────────────────
# value-companies-inc: stored 973-779-9100 ≠ company main 973-473-2800 but no web source
#   confirms it as Andy Abramson's direct either. Paywalled on ZoomInfo. Leave unverified.
# bms-apartment-management: 908-876-8350 confirmed main; Jeanne Bermudez direct on
#   ZoomInfo/ContactOut (paywalled). Leave unverified.


with open(DEALS_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

updated = 0
phone_replaced = 0
killed = 0

for deal in data['deals']:
    did = deal['id']
    ch = deal.setdefault('channels', {})

    if did in PHONE_AND_VERIFY:
        ch['phone'] = PHONE_AND_VERIFY[did]
        ch['phone_verified'] = True
        updated += 1
        phone_replaced += 1
    elif did in KILL:
        ch['phone_verified'] = False
        killed += 1

print(f"phone_verified=true: {updated} leads ({phone_replaced} with phone replaced)")
print(f"phone_verified=false (killed): {killed} leads")

with open(DEALS_PATH, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write('\n')

print(f"Written: {DEALS_PATH}")
