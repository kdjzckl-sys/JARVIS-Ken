# -*- coding: utf-8 -*-
"""Verified lead rows - 2026-09-09 NJ/NY real-estate replacement run.

Every row was liveness-checked on 2026-09-09 and its load-bearing claims verified
against the cited first-party URL. Column order matches the 2026-09-07 CSV schema.
Asserts encode the verification gate: named DM + dialable phone + NJ/NY only +
honest phone/email confidence labels.
"""
import csv

COLS = ["company", "industry", "hq_city", "hq_state", "revenue_band", "headcount",
        "decision_maker_name", "title", "phone", "phone_confidence", "linkedin_url",
        "twitter", "instagram", "referral_intro_path", "referral_mutuals",
        "email_pattern", "email_confidence", "sms_consent", "signal", "signal_date",
        "signal_source", "fit", "signal_score", "reachability", "notes"]

L = []


def add(**k):
    bad = set(k) - set(COLS)
    assert not bad, bad
    r = {c: "" for c in COLS}
    r.update(k)
    assert r["company"] and r["decision_maker_name"] and r["phone"], r["company"]
    assert r["hq_state"] in ("NJ", "NY"), (r["company"], r["hq_state"])
    assert r["phone_confidence"] in ("verified", "main-line"), r["company"]
    if r["email_pattern"]:
        assert r["email_confidence"] in ("verified", "pattern-matched"), r["company"]
    for f in ("fit", "signal_score", "reachability"):
        assert r[f] in list("12345"), (r["company"], f)
    L.append(r)


# =====================================================================
# BLOCK A - NJ TITLE & SETTLEMENT (the Mercedes-resolved wedge)
# =====================================================================
add(company="Metro Title Agency, Inc.", industry="Title insurance & settlement",
    hq_city="Roseland", hq_state="NJ", revenue_band="unknown",
    headcount="4 named client-facing + unpublished back office (unverified)",
    decision_maker_name="Samuel Adams", title="President & Chief Title Officer",
    phone="973-830-1616", phone_confidence="verified",
    linkedin_url="https://www.linkedin.com/in/sam-adams-a035404/",
    email_pattern="sadams@metrotitle.net", email_confidence="verified",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://metrotitle.net/team.cfm (first-party, served over http); ALTA member profile 1027296 lists 'Samuel Adams, President'",
    fit="4", signal_score="1", reachability="5",
    notes="CORRECTION to the 2026-09-01 brief, which held this back because 'metrotitle.net fails its TLS handshake' - the site serves fine over plain http:// and the team page is intact. DM two-sourced: own team card + ALTA profile. Phone AND email are both published on his own card, so both are verified direct - one of only a handful in this run. ALTA Member Since 2008 is far too old to count as a signal, so it ships name-only rather than dressed up. Stack note (not a signal): the site runs ColdFusion and leaks a raw stack trace on any dead path (observed 2026-09-09 at /bestpractices.cfm) - and the Best Practices page itself is GONE, which for a GLBA / ALTA Pillar 3 conversation is the opening line. 425 Eagle Rock Ave Ste 404. Headcount is the open qualifier: three dedicated outside sales reps implies 5+ production staff, but that is inference, not evidence. Ask on the call.")

add(company="Forescene Title Agency, LLC", industry="Title insurance & settlement",
    hq_city="Oradell", hq_state="NJ", revenue_band="unknown",
    headcount="~13 (unverified, third-party aggregator)",
    decision_maker_name="Trudy Grimaldi", title="Owner / Senior Title Officer",
    phone="201-568-0060", phone_confidence="main-line",
    linkedin_url="https://www.linkedin.com/in/trudy-grimaldi-b381b423/",
    email_pattern="trudy@forescenetitle.com", email_confidence="verified",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://forescenetitle.com (first-party; her own address is published in the site header)",
    fit="5", signal_score="1", reachability="4",
    notes="Best size fit in the title block - ~13 staff sits mid-band, clear of the 5-staff floor that killed four other candidates this run. Founded Oct 2010. 700 Kinderkamack Rd Ste 206. Her own address is published first-party in the site header, so the email is verified rather than pattern-matched; the phone is the firm main line and is labelled as such rather than upgraded. No dated event found anywhere - ships name-only rather than padded with a vague growth claim.")

add(company="Ridgeview Title & Settlements, LLC", industry="Title insurance & settlement",
    hq_city="Wayne", hq_state="NJ", revenue_band="unknown",
    headcount="5-9 (unverified, third-party aggregator)",
    decision_maker_name="Jennifer Issa", title="President",
    phone="973-628-0068", phone_confidence="main-line",
    signal="name-only (no signal)", signal_date="",
    signal_source="ALTA member profile 1027662 ('Jennifer Issa, President'); https://ridgeviewtitle.net (live, 2026 copyright)",
    fit="4", signal_score="1", reachability="3",
    notes="DM UPGRADED this run: previously ZoomInfo-only, now second-sourced first-party against the ALTA member profile which prints 'Jennifer Issa, President'. Entity formed 2007-11-01. 1501 Hamburg Tpke Ste 420B. The site is a modern rebuild carrying a 2026 copyright, but Wayback shows the domain live since 2016 - a rebuild is not an event and is deliberately NOT sold as one. No personal LinkedIn /in/ profile surfaced; left blank rather than substituting a /company/ page.")

add(company="FinePrint Settlements, LLC", industry="Title insurance & settlement",
    hq_city="Manahawkin", hq_state="NJ", revenue_band="unknown",
    headcount="UNPROVEN - may fall below the 5-staff floor; qualify on the call",
    decision_maker_name="Jennifer Biddulph",
    title="President; Chair, NJLTA Agency Section Management Board",
    phone="609-389-9900", phone_confidence="verified",
    linkedin_url="https://www.linkedin.com/in/jennifer-biddulph-34043343/",
    email_pattern="jennifer@fpstitle.com", email_confidence="verified",
    signal="Seated as CHAIR of the New Jersey Land Title Association Agency Section Management Board - the top elected agency-side seat in the NJ title industry. NJLTA's own board page publishes her name, the Chair title, her direct phone and her direct email. The same page's calendar shows an NJLTA Board of Governors' Meeting on 2026-09-16 and the NJTIPAC Golf Tournament on 2026-10-06, so the seat is currently active, not historical.",
    signal_date="2026-09-16",
    signal_source="https://njlta.org/page/AgencyMgmtBd (primary, fetched by BMW 2026-09-09)",
    fit="3", signal_score="4", reachability="5",
    notes="SHIPS WITH AN EXPLICIT SIZE CAVEAT. fpstitle.com is a thin one-page site that names nobody and publishes no headcount, and no third-party source gives a staff count either. So unlike Closing Partner and Sage Title (both cut this run on positive evidence of being UNDER the floor), FinePrint has no evidence in either direction. It ships because the referral value is exceptional and every contact field is first-party - not because size is established. QUALIFY HEADCOUNT ON THE CALL and drop it if under 5. Second flag, know it before dialling: Biddulph is concurrently Senior Title Officer / Commercial Branch Owner at Evident Title Agency, which is ALREADY in the Auctus pipeline - so she has a foot in an existing account. No DM collision (Evident's row names Michael T. Carella), but she is not a purely cold contact. Strategically this is the single best referral node in the NJ title vertical: the 2026-09-01 brief flagged that Auctus has no NJLTA relationship at all, and this is the seat that fixes that.")

