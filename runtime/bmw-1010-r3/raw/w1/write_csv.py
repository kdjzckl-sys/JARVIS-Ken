import csv, sys

HEADER = ["company", "industry", "hq_city", "hq_state", "revenue_band", "headcount", "decision_maker_name", "title",
          "phone", "phone_confidence", "linkedin_url", "twitter", "instagram", "referral_intro_path", "referral_mutuals",
          "email_pattern", "email_confidence", "sms_consent", "signal", "signal_source", "fit", "signal_score",
          "reachability", "notes", "signal_date"]

SRC = "C:/Users/lionelke/Downloads/JARVIS/JARVIS/wiki/raw/agents/bmw/2026-10-10-njny-vc-startups.csv"
OUT_DIR = "C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010-r3/"

with open(SRC, encoding="utf-8", newline="") as f:
    orig = {r["company"]: r for r in csv.DictReader(f)}

carry = {
    "Stira Pharmaceuticals LLC": dict(
        headcount_add="; LinkedIn company page shows 47 linked employees, size band 11-50 (viewed 2026-10-13)",
        linkedin_url="https://www.linkedin.com/in/satya-valiveti-ph-d-28b4a43/",
        reachability="3",
        fit_line="FIT: 33-head sterile-injectable CDMO buying a property to scale to 113 heads in two years - batch records, QC/analytical scheduling and client-project reporting will outgrow the team before hiring catches up.",
        new_notes="RE-CHECK 2026-10-13: LIVE - Stira's LinkedIn page posted jobs in the last 1-3 weeks (Project Manager and Analytical Method Development scientist in Fairfield NJ, Mass Spec Scientist, Associate Scientist) and exhibited at CPHI Milan 2026-10-06..08 (booth 18G59); stirapharma.com still shows 862-210-8458 and 161 Dwight Place. CEO CURRENCY: still no 2024-2026 PRIMARY source titling him CEO. Best current evidence: LinkedIn search snippets of Stira's own CPHI Americas 2026 posts (Philadelphia, June 2-4 2026) routing meeting requests to 'Satya Valiveti, Ph.D.' (post URL not captured), plus aggregators whitebridge.ai and ZoomInfo listing him as current CEO (ZoomInfo dates the CEO role to Jul 2020; it shows a masked s***@stirapharma.com that was never seen in full - not shipped). Roger B. Jones III (Valley Bank) LinkedIn post: 'Satya Valiveti, CEO of Stira Pharmaceuticals, gave our team a tour of his amazing facility' (2021-era). LINKEDIN: /in/satya-valiveti-ph-d-28b4a43 is tied to Stira only through an AGGREGATOR - whitebridge.ai page titled 'Satya Valiveti - Chief Executive Officer @ Stira Pharmaceuticals' links that exact URL; the public LinkedIn view shows only 'Satya Valiveti, Ph.D - New York City Metropolitan Area' (company hidden behind login) and it is the top LinkedIn result for 'Satya Valiveti Stira'. Not first-party; treat as probable, confirm on connect. A different Satya Valiveti (/in/satya-valiveti-bb31b8247, Chantilly VA) is NOT him. NEW CAVEAT: stirapharma.com news 2026-03-14 says Stira was certified by the Women's Business Enterprise National Council - WBENC requires 51%+ woman ownership and control, so Valiveti (referred to as 'his' facility) may not be the majority owner; a woman principal likely holds control - ask who signs. BD inbox BD@stirapharma.com appears in a LinkedIn snippet (generic, not a DM address; not shipped).",
    ),
    "Acuitive Technologies, Inc.": dict(
        linkedin_url="https://www.linkedin.com/in/dave-washburn-34752710/",
        reachability="4",
        fit_line="FIT: 10-50-head implant maker mid-commercial-launch with an open $3M round - the COO/CFO chair owns supply chain, manufacturing and finance at once, the seat that feels manual ops load first.",
        new_notes="RE-CHECK 2026-10-13: LIVE - acuitivetech.com/our-team still lists 'Dave Washburn: COO and CFO' and 'Dave Washburn: Director'; latest site news is the CITREGRAFT launch (Nov 2025); the Form D round was still open at filing (2026-09-24). LINKEDIN: search result title 'Dave Washburn - Acuitive Technologies, Inc.' (linkedin.com/in/dave-washburn-34752710) - same name form the first-party team page uses ('Dave Washburn') and the same company; the Form D name is David S. Washburn. Profile page itself returned HTTP 999 on fetch, so tie rests on the search title. Several other David Washburn profiles (Paul Weiss, Katten, Tulane, Virginia Baptist) are different people.",
    ),
    "Orbit International Corp.": dict(
        linkedin_url="https://www.linkedin.com/in/mitch-binder-774bb37/",
        reachability="4",
        fit_line="FIT: 125-head 1957-vintage defense electronics maker just recapitalized ($4.075M placement + $6M ABL) - two plants, legacy processes and no software team; an ops-AI layer is cheaper than adding back-office headcount.",
        new_notes="RE-CHECK 2026-10-13: LIVE - orbitintl.com home promotes AUSA 2026-10-12..14 (booth 2109) and the IR page carries the Q1 2026 report and 2026 proxy. LINKEDIN: search result title 'Mitch Binder - Chief Executive Officer at Orbit International ...'; public profile page title 'Mitch Binder - Orbit International Corp. | LinkedIn', location Manhasset NY. Same person as Form D's Mitchell Binder (Mitch = Mitchell, same company and title). Other Mitchell Binder profiles (Alvarez & Marsal, Brown Hiers Kinder CPA, King Baby Studio) are different people. No COO/VP Ops surfaced on the re-check.",
    ),
    "Edible Garden AG Inc.": dict(
        linkedin_url="https://www.linkedin.com/in/jimkras1/",
        reachability="4",
        fit_line="FIT: 95-head CEA grower/CPG adding Walmart programs and an Iowa RTD plant with a CFO 8 weeks in seat - order-to-cash and production planning under severe cash pressure; any pitch needs hard, fast ROI.",
        new_notes="RE-CHECK 2026-10-13: LIVE but deeply distressed - stockanalysis.com shows a $1.04 close on 2026-10-12 and ~$2.03M market cap; regained Nasdaq bid-price compliance 2026-09-02; no delisting/going-concern notice shown. New since 10-10: bought a 6.2-acre building in Webster City, Iowa for a ready-to-drink manufacturing platform (2026-10-01); Walmart holiday fresh-herb program (2026-10-06) and three new Walmart DC awards (2026-09-22/25); David Ross promoted to SVP Sales & Marketing (2026-09-17). LINKEDIN (Kras): /in/jimkras1 - public profile honors entry reads 'CEO of Edible Garden AG Incorporated' (EY Entrepreneur Of The Year NJ finalist, Jun 2024) and search returns his posts as 'Jim Kras on LinkedIn: Edible Garden Announces Whole Foods Market Plans...' from that slug; location NYC metro. A different Jim Kras (/in/jimkras, Amsterdam) is not him. ALTERNATE DM: Jonathan (Jon) Gutoski, CFO effective 2026-08-17 (8-K; GlobeNewswire 2026-08-18; promoted from Controller hired June 2026; ex-interim CFO/Controller at NOW CFO, ex-multi-site controller at Merck KGaA) - LinkedIn https://www.linkedin.com/in/jongutoski/ (search result title 'Jon Gutoski - Chief Financial Officer at Edible Garden AG Inc.'). First-party ediblegardenag.com/about-us also lists (212) 671-1020 as a phone - not the 10-K number; noted, not shipped. Management page renders no names.",
    ),
    "Stripes, LLC": dict(
        linkedin_url=None,  # keep original
        reachability=None,
        fit_line="FIT: operating partner over Stripes' multi-site consumer food portfolio (Levain, PopUp Bagels, Califia) - one seat that can carry an ops-AI program into several operators at once.",
        new_notes="RE-CHECK 2026-10-13: LIVE - stripes.co/team/sharon-rothstein still titles her 'Operating Partner', lists board seats at Levain Bakery, Califia Farms and PopUp Bagels (plus public boards IHG and Yelp; formerly Block and Afterpay), and links the same /in/ URL (first-party). No newer Stripes fund or deal signal found for Sept-Oct 2026 (CB Insights' latest listed deals are Jan 2026: Etched Series B, Pomelo Care Series C), so the signal stays 6 months old.",
    ),
}

