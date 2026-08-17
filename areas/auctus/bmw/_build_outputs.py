import csv, os

OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "..", "..", "..", "JARVIS", "wiki", "raw", "agents", "bmw")
OUTDIR = os.path.abspath(OUTDIR)
SLUG = "2026-08-11-nj-brokerage-permit-sweep"

COLS = ["company", "industry", "hq_city", "hq_state", "revenue_band", "headcount",
        "decision_maker_name", "title", "phone", "phone_confidence", "linkedin_url",
        "twitter", "instagram", "referral_intro_path", "referral_mutuals",
        "email_pattern", "email_confidence", "sms_consent", "signal", "signal_source",
        "fit", "signal_score", "reachability", "notes"]

IND = "Residential real estate brokerage"

R = []


def add(**k):
    row = {c: "" for c in COLS}
    row["industry"] = IND
    row["hq_state"] = "NJ"
    row.update(k)
    R.append(row)


add(company="J.J. Elek Realty Co.", hq_city="Woodbridge", revenue_band="<$5M (est. GCI)",
    headcount="26 agents + 3 non-producing ops staff",
    decision_maker_name="James J. Elek", title="Founder / Broker of Record",
    phone="732-634-9100", phone_confidence="main-line",
    signal="name-only (no dated signal). STRUCTURAL QUALIFIER: only firm in this batch with a staffed non-producing back office - Diana Acevedo (Controller), Yamari Pacheco and Marielis Fana (Office Assistants). Proves an existing ops budget line and gives Permit Sweep a day-one user who is not the broker.",
    signal_source="https://www.jjelekrealty.com/staff (fetched 2026-08-11)",
    fit="5", signal_score="3", reachability="4",
    notes="Roster verified by BMW directly 2026-08-11: 6 named staff on /staff (Elek BoR, Constance Elek President, Felix Santana Manager/Broker Assoc, + 3 ops) and ~26 producing agents on /agents. 117 Main St, Woodbridge 07095. Non-franchise. Middlesex County. Secondary DM: Constance Elek, President. Ops user: Diana Acevedo, Controller. No email found on site - Hunter/Apollo enrichment required before any email-led sequence.")

add(company="Hallmark Realtors", hq_city="Clark", revenue_band="<$5M (est. GCI)",
    headcount="30 agents",
    decision_maker_name="Walter Smolenski", title="Broker-Owner",
    phone="732-574-9400", phone_confidence="main-line",
    signal="name-only (no dated signal). Structural: left a national franchise and went INDEPENDENT in 2001 - self-describes as a boutique independent; LeadingRE member (referral network, not a franchise). Publishes an 11-town farm list that includes CRANFORD, a confirmed FIRE-CCO town (no building-dept CO on resale, but a mandatory Fire Prevention Bureau continuing certificate) - the exact town where a generic CCO pitch misfires and Permit Sweep still lands.",
    signal_source="https://www.hallmarkrealtors.com/about-hallmark-realtors (fetched 2026-08-11); Cranford determination per Mercedes 2026-08-10 ref [39] cranfordnj.org",
    fit="5", signal_score="2", reachability="4",
    notes="Verified by BMW directly 2026-08-11. NJREC Lic. 0016773. 112 Westfield Ave, Clark 07066. Founded 1985. Published towns: Clark, Colonia, Cranford, Metuchen, North Edison, Rahway, Roselle, Roselle Park, Scotch Plains, Union Twp, Woodbridge Twp. Union County. No named ops seat on roster - the broker-owner IS the transaction coordinator. No email on site.")

add(company="Central Property Realtors", hq_city="Morristown", revenue_band="<$5M (est. GCI)",
    headcount="21 (1 broker/owner + 20 associates)",
    decision_maker_name="Carla Forte", title="Broker / Owner",
    phone="973-539-7100", phone_confidence="main-line",
    signal="name-only (no dated signal). Structural: publishes a tight 5-town farm list (Bernardsville, Harding Township, Madison, Morristown, Morris Township) - all in Morris County, which Mercedes verified at ZERO of 39 towns determined for resale-CCO. TownDesk has literally nothing to say here; Permit Sweep works regardless of the town's CCO posture.",
    signal_source="https://www.centralpropertyrealtors.com/meet-the-team/ (fetched 2026-08-11); Morris 0/39 coverage per Mercedes 2026-08-10",
    fit="5", signal_score="2", reachability="4",
    notes="Roster counted by BMW directly 2026-08-11: 21 people, all producing (Sales Associate / Broker Sales Associate / Referral Agent). 17 Pine Street, Morristown 07960. No named ops seat - broker/owner is the coordinator. Morris County. An earlier sweep reported '2 agents' for this firm; that is WRONG - corrected to 21 on a direct roster read. No email on site.")