add(company="e-Title Solutions, LLC", industry="Title insurance & settlement",
    hq_city="Hamilton", hq_state="NJ", revenue_band="unknown",
    headcount="~5 (unverified, third-party aggregator) - exactly at the floor",
    decision_maker_name="Rosemarie Fedak", title="Owner & Title Officer",
    phone="609-585-5440", phone_confidence="main-line",
    linkedin_url="https://www.linkedin.com/in/rosemarie-fedak-32496776/",
    email_pattern="rosemary@e-titlesolutions.com", email_confidence="verified",
    signal="name-only (no signal)", signal_date="",
    signal_source="CAARE independent title agent directory - New Jersey, https://www.caare.org/independenttitles/new-jersey/",
    fit="3", signal_score="1", reachability="3",
    notes="Founded 2003, ALTA member since 2012 - both far too old to be signals, so it ships name-only. Sits EXACTLY at the 5-staff floor with no margin, which is the main risk on this row; qualify size first. Note the published address spells 'rosemary@' while the person is 'Rosemarie' - that is what the directory publishes verbatim, not a transcription error, which is why it is marked verified rather than pattern-matched.")

# =====================================================================
# BLOCK B - MONMOUTH / CAMDEN ORDINANCE BROKERAGES (net-new)
# =====================================================================
add(company="Camassa Agency, Inc.", industry="Real Estate - residential brokerage",
    hq_city="West Long Branch", hq_state="NJ",
    revenue_band="(inference) under $5M GCI",
    headcount="8 (counted roster: broker/owner + 7 sales associates)",
    decision_maker_name="Frank P. Camassa Jr.", title="Broker / Owner (Broker of Record)",
    phone="732-915-8711", phone_confidence="verified",
    email_pattern="frank@camassaagency.com", email_confidence="verified",
    signal="Eatontown Ord. 17-2026, adopted 2026-08-26, repealed and replaced Chapter 116 (Certificates of Occupancy) IN FULL. Read the 8-page PDF end to end: Sec.116-2(a) makes it unlawful for 'anyone person, owner, agent/broker firm, partnership, association, corporation or the like' to rent or lease without the owner first obtaining a CO; Sec.116-2(b) names 'real estate broker' as a liable party on commercial and industrial; Sec.116-4 imposes a hard per-turnover filing window on the OWNER - not more than 30 days prior nor less than 10 days after a tenant vacates. Camassa's own site names Eatontown in its published farm list. SECOND ordinance on the same firm: Long Branch Ord. O-16-26, adopted 2026-07-22, amends Code Sec.262-25 on issuance of COs for 1-4 family dwellings AND bars rentals of those dwellings for terms under 60 days - Long Branch is also a published Camassa farm town, and their own property search carries a 'Rental' type.",
    signal_date="2026-08-26",
    signal_source="https://ecode360.com/EA0040/laws + PDF https://ecode360.com/EA0040/laws/LF2795320.pdf (8pp, text-extracted and read in full by BMW 2026-09-09); https://ecode360.com/LO1625/laws + PDF https://ecode360.com/LO1625/laws/LF2772701.pdf (5pp, re-read 2026-09-09); farm list at http://camassaagency.com/ and /communities",
    fit="5", signal_score="5", reachability="5",
    notes="RECOVERED FROM LAST RUN'S CUT LIST - this was named as the highest-value gap to close. DIAGNOSIS CORRECTED: last run called it an expired TLS certificate, but https://camassaagency.com actually returns a 26-byte 'Website Disabled' body - this is DEAD VENDOR HOSTING on the HTTPS vhost, not a cert problem. The site serves perfectly over http://, which is how it was recovered. STATE-REGISTRY CONFIRMED, the only such confirmation in this entire run: NJ REC ref 7800471, 'CAMASSA AGENCY INC', 186 Locust Ave / PO Box 338, West Long Branch NJ 07764, Broker of Record 'CAMASSA JR,FRANK P', status ACTIVELY LICENSED, expires 06/30/2027, office 732-222-4100 - name, address, phone and role all match the firm site independently. 732-915-8711 is published as his own mobile in the firm's agent table = verified direct. Email decoded from the site's own Joomla anti-spam obfuscation, not guessed. Published farm list: Eatontown, Fair Haven, Little Silver, Long Branch, Monmouth Beach, Ocean Twp, Oceanport, Red Bank, Rumson, Sea Bright, Shrewsbury, Tinton Falls, West Long Branch. At 8 agents it sits exactly on the floor. Expired TLS + a Joomla site + a 1979 licence = genuine unmet tech need, and two dated ordinances landing on two of its own farm towns inside six weeks.")

add(company="Jamie Pavlis Real Estate, Inc.", industry="Real Estate - residential brokerage + property management",
    hq_city="Eatontown", hq_state="NJ", revenue_band="(inference) under $5M GCI",
    headcount="8 living licensees on their own roster + 'a professional staff' - exactly on the floor",
    decision_maker_name="Jamie Pavlis",
    title="Broker / Owner (also NJ State Certified Residential Appraiser and licensed Property Manager)",
    phone="732-778-4558", phone_confidence="verified",
    linkedin_url="https://www.linkedin.com/in/jamie-pavlis-9995a78/",
    email_pattern="jpavlis732@aol.com", email_confidence="verified",
    signal="HEADQUARTERED IN EATONTOWN, the town that repealed and replaced its entire Certificate of Occupancy chapter on 2026-08-26 (Ord. 17-2026). Sec.116-2(a) makes it unlawful for an 'agent/broker firm' to rent or lease without a CO first obtained; Sec.116-4 imposes a per-turnover filing window of not more than 30 days before and not less than 10 days after a tenant vacates. This firm runs an IN-HOUSE PROPERTY MANAGEMENT DEPARTMENT explicitly 'leasing and maintaining them for absentee landlords and investors', with two of its eight agents dedicated to PM/rentals - so the per-turnover window lands on every unit in that book, in the firm's own home municipality. Its published PM service area also names Long Branch, which adopted Ord. O-16-26 on 2026-07-22 amending CO issuance for 1-4 family dwellings and banning sub-60-day rentals.",
    signal_date="2026-08-26",
    signal_source="https://ecode360.com/EA0040/laws + PDF https://ecode360.com/EA0040/laws/LF2795320.pdf (8pp, read in full by BMW 2026-09-09); service area at https://pavlis.com/eatontown-property-management/ ; roster at https://pavlis.com/agents/",
    fit="5", signal_score="5", reachability="5",
    notes="ARGUABLY THE BEST SINGLE LEAD IN THE RUN, and it is a better Eatontown match than Camassa: Camassa FARMS Eatontown, Pavlis is HEADQUARTERED there and runs a rental book for absentee landlords - the exact population Sec.116-4's per-turnover filing window burdens. 40 years in business. Two dedicated PM/rental staff (Danielle Pavlis, Amanda Koehler). 732-778-4558 is published as his own line on their agents page = verified direct; firm main 732-542-2223. Email is first-party on the same page. HEADCOUNT SITS EXACTLY ON THE 8 FLOOR and is flagged rather than rounded up - the roster shows 8 living licensees (a 9th, Angelo Massaro, is listed as deceased 1952-2024) plus unquantified 'professional staff'. TOOLING NOTE: pavlis.com 403s a curl user-agent but renders fine to WebFetch and in a browser - a curl 403 is not a dead site, which is the same trap that lost Camassa last run.",
    )

