import csv
cols = "company,hq_city,hq_state,market_tier,revenue_band,headcount,backer,backer_source_url,platform_or_addon,sponsor_captive,decision_maker_name,title,dm_sources,phone,phone_confidence,phone_source_url,problems,ask_first,signal,signal_source,notes,gate_status,cut_reason".split(",")
R = []


def add(**k):
    R.append({c: k.get(c, "") for c in cols})


add(company="Milrose Consultants", hq_city="New York", hq_state="NY", market_tier="Tri-State",
    revenue_band="est. $60-120M (inference from 435+ staff at ~$200k/head; not sourced)",
    headcount="435+ (Southfield release)",
    backer="Littlejohn & Co. (acquired from Southfield Capital, 2026-06-03)",
    backer_source_url="https://www.southfieldcapital.com/southfield-capital-announces-the-sale-of-milrose-consultants",
    platform_or_addon="platform", sponsor_captive="false",
    decision_maker_name="Dominic Maurillo", title="CEO (since 2021)",
    dm_sources="https://www.southfieldcapital.com/southfield-capital-announces-the-sale-of-milrose-consultants | https://www.southfieldcapital.com/milrose-consultants-and-southfield-capital-form-strategic-partnership-with-surface-design-group (Jul 2025 quote); Milrose leadership page not fetched (403)",
    phone="212.643.4545", phone_confidence="main-line",
    phone_source_url="milrose.com (surfaced by search result; page not fetched directly, re-verify)",
    problems="[company-evidence] Marketing Coordinator and Proposal Specialist postings with RFP duties, undated and possibly stale: https://www.milrose.com/proposalspecialist (page fetched showed only generic careers copy; roles seen via aggregators) | [company-evidence] Add-on cadence under prior sponsor (Surface Design Group, Borne Consulting, Masterplan): https://www.privsource.com/acquisitions/deal/YBSdjv | [company-evidence] Sponsor change Southfield to Littlejohn 2026-06-03: https://www.southfieldcapital.com/southfield-capital-announces-the-sale-of-milrose-consultants | [niche-hypothesis] acquired firms may still run separate proposal libraries and project accounting",
    ask_first="How many proposals went out last quarter and how many hours does one take? | After the add-ons, how many project-accounting or CRM systems do month-end close and resume pulls touch? | What has been tried for AI in proposals or reporting and what was dropped?",
    signal="Littlejohn acquired Milrose from Southfield 2026-06-03",
    signal_source="https://www.southfieldcapital.com/southfield-capital-announces-the-sale-of-milrose-consultants",
    notes="Owner conflict RESOLVED: Southfield owned through the add-ons; Littlejohn bought it 2026-06 (Hartford Business and Lincoln Intl corroborate). Sequential, not contradictory. Marketing/BD proposal owner not identified. Phone is main line only.",
    gate_status="held_main_line")
add(company="CPL", hq_city="Rochester", hq_state="NY", market_tier="Tri-State",
    revenue_band="est. $100-150M (inference; 480 staff per 2022 notice)",
    headcount="~480 (2022-era award notice; current not found)",
    backer="GHK Capital Partners (acquired 2026-02-23)",
    backer_source_url="https://www.businesswire.com/news/home/20260223794120/en",
    platform_or_addon="platform", sponsor_captive="false",
    decision_maker_name="Todd Liebert", title="Chairman and CEO",
    dm_sources="Feb 2026 GHK/CPL release | May 2026 CPL release naming Liebert Chairman and CEO (both via search summaries); firm leadership page not fetched",
    phone="585.454.4570", phone_confidence="main-line",
    phone_source_url="https://cplteam.com/contact/ (Fairport office line; not confirmed as HQ switchboard)",
    problems="[company-evidence] GHK deal states active M&A program and technology investment: https://www.privsource.com/acquisitions/deal/MySyao | [company-evidence] Serial add-ons (JPT Healthcare Architects, Andrews Architects, Makovich & Pusti): https://www.privsource.com/acquisitions/deal/gaS7kN | [niche-hypothesis] 19 cities / 5 states footprint suggests multiple proposal libraries",
    ask_first="How are proposals assembled across offices today and who owns the library? | Where do hours, budgets and resumes live, and who reconciles them? | What technology investments are planned under the new sponsor?",
    signal="GHK acquired CPL 2026-02-23",
    signal_source="https://www.businesswire.com/news/home/20260223794120/en",
    notes="Businesswire release returned 403 to fetch; facts via search summary. Listed phone is Fairport office. GHK portfolio page not fetched. Headcount stale.",
    gate_status="held_main_line")
