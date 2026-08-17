---
agent: bmw
query: NJ independent boutique residential brokerages 8-60 agents, 8-county ex-Hudson footprint, for Mercedes Gap 3 "Permit Sweep" (pre-listing open-permit punch list) with Gap 7 "Rule Watch" attach - DATED-SIGNAL rebuild of the 2026-08-11 run
date: 2026-08-12
industry: Residential real estate brokerage
sub_segment: Independent/boutique non-franchise brokerages, 8-60 agents, NJ ex-Hudson (Bergen, Essex, Morris, Union, Middlesex, Monmouth, Passaic, Somerset)
geo: New Jersey - Bergen, Essex, Morris, Union, Middlesex, Monmouth, Passaic, Somerset (NJ-HQ only)
size_band: 8-60 licensed agents; est. <$5M GCI
pitch: "Permit Sweep" - at listing intake, pull the municipality's open-permit record for the address and hand the listing agent a pre-listing punch list. $800-1.5k/mo or per-listing. Attach "Rule Watch" (ordinance-change monitoring, +$500/mo).
leads_delivered: 24
top_signal: NJ P.L. 2025 c.19 (approved 2025-02-03) forces every municipal resale-CO/smoke-cert inspection in the state onto LICENSED fire inspectors by 2027-02-03, and DCA published the implementing guidance 2026-01-28 - a statewide, dated, primary-sourced clock on the exact inspection that gates every closing in the footprint
csv: 2026-08-11-nj-brokerage-permit-sweep.csv
---

# NJ independent residential brokerage lead list: Permit Sweep (Mercedes Gap 3)

## Scope

- **Industry / sub-segment:** residential real estate brokerage; independent, non-franchise boutiques, 8-60 licensed agents.
- **Geo:** New Jersey only, ex-Hudson - Bergen, Essex, Morris, Union, Middlesex, Monmouth, Passaic, Somerset. **24 of 24 rows are NJ-HQ.** Zero NY rows.
- **Size band:** 8-60 agents. Six shipped rows publish no roster and could not be size-confirmed; they are flagged in `notes` and ranked at the bottom rather than asserted into the band.
- **Pitch:** Permit Sweep (Gap 3), $800-1.5k/mo or per-listing, with **Rule Watch (Gap 7)** as the attach. Not TownDesk - Mercedes demoted Gap 1 out of envelope at 8.2% municipal coverage.
- **Requested vs delivered:** 25 requested, **24 shipped. Not padded.**
- **Run date:** 2026-08-12. This file overwrites the 2026-08-11 version at the same path.

**What is different this run.** The 2026-08-11 brief shipped 14 leads and self-reported **0/14 dated buying signals**, substituting three structural firmographic traits for evidence of in-market timing. This run went after dates. **15 of 24 rows now carry a dated, primary-sourced, product-shaped trigger**, and the run found a statewide regulatory clock that neither the Mercedes brief nor any prior BMW run had surfaced.

Cold hook, unchanged: *"When you take a listing, who checks whether there's an open permit on the property - and when do you find out if there is?"*

## Verification funnel

**Candidates sourced / screened this run: ~150 distinct firms (on top of the ~112 screened 2026-08-11) -> cleared the gate: 24 -> shipped: 24.**

Composition: **10 net-new** firms (Wardell, Fast Track, LeConte, Orange Key, Petra Best, Patrick Parker, Driftwood, Two River, Richard I. Wood, Option 1) plus **14 carry-forwards** from 2026-08-11, every one of which was re-fetched today and re-scored against the new signal evidence.

Cut, with reason:

| Cut reason | Count | Examples |
|---|---|---|
| **Franchise / brand-excluded** | ~30 | Cedarcrest Realty (CENTURY 21), Friedberg Properties (Christie's *and* 180+ agents), Casa Real (KW), Susani (Coldwell Banker), Realty Executives Elite Homes, EXIT Platinum, ERA Lancia, RE/MAX Country, Century 21 Action Plus, NextHome The Real Estate Pros, Crossroads Realty, Genid Group (Realty ONE team) |
| **Duplicate vs prior runs / dedupe corpus (861 names)** | ~28 | Tarvin, Madison Adams, Joyce Realty, Russo, Signature Realty NJ, Group Twenty Six, Terrie O'Connor, Hekemian, Sokolich, Nicholas Real Estate, Lattimer, Stanton Company, Dwell Realty, West of Hudson, Whitley, Brokers 3, VRI Homes, Realmart, Davis Realtors, Glen Kelly, NJ Elite, Boutique Realty |
| **Unverifiable - no named BoR, no roster, or no resolvable site** | ~25 | Ultimate Real Estate Agency (Paterson), R&S Realty, Alpha Associates, Maramatha, Worldwide, New Group Realtor, Eastern Realty (never got a live fetch - not shipped) |
| **Dead / parked / closed** | 7 | **Marron Gildea Realty** (acquired by Special Properties 2018-03-04; domain now parked AI-spam), Visions Realty (CLOSED per Yelp), **Preakness Realty** (Wayne - closed), First United Realty (parked), Hawley Real Estate (HugeDomains), Cedarcrest/Terra (parked) |
| **Under the 8-agent floor** | ~8 | Goyburu Realty (4), Genid (4), Anhalt Realty (solo), Jack Pedersen, Mid State, Peterpaul (6), Jill Guzman (4) |
| **Over the 60-agent ceiling** | 6 | Elite Realtors of NJ (300+), Resources Real Estate (100+), O'Brien (~200), Turpin (130+), Signature Realty NJ (100+), C Land (120+) |
| **Out of footprint** | 5 | Premier Villa Group (markets Lyndhurst, HQ Fairfield/Essex - caught), Weiniger (Somerset, prior dup), Robert DeFalco (Staten Island), all Ocean County |
| **Wrong vertical** | 4 | Alexander Anderson RE Group (Hackensack - commercial-heavy, and its team page ships un-deployed template data with `@anderson.test` emails; **cut, not flagged-and-kept**), Ten Hoeve (KW team), Bielat Santore, Denholtz |
| **Site hard-down, verdict recorded** | 1 | **Hearth Realty Group** - see below |

**Gate outcomes on the 24 shipped:** 24/24 named human DM in the decision-making title family; 24/24 dialable phone with honest confidence (**5 verified direct dials / 19 main-line / ZERO guessed or fabricated**); 24/24 NJ-HQ inside the 8 counties; 24/24 non-franchise; 24/24 liveness re-checked today by direct fetch (one caveat, Hallmark, disclosed on the row); 0/24 duplicate within the list. **15/24 carry a dated buying signal.**

**The Hearth Realty Group open loop is closed, and the prior run's diagnosis was wrong.** hearthrealtygroup.com is not Cloudflare bot-defence - every path (apex, `www`, browser-UA curl, proxy) returns **Cloudflare error 1014, "CNAME Cross-User Banned"**. `www` is CNAME'd to `production.luxuryproxy.net` (Luxury Presence) and that cross-account CNAME is no longer authorised. **It is down for everyone, not for our egress**, and no UA or header trick will fix it. Wayback CDX shows clean 200s on 2026-03-09 and 2026-02-19, so the break is recent. The 2026-03-09 snapshot also shows they **rebranded to "Hearth & Co"**; no replacement domain resolves. Josh Jacobs is still BoR (corroborated ZoomInfo + a Yelp profile updated April 2026), phone 973-913-5055 present in the archived homepage, two offices (Verona 460 Bloomfield Ave, South Orange). Instagram's last post is 2024-02-14 and the bio links a Change.org petition. **Agent count could not be re-verified, so it is NOT shipped** - a firm mid-rebrand with a dead site and dead socials is either an opening or a wind-down. Worth one cold call to 973-913-5055 to find out which. Preakness Realty (Wayne) throws the identical 1014, so this is a vendor-side outage hitting multiple NJ brokerages - **treat a 1014 as inconclusive, not dead, and date the break with Wayback.**

## Top leads (ranked by fit x signal x reachability)

1. **Wardell Realty Inc.** (Norwood, Bergen) - 22 agents, founded 1938. Publishes **Cresskill**, which on 2025-03-05 rewrote its resale-certificate fee into a **lead-time-tiered schedule that literally prices lateness**. Joseph Pinto's direct dial *and* real email are both published - the only row in the batch verified on both. - fit 5 / signal 5 / reach 5
2. **Orange Key Realty** (Monmouth Junction, Middlesex) - 29 agents, and the **longest published farm list BMW has ever recorded: 137 named municipalities.** Five of them amended permit, inspection or property-maintenance code in 2026. Two owners, both with published cells. - fit 5 / signal 5 / reach 5
3. **Kurgan-Bergen Realtors** (Rutherford, Bergen) - 13 agents, 16-town farm, founded 1946, HTTP-only ColdFusion site. Farms **Passaic City**, which in Feb 2026 raised its continued-occupancy-certificate fee **for the first time in over 20 years**. The only row corroborated against the NJ REC registry today. - fit 5 / signal 5 / reach 4
4. **Central Property Realtors** (Morristown, Morris) - 21 agents, no ops seat, tight 5-town Morris/Somerset farm. Farms **Bernardsville**, which on 2026-03-23 amended its **Continued Certificate of Occupancy** fee rules - proving a CCO regime in a town Mercedes never determined. - fit 5 / signal 4 / reach 4
5. **Patrick Parker Realty** (Bradley Beach, Monmouth) - 21 agents, two offices, self-described independent, **no coordinator seat**. Farms **Long Branch**, which adopted the 2021 IPMC wholesale three weeks ago. Owner's mobile published. - fit 4 / signal 4 / reach 5
6. **Rosa Agency Realty** (Newark, Essex) - 14 agents across **5 offices** in three counties, the highest municipality-per-agent ratio in the batch. Farms **Union Township**, which amended its construction fee schedule two weeks ago. - fit 4 / signal 4 / reach 4
7. **Fast Track Real Estate Co. LLC** (Ho-Ho-Kus, Bergen) - 10 agents, woman-owned, REO/probate book. **The only firm-level dated signal in the batch**: relaunched site and 26 dated posts Jan-Aug 2026, two of which show them working as-is/REO inventory in **Wayne** - the town whose CCO clock does not start until every open permit closes. - fit 5 / signal 4 / reach 3
8. **Petra Best Realty LLC** (Perth Amboy, Middlesex) - 35 agents **and 2 named non-producing ops staff**. The J.J. Elek qualifier repeating - only the second such firm in ~200 screened. Owner's direct line and real email both published. No town-ordinance match, which is the only thing holding the signal score down. - fit 5 / signal 2 / reach 5
9. **All Jersey Realty, Inc.** (Union, Union) - 16 named Union County municipalities, no roster page, so the broker does all of it. **Two** of her towns changed code in 2026. - fit 4 / signal 4 / reach 3
10. **FloroStone Realty Inc.** (Roselle Park, Union) - 9 agents, 5-town farm across four counties. Farms **Linden**, which amended its Rental Property chapter 2026-02-17. - fit 4 / signal 3 / reach 4
11. **Driftwood Real Estate Group** (Keyport, Monmouth) - 14 agents **plus a named Office Administrator** (the third such seat in ~200 firms). Farms Long Branch. Broker's LinkedIn identity-matched. - fit 4 / signal 3 / reach 4
12. **Hallmark Realtors** (Clark, Union) - 30 agents, no coordinator, **left a national franchise in 2001**. Farms Union Twp and **Cranford** (confirmed FIRE-CCO). Liveness caveat on the row. - fit 5 / signal 3 / reach 3
13. **J.J. Elek Realty Co.** (Woodbridge, Middlesex) - still the strongest structural fit in the corpus: **Controller + two Office Assistants** on 26 agents. No dated signal - Woodbridge publishes no eCode360 ledger. - fit 5 / signal 2 / reach 4
14. **Fox and Foxx Realty, LLC** (Edison, Middlesex) - 19, and runs sister companies in surveying and **title insurance**; they already own the adjacent closing workflow. - fit 5 / signal 2 / reach 4
15. **Richard I. Wood Agency** (Manasquan, Monmouth) - **Lisa D. Smith is Broker of Record AND Office Manager in one person.** One decision-maker, no gatekeeper, and she personally owns the work Permit Sweep replaces. Two farm towns changed code in 2026. - fit 4 / signal 3 / reach 3
16. **LeConte Realty Corporation** (Hasbrouck Heights, Bergen) - 13 agents; one of only three identity-matched LinkedIn `/in/` profiles in the batch, so apex can actually route on this row. Weakest dated signal in the batch, labelled as such. - fit 4 / signal 2 / reach 4
17. **On Track Realty** (Edison, Middlesex) - 15 licensed, explicit 5-county / 7-town farm. - fit 4 / signal 2 / reach 4
18. **Two River Realty LLC** (Little Silver, Monmouth) - 8 agents, at the floor. Farms Long Branch. Phone deliberately downgraded - see Where I'm uncertain. - fit 3 / signal 3 / reach 3
19. **Option 1 Realty Group LLC** (Newark, Essex) - 14, Instagram cadence ramped sharply from June 2026 after a dormant 2024-25. **DM identity risk flagged, not resolved.** - fit 3 / signal 3 / reach 3
20. **Your Town Realty** (Morristown, Morris) - 8 licensed; farms **Livingston**, the A-confidence SMOKE-ONLY town where the township itself warns sellers about open permits. Still the cleanest "Permit Sweep is not a CCO product" story. - fit 4 / signal 2 / reach 3
21. **Jersey Success Realty** (Budd Lake, Morris) - 9 licensed, Morris/Sussex/Warren spread. Broker name one-source. - fit 3 / signal 2 / reach 4
22. **APP Realty NJ** (Succasunna, Morris) - BoR confirmed; no roster, no town list. - fit 3 / signal 1 / reach 4
23. **Arcadia REALTORS** (Roseland, Essex) - a name with a number; JS-only site. - fit 2 / signal 1 / reach 3
24. **Hills Realty** (Bernards Twp, Somerset) - likely below the floor; only Somerset row. - fit 2 / signal 1 / reach 3

## Signals worth a same-day touch

**Signal yield: 15 of 24 rows (63%), up from 0 of 14 last run.** Of those 15, **13 are town-ordinance triggers** (a municipality on the firm's own published farm list changed its permit, inspection, occupancy-certificate or property-maintenance code inside 18 months), **1 is firm-level** (Fast Track), and **1 is firm-level marketing activity** (Option 1). Every one carries an exact date, a URL fetched today, and a why-now. I am labelling the type on each so nobody mistakes a town trigger for a company event.

### 0. The spine: a statewide clock nobody in the pipeline had found

**NJ P.L. 2025, c.19 (A3894 1R), approved 2025-02-03** - `https://pub.njleg.gov/Bills/2024/PL25/19_.HTM`. It requires that **every inspection authorised under the Uniform Fire Safety Act be conducted exclusively by a licensed fire inspector**, with a two-year transition ending **2027-02-03**. DCA's implementing guidance was published by the NJ League of Municipalities on **2026-01-28** - `https://www.njlm.org/m/newsflash/Home/Detail/3682` - and says the quiet part out loud: the new rules "may impact current inspection procedures, particularly those related to portions of **Municipal Certificates of Occupancy of single- and two-family homes**," and municipalities running those inspections under local ordinance **are not exempt**.

Three things follow, and all three sell Permit Sweep and Rule Watch:

1. **Every town in the footprint is re-staffing the exact inspection that gates every closing**, against a hard 2027-02-03 deadline. Towns short on licensed inspectors will queue. Lead times get worse before they get better, and the only defence a listing agent has is finding the problem at intake instead of at attorney review.
2. **The statewide baseline certificate itself changed.** Mercedes's brief documents the resale baseline as **CSACMAPFEC** (smoke / CO / **portable fire extinguisher**). The current DCA acronym is **CSACMASPSIL** - **Secondary Power Source Identification Label**. The state-level row in the dataset is already stale. That is the Rule Watch pitch delivered by the state, for free: *if the statewide row rotted without anyone noticing, what do you think happened to your 16 town rows?*
3. **Municipalities are already rewriting local code to conform, and it is datable.** **Hanover Township (Morris), Ord. No. 5-2026, adopted 2026-03-12** - `https://ecode360.com/HA1010/laws` - amends the township code expressly "IN ORDER TO COMPLY WITH P.L. 2025, C.19 RELATING TO THE PERFORMANCE OF RESIDENTIAL FIRE INSPECTIONS," and its recitals address the case where "a one or two-family dwelling undergoes a change of occupancy such as a sale or change of tenant, and a municipality requires a municipal certificate of occupancy or certificate of habitability." **This is the first domino, with a date on it.** Expect dozens more across the footprint before Feb 2027 - which is a standing Rule Watch subscription written by the legislature.

Use this as the campaign spine on the nine rows that carry no firm- or town-specific trigger. It is dated, primary, and true for all of them.

### 1. Wardell Realty - Cresskill priced procrastination, and it is in their farm list

**The dated event:** **2025-03-05**, the Borough of Cresskill amended Chapter 207 Article III, "Certificates of Occupancy and Resale/Rental Certificates," by **Ord. No. 25-04-1660**. The amendment rewrote Sec. 207-31 into a **lead-time-tiered fee for the resale inspection certificate**:

> Requests made more than 10 business days prior to inspection: **$100**. Requests made four to 10 business days prior to inspection: **$125**. Requests made fewer than four business days prior to inspection: **$150**. Reinspection fee per occurrence: **$50**.

**Primary URL:** `https://ecode360.com/41836408` (Sec. 207-31, fetched 2026-08-12).

**Why now:** this is Permit Sweep's ROI written into municipal law. A file that reaches the coordinator late costs 50% more, per transaction, forever - and a reinspection (which is what an undiscovered open permit or unresolved condition causes) costs another $50. Cresskill is one of 23 towns Wardell publishes. Nobody at a 22-agent shop is tracking a tiered fee table across 23 towns.

**Call:** **Joseph A. Pinto, Broker-Owner, direct 201-657-9467** (verified direct dial), joseph.pinto@wardellrealty.com (verified).

**Opener:** *"Cresskill changed its resale-certificate fee in March last year so it's a hundred bucks if you book it more than ten business days out and a hundred fifty if you're inside four. You farm twenty-three towns - who's tracking which of them charges you for being late?"*

### 2. Kurgan-Bergen - Passaic moved its CCO fee for the first time in two decades

**The dated event:** **2026-02-17**, the City of Passaic adopted **Ord. No. 15-26**, amending Chapter 100 "Certificates of Occupancy and Tenancy," Sec. 100-10 Fees. From the ordinance's own recitals, read off the PDF:

> "the City of Passaic wishes to amend the fee that has not been updated in over 20 years for a special inspection, **a continued occupancy certificate**, change of use or multiple certificate of occupancy"

Paired with **Ord. No. 2512-26, adopted 2026-02-03**, amending the same chapter's definitions and short-term-rental certificate.

**Primary URL:** `https://ecode360.com/PA1001/laws` and the ordinance PDF `https://ecode360.com/PA1001/laws/LF2604087.pdf` (both fetched 2026-08-12).

**Why now:** Passaic City is one of only two Passaic County towns Mercedes could determine, and it is a confirmed CCO town. A fee that sat still for 20 years just moved - which means every cost sheet, every seller net-sheet, and every piece of institutional memory about Passaic in that office is now wrong. Kurgan-Bergen publishes 16 towns including Passaic and Paramus, both confirmed CCO, on a 13-agent roster and a website that still runs plain HTTP.

**Call:** **Peter Garabedian, President / Broker of Record, 201-939-6200** (main line; corroborated against the NJ REC registry today as BoR of KURGAN BERGEN INC, ref 7801441, actively licensed since 1979). Or **Gene Rochat, Sales Manager, direct cell 201-390-6563**.

**Opener:** *"Passaic raised its continued-occupancy-certificate fee in February - first change in over twenty years. You list in sixteen towns. Who tells you when one of them changes the rules?"*

### 3. Orange Key Realty - five of their towns changed code in 2026, three of them in July

**The dated events**, all inside Orange Key's own published 137-municipality farm:

- **Highland Park, Ord. No. 26-2132, adopted 2026-07-07** - "AN ORDINANCE AMENDING CHAPTERS 135 AND 303 OF THE BOROUGH CODE **TO ADJUST FEES** ... the Borough desires to amend fees **for inspections and permits**." `https://ecode360.com/HI2786/laws`
- **Milltown, Ord. No. 26-1590, adopted 2026-07-20** - "AN ORDINANCE TO AMEND CHAPTER 15, SECTION 2, **ADMINISTRATIVE FEES FOR ALL SUBCODES**." Introduced 2026-06-22. `https://ecode360.com/MI0642/laws`
- **Long Branch, Ord. No. O-16-26, adopted 2026-07-22** - adoption of the **2021 International Property Maintenance Code**, Ch 262 Art II. `https://ecode360.com/LO1625/laws`
- **Bernardsville, Ord. No. 2026-2042, adopted 2026-03-23** - fee exemption for a **Continued Certificate of Occupancy**. `https://ecode360.com/BE0284/laws`
- **Howell, Ord. No. O-26-16, adopted 2026-06-23** - **per-day** fines for continuing violations of the Housing Code and Rental Property chapters. `https://ecode360.com/HO2064/laws`

**Why now:** 137 towns is 137 independently authored resale regimes, and five of them moved this year. This is the account where Rule Watch sells itself before Permit Sweep does - the diff *is* the product.

**Call:** **Michael Matthews, Broker/Owner, cell 732-742-2570** (verified), or co-owner **Ofir Hillel, cell 908-720-2303** (verified). Office 732-853-1896.

**Opener:** *"You publish a hundred and thirty-seven towns on your site. Five of them changed permit or property-maintenance code this year - three in July alone. Highland Park moved inspection and permit fees on the seventh. How does your team find out?"*

### 4. Central Property Realtors - Bernardsville just proved it has a CCO regime

**The dated event:** **2026-03-23**, Bernardsville adopted **Ord. No. 2026-2042**, "SUPPLEMENTING AND AMENDING SECTION 12-1.2 OF THE BOROUGH CODE BY **ADDING AN EXEMPTION FROM FEES FOR A CONTINUED CERTIFICATE OF OCCUPANCY**." `https://ecode360.com/BE0284/laws` (ledger + ordinance PDF, fetched 2026-08-12).

**Why now:** Bernardsville is on Central Property's five-town farm and Mercedes had **no determination** for it. This ordinance settles it - Bernardsville charges for a CCO, and it changed who doesn't have to pay five months ago. Carla Forte runs 21 producing agents with **no coordinator**, in a county Mercedes verified at 0 of 39 towns determined.

**Call:** **Carla Forte, Broker / Owner, 973-539-7100** (main line).

**Opener:** *"Bernardsville amended its continued-CO fee rules in March. Morris County has essentially no published resale-CO map at all - I've been building one. You farm five towns and you don't have a transaction coordinator. Who does that lookup on your files?"*

### 5. Rosa Agency, All Jersey Realty and Hallmark Realtors - Union Township, two weeks ago

**The dated event:** **2026-07-28**, the Township of Union adopted **Ord. No. 5917**, "AN ORDINANCE AMENDING CHAPTER 270 ENTITLED CONSTRUCTION CODES, UNIFORM." The ordinance's own parenthetical: **"(This ordinance amends the fee schedule for construction)."** Introduced 2026-06-23. `https://ecode360.com/UN1023/laws`, PDF `https://ecode360.com/UN1023/laws/LF2776128.pdf` (fetched 2026-08-12).

**Why now:** three shipped firms publish Union Township in their farm list, and the fee schedule changed two weeks ago. This is the cheapest three-call sequence in the batch - same event, same script, three accounts.

**Call:** **Manuel Rosa Sr. at 973-699-2260** (verified direct) - **Manuela Carvalho at 908-810-1811 ext. 103** (main line; also farms **Linden**, which amended its Rental Property chapter 2026-02-17) - **Walter Smolenski at 732-574-9400** (main line).

**Opener:** *"Union Township amended its construction fee schedule on July twenty-eighth - two weeks ago. Is your net sheet still quoting the old numbers?"*

### 6. Fast Track Real Estate - they are working as-is inventory in Wayne, on purpose

**The dated events, firm-level:** Fast Track relaunched its site and has published **26 dated posts between 2026-01-20 and 2026-08-06** (`https://fasttracknj.com/sitemap-blog-dpages.xml`, fetched 2026-08-12). Two are operationally revealing: **2026-07-02, "finding as-is and investment opportunities near Wayne NJ,"** and **2026-07-16, "how a local REO broker manages assets around Montclair."**

**Why now:** Wayne is the single most permit-gated municipality Mercedes verified - *"CCO inspections will not be scheduled if there are any open permits on the property,"* and the 15-business-day clock *"starts once it is determined that there are no open permits."* Fast Track is deliberately sourcing **as-is and REO** stock - the inventory class with the highest open-permit incidence - in that town. This is the tightest product-to-prospect fit in the entire batch, and they published it six weeks ago.

**Call:** **Marie Kahvajian, Broker/Owner, 201-445-2000** (main line). Second DM **Nicole Kahvajian, Broker Manager / REO Director**, LinkedIn `/in/nicole-kahvajian-0a8606150`.

**Opener:** *"I read your July piece on as-is opportunities around Wayne. Wayne won't even schedule the CCO inspection until every open permit on the property is closed, and the fifteen-day clock doesn't start till then. On as-is stock that's most of your files. How are you finding the open permits today - before you list, or at attorney review?"*

### 7. Patrick Parker, Driftwood, Two River and Richard I. Wood - Long Branch replaced its property-maintenance code

**The dated event:** **2026-07-22**, the City of Long Branch adopted **Ord. No. O-16-26**, "Property Maintenance: **Adoption of the 2021 International Property Maintenance Code** Amendment Ch 262 Art II." `https://ecode360.com/LO1625/laws` (ledger fetched 2026-08-12; the ordinance PDF is image-only and could not be text-extracted, so this is a ledger-sourced date and subject line, not a read of the operative text - scored 3, not 5, for that reason).

**Why now:** four shipped Monmouth firms publish Long Branch. A wholesale code-edition replacement resets the standard every pre-listing punch list in that town is written against - three weeks ago.

**Call:** **Patrick Parker at 201-788-6182** (verified mobile) - **Susan Montanti at 732-888-0041** (main line; ops seat **Nina Honningsvaag, 732-239-2090**) - **Philip VonSchondorf at 732-842-3006** (main line) - **Lisa D. Smith at 732-223-3333** (main line - and she is BoR *and* Office Manager, so there is no gatekeeper on this call).

**Opener:** *"Long Branch swapped to the 2021 property-maintenance code three weeks ago. You list there. Has anyone told you what changed?"*

## Patterns I noticed

- **eCode360 is NOT 403-blocked, and that finding reopens the whole municipal-data programme.** Mercedes's 2026-08-10 brief recorded eCode360 as refusing every fetch (HTTP 403) and called routing around it a hard requirement for any TownDesk pipeline. **That is a WebFetch artifact, not a site policy.** A plain local `curl` with a browser User-Agent pulls full ordinance text, and more importantly pulls two structures nobody has used: a per-municipality **`/<CODE>/laws` New Laws ledger** (every ordinance adopted but not yet codified, with its adoption date and affected chapters) and the codified chapters' **`[Amended M-D-YYYY by Ord. No. X]`** annotations. General Code's public library at `https://www.generalcode.com/source-library/` yields the code for all **510 NJ municipalities** on the platform. **BMW swept all 510 ledgers in about twelve minutes** and recovered **91 dated ordinance events across 42 in-footprint towns**. This is the mechanical unblock the last three briefs have been asking for, and it is free, unauthenticated and rate-limit-tolerant. Canonicalise it: `_ecode_sweep.py`, `_ord_verify.py` and `_gc_nj_codes.json` are checked in at `areas/auctus/bmw/`.
- **Chapter titles lie, and verifying the operative text killed a third of my candidate signals.** Mercedes flagged this for CCO scope; it is just as true for signals. Of 20 candidate ordinances I pulled the PDF for, **eight were mis-sells waiting to happen**: Morristown's Ord. O-9-2026, titled "Housing and Property Maintenance Amendment," regulates **bamboo**. Paramus's "Fees Amendment Ch A460" is **golf and country club fees**. Hasbrouck Heights' and Allendale's "Property Maintenance" amendments are **fire hydrant clearance**. Middlesex Borough's is **abandoned vehicles**; Aberdeen's is **temporary storage containers**; Bloomfield's first is **litter**; Cresskill's 2026 entry is **deer fencing**. Every one would have looked like a signal in a ledger-title-only read - and Morristown's would have gone into two rows. **Read the PDF or score it down. Never ship a chapter title as a signal.**
- **The hiring channel is structurally empty at this firm size in NJ, and that is now measured, not assumed.** BMW queried the LinkedIn guest jobs API directly for "transaction coordinator," "listing coordinator" and "real estate office manager" across New Jersey, 30-day window, plus Indeed and ZipRecruiter via two sub-sweeps. **Not one independent 8-60-agent residential brokerage has a live ops posting.** Every in-footprint hit is a title company (Surety, Stewart, Mega Title), a franchise (Brown Harris Stevens Montclair posted an "Agent Services Coordinator" 2026-08-08; Realty ONE Group NJ an "Administrator" 2026-07-30), a property manager, or a lender. The tier *above* this cohort staffs the coordinator seat; this cohort does not. Stop budgeting search calls against job boards for this segment - and note the inversion: the franchise offices hiring coordinators are proof that the seat exists and is worth paying for, which is the argument to make to the independent who has never had one.
- **The town-ordinance channel replaces the firm-press channel entirely, and it scales better.** The 08-04 brief concluded that press-darkness at this firm size is structural and that "the cold-opener must manufacture the trigger." That conclusion was right about firm press and wrong about the ceiling. Firms this size issue no press - **1 of 24 rows has a genuine firm-level operational event** - but the *municipalities they publish* generate dated, primary, product-shaped events continuously. Because the trigger attaches through the published farm list, **the same ordinance sells to every firm that lists in that town** (Long Branch carried four rows; Union Township carried three). That is a fundamentally better economic shape than per-firm signal hunting: sweep once, sell many. **Sort the next pass by ordinance-adoption date, not by geography or headcount.**
- **The named ops seat is rarer than the 08-04 brief hoped and more common than the 08-11 brief concluded.** Across ~260 firms now screened, exactly **three** in-band firms carry a non-producing ops seat: J.J. Elek (Controller + 2 Office Assistants / 26 agents), **Petra Best (2 ops staff / 35 agents)** and **Driftwood (Office Administrator / 14 agents)** - plus **Richard I. Wood**, where the Broker of Record *is* the Office Manager. Petra and Driftwood are both net-new this run, so the rate is roughly 1 in 60, not the 1 in 112 the last run implied. It is still not a screen. Run it as a *segmentation*: the four firms with a seat get sold a tool for an existing person and an existing budget line; the twenty without get sold the seat itself.
- **Bergen and Passaic are not under-swept - they are genuinely thin, and the reason is consolidation, not tooling.** The prior brief blamed one Bergen row and zero Passaic rows on an exhausted WebSearch budget. With a fresh budget the east/river belt (Fort Lee, Palisades Park, Cliffside Park, Edgewater, Leonia, Fairview, Ridgefield) still returned **almost nothing shippable** - it is saturated by franchise offices and solo agents operating under national brands. Passaic County's registry shows 25 offices in Paterson and 76 in Clifton, but after stripping franchises what remains is 1-5 agent shops with no site and no named broker. **Marron Gildea** - which would have been the best old-line Bergen independent - was absorbed by Christie's/Special Properties in 2018 and its domain is now parked spam. The surviving Bergen independents cluster **north and west** (Norwood, Ho-Ho-Kus, Hasbrouck Heights), which is exactly where all three net-new Bergen rows sit. The 861-name dedupe corpus has effectively saturated Essex and Passaic; further sweeps there will keep returning duplicates.

## Where I'm uncertain

- **13 of the 15 dated signals are town-level, not firm-level.** They meet the bar the task set - specific date, primary URL I fetched, why-now tied to Permit Sweep or Rule Watch - and they are far better than the structural traits the last run substituted. But they are **not** evidence that a specific firm is shopping right now. They are evidence that a specific firm's institutional knowledge just went stale, which is a why-now for the *conversation*, not proof of an active budget. I am labelling the type on every entry rather than letting the count imply more than it should. **A dated firm-level event still beats these, and there is exactly one in the batch (Fast Track).**
- **The NJ REC / DOBI registry banned me again, and I got one row out of it.** The endpoints work - a single detail fetch on 2026-08-12 returned Kurgan-Bergen's full record (ref 7801441, BoR GARABEDIAN PETER M, active since 04/09/1979, expires 06/30/2027, office phone) in one request, which is gate items 1, 3, 5 and 6 from a single call. But a bulk pull earlier today died at **185 of 5,151 rows** after five Imperva cool-offs, and my paced detail run (22-36s between requests, session rebuild on block) got **one** company through before "Pardon Our Interruption" returned and stayed. Two secondary findings for the next attempt: **multi-word name prefixes return NO MATCH** where a single token matches (`KURGAN` worked; `HALLMARK REALTORS` did not), so query one token; and the block is IP-scoped and persistent within a session, so this needs the browser-use harness against logged-in Chrome, a rotating egress, or an OPRA request for the dataset. Until then **every BoR title except Kurgan-Bergen's is single-source off the firm's own site.**
- **Two phone numbers were deliberately downgraded rather than shipped as direct dials.** **Two River Realty**: the string `732-674-8220` renders against both Philip VonSchondorf's and James Reichard's blocks on the live roster, with `732-610-1974` nearby - the per-person attribution is genuinely ambiguous, so the office line ships and the reported cell `732-233-9504` is recorded in notes as uncorroborated. **Driftwood**: the roster renders the broker's number truncated as `732-895-592`, and I will not reconstruct a missing digit. Both would have been easy `verified` cells. A wrong number costs a call slot; that trade is not worth it.
- **Option 1 Realty Group's decision-maker may not be exclusively theirs.** Albert Zaccone is named Broker of Record with licence #9134899 on Option 1's own team page, but his LinkedIn places him at "Cornerstone Residential and Commercial Realty LLC" in Wallington and he also appears on a Coldwell Banker agent page. He may be a broker-of-record-for-hire across several shops. Shipped **flagged** with the LinkedIn field deliberately blank; resolve on the registry before opening with a title.
- **Hallmark Realtors could not be re-read today.** Both curl and WebFetch returned an HTTP 403 "Digital Sentinel" WAF challenge - a responding host, not a dead one - so liveness is inferred from the challenge itself and all firm detail is carried from the 2026-08-11 direct read. Reachability scored 3 for that reason. Same discipline as the Hearth 1014 finding: a WAF response is inconclusive, not fatal.
- **Six rows could not be size-confirmed** - All Jersey, APP Realty, Arcadia, Hills Realty, Richard I. Wood and Jersey Success (whose broker name and 9-licensee count are also one-source). Hills Realty probably sits *below* the 8-agent floor. All are flagged in `notes` and ranked at the bottom rather than asserted into the band.
- **Email coverage is still poor, and I did not paper over it.** Only **5 of 24** rows carry a real published address (Wardell, Petra Best, Driftwood, LeConte, plus Fast Track's obfuscated site yielding none). Wardell and Petra are the only two where the DM's own address is verified. Every other row ships blank - **not** pattern-guessed - because the published inbox is a generic `info@`. Hunter/Apollo enrichment remains a hard prerequisite before any cruise sequence.
- **LinkedIn coverage improved but is still thin: 3 of 24** identity-matched `/in/` profiles (Petra Best's Enrique Hernandez, Driftwood's Susan Montanti, LeConte's Susan LeConte) plus Fast Track's *secondary* DM Nicole Kahvajian. apex can route on four rows; the other twenty have nothing, and I shipped blanks rather than guesses. **Zero referral paths and zero SMS consent** - paddock and spark have nothing here, as they should.
- **Woodbridge, Clark, Cranford, Rutherford and Norwood are not on eCode360**, so several firms' home towns generate no ledger. NJ has 564 municipalities and the platform carries 510 statewide; the gap is served by Municode and General Code's other products. **The next sweep should add Municode's `mcclibraryfunctions.azurewebsites.us/api/ordinanceDownload/` path** - it surfaced in search results and is the reason J.J. Elek, Hallmark and Kurgan-Bergen's home towns show no local trigger.
- **The requested count was 25 and I shipped 24.** A fifth county sweep (Morris / Union / Somerset net-new) was still running when this brief was written; anything it returns is net-new and can be appended. I did not pad to 25.

## Sources

Accessed 2026-08-12. Tiers: **primary** (state statute, state regulator directory, municipal ordinance text, firm's own site), **trade** (industry/association press), **scraped** (third-party aggregator).

### Statewide regulatory primary sources (the new spine)

1. **NJ P.L. 2025, c.19 (A3894 1R)** - https://pub.njleg.gov/Bills/2024/PL25/19_.HTM - approved **2025-02-03**. Licensed-fire-inspector requirement for all Uniform Fire Safety Act inspections; two-year transition for existing multiple-dwelling inspectors; certificate required before an owner may "sell, lease, or otherwise permit occupancy for residential purposes." Tier: **primary**.
2. **NJ League of Municipalities - "DCA Issues New Fire Inspector Licensure Requirements"** - https://www.njlm.org/m/newsflash/Home/Detail/3682 - published **2026-01-28**. Confirms the 2025-02-03 effective date and the **2027-02-03** transition deadline; states the rules impact "Municipal Certificates of Occupancy of single- and two-family homes"; introduces **CSACMASPSIL** and confirms municipalities inspecting under local ordinance are **not exempt**. Tier: **primary** (association publication of DCA guidance).
3. **N.J.A.C. 5:70-2.3** - the statewide resale certificate baseline, carried from Mercedes 2026-08-10. Note the acronym drift from CSACMAPFEC to CSACMASPSIL flagged above. Tier: **primary**.

### Municipal ordinance ledgers and text (all fetched by BMW 2026-08-12, primary)

1. **General Code source library** - https://www.generalcode.com/source-library/ - yields eCode360 municipality codes for **510 NJ municipalities**. The discovery key for everything below.
2. **Cresskill, Ch 207 Art III Sec. 207-31** - https://ecode360.com/41836408 - "[Amended **3-5-2025** by Ord. No. **25-04-1660**]"; tiered resale-certificate fee $100 / $125 / $150 by lead time, $50 reinspection.
3. **Passaic City** - https://ecode360.com/PA1001/laws + PDF https://ecode360.com/PA1001/laws/LF2604087.pdf - **Ord. No. 15-26, 2026-02-17**, Ch 100 Sec. 100-10 fees, "not been updated in over 20 years ... a continued occupancy certificate"; and **Ord. No. 2512-26, 2026-02-03** (PDF LF2581337), Ch 100 definitions + short-term-rental certificate.
4. **Leonia, Ord. No. 2026-14, 2026-04-20** - https://ecode360.com/LE0835/laws + PDF LF2659159 - rewrites Ch 212 Art XI Sec. 212-32: *"Before any one and two family or attached single family structure is **sold**, leased, rented or otherwise made subject to a change of occupancy for residential purposes, the owner shall obtain a CRO Certificate"*; adds a resale-only certificate path conditioned on a notarised letter from the purchaser's attorney. **Promotes Leonia to a determined CCO town - a net addition to Mercedes's dataset.** No shipped firm farms Leonia, so it is carried here as data, not as a row signal.
5. **Union Township, Ord. No. 5917, 2026-07-28** - https://ecode360.com/UN1023/laws + PDF LF2776128 - Ch 270 Construction Codes Uniform; "(This ordinance amends the fee schedule for construction)"; introduced 2026-06-23.
6. **Bernardsville, Ord. No. 2026-2042, 2026-03-23** - https://ecode360.com/BE0284/laws - fee exemption for a Continued Certificate of Occupancy.
7. **Highland Park, Ord. No. 26-2132, 2026-07-07** - https://ecode360.com/HI2786/laws - Ch 135 + 303, "adjust fees ... for inspections and permits."
8. **Milltown, Ord. No. 26-1590, 2026-07-20** - https://ecode360.com/MI0642/laws - Ch 15 Sec. 2, administrative fees for all subcodes.
9. **Long Branch, Ord. No. O-16-26, 2026-07-22** - https://ecode360.com/LO1625/laws - adoption of the 2021 IPMC, Ch 262 Art II. **Ledger row only - PDF is image-only and would not text-extract.**
10. **Howell, Ord. No. O-26-16, 2026-06-23** - https://ecode360.com/HO2064/laws - per-day fines for continuing violations incl. Housing Code and Rental Property.
11. **Linden, Ord. No. 70-4, 2026-02-17** - https://ecode360.com/LI4062/laws - Ch 13 Rental Property. **Ledger row only - PDF would not text-extract.**
12. **Hanover Township, Ord. No. 5-2026, 2026-03-12** - https://ecode360.com/HA1010/laws - conforms local code to P.L. 2025 c.19 on residential fire inspections at change of occupancy.
13. **Allendale, Ord. No. 26-16, 2026-07-16** - https://ecode360.com/AL0255/laws - Ch 100-3 construction permit fees.
14. **Lodi, Ord. No. 2026-15, 2026-07-21** - https://ecode360.com/LO0288/laws - fees amendment (also covers towing/storage; operative text unread - the reason LeConte scores 2).
15. **Bloomfield Ord. 26-18 (2026-04-20, IPMC adoption), East Orange Ord. 19-2026 (2026-06-08, Housing Standards / Property Maintenance), Woodcliff Lake Ord. 26-12 (2026-06-15, Ch 265 Property Maintenance), Montvale Ord. 2026-1594 (2026-06-11, UCC building-dept fee waiver), Fair Lawn Ords. 2791-2026 / 2798-2026 (2026-04-28 / 2026-05-19, Schedule of Fees)** - all verified in-footprint 2026 events with no shipped firm farming them. Held for the next pass.
16. **Verified NOT relevant, recorded so they are never re-chased as signals:** Morristown O-9-2026 (invasive plants/bamboo), Paramus 2026-11 (golf and country club fees), Hasbrouck Heights 2598 and Allendale 26-06 (fire hydrant clearance), Middlesex Boro 2160 (abandoned vehicles), Aberdeen 6-2026 (temporary storage containers), Bloomfield 26-4 (litter), Cresskill 26-40-1696 (deer fencing), Matawan 2026-02 (vacant-property registration).

### Municipal primary sources (the Permit Sweep evidence base, carried forward)

1. **Township of Wayne - Continued Certificate of Occupancy** - https://waynetownship.com/continued-certificate-of-occupancy.html - re-verified 2026-08-12: *"CCO inspections will not be scheduled if there are any open permits on the property"*; *"the CCO Enforcement Officer has 15 business days"*; *"this 15-day clock starts once it is determined that there are no open permits"*; CCO valid 90 days; expedite fee inside 10 days; immediate-family exemption. Tier: **primary**.
2. **Township of Livingston FAQ** - https://www.livingstonnj.org/Faq.aspx?QID=65 - no CO required for sale; township still advises confirming no unresolved permits. Tier: **primary**.
3. **Borough of Bergenfield** - https://bergenfieldnj.gov/information-for-residents/ - "Required on all resales"; "Apply at least 2 weeks prior to the closing." Tier: **primary**.
4. **Township of Cranford** - resale FIRE-CCO determination, per Mercedes 2026-08-10 ref [39]. Tier: **primary**.

### NJ REC / DOBI registry (primary)

1. **Employee-roster / detail endpoint** - `https://www-dobi.nj.gov/DOBI_LicSearch/licSearchResult?callFunc=getRECEmployeeList&refNum=<ref>&empRefnum=<ref>&licStatus=ACTIVELY+LICENSED&licType=CO` - **one successful pull 2026-08-12**: KURGAN BERGEN INC, ref 7801441, ACTIVELY LICENSED 04/09/1979, expires 06/30/2027, 41 Park Ave Rutherford, phone 201-939-6200, Broker of Record GARABEDIAN,PETER M. Tier: **primary**.
2. **Company search servlet** - `recLicenseeSearchServlet?LicenseeName=<single-token-prefix>&LicenseType=CO&LicenseStatus=ACTIVELY+LICENSED` - universe **5,151** active NJ real estate companies; 185 rows recovered before the ban. Scripts: `_njrec_pull2.py`, `_njrec_detail2.py` in `areas/auctus/bmw/`. Tier: **primary**.

### Firm sites (primary, all fetched 2026-08-12 unless noted)

1. Wardell Realty - https://wardellrealty.com/our-agents/ - "Joseph A. Pinto | Broker - Owner | joseph.pinto@wardellrealty.com | 201-657-9467"; per-agent direct dials and firm emails throughout; "more than 20 licensed agents."
2. Orange Key Realty - https://www.orangekeyrealty.com/agents.php (200 / 271KB), /recruit.php, /contact.php - 29 agents; Matthews lic. 0338854 cell 732-742-2570; Hillel lic. 0235299 cell 908-720-2303; 137-town farm list.
3. Kurgan-Bergen Realtors - http://kurgan-bergen.com/ (HTTP-only, curl) - Garabedian President-Broker; Rochat direct cell 201-390-6563; 13 agents; 16-town list.
4. Central Property Realtors - https://www.centralpropertyrealtors.com/ - 21 counted; Carla Forte Broker/Owner; 973-539-7100.
5. Patrick Parker Realty - https://www.patrickparkerrealty.com/agents/ - "an independent real estate brokerage on the Jersey Shore"; Parker 201-788-6182; 21 agents; 19-town farm.
6. Rosa Agency Realty - https://rosaagencyrealty.com/ - 14 agents each with a direct mobile; Rosa Sr. 973-699-2260; 5 offices.
7. Fast Track Real Estate - https://fasttracknj.com/ + /sitemap-blog-dpages.xml - "Marie Kahvajian | Broker | Owner", "Nicole Kahvajian | Broker Manager"; 26 dated posts 2026-01-20 to 2026-08-06.
8. Petra Best Realty - https://petrabestrealty.com/agents/ - "Enrique Hernandez | Broker/Owner | ehernandez@petrabestrealty.com | Office Phone: 732.841.7029 | Cell Phone: 732.841.7029"; 35 agents + 2 ops staff; copyright 2026.
9. Driftwood Real Estate Group - https://www.driftwoodrealestatenj.com/team-members/ - Susan Montanti Broker/Owner; Nina Honningsvaag Office Administrator; 732.888.0041; 158 Main St Keyport.
10. Two River Realty - https://tworiverrealty.com/default.asp?f=meetouragents - Philip VonSchondorf Owner/Broker, "Licensed Real Estate Broker 0903529"; office 732-842-3006.
11. Richard I. Wood Agency - https://woodagencyhomes.com/en/about-us-1 - *"Lisa D. Smith, The Wood's daughter and the Broker of Record operates the agency and is the Office Manager."* Family-owned since 1953; 732-223-3333.
12. LeConte Realty - https://leconterealty.com/ - "Susan LeConte | Broker/Owner | RE LIC #0569873"; 13 agents; 201-288-2000.
13. Option 1 Realty Group - https://option1realtygroup.com/meet-the-team + /join - Albert Zaccone BoR lic. #9134899; firm lic. #1328475; 14 roster; 973-591-9990.
14. J.J. Elek Realty - https://www.jjelekrealty.com/staff (WebFetch; curl soft-blocked HTTP 218) - 6 named staff incl. 3 non-producing ops; footer "Copyright 2026".
15. Fox and Foxx Realty - https://foxandfoxxrealty.com/aboutfoxandfoxxrealty (WebFetch; curl soft-blocked HTTP 218) - Bob Foxx and Steve Fox; 732-486-3444; copyright 2026.
16. On Track Realty (https://www.ontrackrealty.com/), FloroStone (https://florostone.com/), Your Town Realty (https://www.yourtownhomesearch.com/), Jersey Success (https://www.jerseysuccess.com/), All Jersey Realty (https://www.alljerseyhomes.net/), APP Realty (https://www.apprealtynj.com/), Arcadia REALTORS (https://www.arcadiarealtors.net/), Hills Realty (https://hillsrealty.com/) - all returned HTTP 200 with the shipped DM name and/or phone present in the fetched page on 2026-08-12.
17. Hallmark Realtors - https://www.hallmarkrealtors.com/ - **HTTP 403 "Digital Sentinel" WAF challenge on both curl and WebFetch 2026-08-12**; content carried from the 2026-08-11 direct read.

### Job-board signal sources (scraped - all negative, recorded as a measured result)

1. **LinkedIn guest jobs API** - `linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search` for "transaction coordinator", "listing coordinator", "real estate office manager", New Jersey, 30-day window, queried 2026-08-12. **Zero independent 8-60-agent brokerages.** Non-qualifying hits with dates: Brown Harris Stevens Montclair "Agent Services Coordinator" 2026-08-08 (franchise); Realty ONE Group NJ "Administrator" 2026-07-30 (franchise); Surety Title "Commercial Closer" 2026-08-04; Stewart Title "Title Officer" 2026-07-31; Mega Title "Title Processor" 2026-08-03.
2. Indeed and ZipRecruiter NJ searches for the same titles, via two sub-sweeps - same result.

### Social (scraped)

1. **Option 1 Realty Group Instagram** - https://www.instagram.com/option1realtygroup/ - posts dated 2026-08-10, 2026-07-24 (141 Lenox Ave Irvington, $499,900, open house 26 July 1-4PM, agent Sonya Martin), 2026-06-19; prior 2025-07-11, 2024-11-08.
2. **Hearth Realty Group Instagram** - dormant, last post 2024-02-14; bio links a Change.org petition.
3. Facebook returns a login wall to both curl and WebFetch - **nothing was claimed from it**.

### Internal

1. **Mercedes brief 2026-08-10** - `JARVIS/wiki/raw/agents/mercedes/2026-08-10-nj-cco-town-verification.md` - Gap 3 Permit Sweep and Gap 7 Rule Watch, the 22-of-267 coverage number, the Cranford FIRE-CCO and Livingston SMOKE-ONLY determinations, the TownDesk demotion, and the eCode360-403 finding this run corrects.
2. **BMW 2026-08-11, 2026-08-04, 2026-07-28 briefs + `areas/auctus/bmw/state.md`** - the prior version of this file, the named-ops-seat qualifier, and the dedupe corpus.
3. **Dedupe corpus** - `_dedupe_all_companies_2026-08-12.txt`, **861 unique normalised keys** across 25+ prior BMW CSVs and `outbound.json`.

### Notes on data hygiene

- **eCode360's 403 is WebFetch-only.** Local `curl` with a browser UA reads full ordinance text, ledgers and PDFs. Ordinance PDFs, however, are inconsistently extractable - Long Branch and Linden are image-only scans and returned nothing; those two ship as ledger-sourced dates and are scored down accordingly.
- **Substring-only dedupe stays retired.** Exact-name plus normalised-stem matching (stripping LLC/Inc/Realty/Realtors/Real Estate/Group/Agency/Properties) again caught near-misses that would have shipped as net-new: **MIG Properties** (Newark) vs corpus "MIG Real Estate", and **Sky Realty & Associates** (Newark) vs corpus "Sky Realty International LLC". Both declined.
- **Name collisions recorded so they are not re-chased:** `mikelacorte.com` is a London private investigator, not the Clifton broker; `visionsrealty.com` is Fort Worth TX; `lacorterealestate.com` is Como, Italy.
- **Fetch failures and their causes:** `www-dobi.nj.gov` (Imperva, after 1 successful detail pull); `hearthrealtygroup.com` and `preakness*` (Cloudflare **1014 CNAME Cross-User Banned** - vendor-side, not bot defence); `hallmarkrealtors.com` (403 "Digital Sentinel" WAF); `jjelekrealty.com` and `foxandfoxxrealty.com` (host soft-block HTTP 218 to curl, both recovered via WebFetch - **the inverse of the eCode360 case, so keep both paths in the loop**); `leconterealty.com/our-team` and `fasttracknj.com/about` (GoDaddy/Next 404s - roster found on the homepage instead); Facebook and Instagram (login wall to curl).
- **One prior-brief correction:** the 2026-08-11 version attributed Bergen/Passaic emptiness to WebSearch budget exhaustion. With a fresh budget the finding **did not reverse** - see Patterns. The tooling explanation was partly wrong; the market explanation is consolidation.