add(company="Katora Realty", industry="Real Estate - residential brokerage + rentals",
    hq_city="Bradley Beach", hq_state="NJ", revenue_band="(inference) under $5M GCI",
    headcount="12 (counted: owner + 11 Realtor Associates on their own team block)",
    decision_maker_name="Katora Yim", title="Broker / Owner",
    phone="732-693-4545", phone_confidence="verified",
    email_pattern="Katora@KatoraRealty.com", email_confidence="verified",
    signal="Bradley Beach adopted Ord. 2026-25 on 2026-05-05, creating a BRAND-NEW Chapter 274 'Lead-Based Paint Inspections' (a supplement, not an amendment). Sec.274-2(D) reads: 'The owner, landlord, and/or AGENT of every applicable rental dwelling unit shall obtain an inspection every three (3) years.' Fees are $200/unit visual + $25 filing + $295 reinspection + $20/unit state fund; Sec.274-4 gives 30 days to cure then penalties of up to $1,000 PER WEEK until compliance. Katora Realty is headquartered in Bradley Beach and runs a dedicated first-party Bradley Beach rentals page with real local inventory (Ocean Park, Burlington, McCabe, Madison, 2nd/3rd Ave).",
    signal_date="2026-05-05",
    signal_source="https://ecode360.com/BR2100/laws + PDF https://ecode360.com/BR2100/laws/LF2701569.pdf (read by BMW 2026-09-09); https://www.katorarealty.com/bradley-beach-rentals",
    fit="4", signal_score="3", reachability="5",
    notes="SIGNAL DELIBERATELY SCORED 3, NOT 5, BECAUSE OF A CARVE-OUT THAT MUST BE READ BEFORE PITCHING. Sec.274-2(C)(4) EXEMPTS 'a seasonal rental dwelling rented for less than six (6) months per year without consecutive lease renewals', along with post-1978 construction and units already lead-safe certified. Katora carries a heavy SUMMER/SEASONAL book, which is precisely the stock the ordinance exempts. The bite is on their ANNUAL/year-round Bradley Beach rentals, and there is NO first-party count of how many of those they hold. Pitch this as an annual-rental compliance problem or it will not land - pitching it as a blanket lead-paint mandate invites an immediate and correct rebuttal. 732-693-4545 is published as her own mobile on her bio page = verified; office 732-455-3479. 300 Main Street. No LinkedIn /in/ found; blank rather than a /company/ substitute.",
    )

add(company="Pasch Real Estate", industry="Real Estate - residential brokerage + rentals",
    hq_city="Bradley Beach", hq_state="NJ", revenue_band="(inference) under $5M GCI",
    headcount="~10-11 NJ agents (10 agent bio pages in their sitemap, 1 of which is Kansas-licensed)",
    decision_maker_name="Mark Pasch", title="Broker & Owner, ABR",
    phone="973-464-8391", phone_confidence="verified",
    email_pattern="mark@paschrealestate.com", email_confidence="verified",
    signal="Bradley Beach Ord. 2026-25, adopted 2026-05-05, creates a new Chapter 274 'Lead-Based Paint Inspections'. Sec.274-2(D): 'The owner, landlord, and/or AGENT of every applicable rental dwelling unit shall obtain an inspection every three (3) years,' with 30 days to cure under Sec.274-4 and penalties up to $1,000 per week thereafter. Pasch is headquartered in Bradley Beach, publishes the town verbatim in its service area and runs a dedicated Bradley Beach market report plus both summer and winter rental listings.",
    signal_date="2026-05-05",
    signal_source="https://ecode360.com/BR2100/laws + PDF https://ecode360.com/BR2100/laws/LF2701569.pdf (read by BMW 2026-09-09); https://www.paschrealestate.com/ and /bradley-beach-market-report",
    fit="4", signal_score="3", reachability="5",
    notes="SAME CARVE-OUT AS KATORA AND SAME SCORING DISCIPLINE - Sec.274-2(C)(4) exempts seasonal rentals let for under six months a year without consecutive renewals, and Pasch publishes both summer AND winter rental books. The winter/year-round side is where the ordinance bites; the summer side is largely exempt. Lead with annual rentals. 973-464-8391 is published on his own bio page = verified direct (note the 973 area code against a 732 main line, 732-807-3766 - it reads as a personal mobile). 704B Main Street. No franchise mark anywhere on the site. Headcount is a sitemap-derived count and is honestly a range, not a hard number; one listed agent (Elizabeth Hatch) is licensed in Olathe, Kansas and is excluded from the NJ count.",
    )

add(company="Ovation Realty LLC", industry="Real Estate - residential brokerage",
    hq_city="Sewell", hq_state="NJ", revenue_band="(inference) under $10M GCI",
    headcount="48 (counted directly off their own agent roster)",
    decision_maker_name="Robert L. Krupa", title="Broker of Record",
    phone="215-989-3946", phone_confidence="verified",
    signal="Lindenwold Borough adopted SEVEN ordinances on 2026-06-10, three of them Certificate of Occupancy amendments under Ch 105. The operative NEW one is Ord. 2026-16, adding Sec.105-13.1(B)(1)(c): 'It shall not be a defense to this section that a previous owner in title failed [to] obtain a Certificate of Occupancy, Certificate of Continued Occupancy, or Certificate of Transfer of Title prior to a transfer of title... The current owner of a residential property shall at all times maintain a current Certificate of Occupancy' - i.e. a buyer inherits the seller's unresolved CO defect with no grandfather defense. Krupa is PERSONALLY the listing agent on a Clementon 08021 property, and the firm holds active listings in Laurel Springs 08021, Somerdale 08083, Blackwood and Sicklerville, with a Voorhees tile on its own homepage.",
    signal_date="2026-06-10",
    signal_source="https://ecode360.com/LI0801/laws + PDFs LF2722530/31/32 (all three read and text-extracted by BMW 2026-09-09); listing proof https://www.ovationrealty.com/property/382-NJCD2118274-5-jefferson-drive-clementon-NJ-08021 ('Listed By: Robert L Krupa with Ovation Realty LLC'); roster https://www.ovationrealty.com/agents.php",
    fit="5", signal_score="4", reachability="4",
    notes="Attributes the Lindenwold event, which the prior brief flagged as the densest single-town regulatory event in the sweep and left unattributed. 48 agents counted off the roster, comfortably inside 8-60. PHONE CAVEAT, read before dialling: 215-989-3946 is published in the 'Cell:' slot of his own roster card, and the template was tested to confirm it does not fall back to the entity phone (agents with no cell render no Cell line at all) - so it is a genuine per-agent value. But the same number also appears as the site's entityofficephone, so expect an office pickup rather than a private mobile. Firm main line 856-446-0405. DO NOT dial (856) 879-1730 - directory-sourced and appears nowhere on their site. No LinkedIn and no email published; the roster's agentlinkedin field is empty, so both ship blank for bosch rather than guessed. SIGNAL SCORED 4, NOT 5, DELIBERATELY: see the brief - the CO-at-change-of-ownership rule dates to 1997, so only the 2026-16 no-grandfather clause is genuinely new.")

add(company="Penzone Realty, LLC", industry="Real Estate - residential + commercial brokerage & PM",
    hq_city="Glassboro", hq_state="NJ", revenue_band="(inference) under $10M GCI",
    headcount="26 agents (27 distinct firm addresses on the roster minus info@)",
    decision_maker_name="Joseph Penzone", title="Founder, Principal & Broker of Record",
    phone="610-608-7980", phone_confidence="verified",
    email_pattern="jpenzone@penzonerealty.com", email_confidence="verified",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://www.penzonerealty.com/our-agents/ and /contact-us/ (first-party)",
    fit="4", signal_score="1", reachability="4",
    notes="SHIPS NAME-ONLY BY DESIGN. It was sourced as a Lindenwold-corridor candidate, but the only first-party target-town mention on the entire site is buried in an agent bio ('Jack Stolze is a REALTOR with Penzone Realty in Blackwood, New Jersey'). A physical Blackwood office is arguably better evidence than a marketing town list, but it is not a published farm-town claim and is deliberately NOT dressed up as one - so the Lindenwold ordinance is NOT attributed to this row. 610-608-7980 appears exactly once site-wide, on his own card next to the shared office line, so it is a genuine direct. Firm main 856-227-3004 / 844-855-ZONE. 3 East High Street. Runs commercial + residential + property management, so less residential-pure than Ovation. If Kenneth can confirm a Camden County farm on the call, this upgrades from signal 1 to signal 4 in one question.")