add(company="Fox and Foxx Realty, LLC", hq_city="Edison", revenue_band="<$5M (est. GCI)",
    headcount="19 (18 agents + broker of record)",
    decision_maker_name="Donald Weingart", title="Broker of Record",
    phone="732-486-3444", phone_confidence="main-line",
    signal="name-only (no dated signal). Structural: runs sister companies in land surveying and TITLE INSURANCE (Fox & Foxx Development) - already owns the adjacent closing workflow, so the open-permit punch list plugs into a process they control end to end. Publishes a 6-town farm list.",
    signal_source="https://foxandfoxxrealty.com/our-agents and /aboutfoxandfoxxrealty (fetched 2026-08-11)",
    fit="5", signal_score="2", reachability="4",
    notes="Roster verified by BMW directly 2026-08-11: 18 named agents + Donald Weingart as Broker. 940 Amboy Ave Ste 102, Edison 08837. Principals Bob Foxx and Steve Fox (partnership since 1992). Published towns: Edison, Metuchen, Woodbridge, Perth Amboy, Westfield, Princeton. No named ops seat. Middlesex County. info@foxandfoxxrealty.com is a generic inbox, not a DM address.")

add(company="On Track Realty", hq_city="Edison", revenue_band="<$5M (est. GCI)",
    headcount="15 licensed",
    decision_maker_name="Sanjeev Aneja", title="President & Broker of Record",
    phone="732-494-2211", phone_confidence="main-line",
    signal="name-only (no dated signal). Structural: publishes an explicit multi-county farm (Middlesex, Mercer, Somerset, Union, Hudson) plus 7 named towns - a multi-jurisdiction footprint is the single best Permit Sweep qualifier, because every added municipality multiplies the per-file lookup burden.",
    signal_source="https://www.ontrackrealty.com/about-us (fetched 2026-08-11)",
    fit="4", signal_score="2", reachability="4",
    notes="Verified by BMW directly 2026-08-11. Founded 1994. 186 Lincoln Hwy (Rt 27), Edison 08820. All 15 roster members are licensed - no named ops seat, so the BoR is the transaction coordinator. Published towns: Edison, Iselin, Woodbridge, Colonia, Metuchen, Hoboken, Jersey City. Middlesex County. No email on site.")

add(company="Kurgan-Bergen Realtors", hq_city="Rutherford", revenue_band="<$5M (est. GCI)",
    headcount="13 licensed",
    decision_maker_name="Peter Garabedian", title="President / Broker of Record",
    phone="201-939-6200", phone_confidence="main-line",
    signal="name-only (no dated signal). Structural: publishes a 16-town community list that includes PARAMUS and PASSAIC CITY - both confirmed resale-CCO towns - plus Teaneck, Ridgewood and Clifton, which are undetermined. One firm, 16 municipalities, at least two distinct CCO regimes. Founded 1946; site still runs a 'Celebrating our 70th Anniversary' banner (i.e. last refreshed ~2016) on HTTP-only ColdFusion - no in-house tech function.",
    signal_source="http://kurgan-bergen.com/about.cfm, /agents.cfm, homepage (fetched 2026-08-11); Paramus + Passaic City CCO per Mercedes 2026-08-10 refs [20][36]",
    fit="4", signal_score="2", reachability="4",
    notes="Verified by BMW directly 2026-08-11 (HTTP-only site; unreachable via WebFetch, pulled with curl). 41 Park Avenue, Rutherford 07070. Owners Peter Garabedian (President-Broker) and Gene Rochat (Sales Manager) bought the firm from Fred P. Kurgan in 1978. Self-describes as Rutherford's largest independent brokerage. Secondary DM with a VERIFIED DIRECT CELL: Gene Rochat 201-390-6563. Published towns: Clifton, East Rutherford, Hackensack, Hasbrouck Heights, Kearny, Lyndhurst, North Arlington, Nutley, Paramus, Passaic, Ridgewood, Rutherford, Secaucus, Teaneck, Wallington, Wood Ridge. Real published inbox info@kurgan-bergen.com is generic, not a DM address. ONLY Bergen County row in this batch.")

