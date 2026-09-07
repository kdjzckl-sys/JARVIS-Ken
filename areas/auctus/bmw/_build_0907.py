import csv
cols=["company","industry","hq_city","hq_state","revenue_band","headcount","decision_maker_name","title","phone","phone_confidence","linkedin_url","twitter","instagram","referral_intro_path","referral_mutuals","email_pattern","email_confidence","sms_consent","signal","signal_date","signal_source","fit","signal_score","reachability","notes"]
R=[]
def add(**k):
    row={c:"" for c in cols}; row.update(k); R.append(row)

add(company="Librett Real Estate Group",industry="Real Estate - residential/commercial property management",
 hq_city="New Rochelle",hq_state="NY",revenue_band="(inference) $5M-$15M mgmt fees",headcount="3,000+ residential units + ~330,000 sq ft office",
 decision_maker_name="Steve Librett",title="Founder & President",phone="(914) 636-6100",phone_confidence="main-line",
 linkedin_url="https://www.linkedin.com/in/steve-librett-0b7b8017/",
 email_pattern="Steve@Librett.com",email_confidence="verified",
 signal="NYS Lead Rental Registry final regulations published in the State Register 2026-04-08 (law effective 2025-11-03). Mandatory for rentals of 2+ units built before 1980 in New Rochelle ZIP 10801 - Librett's own HQ ZIP and the core of its 3,000-unit book. Owners must verify properties in Lead Safe NY, notify tenants, schedule county lead inspections, remediate via EPA-certified contractors, obtain Lead Safety Certificates and re-certify every 3 years; penalties for failing to certify on time.",
 signal_date="2026-04-08",
 signal_source="https://health.westchestercountyny.gov/lead-poisoning-prevention?view=article&id=2919%3Anew-york-state-lead-rental-registry&catid=145%3Ahazards (Westchester County Dept of Health, fetched by BMW 2026-09-07)",
 fit="5",signal_score="5",reachability="5",
 notes="DM corroborated 3 ways: firm site (Founder/President), LinkedIn /in/ profile, and nystatemls licensee profile 'Steven Librett of LIBRETT REAL ESTATE GROUP INC'. Email published on firm site = verified. Phone is the published main line; no direct dial found. Largest door-count in this run = highest per-unit compliance load.")

add(company="KeyVest LLC",industry="Real Estate - property management + brokerage",
 hq_city="Burlington",hq_state="NJ",revenue_band="(inference) $2M-$10M",headcount="10 (counted roster)",
 decision_maker_name="Thomas M Santoro Jr",title="Broker Manager/Owner",phone="732-597-1840",phone_confidence="verified",
 signal="Long Branch (a published KeyVest service town) adopted Ord. No. O-16-26 on 2026-07-22 amending Code Sec. 262-25 governing issuance of Certificates of Occupancy for 1-4 family dwellings, AND barring rentals of 1-4 family dwellings for terms shorter than 60 days. That rewrites the CO workflow and removes short-term rental inventory for any manager with Long Branch doors. Highland Park (also a published service town) adopted Ord. 26-2132 on 2026-07-07 adjusting building-construction and property-maintenance inspection and permit fees.",
 signal_date="2026-07-22",
 signal_source="https://ecode360.com/LO1625/laws + ordinance PDF https://ecode360.com/LO1625/laws/LF2772701.pdf ; https://ecode360.com/HI2786/laws + PDF https://ecode360.com/HI2786/laws/LF2745400.pdf (both PDFs read by BMW 2026-09-07)",
 fit="5",signal_score="5",reachability="5",
 notes="732-597-1840 is published as Santoro's own agent line on keyvestre.com/agents = direct. Firm main 877-662-7540. Published service list: New Brunswick, Highland Park, Long Branch, Middletown, Red Bank, Freehold, Neptune, Asbury Park. Offices Burlington + Brielle + Palmyra. Only a firm-generic email (service@keyvestre.com) is published - no DM address, left blank for bosch.")