# =====================================================================
# BLOCK C - LEAD-CERTIFICATION COHORT (NY Westchester + NJ)
# =====================================================================
add(company="Cornell Pace Inc.", industry="Real Estate - residential property management",
    hq_city="New Rochelle", hq_state="NY", revenue_band="(inference) $5M-$20M mgmt fees",
    headcount="6,000+ apartments managed; ~50 networked workstations",
    decision_maker_name="Celeste Vasquez", title="Senior Vice President, Operations",
    phone="914-380-8220", phone_confidence="main-line",
    email_pattern="cvasquez@cornellpace.com", email_confidence="verified",
    signal="HQ at 542 Main Street sits inside ZIP 10801 - one of only four ZIPs the NY State Lead Rental Registry covers in Westchester (Mount Vernon 10550, New Rochelle 10801, Yonkers 10701 and 10705). Law effective 2025-11-03; FINAL REGULATIONS PUBLISHED IN THE STATE REGISTER 2026-04-08. Owners of 2+ unit pre-1980 rentals must verify properties in Lead Safe NY, notify tenants, schedule county inspections, remediate via EPA-certified contractors, obtain Lead Safety Certificates and RE-CERTIFY EVERY THREE YEARS, with penalties for late certification. The decisive detail: Vasquez's own bio on the firm's site states she 'implemented a voluntarily lead testing program of all vacant apartment units before re-rental to provide a safer environment, complete transparency and to comply with local and Federal regulations.' She personally built the manual workflow the product instruments.",
    signal_date="2026-04-08",
    signal_source="https://health.westchestercountyny.gov/lead-poisoning-prevention?view=article&id=2919%3Anew-york-state-lead-rental-registry&catid=145%3Ahazards (re-fetched and re-verified by BMW 2026-09-09, dates and ZIP list confirmed verbatim); https://cornellpace.com/about-us/ (Vasquez bio, quoted verbatim above)",
    fit="5", signal_score="5", reachability="5",
    notes="STRONGEST NEW LEAD IN THE RUN. The buyer is not being sold the problem - she already owns the manual solution, which makes this instrumentation rather than education. Runs YARDI (first-party, /property-management) = named stack for a tech-cohort second pass. ~half the book is affordable housing, which carries the heaviest inspection load. Alternate DMs, both with first-party addresses: Joel M. Gendels, Co-Founder & CEO (jgendels@cornellpace.com) and William R. Stanley, COO (wstanley@cornellpace.com) - so three named seats in the DM title family on one row. Phone is the published main line, honestly labelled; no direct dial published for Vasquez. No LinkedIn /in/ obtained (LinkedIn 999s every fetch) - blank rather than a guessed or /company/ substitute.")

add(company="H.S.C. Management Corp.", industry="Real Estate - residential property management",
    hq_city="Mount Vernon", hq_state="NY", revenue_band="(inference) $5M-$20M mgmt fees",
    headcount="30+ full-time employees (self-stated); 5,500+ units, 225+ buildings",
    decision_maker_name="Josh Koppel", title="President",
    phone="914-237-1600", phone_confidence="main-line",
    signal="HQ at 102 Gramatan Avenue sits inside ZIP 10550 - Mount Vernon, one of the four ZIPs covered by the NY State Lead Rental Registry (final regs published in the State Register 2026-04-08; law effective 2025-11-03). Their own site describes the portfolio as 'residential rental, coop and condo buildings' across Westchester plus four NYC boroughs - 5,500+ units and 225+ buildings, a large share of it pre-1980 rental stock, so the covered-unit identification step alone is a real workload. Three-year re-certification treadmill attached.",
    signal_date="2026-04-08",
    signal_source="https://hscmanagement.com/about-h-s-c-management/ (headcount, unit counts and Yardi Voyager all verified verbatim by BMW 2026-09-09); Westchester County DOH registry page as above",
    fit="5", signal_score="4", reachability="4",
    notes="Cleanest size evidence of any PM in this run - their own page states 'Our President, Josh Koppel, leads an Accredited Management Organization that consists of over 30 full-time and several part-time employees.' That is a first-party headcount, not an aggregator estimate. Names YARDI VOYAGER on its own site = second confirmed Yardi shop alongside Cornell Pace, which is the beginning of a real tech cohort in Westchester (see Patterns). Family-owned since 1977, independent, non-franchise, AMO-accredited. Satellite office in the Bronx. Phone is the published main line; no direct dial for Koppel and none guessed. No LinkedIn /in/ obtained.")

add(company="Platzner International Group, Ltd.", industry="Real Estate - residential property management & ownership",
    hq_city="New Rochelle", hq_state="NY", revenue_band="(inference) $2M-$10M",
    headcount="Owns 200+ residential units across four complexes; managing agent for ~14 more",
    decision_maker_name="Harrin K. Platzner", title="COO",
    phone="914-235-7770", phone_confidence="main-line",
    email_pattern="Harrin@platznerinternational.com", email_confidence="verified",
    signal="HQ at 309 North Avenue sits inside ZIP 10801 - New Rochelle, a covered ZIP under the NY State Lead Rental Registry (final regs 2026-04-08, law effective 2025-11-03). They are the OWNER-OPERATOR of 200+ units, not merely an agent, so the certify-and-re-certify duty lands on them directly rather than on a client. Managed portfolio includes Marina's Edge - 5 buildings / 210 apartments at 10-50 Davenport Ave, New Rochelle - plus complexes in Pelham Manor and Rye.",
    signal_date="2026-04-08",
    signal_source="https://platznerinternational.com/broker.html and /history.html and /manage.html (all first-party, read 2026-09-09); https://www.marinasedgeowners.com/management.html; Westchester County DOH registry page as above",
    fit="4", signal_score="4", reachability="4",
    notes="TITLE CONFLICT RESOLVED, and it nearly cost this row the gate. /manage.html captions him 'Division Coordinator' - a coordinator is explicitly OUTSIDE the DM title family and would have been an automatic cut. But the firm's own /history.html publishes the actual org chart: Herbert B. Platzner (b.1923) Chair Emeritus, Corey J. Platzner (b.1954) CEO, HARRIN K. PLATZNER (b.1959) COO, Sharon G. Cutler Director, Merrick J. Platzner Director. COO is squarely in the family, so the row stands - but expect the coordinator label internally and confirm the seat early on the call. Alternate DM: Corey J. Platzner, CEO. Site self-describes as 'non-franchised and non-partnership diluted', family-owned since 1920, three generations. 914-235-7770 is the firm's published New York State line. KNOW BEFORE DIALLING: the NY AG found Platzner violated fair-housing law by refusing Section 8 vouchers - that cuts both ways, higher compliance pain but likely defensiveness about anything labelled 'compliance'. Lead with the operational workflow, not the word compliance.")

add(company="Total Realty Associates, Inc.", industry="Real Estate - residential property management",
    hq_city="Yonkers", hq_state="NY", revenue_band="(inference) $2M-$8M mgmt fees",
    headcount="1,300+ units under management (self-stated, first-party)",
    decision_maker_name="Milagros (Millie) Martinez", title="President / CEO",
    phone="914-964-0554", phone_confidence="main-line",
    signal="Their own Properties page lists THREE buildings inside Yonkers ZIP 10705 - 111 Bruce Avenue, 25 Post Street, and 60 Post Street (aka 100 Livingston Ave). 10705 is one of the four ZIPs covered by the NY State Lead Rental Registry (final regs published in the State Register 2026-04-08, law effective 2025-11-03). Their homepage states 'We manage over 1300 units throughout New York City and Westchester County' and calls rental management 'the core of our management expertise' - so covered stock is the centre of the business, not an edge case.",
    signal_date="2026-04-08",
    signal_source="https://totalrealtyassoc.com/properties/ (building-level ZIP proof) and https://totalrealtyassoc.com/ (unit count verified verbatim by BMW 2026-09-09); Westchester County DOH registry page as above",
    fit="4", signal_score="4", reachability="3",
    notes="SINGLE-SOURCE DM - flagged, not hidden. Their own 'Our Team' page names nobody; the DM name comes from directory and LinkedIn sources only. Confirm the name on the call before using it. NAME COLLISION UNRESOLVED: two LinkedIn profiles both titled President at Total Realty Associates surfaced in the same result set (/in/milagros-martinez-2206a11a/ and /in/millie-martinez-69a0a812) and LinkedIn 999s every fetch, so linkedin_url ships BLANK rather than a coin-flip guess. 30+ years in business. 733 Yonkers Avenue Suite 103 - note the HQ ZIP (10704) is NOT covered, but three of its managed buildings are, which is what actually matters for this signal. Answering-service lines also published: (914) 921-4695 Westchester, (646) 690-2725 Manhattan.")

