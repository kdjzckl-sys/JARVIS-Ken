#!/usr/bin/env python3
"""
Pass 5 — batch phone_verified patch for auctus deals.json
Re-applies all passes 1-4 verifications + new pass 5 web-lookup confirmations.
Run once, then delete.
"""
import json, sys, os

DEALS_PATH = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'areas', 'auctus', 'lambo', 'deals.json')

# ── SET phone_verified=true, phone already correct ──────────────────────────
VERIFY_ONLY = {
    "the-modlin-group",            # "Direct dial 212-586-3821"
    "salmon-real-estate",          # "direct 917-417-9450 (office 718-273-1200)"
    "exit-realty-urban-living",    # "owner cell 201-954-0292 (verified)"
    "realty-executives-elite-homes", # "Direct 862-228-0554; office 973-846-0065"
    "leslie-j-garfield-co",        # "Direct 212-574-6980; main 212-371-8200"
    "bertelsen-realty-management-co", # "cell 201-772-4505=direct"
    "power-realty-group",          # "Direct mobile 201-546-0040; office 201-489-3020"
    "nicholas-real-estate-agency", # "owner direct 973-725-3778"
    "accord-real-estate-group",    # "Owner Jeff Grandis; direct 917-804-3198"
    "spiralny",                    # "Founder/CEO Marcel Bellucci; direct 917-532-6019"
    "ams-mortgage-services-inc",   # "direct 973-344-9090"
    "kza-realty-group-inc",        # "cell 347-386-9452=direct"
    "kza-realty-group",            # same number, gate deduplicates
    "mns-real-estate",             # "Direct 212-475-9000; HQ main 718-222-0211"
    "christina-gibbons-group",     # "Direct 917-837-8853"
    "resources-real-estate-llc",   # "direct 732-212-0450"
    "olshan-realty",               # "Mobile 917-287-0458"
    "home-sweet-home-properties-inc", # "direct 914-350-2168 (main 914-777-5900)"
    "corcoran-legends-realty",     # "Lerner direct 914-438-7556"
    "lattimer-realty",             # "cell 973-768-2942=direct"
    "pollock-properties-group",    # "Vanessa Pollock direct 973-544-8484"
    "bmg-abstracting-llc",         # "DOBI direct 973-214-6781"
    "sloane-square-nyc",           # "Direct 212-327-3068"
    "century-21-venture-real-estate", # "Direct 201-376-7700; office 201-460-8000"
    "ny-empire-real-estate",       # "Owner Alla Yakubov; direct 718-864-5552"
    "exit-on-the-hudson-realty-annette-cell", # "Direct cell for Annette 201-424-1182"
    "tverdov-housing",             # web: 732-344-0701 confirmed direct (loopnet + tvdhousing)
    "elysian-realty",              # web: 201-420-6636 on Zillow/Homes&Land agent profiles
}

# ── UPDATE phone + set phone_verified=true ───────────────────────────────────
PHONE_AND_VERIFY = {
    "mirador-real-estate":          "347-657-3416",  # mobile in notes, office was (212) 248-3333
    "coleman-real-estate":          "917-494-7209",  # mobile in notes, office was 212-677-4040
    "bohemia-realty-group":         "917-496-5154",  # mobile in notes, office was (212) 663-6215
    "level-group":                  "917-604-6034",  # mobile in notes, office was 212-994-9965
    "exr":                          "603-787-5205",  # mobile in notes, office was 212-991-8983
    "union-title-company-llc":      "856-812-3942",  # cell in notes, office was 856-514-2263
    "defelice-realty-group-llc":    "732-400-4821",  # cell in notes, office was (732) 920-0900
    "trompeter-real-estate-serhant":"917-355-1329",  # "Mark direct cell 917-355-1329"
    "exit-elite-realty-group":      "973-715-4254",  # cell in notes, office was 973-268-4000
    "century-21-viewpoint-realty":  "201-888-6632",  # "Cell direct 201-888-6632"
    "vri-homes-bayonne-office":     "800-531-2885",  # "Larry direct 800-531-2885"
    "hauss-dwell-real-estate":      "551-372-0078",  # web (Yelp): Julio Gallardo direct; main was 201-877-5815
    "hudson-digs-realty-llc":       "201-749-2056",  # web: Michael Dibi direct; company was 703-217-1659
    "mid-realty-inc":               "201-602-7222",  # web (ZoomInfo): Jarlynn Hyde direct; office was 201-991-5719
}

# ── SET phone_verified=false (confirmed main/office lines) ───────────────────
KILL = {
    "costanza-realtors-inc",        # notes: "Main 201-339-1300"
    "rho-residential",              # notes: "office line"
    "exit-on-the-hudson-realty",    # office main 201-437-0411; direct is on separate annette-cell entry
}

with open(DEALS_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

updated = 0
phone_replaced = 0
killed = 0

for deal in data['deals']:
    did = deal['id']
    ch = deal.setdefault('channels', {})

    if did in VERIFY_ONLY:
        ch['phone_verified'] = True
        updated += 1
    elif did in PHONE_AND_VERIFY:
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