add(company="The Blau & Berg Company",industry="Real Estate - commercial brokerage (industrial/retail/office)",
 hq_city="Short Hills",hq_state="NJ",revenue_band="(inference) $10M-$40M",headcount="~15-20 brokers",
 decision_maker_name="Jason M. Crimmins, CCIM, SIOR",title="Chief Executive Officer / Broker of Record",phone="973-379-6644",phone_confidence="main-line",
 linkedin_url="https://www.linkedin.com/in/jason-crimmins-ccim-sior-3466481b/",twitter="https://x.com/jasonmcrimmins",
 signal="Announced 2026-01-06: Chairman Kenneth Crimmins named Jason Crimmins CEO and Alessandro (Alex) Conte President, both effective 2026-01-01, with Ken Crimmins staying on as sole Chairman. A new CEO inside his first year is the classic ops-mandate window, and the firm is family-run since 1932 with no in-house technology function.",
 signal_date="2026-01-06",
 signal_source="https://blauberg.com/news/kenneth-crimmins-announces-key-leadership-transitions/ (fetched by BMW 2026-09-07), corroborated by Real Estate NJ https://re-nj.com/blau-berg-taps-jason-crimmins-as-ceo-conte-as-president-with-ken-crimmins-remaining-as-chairman/",
 fit="4",signal_score="4",reachability="4",
 notes="Commercial rather than residential - in-segment as an independent non-franchise brokerage but a different workflow from the CO/rental cohort. Individuals are listed by extension only (Jason ext. 122); no direct dial published, so this is main line + extension. Dated signal is firm-published AND independently reported = 2 sources.")

add(company="A&L Management Services LLC",industry="Real Estate - residential property management",
 hq_city="Cliffwood",hq_state="NJ",revenue_band="(inference) $1M-$5M",headcount="(not published)",
 decision_maker_name="Nick Bosco",title="Co-owner",phone="732.351.2287",phone_confidence="main-line",
 signal="Howell Township, inside A&L's stated Monmouth service area, adopted Ord. No. O-26-16 on 2026-06-23 amending numerous penalty provisions of the Revised General Ordinances to authorize PER DAY fines for continuing ordinance violations - enacted in response to the NJ Appellate Division's 2026-05-19 decision in State v. Springfield Urban Renewal Center Corp. For a fee manager, per-day accrual turns a slow housing-code or property-maintenance cure from a fixed penalty into a compounding one.",
 signal_date="2026-06-23",
 signal_source="https://ecode360.com/HO2064/laws + ordinance PDF https://ecode360.com/HO2064/laws/LF2751702.pdf (read by BMW 2026-09-07)",
 fit="4",signal_score="4",reachability="3",
 notes="Serves Hunterdon, Mercer, Monmouth, Ocean, Burlington and Camden counties from Cliffwood (firm-stated on /about). Only a main line is published - no direct dial for Bosco. CAUTION: his LinkedIn headline reads 'Owner of Castle Realty Group, COO of A&L Management Services', which conflicts with the site's 'Co-owner' - confirm the title in the first 20 seconds of the call. Only admin@almanagementnj.com published, so no DM email.")

add(company="Joe Wiessner Realty LLC",industry="Real Estate - residential brokerage",
 hq_city="Berlin",hq_state="NJ",revenue_band="(inference) $3M-$10M GCI",headcount="37 employees (firm-stated)",
 decision_maker_name="Joe Wiessner",title="Broker/Owner",phone="609-400-3035",phone_confidence="verified",
 linkedin_url="https://www.linkedin.com/in/joe-wiessner-19709344/",instagram="https://www.instagram.com/joewiessner/",
 signal="name-only (no signal)",
 fit="5",signal_score="1",reachability="5",
 notes="STRONG ICP, NO SIGNAL - it ranks here for that reason alone. 609-400-3035 is published on the firm site as 'mobile/text' = direct. Office 609-561-1010. Independent since 2002; corroborated firm site + LinkedIn (Broker/Owner) + LoopNet. Instagram is the firm-branded owner account, not a separate personal handle. DELIBERATE OMISSION: Berlin TOWNSHIP adopted a fee-consolidation ordinance 2026-07-20, but the firm's address (45 NJ-73, Berlin 08009) is Berlin BOROUGH, which had ZERO qualifying ordinances - the Township is ZIP 08091. Not attributed. The firm publishes no farm-town list, so nearby Lindenwold's six 2026-06-10 ordinances could not be attributed either. Site email is Cloudflare-obfuscated - left blank for bosch.")