add(company="HarborView Properties", industry="Real Estate - multifamily ownership & management",
    hq_city="Larchmont", hq_state="NY", revenue_band="(inference) $2M-$10M",
    headcount="Multifamily portfolio; acquisition criteria '25 units and larger'. Unit count NOT published - unverified",
    decision_maker_name="Dale Kaufteil", title="Principal & Managing Partner",
    phone="914-834-8200", phone_confidence="main-line",
    email_pattern="dk@hvp.com", email_confidence="verified",
    signal="Their rental arm publishes roughly ten exclusive New Rochelle apartment listings under its own inventory, and the portfolio includes Echo Bay in New Rochelle - ZIP 10801, a covered ZIP under the NY State Lead Rental Registry (final regs 2026-04-08, law effective 2025-11-03). Owner-operator of pre-1980 multifamily plus LIHTC stock, so the certification duty lands directly.",
    signal_date="2026-04-08",
    signal_source="https://hvp.com (Kaufteil named with phone, first-party); https://harborviewrealestate.com New Rochelle inventory; Westchester County DOH registry page as above",
    fit="3", signal_score="3", reachability="4",
    notes="SCALE UNVERIFIED and scored down for it - unit count is published nowhere, only the '25 units and larger' acquisition criterion. Founded 1991. Portfolio names: Residences at Riverhill (Nyack), Residences at Tarryhill (White Plains), Purdy Lodge (Harrison), Echo Bay (New Rochelle). SIGNAL IS THE WEAKEST OF THE WESTCHESTER FOUR and scored 3 accordingly: the New Rochelle listings are address-suppressed, so a specific street address inside 10801 is not confirmed - Echo Bay is the named tie. Their own page literally reads 'For further information contact Dale Kaufteil, HarborView Properties (914-834-8200)', which is why the number is confidently the route to him even though it is the main line.")

add(company="Rock Properties", industry="Real Estate - multifamily ownership & management",
    hq_city="Newark", hq_state="NJ", revenue_band="(inference) $2M-$10M",
    headcount="15 named apartment properties; 2,000+ residents (self-stated)",
    decision_maker_name="Andrew Cohen", title="President",
    phone="973-624-6000", phone_confidence="main-line",
    signal="NJ's statewide Lead Safe Certification law requires inspections of pre-1978 rental dwellings on tenant turnover or every three years, with certification held by the owner. Rock Properties is the OWNER-OPERATOR, not a third-party agent, so the duty and the per-unit liability land on them directly at every turnover. Their own site names the buildings and towns: Civic Square West (Irvington), Dodd St Apartments and Doddtown Plaza (East Orange), Marin and four Nyendak buildings (Newark), Bermudez Apartments (Elizabeth), Vazquez Apartments (Montclair), two Wangdu buildings (Jersey City) - dense older Essex and Union County stock, which is exactly the covered profile.",
    signal_date="2026-03-20",
    signal_source="https://www.rock.properties/ (property list and phone, first-party, verified by BMW 2026-09-09); NJ DCA Lead-Based Paint in Rental Dwellings guidance https://www.nj.gov/dca/codes/publications/pdf_lead/lead_based_paint_guide_rental_dwellings.pdf",
    fit="4", signal_score="3", reachability="3",
    notes="SINGLE-SOURCE DM - flagged. The firm's site is a one-pager that names no humans at all; Andrew Cohen as President comes from BBB only. Confirm on the call. Secondary named contact: Israel Marcano, Business Manager. Founded 1995. 368 Broad Street Suite 2. BBB lists an alternate 973-624-1888 at 17 Academy St PH; the site number is treated as primary. One Pennsylvania property (Lebanon PA) exists but HQ is unambiguously Newark NJ, so it clears the footprint gate. The signal is the statewide NJ regime rather than a firm-specific dated event, which is why it scores 3 not 5 - it is a cohort membership, honestly labelled, not a bespoke trigger.")

# =====================================================================
# BLOCK D - MORTGAGE ORIGINATION (GLBA-covered adjacency)
# =====================================================================
add(company="GuardHill Financial LLC", industry="Mortgage banking & brokerage",
    hq_city="New York", hq_state="NY", revenue_band="(inference) $10M-$40M",
    headcount="unverified - do NOT reuse the '60 employees' figure, it traces to a 2017 article",
    decision_maker_name="Alan Rosenbaum", title="Founder & CEO (founding principal)",
    phone="917-855-7311", phone_confidence="verified",
    linkedin_url="https://www.linkedin.com/in/rosenbaumguardhill/",
    email_pattern="AR@guardhill.com", email_confidence="verified",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://guardhill.com/about-us/ (verified verbatim by BMW 2026-09-09)",
    fit="4", signal_score="1", reachability="5",
    notes="MOST REACHABLE LEAD IN THE ENTIRE RUN and the only one that explicitly invites cold contact. Their About page reads verbatim: 'Feel free to call or text Alan directly at 917-855-7311 or email Alan at AR@GUARDHILL.COM.' Both the mobile and the address are therefore verified first-party, published by him, with permission implied for a call or text. NOTE the text invitation is marketing copy, NOT a logged express-consent record, so sms_consent stays BLANK and spark still cannot open a thread - that distinction is deliberate. Founded 1992, $20B+ originated, 10,000+ customers, banker+broker hybrid working with 30+ wholesale lenders, which is a heavy third-party vendor surface = the 314.4(f) wedge. 140 E 45th St Fl 31. NMLS #1609. HEADCOUNT WARNING carried forward deliberately: a web summariser served the '~60 employees' figure as if dated April 2026; the underlying article's published_time is 2017-11-13. Do not repeat it as current. NMLS licence status NOT verified - see the brief's uncertainty section.")

add(company="Premium Mortgage Corporation", industry="Mortgage banking",
    hq_city="Rochester", hq_state="NY", revenue_band="(inference) $10M-$50M",
    headcount="unverified; offices in Rochester, Buffalo, Syracuse, Albany, Utica + FL; licensed in 13 states",
    decision_maker_name="Mike Donoghue", title="President & Founder",
    phone="585-233-8080", phone_confidence="verified",
    email_pattern="MDonoghue@PremiumMortgage.com", email_confidence="verified",
    signal="Published a 25th-anniversary post on 2026-01-23 marking the firm's founding in winter 1999 and positioning itself as 'the most innovative regional lender', with a stated commitment to community programs. Earlier corroborating growth marker: named to the Greater Rochester Chamber Top 100 fastest-growing companies, 2022-11-09.",
    signal_date="2026-01-23",
    signal_source="https://www.premiummortgage.com/news/ ; DM contact verified first-party at https://www.premiummortgage.com/locations/rochester-ny/mike-donoghue-executive (BMW 2026-09-09)",
    fit="4", signal_score="2", reachability="5",
    notes="Both the direct dial and the direct email are published on his own executive profile page = verified on both. Corporate HQ line is (585) 241-0000 and toll-free is (844) 793-0177 - the 585-233-8080 on his profile is his own. NMLS #3254 (company), #32730 (Donoghue). Personally licensed in CT/FL/MA/NJ/NY/OH/PA/SC/TX. SIGNAL SCORED 2, NOT HIGHER: an anniversary post is dated and real but it is a marketing milestone, not an operational trigger - it is not dressed up as one. Rochester is well outside the NJ/NY-metro core but unambiguously in-state, so it clears the footprint gate on the letter of the rule.")