rows = []
for name, upd in carry.items():
    r = dict(orig[name])
    if upd.get("headcount_add"):
        r["headcount"] = r["headcount"] + upd["headcount_add"]
    if upd.get("linkedin_url"):
        r["linkedin_url"] = upd["linkedin_url"]
    if upd.get("reachability"):
        r["reachability"] = upd["reachability"]
    r["notes"] = upd["fit_line"] + " " + upd["new_notes"] + " ORIGINAL 2026-10-10 NOTES: " + r["notes"] + " Dedupe 2026-10-13: DUPE vs 2026-10-10-njny-vc-startups.csv by design (carry-forward)" + (" (Edible Garden returned NEAR on its own 10-10 row)." if name.startswith("Edible") else ".")
    rows.append(r)

ismash = {
    "company": "Smash Franchising LLC (iSmash)",
    "industry": "Consumer entertainment franchisor (rage rooms / smash-and-splatter venues)",
    "hq_city": "Rochester (Henrietta)",
    "hq_state": "NY",
    "revenue_band": "$1M-$5M (SEC Form D filed band)",
    "headcount": "11-50 (LinkedIn company page size band, 30 linked profiles, viewed 2026-10-13 - likely includes franchise-unit staff; ZipRecruiter says 1-10 - CONFLICTING)",
    "decision_maker_name": "Steven J. Shortino",
    "title": "Founder & CEO (Managing Member)",
    "phone": "585-601-2247",
    "phone_confidence": "main-line",
    "linkedin_url": "https://www.linkedin.com/in/steven-shortino-41183818b",
    "twitter": "",
    "instagram": "",
    "referral_intro_path": "",
    "referral_mutuals": "",
    "email_pattern": "",
    "email_confidence": "",
    "sms_consent": "no",
    "signal": "SEC Form D filed 2026-10-01: Smash Franchising LLC sold $1,799,962 of $1,799,962 (closed, 3 investors, first sale 2026-09-09), with a companion Form D the same day for Smash IP Holdings LLC; the brand reported 100+ franchises sold, 9 open and 8 under construction (2025-12-08) and about 40 openings planned for 2026.",
    "signal_source": "SEC Form D CIK 2157938 accession 0002157938-26-000001 filed 2026-10-01 + SEC Form D CIK 2157937 accession 0002157937-26-000001 (Smash IP Holdings LLC) + https://www.franchising.com/amp/news/20251208_ismash_surpasses_100_franchise_locations_after_only_3_years_of_franchising.html",
    "fit": "3",
    "signal_score": "4",
    "reachability": "3",
    "notes": "FIT: franchisor going from 9 open units to ~40 openings in a year on a small corporate team - franchisee onboarding, build-out tracking, training and lead response are the manual ops load an AI ops layer absorbs, and there is no in-house engineering. DM corroboration: Form D (Steven James Shortino, Executive Officer, Managing Member and signer on both filings), franchising.com release 2025-12-08 ('Founder and CEO of iSmash'), Rochester Business Journal 2024-09-09 ('founder and CEO'), WHEC ('owner'). Phone: first-party ismashfranchise.com home page 'Call or Text Us 585-601-2247' (viewed 2026-10-13) and the Form D issuer phone, same number - it is the franchise-inquiry line, so it may reach franchise development before Shortino. LinkedIn: slug taken from his own LinkedIn post URLs (linkedin.com/posts/steven-shortino-41183818b_...) whose author line in search reads 'Owner/Founder of iSmash ismashusa.com'; the /in/ page itself returned HTTP 999 on fetch, so it was not opened - not first-party. HEADCOUNT CAVEAT: the only 10+ source is LinkedIn's self-reported band; corporate staff alone may be under 10 (ZipRecruiter 1-10) - confirm on the call. HQ CAVEAT: LinkedIn company page lists Boston MA, but the Form D (1225 Jefferson Rd, Rochester NY 14623), the franchising.com dateline and WHEC all place the corporate office in Rochester/Henrietta, where the first venue opened in 2018 - Form D governs. Alternate DM, UNVERIFIED: a LinkedIn profile titled 'Kevin MacMaster - Chief Operating Officer at iSmash' (/in/kevin-macmaster-50b4b9175) surfaced once; it may belong to the unrelated UK iSmash phone-repair chain - not shipped. Shortino posted a Director of Marketing hire for iSmash Franchising (LinkedIn, undated) and a vendor-style case study crediting an automated franchise-sales system with lifting lead response - he already buys automation. Capital is angel Reg D, not VC. Use of proceeds not disclosed. Dedupe CLEAR (iSmash, Smash Franchising, Smash IP Holdings).",
    "signal_date": "2026-10-01",
}


def write(path, rs):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=HEADER, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for r in rs:
            w.writerow({k: r.get(k, "") for k in HEADER})


write(OUT_DIR + "w1-carry.csv", rows)
write(OUT_DIR + "w1.csv", [ismash])

# validate
for p in ["w1-carry.csv", "w1.csv"]:
    raw = open(OUT_DIR + p, encoding="utf-8").read()
    bad = [(i, c) for i, c in enumerate(raw) if ord(c) > 127]
    with open(OUT_DIR + p, encoding="utf-8", newline="") as f:
        rr = list(csv.DictReader(f))
    print(p, "rows:", len(rr), "non-ascii:", len(bad), bad[:5])
    for r in rr:
        print("  ", r["company"], "|", r["linkedin_url"], "| reach", r["reachability"], "| notes starts:", r["notes"][:40])