add(company="Tectonic Engineering", hq_city="Mountainville", hq_state="NY", market_tier="Tri-State",
    revenue_band="est. $100M+ (inference)", headcount="500+ (PR Newswire 2024-10-30)",
    backer="Good Springs Capital (2024-10-30)",
    backer_source_url="https://prnewswire.com/news-releases/good-springs-capital-announces-investment-in-tectonic-engineering-302290605.html",
    platform_or_addon="platform", sponsor_captive="false",
    decision_maker_name="Ayman Baki, P.E.", title="President & CEO (per firm page); COO Mark Stier",
    dm_sources="https://www.tectonicengineering.com/leadership (Baki CEO, Benvie Executive Chairman, Stier COO) | PR Newswire 2024 names Benvie as CEO; NO second source confirms Baki as CEO",
    phone="800.829.6531", phone_confidence="main-line",
    phone_source_url="https://www.tectonicengineering.com/leadership",
    problems="[company-evidence] Sponsor mandate includes add-on acquisitions and geographic expansion: PR Newswire link above | [company-evidence] Multiple offices plus two in-house labs, 500+ staff, same release | [niche-hypothesis] growth by add-on strains proposal and project-data consolidation",
    ask_first="How many proposals last quarter and what is the win rate? | How do project hours and budgets reconcile across offices and labs? | What systems would an acquired firm need to move onto?",
    signal="Good Springs investment 2024-10-30; leadership shift to Baki as CEO",
    signal_source="https://prnewswire.com/news-releases/good-springs-capital-announces-investment-in-tectonic-engineering-302290605.html",
    notes="500+ staff is at/over band edge. DM confirmation single-source. Marketing/BD owner not on page. No job postings searched.",
    gate_status="held_main_line")
add(company="BKF Engineers", hq_city="Walnut Creek", hq_state="CA", market_tier="West Coast",
    headcount="~800 after MNS merger", backer="Long Point Capital (2024-09)",
    backer_source_url="https://longpointcapital.com/news/long-point-capital-announces-partnership-with-bkf-engineers",
    platform_or_addon="platform", sponsor_captive="false",
    decision_maker_name="Darren K. Riegler, PE", title="President & CEO",
    dm_sources="https://www.bkf.com/about/leadership/executive-corporate-leadership/ | https://www.bkf.com/bkf-announces-ceo-transition/",
    phone="925.940.2200", phone_confidence="main-line",
    phone_source_url="https://www.bkf.com/contact/walnut-creek-office/",
    signal="CEO transition Hurd to Riegler eff. 2026-06-01; Lotus Water add-on 2026-04",
    signal_source="https://www.bkf.com/bkf-announces-ceo-transition/",
    notes="Otherwise qualified: VP Marketing Susan Mays on leadership page.",
    gate_status="cut", cut_reason="size: ~800 staff after BKF-MNS merger exceeds 500-staff band")
add(company="Creighton Manning Engineering (GAI Consultants platform)", hq_city="Albany", hq_state="NY",
    market_tier="Tri-State", headcount="GAI ~1,100",
    backer="Comvest Partners via GAI Consultants (2024-05-13)",
    backer_source_url="https://gaiconsultants.com/gai-consultants-announces-acquisition-of-creighton-manning-engineering/",
    platform_or_addon="add-on (target = GAI CEO Gary DeJidas)", sponsor_captive="false",
    decision_maker_name="Gary DeJidas", title="GAI Chairman and CEO", dm_sources="deal release only",
    signal="Add-on 2024-05", signal_source="https://www.businesswire.com/news/home/20240510860120/en",
    gate_status="cut", cut_reason="size: GAI platform ~1,100 staff, ENR #141 design firm, above band")
add(company="JDC Power Systems", hq_city="Armonk", hq_state="NY", market_tier="Tri-State",
    backer="Madison River Capital (2024-07, $190M recap)",
    backer_source_url="https://www.businesswire.com/news/home/20240710265550/en/Madison-River-Capital-Announces-Investment-in-JDC-Power-Systems",
    platform_or_addon="platform", sponsor_captive="false",
    decision_maker_name="John Raio", title="CEO (per later MRC release)",
    gate_status="cut", cut_reason="niche mismatch: data-center power equipment supplier, not A/E; deal scale ~$190M")
add(company="Agathos AEC (Tecton Architects, Hartford CT add-on)", hq_city="Galveston", hq_state="TX",
    market_tier="out of region", backer="Hunter Forest Capital",
    backer_source_url="https://www.prweb.com/releases/hunter-forest-capital-announces-agathos-aec-strategic-partnership-with-tecton-architects-302857028.html",
    platform_or_addon="platform (Tecton, JMPE, Plump are add-ons)", sponsor_captive="false",
    decision_maker_name="not found (Mike Meredith quoted, title unconfirmed)",
    gate_status="cut", cut_reason="HQ outside target geography and no confirmed CEO/COO; platform size unverified")
for n, why in [
    ("CHA Consulting", "not evaluated this pass; H.I.G. backer per niches.md; size unverified (likely above band, unchecked)"),
    ("TranSystems / NCM Engineering (Sentinel)", "not evaluated this pass; size unverified"),
    ("DCCM / Southstar (White Wolf)", "not evaluated this pass; backer and size unverified"),
    ("Verdantas / Peterson Brustad (RTC)", "not evaluated this pass; backer and size unverified"),
    ("Legence / AMA Group (Blackstone)", "not evaluated this pass; sponsor-captive; size unverified"),
    ("Salas O'Brien (Blackstone minority)", "not evaluated this pass; sponsor-captive; size unverified")]:
    add(company=n, sponsor_captive="true" if "Blackstone" in n else "", gate_status="cut", cut_reason=why)

with open(r"C:\Users\lionelke\Downloads\JARVIS\runtime\bmw-1115\ae\leads.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, cols)
    w.writeheader()
    w.writerows(R)
print(len(R))