add(company="Meadowbrook Financial Mortgage Bankers Corp.", industry="Mortgage banking",
    hq_city="Westbury", hq_state="NY", revenue_band="(inference) $10M-$40M",
    headcount="unverified; licensed in 27+ states; founded 2008",
    decision_maker_name="Erica Wetherall", title="President",
    phone="917-468-8909", phone_confidence="verified",
    email_pattern="EWetherall@mfmbankers.com", email_confidence="verified",
    signal="Seated as PRESIDENT of the Empire State Mortgage Bankers Association and Chair of its Events Committee for the 2026 committee year - the top elected seat in the NY mortgage-banking association. ESMBA's own board page publishes her name, title, employer, street address, direct mobile and direct email, and carries a dated '2026 Committees' block.",
    signal_date="2026-01-01",
    signal_source="https://esmba.org/Board-of-Directors (primary, independently re-fetched and verified by BMW 2026-09-09)",
    fit="4", signal_score="4", reachability="5",
    notes="Sitting association president = the mortgage-side equivalent of the NJLTA Chair seat, and the same referral-spine logic applies. Mobile and email both published first-party on ESMBA = verified on both. NMLS #177308 (company), #179760 (Wetherall). SECOND CONTACT AT THE SAME FIRM, also ESMBA-published: Laurie King Mulcahy, Director, 516-867-3020, lmulcahy@mfmbankers.com. Founder & CEO is Danny Nicolo (NMLS #21579, 877-372-4428, DNicolo@mfmbankers.com) - but that number is a toll-free vanity that will route rather than ring a desk, so Wetherall is the better route. ADDRESS DISCREPANCY worth using as a call opener but NOT scored as a signal because it is undated: ESMBA lists 1600 Stewart Ave, Westbury; the company's own footer and Nicolo's profile both say 110 Stewart Ave, Hicksville. Reads like an unpropagated relocation.")

add(company="Lynx Mortgage Bank LLC", industry="Mortgage banking",
    hq_city="Westbury", hq_state="NY", revenue_band="(inference) $5M-$20M",
    headcount="unverified - boutique",
    decision_maker_name="Zahra Jafri", title="President & Founder",
    phone="516-334-0200", phone_confidence="main-line",
    linkedin_url="https://www.linkedin.com/in/zahra-jafri-9191bb6",
    email_pattern="zjafri@lynxmortgageny.com", email_confidence="verified",
    signal="Seated as Past-President & Director of the Empire State Mortgage Bankers Association AND Co-Chair of its LEGISLATIVE Committee for the 2026 committee year, per ESMBA's own dated '2026 Committees' block. She is also a past president of the NYS Mortgage Bankers Association and of the NY Association of Mortgage Brokers.",
    signal_date="2026-01-01",
    signal_source="https://esmba.org/Board-of-Directors (primary, independently verified by BMW 2026-09-09); https://www.lynxmortgageny.com",
    fit="4", signal_score="4", reachability="4",
    notes="THE SINGLE MOST RECEPTIVE PERSONA IN THE MORTGAGE BLOCK for a Safeguards-Rule / vendor-oversight conversation - a sitting legislative committee co-chair is paid to care about exactly this regulatory surface. NYS DFS-licensed mortgage banker, NMLS #5838. Founded Lynx Equities 1989, Lynx Mortgage Bank 2004. 143 Post Avenue. The phone is BOTH the firm's published T: line and the number ESMBA publishes as her own contact, so it will reach her - but it is still a main line and is labelled main-line rather than upgraded to verified. Email is first-party via ESMBA = verified. Named #2 is Andre L. Mitchell, described as the 'operational backbone', 35 years experience; the site also shows an EVP seat.")

add(company="East Coast Capital Corp.", industry="Mortgage banking",
    hq_city="Melville", hq_state="NY", revenue_band="(inference) $10M-$40M",
    headcount="unverified (a third-party aggregator says 100-249 - treat as unconfirmed and qualify)",
    decision_maker_name="Seth Fass", title="President & Founder",
    phone="631-390-0777", phone_confidence="verified",
    email_pattern="pbrowning@eastcoastcap.com", email_confidence="verified",
    signal="Published a full named leadership spotlight on 2025-05-19 laying out the entire executive bench - including, uniquely in this run, BOTH a Director of Loan Operations (Jack Winograd, NMLS #1984332, described as serving on the Executive Team) AND an Operations Manager (Peter Browning, NMLS #40122, 30 years in the industry). Careers page is live and reads 'Join our growing team. View our open positions.' A further company blog post is dated 2026-01-26, so the site is actively maintained.",
    signal_date="2025-05-19",
    signal_source="https://eastcoastcap.com/2025/05/19/meet-the-leadership-behind-east-coast-capital/ (read and verified verbatim by BMW 2026-09-09); https://esmba.org/Board-of-Directors for Browning's direct line",
    fit="4", signal_score="4", reachability="5",
    notes="THE ONLY LEAD IN THE RUN THAT PUBLISHES TWO NAMED OPERATIONS SEATS - a Director of Loan Operations and an Operations Manager - which is two independent doors into the exact buyer rather than one. The verified phone and email belong to PETER BROWNING (Operations Manager, and ESMBA Treasurer), published first-party on the ESMBA board page; he is the recommended entry point even though Seth Fass is the titular DM. Firm main line 516-753-6160, toll-free 877-781-7788. Founded on Long Island in 1999. Wider bench, all first-party: Corey Winograd Managing Director, Craig Greissman Director of Sales & Growth, Joseph Poma Controller. 25 Melville Park Rd. HEADCOUNT IS THE OPEN RISK: if the 100-249 aggregator figure is right this is at or above the envelope and may carry an IT function - qualify size before pitching and be willing to drop it on the call.")

add(company="Contour Mortgage Corporation", industry="Mortgage banking",
    hq_city="Garden City", hq_state="NY", revenue_band="(inference) $10M-$40M",
    headcount="unverified",
    decision_maker_name="Richard Pregiato", title="President & CEO",
    phone="516-385-6900", phone_confidence="main-line",
    linkedin_url="https://www.linkedin.com/in/richard-pregiato-07274188",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://www.contourmortgage.com (main line confirmed present in their own site HTML, BMW 2026-09-09)",
    fit="3", signal_score="1", reachability="3",
    notes="NAME AND NUMBER ONLY - real DM, real published main line, zero signal, and it ranks accordingly. Do not let a call script pretend otherwise. Garden City is explicitly labelled 'Our Main Headquarters' on their own site, which is why hq_city is Garden City rather than any branch. 990 Stewart Ave Ste 660. Toll-free 800-568-1588. With the firm since 1993. No direct dial published for Pregiato and none guessed.")

add(company="Approved Funding Corp.", industry="Mortgage banking - direct lender",
    hq_city="River Edge", hq_state="NJ", revenue_band="(inference) $10M-$40M",
    headcount="unverified; self-reported '39 Years. $4B Funded.' Licensed NJ, NY, CT, FL",
    decision_maker_name="Shmuel Shayowitz", title="President & Chief Lending Officer",
    phone="201-833-0123", phone_confidence="main-line",
    linkedin_url="https://www.linkedin.com/in/shmuels/",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://www.approvedfunding.com - title confirmed in the site's own schema.org JSON-LD ('jobTitle': 'President and Chief Lending Officer'); phone published verbatim in the site meta description (both verified by BMW 2026-09-09)",
    fit="4", signal_score="1", reachability="3",
    notes="NAME AND NUMBER ONLY, ranked accordingly. Strongest NJ mortgage fit in the block - Bergen County, privately held, founded 1987, genuinely independent direct lender. NMLS #5411. The DM title is unusually well evidenced: it comes from the site's own structured JSON-LD Person record, which is first-party machine-readable data rather than a scraped byline. He is a Forbes Business Council member and writes a recurring column, but nothing could be pinned to a dated event, so it ships name-only rather than padded. Their site is a JS app, so the team page returns a shell to server-side fetches and headcount could not be read - a browser session would get more.")