add(company="Rosa Agency Realty (Devore-Rosa)", hq_city="Newark", revenue_band="<$5M (est. GCI)",
    headcount="14 agents",
    decision_maker_name="Manuel Rosa Sr.", title="Founder / Principal",
    phone="973-699-2260", phone_confidence="verified",
    signal="name-only (no dated signal). Structural: 5 offices (Newark HQ, Belleville, Union, Hillside, Kearny) across Essex, Union and Hudson counties on a 14-agent roster - the highest municipality-per-agent ratio in the batch, which is exactly where per-file municipal lookup cost concentrates.",
    signal_source="https://rosaagencyrealty.com/our-agents/ (fetched 2026-08-11)",
    fit="4", signal_score="2", reachability="4",
    notes="Roster verified by BMW directly 2026-08-11 - 14 named agents each with a published direct mobile. HQ 360 Lafayette St, Newark 07105 (973-589-7550); Belleville branch 18-20 Bloomfield Ave (973-751-1000). Founded 1976. BROKER OF RECORD IS NOT PUBLISHED on the site - Manuel Rosa Sr. is the named founder and is shipped as the principal DM; Manuel Rosa Jr. (973-751-1000) is the second-generation principal and the alternate DM. Confirm BoR on the NJ REC registry before the call. Phone marked verified because 973-699-2260 is Rosa Sr.'s own published direct line. Essex County - Newark is in the target footprint.")

add(company="FloroStone Realty Inc.", hq_city="Roselle Park", revenue_band="<$5M (est. GCI; site claims $20M+ annual sales volume)",
    headcount="9 (1 broker/CEO + 8 agents)",
    decision_maker_name="Grisela Flores", title="Broker of Record / CEO",
    phone="908-445-5339", phone_confidence="main-line",
    signal="name-only (no dated signal). Structural: publishes a 5-town farm (Newark, Elizabeth, Roselle, Linden, Edison) spanning four counties - Union, Essex, Bergen and Middlesex - on nine agents. Elizabeth and Newark are dense older housing stock where open-permit history is deepest.",
    signal_source="https://florostone.com/team (fetched 2026-08-11)",
    fit="4", signal_score="2", reachability="4",
    notes="Roster verified by BMW directly 2026-08-11: 9 named people, all licensed (individual NJ license numbers published). 429 Chestnut St, Roselle Park 07204. Firm lic. 1539648; Flores lic. 792631. No named ops seat - broker/CEO is the coordinator. Union County. No email on site.")

add(company="Your Town Realty", hq_city="Morristown", revenue_band="<$5M (est. GCI)",
    headcount="8 licensed",
    decision_maker_name="Ronnie Glomb", title="Broker / Owner (title single-source)",
    phone="973-865-5050", phone_confidence="main-line",
    signal="name-only (no dated signal). Structural: the published 5-town farm includes LIVINGSTON, the one town Mercedes confirmed at A-confidence as SMOKE-ONLY - no CO required for a sale - where the township itself still tells sellers to check for open permits because they 'slow the process of selling your home'. This is the cleanest Permit-Sweep-without-TownDesk account in the batch.",
    signal_source="https://www.yourtownhomesearch.com/connect and /realestateagent/search (fetched 2026-08-11); Livingston smoke-only per https://www.livingstonnj.org/Faq.aspx?QID=65 (re-verified by BMW 2026-08-11)",
    fit="4", signal_score="2", reachability="3",
    notes="Roster verified by BMW directly 2026-08-11: 8 licensed (Aussem, Butt, Carrillo, Glomb, Starcke, Tomlin, Trematore, Tucci). 5 Maple Ave, Morristown 07960. WARNING: the firm's own contact page lists Ronnie Glomb only as 'Real Estate Agent'; his Broker/CEO title is SINGLE-SOURCE from third-party bios - confirm on the NJ REC registry before opening with a title. Second published number 866-295-3322 (toll-free) appears in the footer - reconcile before dialing. Published towns: Morristown, Livingston, Mendham, Randolph, Roxbury. Morris County.")

add(company="Jersey Success Realty", hq_city="Budd Lake (Mount Olive Twp)", revenue_band="<$5M (est. GCI)",
    headcount="9 licensed",
    decision_maker_name="Jeff Denholtz, GRI", title="Broker & Founder",
    phone="973-691-0022", phone_confidence="main-line",
    signal="name-only (no dated signal). Structural: self-describes as 'the oldest and most experienced real estate company in Mount Olive Township' and works a Morris/Sussex/Warren spread - three counties, all outside any verified CCO dataset.",
    signal_source="https://www.jerseysuccess.com/ (phone and address fetched by BMW 2026-08-11); broker name and roster count via firm site /agents",
    fit="3", signal_score="2", reachability="4",
    notes="Phone and address verified by BMW directly 2026-08-11 (389 US-46, Budd Lake 07828). Broker name and the 9-licensee count came from the firm's own agents page via the county sweep, not re-fetched by BMW - treat the count as one-source. No named ops seat. No itemized town list published. Morris County.")