add(company="Realty Direct NY, Inc.",industry="Real Estate - residential brokerage",
 hq_city="North Babylon",hq_state="NY",revenue_band="(inference) $1M-$5M GCI",headcount="~18 named agents",
 decision_maker_name="Amy Kernaghan",title="Licensed Real Estate Broker / Owner",phone="(516) 805-5279",phone_confidence="main-line",
 linkedin_url="https://www.linkedin.com/in/amy-kernaghan-a92b7ab6/",
 signal="name-only (no signal)",
 fit="4",signal_score="1",reachability="4",
 notes="Firm NYS license #10991222881 published on site; DM corroborated firm site + LinkedIn (Licensed Real Estate Broker/Owner). (516) 805-5279 is published site-wide on realtydirectny.com so it ships as main-line; a third-party aggregator lists it as her mobile with office 631-392-4540 ext 266 - that is NOT first-party, so it was not upgraded to verified. Suffolk County sits outside the NY Lead Rental Registry footprint and no 2026 Babylon rental ordinance surfaced. Only rdnyinc@gmail.com published (firm-generic), so no DM email.")

add(company="Benjamin Realty (Benjamin Of Forest Hills Realty Inc.)",industry="Real Estate - residential brokerage (co-op/condo)",
 hq_city="Forest Hills (Queens)",hq_state="NY",revenue_band="(inference) $1M-$5M GCI",headcount="~20 named team members",
 decision_maker_name="Dinko Grancaric",title="Licensed Real Estate Broker / Owner",phone="718.263.1600",phone_confidence="main-line",
 signal="name-only (no signal)",
 fit="4",signal_score="1",reachability="3",
 notes="Independence confirmed - I fetched the homepage specifically to check for franchise branding and found none (an old third-party directory slug reads 'century21benjamin', which is historical, not current). Acquired the firm in 1989; corroborated by the firm bio page + NY corporations registry (Benjamin Of Forest Hills Realty Inc., 108-16 72nd Ave). Only firm-generic emails published (info@ / contactus@). The team page is JS-rendered, so headcount comes from a roster count I did not personally re-fetch.")

add(company="Our Shore Real Estate",industry="Real Estate - residential brokerage",
 hq_city="Toms River",hq_state="NJ",revenue_band="(inference) under $2M GCI",headcount="(not published)",
 decision_maker_name="Joseph E. Haberl",title="Broker of Record / Broker-Owner",phone="732-244-1774",phone_confidence="main-line",
 signal="name-only (no signal)",
 fit="3",signal_score="1",reachability="3",
 notes="Broker of Record named explicitly in the site's own fair-housing footer = first-party. The firm publishes a farm list (Toms River, Seaside Heights, Lavallette, Seaside Park, Ortley Beach, Point Pleasant) and I checked every town against the sweep: Toms River, Seaside Heights, Lavallette and Point Pleasant have NO new-laws ledger entries at all, and Seaside Park's only 2026 hit (Ord. 2026-20, 2026-05-07) is a beach badge/permit ordinance - a mis-sell. No signal attributed. Headcount unpublished, so ICP size is unconfirmed; lowest fit of the shipped set.")

out="JARVIS/wiki/raw/agents/bmw/2026-09-07-njny-real-estate.csv"
with open(out,"w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=cols,quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(R)
print("wrote",out,len(R),"rows")
for r in R:
    print("  ",r["hq_state"],"|",r["company"][:44],"|",r["decision_maker_name"],"|",r["phone"],r["phone_confidence"],"| fit",r["fit"],"sig",r["signal_score"],"reach",r["reachability"])