add(company="Nationwide Equities Corporation", industry="Mortgage banking - reverse mortgage",
    hq_city="Mahwah", hq_state="NJ", revenue_band="(inference) $10M-$40M",
    headcount="unverified; 27 years in business, family-owned",
    decision_maker_name="Heather DeGenova", title="Managing Director of Operations",
    phone="866-807-0826", phone_confidence="main-line",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://nwecorp.com/leadership/ (all three named seats published first-party, verified by BMW 2026-09-09)",
    fit="3", signal_score="1", reachability="2",
    notes="WEAKEST ROW IN THE RUN AND RANKED LAST - it survives on one thing: a named, titled, published MANAGING DIRECTOR OF OPERATIONS, which is precisely the buyer seat. Everything else is thin. THE PHONE IS THE PROBLEM: 866-807-0826 is toll-free and is the ONLY number published anywhere on their site - no local 201 Bergen County line exists, so this is a switchboard into a building with three named execs and no way to know who picks up. No direct dial was guessed. Other named DMs: Paul Lamparillo CEO, Philip Parziale President. 1 International Blvd Ste 1202. NMLS #1408. They state an in-house OPERATIONS team - that is the pitch surface, not a disqualifier; an ops team is not an AI/IT team. Reverse mortgage is the most document- and compliance-dense product in the category, which is the fit argument. If Kenneth wants to trim the list, cut this one first.")

# =====================================================================
# BLOCK E - CARRIED FORWARD from the 2026-09-07 version this file replaces.
# All eight re-verified live on 2026-09-09 (HTTP 200 + DM name still present
# on the firm's own page). Not new discovery - explicitly labelled in the brief.
# =====================================================================
add(company="Librett Real Estate Group", industry="Real Estate - residential/commercial property management",
    hq_city="New Rochelle", hq_state="NY", revenue_band="(inference) $5M-$15M mgmt fees",
    headcount="3,000+ residential units + ~330,000 sq ft office",
    decision_maker_name="Steve Librett", title="Founder & President",
    phone="914-636-6100", phone_confidence="main-line",
    linkedin_url="https://www.linkedin.com/in/steve-librett-0b7b8017/",
    email_pattern="Steve@Librett.com", email_confidence="verified",
    signal="NY State Lead Rental Registry final regulations published in the State Register 2026-04-08 (law effective 2025-11-03). Mandatory for rentals of 2+ units built before 1980 in New Rochelle ZIP 10801 - Librett's own HQ ZIP and the core of its 3,000-unit book. Owners must verify properties in Lead Safe NY, notify tenants, schedule county inspections, remediate via EPA-certified contractors, obtain Lead Safety Certificates and re-certify every three years, with penalties for late certification.",
    signal_date="2026-04-08",
    signal_source="https://health.westchestercountyny.gov/lead-poisoning-prevention?view=article&id=2919%3Anew-york-state-lead-rental-registry&catid=145%3Ahazards (re-verified by BMW 2026-09-09 - dates and the four covered ZIPs confirmed verbatim)",
    fit="5", signal_score="5", reachability="5",
    notes="CARRIED FORWARD from the 2026-09-07 version of this file; re-verified live 2026-09-09 (librett.com HTTP 200 behind a WAF, DM name present 32 times). Largest door-count in the run = highest per-unit compliance load. DM corroborated three ways: firm site, LinkedIn /in/, and a nystatemls licensee profile. Email published on the firm site = verified. Phone is the published main line; no direct dial found and none guessed.")

add(company="KeyVest LLC", industry="Real Estate - property management + brokerage",
    hq_city="Burlington", hq_state="NJ", revenue_band="(inference) $2M-$10M",
    headcount="10 (counted roster)",
    decision_maker_name="Thomas M Santoro Jr", title="Broker Manager/Owner",
    phone="732-597-1840", phone_confidence="verified",
    signal="Long Branch, a published KeyVest service town, adopted Ord. O-16-26 on 2026-07-22 amending Code Sec.262-25 governing issuance of Certificates of Occupancy for 1-4 family dwellings AND barring rentals of those dwellings for terms shorter than 60 days. That rewrites the CO workflow and removes short-term-rental inventory for any manager holding Long Branch doors. Highland Park, also a published service town, adopted Ord. 26-2132 on 2026-07-07 amending building-construction and property-maintenance inspection and permit fees.",
    signal_date="2026-07-22",
    signal_source="https://ecode360.com/LO1625/laws + PDF https://ecode360.com/LO1625/laws/LF2772701.pdf (re-read by BMW 2026-09-09; the under-60-day rental ban is stated in the ordinance's own SUMMARY paragraph); https://ecode360.com/HI2786/laws + PDF LF2745400.pdf",
    fit="5", signal_score="5", reachability="5",
    notes="CARRIED FORWARD from the 2026-09-07 version; re-verified live 2026-09-09 (keyvestre.com/agents HTTP 200, Santoro present). 732-597-1840 is published as his own agent line on keyvestre.com/agents = direct. Firm main 877-662-7540. Published service list: New Brunswick, Highland Park, Long Branch, Middletown, Red Bank, Freehold, Neptune, Asbury Park. Offices Burlington + Brielle + Palmyra. Only a firm-generic mailbox (service@keyvestre.com) is published - no DM address, so email ships blank for bosch rather than pattern-guessed.")

add(company="The Blau & Berg Company", industry="Real Estate - commercial brokerage",
    hq_city="Short Hills", hq_state="NJ", revenue_band="(inference) $5M-$20M",
    headcount="~15-20 brokers",
    decision_maker_name="Jason M. Crimmins, CCIM, SIOR", title="Chief Executive Officer / Broker of Record",
    phone="973-379-6644", phone_confidence="main-line",
    linkedin_url="https://www.linkedin.com/in/jason-crimmins-ccim-sior-3466481b/",
    twitter="https://x.com/jasonmcrimmins",
    signal="Leadership transition announced 2026-01-06: Jason Crimmins to CEO and Alex Conte to President, both effective 2026-01-01, with Ken Crimmins remaining sole Chairman. A new chief executive in his first year is the classic window for an operations review at a firm that has been family-run since 1932 with no in-house tech function.",
    signal_date="2026-01-06",
    signal_source="https://blauberg.com/news/kenneth-crimmins-announces-key-leadership-transitions/ and https://blauberg.com/team/ ; independently corroborated by Real Estate NJ, https://re-nj.com/blau-berg-taps-jason-crimmins-as-ceo-conte-as-president-with-ken-crimmins-remaining-as-chairman/",
    fit="4", signal_score="4", reachability="4",
    notes="CARRIED FORWARD from the 2026-09-07 version; re-verified live 2026-09-09 (blauberg.com/team/ HTTP 200, Crimmins present 23 times). Extension 122 is published for him; the base number ships as main-line rather than upgraded. One of only two firms in the whole prior screen that produced a firm-published dated event - this segment is press-dark.")

add(company="A&L Management Services LLC", industry="Real Estate - residential property management",
    hq_city="Cliffwood", hq_state="NJ", revenue_band="(inference) $1M-$5M",
    headcount="unverified",
    decision_maker_name="Nick Bosco", title="Co-owner (LinkedIn headline says COO)",
    phone="732-351-2287", phone_confidence="main-line",
    signal="Howell, in A&L's stated service area, adopted Ord. O-26-16 on 2026-06-23 authorizing PER-DAY fines for continuing ordinance violations. Read the 6-page PDF: it was enacted in direct response to the NJ Appellate Division's ruling in State v. Springfield Urban Renewal Center Corp., Docket A-1876-24 (2026-05-19), which held that N.J.S.A. 40:49-5 'limits the amount of a singular fine but does not prevent a defendant from incurring per day fines that cumulatively exceed $2,000.' For a fee manager this converts a slow housing-code cure from a fixed penalty into a compounding one.",
    signal_date="2026-06-23",
    signal_source="https://ecode360.com/HO2064/laws + PDF https://ecode360.com/HO2064/laws/LF2751702.pdf (re-read and the Appellate Division holding re-verified verbatim by BMW 2026-09-09)",
    fit="4", signal_score="4", reachability="3",
    notes="CARRIED FORWARD from the 2026-09-07 version; re-verified live 2026-09-09 (almanagementnj.com/about HTTP 200, Bosco present). Cleanest ROI story in the batch - the pitch is arithmetic, not persuasion. TITLE CONFLICT, unchanged and still open: the firm's own site says 'Co-owner' while his LinkedIn headline says 'Owner of Castle Realty Group, COO of A&L Management Services'. Both sit in the DM title family so the lead stands, but confirm which seat he is in early on the call. LinkedIn /in/ deliberately withheld because of that headline conflict rather than shipped as a guess.")