add(company="All Jersey Realty, Inc.", hq_city="Union", revenue_band="<$5M (est. GCI)",
    headcount="not published (roster page absent)",
    decision_maker_name="Manuela Carvalho", title="Broker of Record / Owner",
    phone="908-810-1811 ext. 103", phone_confidence="main-line",
    signal="name-only (no dated signal). Structural: publishes the LONGEST explicit municipality list in the batch - 16 named Union County municipalities plus seven counties (Union, Essex, Middlesex, Monmouth, Ocean, Bergen, Hudson). Sixteen towns, sixteen independently authored resale regimes, and no roster page means no one but the broker is doing the lookups.",
    signal_source="https://www.alljerseyhomes.net/ (fetched 2026-08-11)",
    fit="3", signal_score="2", reachability="4",
    notes="Verified by BMW directly 2026-08-11. 1200 Morris Avenue, Union 07083. AGENT COUNT UNCONFIRMED - the site publishes no roster and refers only to 'my team and I', so the 8-60 band could NOT be confirmed; shipped on ops-heaviness (16-town farm) not headcount. Ext. 103 is Carvalho's published extension, not a separate direct dial. No named ops seat. Union County.")

add(company="APP Realty NJ (APP Realty LLC)", hq_city="Succasunna (Roxbury Twp)", revenue_band="<$5M (est. GCI)",
    headcount="not published (no team page)",
    decision_maker_name="Ernest 'Ernie' Polej", title="Broker of Record",
    phone="973-641-2664", phone_confidence="main-line",
    signal="name-only (no signal). Structural only: states coverage across 'North, Central and South NJ' with no named towns - a statewide-claim shop with no published roster is the profile where per-file municipal lookup is entirely in one person's head.",
    signal_source="https://www.apprealtynj.com/ (fetched 2026-08-11)",
    fit="3", signal_score="1", reachability="4",
    notes="Broker of Record and phone verified by BMW directly on the firm's own site 2026-08-11. 151 Rt 10 East Suite 106, Succasunna 07876. AGENT COUNT UNCONFIRMED - no team page exists (sub-pages 404), so the 8-60 band could NOT be confirmed. No named ops seat. No published town list. Morris County. Ranks low deliberately.")

add(company="Arcadia REALTORS", hq_city="Roseland", revenue_band="<$5M (est. GCI)",
    headcount="not published",
    decision_maker_name="Richard Leonard", title="Broker / Owner",
    phone="973-228-7060", phone_confidence="main-line",
    signal="name-only (no signal).",
    signal_source="https://www.arcadiarealtors.net/ (fetched 2026-08-11 - JS-only site, header rendered)",
    fit="2", signal_score="1", reachability="3",
    notes="Name and phone read off the firm's own site header by BMW 2026-08-11; the site is JavaScript-only and no roster, town list or ops seat could be rendered. AGENT COUNT UNCONFIRMED - 8-60 band NOT confirmed. Roseland, Essex County. Shipped as a name with a number, not a meeting - qualify size on the call. Ranks low deliberately.")

add(company="Hills Realty", hq_city="Bernards Twp / Basking Ridge area", revenue_band="<$5M (est. GCI)",
    headcount="not published (no roster page)",
    decision_maker_name="Peter Cagnassola", title="Broker / Owner",
    phone="908-658-3400", phone_confidence="main-line",
    signal="name-only (no signal). Structural: publishes an explicit farm list (Bernards Township, Hills Highlands, Hills Village, Hills Village North, Branchburg, Bridgewater, Bedminster) - a townhome/HOA-heavy Somerset farm where open permits on unit alterations are common.",
    signal_source="https://hillsrealty.com/ (fetched 2026-08-11)",
    fit="2", signal_score="1", reachability="3",
    notes="Broker-owner name, phone and town list verified by BMW directly 2026-08-11. EXACT HQ STREET ADDRESS NOT PUBLISHED - county assigned as Somerset from the stated farm area, not from a published address. AGENT COUNT UNCONFIRMED and the shop reads as very small, possibly BELOW the 8-agent floor - shipped flagged, not asserted. Only Somerset County row in this batch. Most recent dated site content is a syndicated blog post from Aug 2023. Ranks last deliberately.")

os.makedirs(OUTDIR, exist_ok=True)
p = os.path.join(OUTDIR, SLUG + ".csv")
with open(p, "w", newline="", encoding="ascii", errors="replace") as fh:
    w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
    w.writeheader()
    for r in R:
        w.writerow(r)
print("wrote", p, len(R), "rows")