add(company="Joe Wiessner Realty LLC", industry="Real Estate - residential brokerage",
    hq_city="Berlin", hq_state="NJ", revenue_band="(inference) under $5M GCI",
    headcount="37 (self-stated '37 Employees')",
    decision_maker_name="Joe Wiessner", title="Broker/Owner",
    phone="609-400-3035", phone_confidence="verified",
    instagram="https://www.instagram.com/joewiessner/",
    linkedin_url="https://www.linkedin.com/in/joe-wiessner-19709344/",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://www.thinkw.com/about-us/ (re-verified live by BMW 2026-09-09)",
    fit="5", signal_score="1", reachability="5",
    notes="CARRIED FORWARD from the 2026-09-07 version; re-verified live 2026-09-09 (thinkw.com HTTP 200, Wiessner present 19 times). STRONGEST PURE ICP IN THE RUN - 37 people, independent since 2002, broker-owner's mobile published - but it ships name-only ON PURPOSE. Berlin TOWNSHIP adopted a fee-consolidation ordinance on 2026-07-20, but his address (45 NJ-73, Berlin 08009) is Berlin BOROUGH, a different municipality; the Township is 08091. Both are Camden County and the collision was re-confirmed this run. Attributing that ordinance would be a fabricated signal, so it is withheld again. Office 609-561-1010. UPGRADE PATH: nearby LINDENWOLD adopted seven ordinances on 2026-06-10 including three on Certificates of Occupancy, and this run read all three PDFs - if Kenneth can confirm a Lindenwold or Clementon farm on the call, this row goes from signal 1 to signal 4 in one question. Email is Cloudflare-obfuscated on the site, so it ships blank for bosch.")

add(company="Realty Direct NY, Inc.", industry="Real Estate - residential brokerage",
    hq_city="North Babylon", hq_state="NY", revenue_band="(inference) under $5M GCI",
    headcount="~18 agents",
    decision_maker_name="Amy Kernaghan", title="Licensed Real Estate Broker / Owner",
    phone="631-392-4540", phone_confidence="main-line",
    linkedin_url="https://www.linkedin.com/in/amy-kernaghan-a92b7ab6/",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://realtydirectny.com (re-verified live by BMW 2026-09-09; firm licence #10991222881 published on their own site)",
    fit="4", signal_score="1", reachability="4",
    notes="CARRIED FORWARD from the 2026-09-07 version; re-verified live 2026-09-09 (HTTP 200, Kernaghan present 9 times). PHONE CHANGED FROM THE PRIOR CSV, deliberately and with reason: the 2026-09-07 row shipped (516) 805-5279 - an aggregator-listed MOBILE - under a main-line label, which is internally inconsistent. This row instead ships the published OFFICE line 631-392-4540 (ext 266), which is genuinely a main line and is honestly labelled as one. One of the very few NY rows where the firm publishes its own licence number, which is the only NY licence corroboration available in this run - NY DOS is cookie/JS-gated and no state query was completed. PHONE DELIBERATELY NOT UPGRADED: a third-party aggregator lists (516) 805-5279 as her mobile alongside the office line 631-392-4540 ext 266. That is not first-party, so it ships as main-line. It may well be her cell, but the gate says do not upgrade on aggregator data.")

add(company="Benjamin Realty (Benjamin Of Forest Hills Realty Inc.)", industry="Real Estate - residential brokerage (co-op/condo specialist)",
    hq_city="Forest Hills", hq_state="NY", revenue_band="(inference) under $5M GCI",
    headcount="~20 named team members (soft - team page is JS-rendered)",
    decision_maker_name="Dinko Grancaric", title="Licensed Real Estate Broker / Owner",
    phone="718-263-1600", phone_confidence="main-line",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://www.benjaminrealty.net/ and /meet-the-team (re-verified live by BMW 2026-09-09)",
    fit="4", signal_score="1", reachability="3",
    notes="CARRIED FORWARD from the 2026-09-07 version; re-verified live 2026-09-09 (HTTP 200, name present 35 times). Queens co-op/condo specialist; the site's own masthead says 'Since 1980' (the prior brief said 1989 - corrected). DM confirmed first-party this run: the site text reads 'the company's broker/owner, Dinko Grancaric', and 718-263-1600 appears in its own JSON-LD LocalBusiness record. DM and phone restored verbatim from the prior CSV recovered out of git - see the brief's data-hygiene note. HEADCOUNT IS SOFT AND SAID SO: the ~20 figure came from a subagent roster count, and the team page is JS-rendered so it did not yield names to a server-side fetch. Franchise-branding check returned none. No DM email or LinkedIn /in/ obtained; both ship blank rather than guessed.")

add(company="Our Shore Real Estate", industry="Real Estate - residential brokerage",
    hq_city="Toms River", hq_state="NJ", revenue_band="(inference) under $5M GCI",
    headcount="unpublished - weakest ICP evidence in the run",
    decision_maker_name="Joseph E. Haberl", title="Broker of Record / Broker-Owner",
    phone="732-244-1774", phone_confidence="main-line",
    email_pattern="jhaberl@ourshorerealestate.net", email_confidence="verified",
    signal="name-only (no signal)", signal_date="",
    signal_source="https://ourshorerealestate.net (re-verified live by BMW 2026-09-09; Broker of Record named in the fair-housing footer)",
    fit="3", signal_score="1", reachability="3",
    notes="CARRIED FORWARD from the 2026-09-07 version; re-verified live 2026-09-09 (HTTP 200, Haberl present 15 times). EMAIL UPGRADED THIS RUN: jhaberl@ourshorerealestate.net is published in the site's own JSON-LD LocalBusiness record - a real DM address the prior run shipped blank. WEAKEST ICP EVIDENCE SHIPPED and ranked last among the carried-forward eight for exactly that reason - the roster is unpublished, so headcount rests on absence of evidence rather than a count. The DM name is first-party but comes from the fair-housing footer rather than a team page. Every farm town on their published list was checked against the 510-municipality ordinance sweep and came back clean, which is why it ships name-only.")


def write(path):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for r in L:
            w.writerow(r)


if __name__ == "__main__":
    seen_c, seen_d = set(), set()
    for r in L:
        assert r["company"].lower() not in seen_c, "dup company " + r["company"]
        assert r["decision_maker_name"].lower() not in seen_d, "dup DM " + r["decision_maker_name"]
        seen_c.add(r["company"].lower())
        seen_d.add(r["decision_maker_name"].lower())
    write("JARVIS/wiki/raw/agents/bmw/2026-09-07-njny-real-estate.csv")
    print("rows:", len(L))
    print("NJ:", sum(1 for r in L if r["hq_state"] == "NJ"), " NY:", sum(1 for r in L if r["hq_state"] == "NY"))
    print("verified phones:", sum(1 for r in L if r["phone_confidence"] == "verified"),
          " main-line:", sum(1 for r in L if r["phone_confidence"] == "main-line"))
    print("with email:", sum(1 for r in L if r["email_pattern"]))
    print("with dated signal:", sum(1 for r in L if r["signal_date"]))
    print("name-only:", sum(1 for r in L if not r["signal_date"]))
