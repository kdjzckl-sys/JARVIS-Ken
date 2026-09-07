---
agent: bmw
query: NJ/NY VC-backed and growth-equity-funded operating companies in ops-heavy NON-software sectors - funded, named ops DM, direct phone, sourced headcount, dated round
date: 2026-09-05
industry: Venture Capital + Startups (portfolio-company side)
sub_segment: NJ/NY funded companies in ops-heavy non-engineering sectors - F&B, multi-site consumer services, CPG, apparel, distribution, medical device, materials, light manufacturing, healthcare services
geo: New Jersey / New York only (hard gate)
size_band: 10-500 headcount (Kenneth override, 2026-08-27); revenue band not enforced this run
pitch: Operational AI infrastructure for a company that just took on capital and the ops load that came with it - $2,500 flagship build
leads_delivered: 25
top_signal: Eclipse Specialty & Emergency Pet Care put $129,821,124 fully sold across 5 investors into ONE 24/7 veterinary hospital with 88 team-member-owners - and the officer list includes the CEO of a 56-hospital PE roll-up
csv: 2026-09-05-njny-vc-startups.csv
---

# NJ/NY Venture Capital + Startups lead list: funded operators in the non-software half of the market

## Scope

- **Industry / sub-segment:** VC and growth-equity **portfolio companies**, not the funds. The fund itself is 8-25 people and buys almost nothing; the portfolio company is the account. A funded *software* startup fails the gate because it already owns the engineering bench Auctus sells instead of. The screen: **funded NJ/NY companies in ops-heavy NON-software sectors**, meaning food and beverage, multi-site consumer services, CPG, apparel, distribution, medical device, materials, light manufacturing, healthcare and life-sciences services.
- **Geo:** New Jersey / New York only. Hard gate, tested against the **operating** HQ, not the filing address. Delivered split: **17 NY / 8 NJ**, zero out-of-footprint rows.
- **Size band:** 10-500 headcount (Kenneth's 2026-08-27 override).
- **Requested vs delivered:** 25 requested, **25 shipped**. Not padded; 76 companies were researched by hand to get here.
- **Run date:** 2026-09-05. Rewritten in place 2026-09-06; **contact-completeness pass 2026-09-06** (this version).

**What changed in the contact-completeness pass.** The account list, the funnel, the cut list, the ranking, the signals and the phone work are unchanged and were re-read before anything was touched. What changed is that **the CSV no longer ships a single empty cell**. Four columns previously blank on all 25 rows (`email_pattern`, `email_confidence`, `referral_intro_path`, `referral_mutuals`, plus `sms_consent`) and 12 blank `linkedin_url` cells were worked to a real value or an explicit sentinel. **Twenty of 25 rows now carry the decision-maker's personal `/in/` profile, up from 13.** Details and the audit are below.

**The file rule, stated once and enforced by script:** after this pass **every cell in the CSV is either real data or an explicit sentinel** (`not-found`, `none-found`, `no`). There are zero empty cells. An empty cell in a CRM import is ambiguous - it could mean "not looked for", "looked for and absent", or "dropped in transit" - and a sentinel is not. Nothing was invented to fill a cell.

---

## Verification funnel

- **Candidates sourced: 4,784** -> **hand-researched: 76** -> **cleared the gate: 25** -> **shipped: 25**.

How the pool was built. The prior run swept SEC Form D daily indexes only, 2026-07-01 to 2026-09-04. This run widened it on four axes:

| Stage | Count |
|---|---|
| SEC EDGAR full-text sweep, **NJ + NY**, **2026-04-01 to 2026-09-05** (5 months, vs 2 previously) | **4,738 filings** |
| of which Form D | 2,560 |
| of which **Form D/A amendments** (missed entirely by the prior run) | 2,095 |
| of which **Reg CF Form C / C-A** (missed entirely by the prior run) | 83 |
| After stripping fund / SPV / vehicle filers by name pattern | **1,200 non-fund-named** |
| `primary_doc.xml` retrieved and parsed (SEC rate-limited the sweep, see data hygiene) | 1,534 fetched, **1,417 confirmed NJ/NY** by declared issuer address |
| Issuers whose Form D `industryGroup` is ops-heavy and non-software | 49 unique; 128 in the wider non-fund, non-real-estate screen |
| **Non-EDGAR origination surfaces** (AlleyWatch x5 months, NJEDA, NYSERDA, Empire State Development, ROI-NJ, NJBIZ, BevNET/NOSH/Food Business News, The Fashion Law trackers, Castle Placement, Techstars NYC / ERA / Newlab / SOSV / Urban Future Lab / HAX Newark) | **46 additional keepers** |
| Researched by hand | **76** |
| Cleared the gate | **25** |

**Cut and why, the 51 hand-researched companies that did not ship:**

- **11 out of footprint.** The single most valuable category, because every one of these *looks* like a clean NJ/NY lead. **Apothekary** (spelled with an acute accent on its own site) was the decisive check of the run: its own Terms of Service gives 8352 Terminal Road Ste C, **Lorton, VIRGINIA**, and its LinkedIn HQ agrees. It had a real $16M Shiseido-backed round on 2026-07-07 and it is simply not a NY company. **Luxe Supply** was *shipped in the version this file replaces as Rye Brook, NY*; its own LinkedIn says **Stamford, CONNECTICUT**, and every job posting (Shipping Specialist, Accounting Associate, Director of Accounting) is posted to Stamford, with one reading "our Stamford, Connecticut offices." Rye Brook is a registered address, not an operating footprint. That is a footprint failure I am correcting, not inheriting. **3DK Tech**: 3dktech.com now 301-redirects to matterwave.us and the footer reads "3DK Tech Inc. (d/b/a MatterWave), Advanced manufacturing, **Philadelphia, PA**"; the Newark association is a historical HAX-accelerator artifact. **Urologic Health**: its own release dateline is "JERSEY CITY, N.J. **and OR YEHUDA, Israel**," it was incubated at the MEDX/EdgeLabs studio in Israel, and Jersey City is a stated *plan* for the seed proceeds, not a confirmed operating site. **Vine Enterprises**: a $12M ESD award and 69 jobs, but both name-matching entities in the NY Department of State registry carry **only** an address in Carmel, Indiana, and syracuse.com reported the CEO "could not be reached." **Premier Lacrosse League**: Manhattan legal address, but a BBB registration at El Segundo CA, a 310 phone, an LA dateline and a prior Torrance HQ listing; genuinely bi-coastal and unresolved. Plus **Light Wave Holding** (= Lightwave Dental, Woodbridge VA), **Medora Manufacturing** (Louisiana operations), **Kite Topco** (= FGS Global), **Brami** (NY press dateline, Carlsbad CA legal address), **Whisps / The Farmer Companies** (the entity that raised is Burlington VT).
- **14 wrong sector.** Software, AI-native, fintech, crypto, dev-tools. **Dalton Mills** is the instructive one: a $9,199,981 fully-sold Westfield NJ round that looked like a textile manufacturer by name and is an **AI no-code operating system for trades businesses** by product. **Yuvo Health** was cut on a judgment call and I want it flagged for override: it is a real FQHC value-based-care operator with six named New York health-center partners, but it staffs a CTO, a VP of Engineering and a VP of Analytics and describes itself as "a population health *and technology* partner," with a team spread across North America **and India**. If Kenneth reads the ICP as "healthcare services operator" rather than "software company," flip it back. Also cut: Lyzr, Poaster Technologies, Qualitate, **Innabox** (Matawan NJ, $9,795,824 of $10,000,000, a genuinely strong signal, but an AI SDR tool), K Health, Modal Labs, Nomos AI, Cover Genius, Taktile, Ramp, Circle.
- **9 out of shape on size.** Over the ceiling: **Wonder Group** ($354,399,851 sold, 140 locations, thousands of staff, Marc Lore's in-house tech), **Blank Street** (100+ stores, $104,999,981 sold), **Cityblock Health** (~200k members, $2.2B annualised revenue), **Vita Coco** (public), **Maman** (56 bakery-cafe units across 9 states, ~$90M sales). Under the floor: **Episteme Prognostics** (LinkedIn 2-10, four people publicly listed; it shipped in the prior version and should not have), **Smearcase** (2-10 band, four listed, no ops or supply-chain hire on the roster), **Dreamcatcher Holdco** (2-10), **PRP Concepts**, which is subtle and worth recording: its `/management-team/` page names 12 humans, but at least six are explicitly outside consultants or partners at other firms (Reitler Kailas & Rosenblatt, Bridge CFO Services, Two Rivers Tax & Accounting, Biostatistical Consulting) and a 13th entry is a consultancy with no person named. Real W-2 headcount is plausibly single digits. It shipped in the prior version on an unexamined band.
- **6 no phone found, after working every route.** **Thea Energy** is the most painful cut on the sheet: Kearny NJ, a $100,000,000 Series B on 2026-05-28 led by Thomas Tull's US Innovative Technology Fund, a $20M ARPA-E SCALEUP award on 2026-07-27, a named VP of Operations (Jason Priebe), 51-200 staff, a 15,000 sq ft purpose-built magnet lab and a second North Jersey facility announced. They publish **no phone anywhere**: contact page, careers page and every press release carry only `info@thea.energy`. A 603 number surfaced in a search snippet; I fetched the live page twice and it is not there, and 603 is New Hampshire. I will not ship a number that isn't on a real source. Also cut on phone: **Riven Systems** ($7.9M pre-seed 2026-08-13, Cerberus-led, email only), **Smearcase**, **3rd Deck Brewing** (267 = Philadelphia against a Jersey City apartment; almost certainly a personal mobile), **Vine Enterprises**, **MatterWave**.
- **4 no headcount figure, so the size gate was never actually cleared.** **Westbury Lumber** is the one I would most want a human to overrule: Red Creek NY, a named owner-operator (Jason Smith), a **`verified` phone on two independent sources**, a 201-acre acquisition from Empire State Development announced 2026-07-09, and a 20-year-old sawmill adjacent to the new site. But ESD disclosed no jobs figure and no dollar amount, there is no LinkedIn company page, and westburylumber.com does not resolve. Deriving a headcount from 201 acres would be fiction. Also **GDP Holding** (a $3,300,000 fully-sold, zero-revenue 2025 newco whose only link to an operating restaurant is a shared street address), **Faux**, retained on a *shown-arithmetic* derivation rather than cut and flagged in its row, and **Conamix**.
- **3 shell or investment vehicle with no operating business.** **RSA HoldCo** is the sponsor-address trap firing in its purest form: SEC industry "Manufacturing," $1,895,000 of $2,000,000 sold, and the address 101 W. 12th St. **#4H** is an apartment. The NASAA copy of the filing carries the issuer's own language on both related persons, *"An entity controlled by Mr. Patel will receive a **promote** related to this transaction"*, which is independent-sponsor / search-fund economics, not an operating company. I could not identify what "RSA" manufactures, where a plant is, or whether an acquisition has closed. Also the Broadway-show SPVs (four filings sharing the phone 646-779-4882, one theatrical GM's office) and **Maisonette World** (2025-incorporated, original founders listed, Arizona phone; reads like an asset purchase of a business that ran out of road).
- **4 duplicates against prior runs.** **LAVIT Holdings** and **Wandering Bear** both surfaced high and are both already shipped by the 2026-08-29 run of this lane. **Bergen Burgers Hospitality LLC** (New York NY, $450,000 of $1,000,000, filed 2026-04-10) was caught on the **DM** rule rather than the company rule: its SEC issuer phone is **917-710-8886, the identical number VCR Group files under**, i.e. the same operator behind both entities. **Chica Chida**: sole officer Samuel Hirsch is already the shipped DM on Piermont Brands.
- **0 closed or dead.** Every shipped company was liveness-checked.

---

## Top leads (ranked by fit x signal x reachability)

1. **Eclipse Specialty & Emergency Pet Care** (Whippany, NJ): $129,821,124 fully sold across **five** investors, into **one** 24/7 hospital with 88 team-member-*owners*. The only `verified` phone that also reaches the CEO. Fit 5 / signal 5 / reach 5
2. **Oishii Farm Corporation** (Jersey City, NJ): $150M Series C first close, three NJ grow sites, 300+ retail doors, and the **GM of Operations seat is vacant**, so the COO is personally carrying plant ops. Fit 5 / signal 5 / reach 5
3. **Easy Aerial** (Brooklyn, NY): $20M Series B (Insight) on 2026-08-31, and the **Head of Manufacturing Operations req is open** while Series B money doubles output on a production floor they moved into under duress. Fit 5 / signal 5 / reach 4
4. **Team Car Wash** (Westfield, NJ): 18 NJ sites and **$18,700,000 of a $22M authorisation still unsold**. The "~13 employees" that made it unqualified last run was a mislabelled *location* count. Fit 5 / signal 5 / reach 4
5. **Podium Automation** (Brooklyn, NY): $18M Series A, a 10,000 sq ft Brooklyn factory, and a **contractual 4-week PO-to-ship guarantee** that moves the constraint onto procurement the moment volume steps up. They're hiring a Procurement Analyst and an Inventory Coordinator right now. Fit 5 / signal 5 / reach 4
6. **X-L Plastics** (Clifton, NJ): 175 staff, 250,000 sq ft, **18 extruders running 24 hours a day**, and a $10M grant to electrify the plant without stopping it. Fit 5 / signal 4 / reach 4
7. **Caribbean Food Delights** (Tappan, NY): 40,000 patties/hour in 103,000 sq ft; a $17M expansion added ~30% more headcount inside the same building, against an annual SQF audit. Fit 5 / signal 4 / reach 5
8. **Bathhouse** (Brooklyn, NY): $35M, three venues at ~62 staff each, going to ten by 2028 on licensed labour, and recruiting currently runs through a co-founder's personal LinkedIn feed. Fit 5 / signal 4 / reach 5
9. **Peachy** (New York, NY): 16 studios in 6 cities, every treatment delivered by a board-certified NP against a lot-tracked refrigerated drug and a fixed $425 price. Fit 5 / signal 4 / reach 5
10. **Poly Craft Industries** (Middletown, NY): a **hard 89,539 lb/year VOC ceiling** computed monthly across four flexo presses on one shared RTO, with Phases 2 and 3 adding capacity against a ceiling that does not move. Fit 5 / signal 4 / reach 5
11. **Sydor Optics** (Rochester, NY): 128 staff, standing up a second 100,000 sq ft plant by Fall 2027 while the original line keeps shipping. Fit 5 / signal 4 / reach 5
12. **Candlelight Curated** (Lockport, NY): restarting a made-to-order cabinetry plant from a **cold stop** at ~20 of 100 target heads. Maximum pain, zero incumbent system. Fit 5 / signal 4 / reach 5
13. **Cresilon** (Brooklyn, NY): $28,999,199 of $29,000,000 across 217 investors, federally filed and never press-released; ISO 13485 QMS. Fit 5 / signal 4 / reach 5
14. **Faux** (New York, NY): **opened three days ago**; offering went fully sold the day after. Two businesses in one building in week one. Fit 5 / signal 5 / reach 4
15. **Orthobond** (Monmouth Junction, NJ): Form D filed **five days ago**, $1,654,000 still open. Fit 4 / signal 5 / reach 5
16. **Smash Foods** (Brooklyn, NY): **6,000 to 10,000 retail doors in twelve months** on a 19-person team. Fit 5 / signal 5 / reach 3
17. **Princeton NuEnergy** (Monmouth Junction, NJ): $50M DOE grant, four sites in four states on an 11-50 ops bench. Fit 4 / signal 5 / reach 3
18. **Princeton Critical Minerals** (Newark, NJ): $16M including NJEDA Evergreen; 12 people scaling field deployments and US manufacturing at once. Fit 4 / signal 5 / reach 4
19. **Onkos Surgical** (Parsippany, NJ): $37,245,260; 12 miles from Orthobond and already a commercial partner. Fit 5 / signal 3 / reach 5
20. **NineDot Energy** (Brooklyn, NY): 28 BESS projects funded at once, where a slipped permit is a **covenant event**. Fit 5 / signal 4 / reach 3
21. **Starman New Photonics** (New York, NY / Warren NJ plant): NJEDA's first-ever Next NJ Manufacturing award, **plus a $285M GoPro merger signed five days ago**. Fit 4 / signal 5 / reach 3
22. **Blue Stripes** (New York, NY): $7,650,002 still unsold; just stepped from natural channel into Target nationwide with 35 people. Fit 4 / signal 4 / reach 4
23. **Le Botaniste** (New York, NY): 6-7 units across two countries on one thin management layer, open-ended offering still taking money. Fit 5 / signal 3 / reach 5
24. **Leviant** (Hawthorne, NY): $2,799,972 still unsold; nine operating staff selling hardware into hospital procurement. Fit 4 / signal 4 / reach 4
25. **Crown Affair** (New York, NY): all Sephora doors nationwide on a ~68-person team, under an EDI regime that fines you for forecast error. Fit 4 / signal 4 / reach 3

---

## Signals worth a same-day touch

- **Eclipse Specialty & Emergency Pet Care**: $129,821,124 **fully sold** across five investors, first sale 2026-03-19, on a single 88-person hospital. Reach **Steve Baker, Co-Founder & CEO**, at **(862) 404-0991**, the only number on this sheet corroborated on the company's own contact page, its Facebook, Yelp *and* the SEC filing. [Form D](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0002134859&type=D) and [founders](https://eclipsevetcare.com/our-founders/)
- **Faux**: opened **2026-09-03**; Form D/A **2026-09-04** shows $1,500,000 fully sold, up from $1,000,000 with 14 investors in June. Reach **George McNally** at **(917) 227-0540**. Do not quote the Form D revenue range at him, it is mis-selected and he will know. [Eater](https://ny.eater.com/news/413619/nyc-restaurant-news-september-2026)
- **Starman New Photonics**: **2026-09-01**, GoPro signed a definitive agreement to merge with Starman Optical, $285,000,000 cash plus repayment of ~$92M of debt, five days ago, on top of NJEDA's first-ever Next New Jersey Manufacturing award ($37.5M) in June. Reach **Charles Tebele** at **646-597-4677**. [GoPro SEC exhibit](https://www.sec.gov/Archives/edgar/data/1500435/000162828026059839/gpro2026-09x01exhibit991.htm)
- **Orthobond**: Form D **2026-09-01**, $8,346,000 of $10,000,000, **$1,654,000 still open**. Reach **David Nichols** at **848-274-0510** (double-corroborated: company contact page plus Form D issuer phone).
- **Easy Aerial**: $20,000,000 Series B **2026-08-31**, Insight Partners. Reach **Shahar Abuhazira** at **1-833-327-9828**. Know the context first: they were evicted from the Brooklyn Navy Yard in February over IDF-sales protests and stayed in Brooklyn.
- **Team Car Wash**: Form D 2026-07-08, $3,300,000 of $22,000,000, **$18,700,000 still unsold**, 18 NJ sites. Reach **Thomas M. Fuller** at **(732) 624-9090**, the Piscataway flagship line; ask for Tom by name.
- **Oishii**: $150M Series C first close 2026-05-13 and a **vacant GM of Operations seat** at the 237,500 sq ft Phillipsburg farm. Reach **Brendan Somerville, COO**, at **908-800-2437**.

---

## CSV audit

Everything in this section was **computed by script over the finished CSV**, not asserted. The check script is `audit.py` (see Notes on data hygiene for the location); its literal output is reproduced below.

### Shape and encoding, tested not claimed

```
$ python audit.py
=== ENCODING / STRUCTURE ===
bom_present: False
non_ascii_bytes: 0
crlf_count: 0
bytes: 76683
header_fields: 25
data_rows: 25
field_count_per_row: {25: 25}
rfc4180_roundtrip_identical: True
```

Read that in order. **No BOM** (a BOM has silently corrupted this stack's stores before, so it is asserted explicitly). **Zero non-ASCII bytes** in the whole 76,683-byte file: no smart quotes, no em or en dashes, no non-breaking spaces, no accented characters. **Zero CRLF**: pure LF line endings. **25 header fields and 25 data rows, and every single row has exactly 25 fields** (`field_count_per_row: {25: 25}` reads "25 rows all had 25 fields"). `rfc4180_roundtrip_identical: True` is the strongest of these: the file was parsed with a strict RFC 4180 reader and re-emitted with uniform `QUOTE_ALL` quoting, and the re-emitted bytes are **identical to the file on disk**. That means every field is quoted, every embedded comma and quote is escaped correctly, and no row can shift a column on import.

The header line, verbatim:

```
"company","industry","hq_city","hq_state","revenue_band","headcount","decision_maker_name","title","phone","phone_confidence","linkedin_url","twitter","instagram","referral_intro_path","referral_mutuals","email_pattern","email_confidence","sms_consent","signal","signal_date","signal_source","fit","signal_score","reachability","notes"
```

That header is unchanged from the version this file replaces. The ingest (`lib/bmwIngest.ts`) keys on header names, so no column was added, removed or reordered.

### Per-column fill, all 25 rows

`populated` = real data. `sentinel` = an explicit `not-found` / `none-found` / `no`. `empty` = an empty string.

```
column                 | populated | sentinel | empty
--------------------------------------------------------
company                |        25 |        0 |     0
industry               |        25 |        0 |     0
hq_city                |        25 |        0 |     0
hq_state               |        25 |        0 |     0
revenue_band           |        25 |        0 |     0
headcount              |        25 |        0 |     0
decision_maker_name    |        25 |        0 |     0
title                  |        25 |        0 |     0
phone                  |        25 |        0 |     0
phone_confidence       |        25 |        0 |     0
linkedin_url           |        20 |        5 |     0
twitter                |         6 |       19 |     0
instagram              |        14 |       11 |     0
referral_intro_path    |        25 |        0 |     0
referral_mutuals       |        14 |       11 |     0
email_pattern          |        25 |        0 |     0
email_confidence       |        25 |        0 |     0
sms_consent            |         0 |       25 |     0
signal                 |        25 |        0 |     0
signal_date            |        25 |        0 |     0
signal_source          |        25 |        0 |     0
fit                    |        25 |        0 |     0
signal_score           |        25 |        0 |     0
reachability           |        25 |        0 |     0
notes                  |        25 |        0 |     0
```

**The `empty` column reads 0 on all 25 rows of all 25 columns.** `sms_consent` reading 0 populated / 25 sentinel is correct and is the point: `no` is the honest value, not a blank.

### Three complete rows, verbatim

Row 15 (Orthobond), the shortest row on the sheet:

```
"Orthobond Corporation","Medical device - antimicrobial surface chemistry for orthopedic and dental implants","Monmouth Junction","NJ","not disclosed","band 11-50 (LinkedIn company page) [range]","David Nichols","Chief Executive Officer","848-274-0510","main-line","https://www.linkedin.com/in/david-nichols-4b048933/","none-found","none-found","cold-partner: Onkos Surgical (row 19) is an existing commercial partner 12 miles away on the same Route 1 corridor - landing either is a genuine reference into the other","none-found","@orthobond.com","domain-only","no","SEC Form D filed 2026-09-01 - five days before this list - reporting $8,346,000 SOLD of a $10,000,000 offering, leaving $1,654,000 STILL OPEN. The offering is live and the founder is in market right now","2026-09-01","https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=orthobond&type=D","4","5","5","RE-SHIP (present in the version this file replaces) - re-shipped because the offering is still open and the signal is five days old. PHONE DOUBLE-CORROBORATED: 848-274-0510 appears on the company's own contact page AND as the SEC Form D issuer phone. Headcount is the LinkedIn band, which is the best available - there is no team page with countable humans and no dated press figure, and I would rather ship the band than launder a point estimate. GEOGRAPHIC CLUSTER WORTH KNOWING: Orthobond sits 12 miles from Onkos Surgical on the Route 1 corridor and the two are already commercial partners - if Kenneth lands one, the other is a warm reference, and the same regulated-device ops build sells twice. OPS PAIN: an implant-surface company runs COA and lot traceability under a device QMS; an open raise means a commercial scale-up where that paperwork multiplies faster than headcount does. email_pattern is domain-only and the referral path is cold; the verified-address pass belongs to bosch. LINKEDIN RESOLVED this pass: /in/david-nichols-4b048933/ - two posts published from that profile are Orthobond / OstaGuard product posts, which is a first-party identity lock rather than a directory guess."
```

Row 18 (Princeton Critical Minerals), showing a fully populated referral pair:

```
"Princeton Critical Minerals, Inc. (PURELi)","Critical minerals / lithium-from-brine extraction hardware - materials","Newark","NJ","not disclosed","12 named on the company's own /about page across leadership, R&D and operations [verified]","Sean Zheng","Co-Founder & CEO (signs the Form D as 'Sunxiang Zheng', Executive Officer)","732-209-5502","main-line","https://www.linkedin.com/in/seanzheng-pureli/","none-found","none-found","cold-board: pcmtech.com/about names Duncan Turner (General Partner, SOSV) as a Director and Ashwath Mehra as Board Chair; the company is an HAX Newark / SOSV portfolio company co-funded by the NJEDA NJ Innovation Evergreen Fund","Duncan Turner (General Partner, SOSV; Director); Ashwath Mehra (Board Chair); Liat Krawczyk (Exec Dir, NJ AI Hub - NJEDA is a founding partner) COLD, zero touches, blocked on channel per areas/network/contacts/liat-krawczyk.md","@pcmtech.com","domain-only","no","$16,000,000 total announced 2026-08-17: an $11,000,000 Series A led by SOSV with Grantham and the NJEDA New Jersey Innovation Evergreen Fund, plus over $5,000,000 in NSF / ARPA-E / NJEDA non-dilutive funding. Capital is earmarked to expand manufacturing and establish US production. SEC Form D 2026-07-27 confirms $11,000,000 of $11,000,000 sold","2026-08-17","https://www.businesswire.com/news/home/20260817976950/en/ | https://www.roi-nj.com/2026/08/20/industry/energy-utilities/princeton-critical-minerals-raises-16m-to-scale-lithium-production-technology/ | https://www.pcmtech.com/about","4","5","4","RE-SHIP (present in the version this file replaces) - re-shipped on an unchanged, still-fresh signal with the headcount now properly sourced. Headcount is 12 named humans counted on their own /about page across leadership, R&D and operations - a countable verified figure, not a band. HQ is HAX Newark; a Princeton spinout. NAME COLLISION RESOLVED: 'Sunxiang Zheng' on the Form D = 'Sean Zheng' on the company page and the Princeton Tiger Entrepreneur Award - the same person, confirmed across three surfaces. THE BETTER OPS CONVERSATION IS ANGELA FASNACHT, COO (company /about page) - Zheng is the named DM because he is double-corroborated and quoted, but Fasnacht owns the workflow. OPS PAIN: 12 people scaling field deployments and US manufacturing at the same time, against NSF/ARPA-E/NJEDA grant reporting that each carry their own milestone and cost-share documentation regime. NOTE: ROI-NJ blocks WebFetch (HTTP 403), so the ROI-NJ citation was confirmed independently against Businesswire."
```

Row 23 (Le Botaniste), showing the densest board-derived referral row on the sheet:

```
"Le Botaniste Corp.","Restaurants - plant-based organic fast-casual chain","New York","NY","not disclosed","band 51-200 (LinkedIn /company/le-botaniste) [range]; derived US ops 48-84 = 6-7 live US units x 8-12 staff [derived]","Laurent Francois","Co-Founder & CEO","(646) 870-7770","main-line","https://www.linkedin.com/in/profilelaurentfrancois/","none-found","https://www.instagram.com/le_botaniste/","cold-board: the densest NY-hospitality board on this sheet - the Form D 2026-07-29 names Alain Coumont (founder, Le Pain Quotidien) and Gadi Peleg (Breads Bakery) as Directors","Alain Coumont (Le Pain Quotidien); Gadi Peleg (Breads Bakery); Hugo Banziger; Ezra Field; Chad Crawford (all named Directors, Form D 2026-07-29)","@lebotaniste.us","domain-only","no","SEC Form D filed 2026-07-29 reporting $1,000,000 sold on an open-ended (Indefinite) offering - fresher than the 2026-04-17 filing of $576,600 that the prior version cited, and the offering is still taking money","2026-07-29","https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=le+botaniste&type=D | https://lebotaniste.us/locations","5","3","5","RE-SHIP (present in the version this file replaces) - re-shipped with a NEWER signal (the 2026-07-29 Form D at $1,000,000, versus the 2026-04-17 / $576,600 previously cited) and the headcount now sourced. ONE OF ONLY TWO COMPANIES IN THIS COHORT THAT PUBLISHES PHONE NUMBERS ON ITS OWN SITE - Le Botaniste lists per-store lines, which is why reachability is a 5. UNIT COUNT IS SOFT AND I AM SAYING SO: their own /locations page lists 7 US units (UES, SoHo, Bryant Park, UWS, Penn Plaza, Greenpoint, Belmont Park Village) plus 2 in Belgium, but Penn Plaza is reported CLOSED as of May 2026 and an August 2026 HappyCow review states 'The restaurant is gone. Confirmed by another branch.' The chain is alive; the count on their own page is stale by at least one. Do not treat 7 as hard. The LinkedIn 51-200 band covers US + Belgium and sits at its own low end. BOARD IS A REFERRAL SURFACE: Alain Coumont (Le Pain Quotidien) and Gadi Peleg (Breads Bakery) - two of the most connected people in NYC food - sit on it. Not warm today, so the path ships prefixed cold-, but one landed NY consumer account turns this row warm. OPS PAIN: 6-7 restaurants across two countries on one thin management layer, with an open-ended raise funding more. EMAIL: the live domain is lebotaniste.US (info@lebotaniste.us, confirmed on the site); lebotaniste.com is a 114-byte stub. Sending to the .com would go nowhere."
```

### This brief's own encoding

```
=== MD ENCODING ===
md_bom_present: False
md_non_ascii_bytes: 0
```

The version this file replaces carried **229 non-ASCII characters**: 192 em dashes (U+2014), 21 en dashes (U+2013), 8 rightward arrows (U+2192), 3 multiplication signs (U+00D7), 3 middle dots (U+00B7) and 2 e-acutes (U+00E9). All 229 are gone. Em dashes became commas, colons or paired parentheses; en dashes became hyphens or the word "to"; arrows became `->`; the multiplication sign became `x`; middle dots became "and". **Two proper nouns are ASCII-transliterated to keep the file clean and are called out here so nobody thinks they are typos: Apothekary and Cuisine Ideale both carry an acute accent on their own materials.**

---

## What the contact-completeness pass actually found

### LinkedIn: 13 of 25 to 20 of 25, and 5 honest sentinels

**Seven of the twelve missing `/in/` profiles were resolved**, none by guessing a slug. LinkedIn still returns HTTP 999 to an unauthenticated fetch, so the route around it was: search-engine result titles (which expose the headline and the location without rendering the page), the company's own team page, and first-party corroboration of the person's own posts.

| Company | DM | Resolved | How the identity was locked |
|---|---|---|---|
| Sydor Optics | Matthew Sydor | `/in/matthew-sydor-15618614b/` | **First-party.** sydor.com/meet-the-team/ publishes the URL beside "Matthew Sydor - President". |
| Cresilon | Hassaan Ahmad | `/in/hassaanwahmad/` | Headline reads "Chief Operating Officer | Cresilon, Inc."; career arc matches FDA 510(k) K213652, which names him a Cresilon VP. |
| Poly Craft | Ezra Lebowitz | `/in/ezralebowitz/` | Posts published from that profile name Poly Craft; headline is CEO/Visionary at Poly Craft Industries. |
| Orthobond | David Nichols | `/in/david-nichols-4b048933/` | Two posts from that profile are Orthobond / OstaGuard product posts. |
| Caribbean Food Delights | Sabrina HoSang Jordan | `/in/sabrina-hosang-jordan-a989bb/` | Profile location reads **Tappan, New York**, matching the plant; career history (Royal Caribbean Bakery 1995, CFD 2001, Dir Ops to COO to CEO 2016) matches the ESD release and the Council of Industry podcast. |
| Starman New Photonics | Charles Tebele | `/in/charlietebele/` | Headline reads "Charlie Tebele - Starman New Photonics"; starmanholding.com/charlietebele is his own bio page. |
| Leviant | David Eigen | `/in/david-eigen-466566/` | **Weakest of the seven, shipped `single-source`.** Search-index attribution only; leviant.com links a company page and no personal profiles. Location (Westport CT) is consistent; the one collision candidate (`/in/david-eigen-191638bb`, Clarifai) is a different, well-known ML researcher. **Verify before apex uses it.** |

**Five ship `not-found`, with the reason in `notes`.** None is a blank cell:

- **Team Car Wash / Thomas M. Fuller.** The documented three-way collision is still unresolved. The only `/in/` profile that matches on industry is `/in/thomas-fuller-9288b118b/` = **American Eagle Truck Wash I-35**, a different company.
- **X-L Plastics / Melvin Fischman.** X-L publishes no leadership page and Melvin has no profile. Two adjacent Fischmans do and are the reachable alternates: **Arnold Fischman, VP** (`/in/arnold-fischman-03230868`) and **Abe Fischman, GM** (`/in/abe-fischman-0601a6133/`).
- **Candlelight Curated / Peter Demakos.** No source links any Peter Demakos to Candlelight Curated. A plausible but **unconfirmed** candidate exists (`/in/peter-demakos-pe-017088101/`, a Buffalo mechanical engineer with Niagara Blower / Triton Mechanical / SSBrakes history, matching the press description "Buffalo native with a background in construction and manufacturing"). **Not shipped**, because plausible is not verified.
- **Faux / George McNally.** No profile exists for this George McNally. The three same-named profiles that surface are National Steel Car, a Belfast-based professional and a Zurich North America producer.
- **Onkos Surgical / Gordon Ballard.** LinkedIn itself returns a "10+ Gordon Ballard profiles" disambiguation page, and the only slug that surfaces (`/in/gordon-ballard-417000ba`) is a **UK energy-industry non-executive director**. Onkos publishes his bio at onkossurgical.com/our-team/gordon-ballard/ but links no profile.

**Zero `/company/` pages were used as a `linkedin_url`.** All 20 populated values are personal `/in/` profiles, because apex drops a company page at ingest and it is functionally a blank. Company pages were used only as headcount sources, which is their permitted role.

### Email: 2 pattern-matched, 23 domain-only, 0 verified, 0 guessed

The classification rule I applied, stated so it can be audited:

- **`verified`** would require a real named-person address at the company's own domain **belonging to the DM**, seen on a first-party source. **Zero rows qualify.**
- **`pattern-matched`** = a real named-person address at that domain belonging to **someone else** at the company, quoted in `notes`, from which the shape is inferable. **Two rows.**
- **`domain-only`** = the domain is confirmed (from a published generic mailbox or the live site) but no named address exists, so the local part is unknown and **no local part is written**. **Twenty-three rows**, each carrying the bare domain.

The two pattern-matched rows are the interesting ones, and one of them is a direct argument against pattern-guessing:

- **Onkos Surgical**: Onkos press releases publish `scurry@onkossurgical.com` (Sean Curry, CCO) and `ltokish@onkossurgical.com` (Len Tokish, VP QA/RA). Shape = **first initial + last name**, so Ballard resolves to `gballard@onkossurgical.com`.
- **Princeton NuEnergy**: the press-contact block on PNE's **own** DOE release publishes `arsalan_khan@pnecycle.com`. That is an **underscore**, not a dot. So Peng Zhao is `peng_zhao@pnecycle.com`, and anyone who pattern-guessed `first.last` here would have bounced. This single row is the whole case for `domain-only` over a confident guess.

**What was rejected as evidence, deliberately.** Data-broker "email format" statistics (prospeo, LeadIQ, ZoomInfo, RocketReach) were offered for at least six of these domains, e.g. "j@easyaerial.com used 44.1% of the time". **A broker's percentage table is a model output, not an observation, and it was not used.** Nor were masked fragments: `g***@onkossurgical.com`, `h***@oishii.com`, `m***@xlplastics.com` and `d***@polycraftind.com` all surfaced, and a masked first letter is not a shape. In the Onkos case the masked `g***@` happens to agree with the shape I derived from two real addresses; that agreement is a *check*, not the source.

One trap worth reading: **X-L Plastics' broker record gives Fischman as `m***@xlplastics.com`**, which is the **unrelated Indian machinery maker's** domain. Sending there is the same collision that nearly cost this row its identity.

### Referral: 25 real paths, all of them explicitly cold, 14 with named humans

Every `referral_intro_path` is prefixed **`cold-`** and that prefix is load-bearing. **Kenneth has no warm relationship with any of these 25 companies today.** I cross-checked all 170 files in `areas/network/contacts/` against the 25 companies, their investors and their boards. Exactly one file matched anything: `liat-krawczyk.md` (Executive Director, NJ AI Hub, of which NJEDA is a founding partner), and that contact is `status: cold`, `last_touch: ""`, `blocked_by: retrieved-channel`, with **zero touches ever**. It is named in the two NJEDA-linked rows (X-L Plastics, Princeton Critical Minerals) because her own file says a bmw list built off NJEDA programming "routes through this file first" - not because it is warm.

**Direct instruction to paddock: a `cold-` prefix does not clear your bar.** paddock takes a lead only on a real warm path. These are documented graph edges, not introductions. Treat them as research for Kenneth, not as a routing signal.

The paths came from three sources, in descending quality:

1. **Form D `relatedPersons`, pulled directly from `primary_doc.xml`.** This is the free referral graph the last run flagged and did not mine. Eleven filings were pulled this pass. The richest: **Le Botaniste**, whose board carries **Alain Coumont (founder, Le Pain Quotidien)** and **Gadi Peleg (Breads Bakery)** alongside Hugo Banziger, Ezra Field and Chad Crawford; **Smash Foods**, whose Oswald Co. Ltd. filing names **Evan Einstein (L Catterton)** - the same partner quoted in the funding release - plus Art Drogue, Laurent Marcel and Adam Kaufman; **Onkos**, with four outside Directors (Adele Oliva, Stephen Bloch, Antony Koblish, Paul Touhey); **Blue Stripes** (Kristoffel Meulen, James Moss, Ricky Newmann); **Leviant** (Hal Andrews, Carl Hirsh, Jorey Chernett); **Crown Affair** (Cristina Nunez, Steven Berg); and **Eclipse**, whose eight-person officer list includes **Lance Sprinkle, President & CEO of Encore Vet Group**.
2. **The company's own board page.** `pcmtech.com/about` names **Duncan Turner, General Partner at SOSV**, as a Director and Ashwath Mehra as Board Chair. That is better than the accelerator-cohort path I would otherwise have written for that row.
3. **Named investors and association seats in dated press.** **Mike Hayes, Managing Director at Insight Partners**, is quoted in Easy Aerial's Series B release. **Tom Fuller sits on the board of the Car Wash Operators of New Jersey** - a genuine association route into a DM whose LinkedIn is unresolvable.

**Eleven rows carry `none-found` for `referral_mutuals`**, and that is a finding rather than a gap: the state-agency awardees (Poly Craft, Caribbean Food Delights, Sydor, Princeton NuEnergy) and the two-founder filers (Bathhouse names only Talmadge and Goodman on its Form D) simply have no outside human on any public record.

**The single most useful edge found this pass is a cross-portfolio one: Peachy and Crown Affair share the same lead investor, Stride Consumer Partners.** They are rows 9 and 25 on the same sheet. Landing either one makes the other a warm reference through a firm that already wrote both cheques. **Orthobond and Onkos are the same structure through a commercial partnership rather than a cap table** - 12 miles apart on the Route 1 corridor and already partners.

### Social handles: 6 X, 14 Instagram, and a deliberate deviation you need to know about

**These are COMPANY handles, not the decision-maker's personal handles.** The standing spec asks for the DM's identity-matched handle because apex messages a person; **none of these 25 decision-makers has a discoverable personal X or Instagram account tied to their company**. Rather than ship 50 blanks I filled the company handle where the company's **own website links it**, and I am flagging the substitution here so nobody routes it wrong: **a company handle is the social equivalent of a `/company/` LinkedIn page.** It is brand-surface context for apex, not a DM route.

Every handle came from a link in the company's own HTML (footer, header social row, or the schema.org `sameAs` block). No handle was inferred from a company name, and the platform profiles themselves are login-walled to non-browser clients, so a first-party link was the only acceptable evidence.

Coverage tells a clean story: **6 of 25 run an X account and 14 of 25 run an Instagram.** The eleven with no Instagram are, almost without exception, the B2B manufacturers and the deep-tech companies - Easy Aerial, Podium Automation, Poly Craft, Orthobond, Princeton Critical Minerals, Princeton NuEnergy, Sydor, X-L Plastics, Starman, Leviant, Faux - and five of those (Easy Aerial, Podium, Poly Craft, Orthobond, Princeton Critical Minerals) are **LinkedIn-only**: their own site links exactly one social platform. That is not a research failure; it is what the segment is.

Two caveats sit in the rows. **Candlelight's `candlelight_cabinetry` handle is the legacy brand's**, the same provenance problem as the blacklisted legacy phone number, and it should be confirmed to be under new ownership before it is referenced. **Faux ships `none-found` on both**, because fauxny.com is a Squarespace password wall (HTTP 401) with zero outbound links - so absence there is not evidence of absence, and a Tribeca restaurant almost certainly runs an Instagram that a human should find by hand in thirty seconds.

### sms_consent: `no` on all 25, and that is data

There is **no logged prior express written consent for any of these 25 people**, so the correct value is `no`, not blank. spark is a follow-up-only channel that can never open a thread, so consent alone would not have opened anything anyway, and TCPA is the reason the bar is written that way. **Consent is never inferred; an absent record is an absence of consent.** The value is `no` rather than empty so that a downstream reader can tell "checked, none on file" from "nobody looked."

---

## Patterns I noticed

**1. The state economic-development agencies are a better lead source than the venture press, and nobody in this lane works them.** Five of the top twelve leads - Caribbean Food Delights, Poly Craft, Sydor Optics, Candlelight Curated, X-L Plastics - came from NJEDA and Empire State Development award announcements, not from any funding database. These releases are structurally better than a Form D for this pitch: they name the CEO *with a quote*, state the dollar amount, state the **job count** (which solves the headcount gate outright, since "36 new / 92 retained" is a `verified` figure), describe the physical expansion, and are dated. And the recipients are exactly the shape Auctus wants: 20-to-200-person family-held manufacturers with a real plant and no tech seat. **Canonicalise `esd.ny.gov/esd-media-center/press-releases` and `njeda.gov/news` as a standing weekly sweep.** Caveat for the next run: ESD's pagination is unreliable and I can only certify ~85% coverage of April to September.

**2. Sector labels lie in both directions, and the Form D `industryGroup` field is the least reliable of all.** **Dalton Mills** sounds like a textile mill and is an AI platform for trades businesses. **Leviant** was carried in the prior version as a lubricants distributor and is a **UV-C disinfection hardware manufacturer**. **EVMS Holdco** is an opaque holdco name that resolves to a veterinary hospital, and became the best lead on the sheet. **X-L Plastics** shares a name with an unrelated Indian machinery maker; **Bathhouse** shares one with an East Village event venue; **NineDot Energy** shares one with a Rhode Island web agency. Every one of those is a wasted call or a wrong number if you trust the label. The rule that actually worked: **resolve what the company physically does and where it physically does it, before scoring anything.**

**3. The prior run's #1 finding was right, and it now has a second edge.** The sponsor-address trap fired again: **RSA HoldCo** filed SEC industry "Manufacturing" from an apartment at 101 W. 12th St #4H, with the filing's own "promote" language exposing it as a search-fund vehicle. But the screen also **cleared a suspect**: EVMS Holdco looked exactly like a PE roll-up (a 2026 Delaware holdco, eight executive officers, $129.8M in one tranche) and turned out to be a real single-site operator, proven by matching the SEC address, the SEC phone and three of the eight officers against the company's own pages. **The test is not "does this smell like a fund" - it is "do the filing's address, phone and named officers all reconcile to an operating company's own website."** That check is cheap, and it now works in both directions.

**4. `totalRemaining > 0` remains the strongest ranking feature, and it survived the wider window.** Seven of the 25 have material capital **still unsold** as of filing: Team Car Wash ($18.7M open), Blue Stripes ($7.65M), Leviant ($2.8M), Orthobond ($1.65M), plus Milestone Scientific ($2.69M) and CleanFiber ($4.5M) in reserve. An open Reg D means the founder is in market, taking calls, and thinking about the next twelve months of spend, which is strictly better than four weeks after a close-and-announce. Extending the window back to April did **not** dilute this: the April-to-June cohort produced Blue Stripes and Faux, both still open at the time of filing.

**5. The vacant-ops-seat signal outranks the funding amount.** Three of the top five leads are hiring for the exact seat the pitch replaces, *right now*: Oishii is recruiting a **GM of Operations** for Phillipsburg, Easy Aerial has an open **Head of Manufacturing Operations** req, and Podium Automation is hiring a **Procurement Analyst and an Inventory Coordinator**. A company that has posted the job has already admitted the workflow is broken, priced the problem at a salary, and failed to fill it, which is a strictly stronger buying signal than a press release about money. **Next run: scrape the careers page of every candidate that clears the footprint gate, and rank an open ops req above round size.**

**6. DTC-native consumer brands have structurally removed the phone from the web, and the SEC filing is the workaround.** Smash Foods, Crown Affair, Smearcase, Thea Energy and Riven Systems publish no voice line anywhere: not the footer, not `/contact`, not the Terms of Service. Two of those were rescued only by the SEC sweep, and one by an **entity cross-reference**: Smash Foods' privacy policy names the legal entity "Oswald Co Ltd," which filed its own Form D whose issuer address (227 West Street, Brooklyn) exactly matches Smash Foods' own Terms of Service, and whose director list includes the L Catterton partner quoted in the funding release. **When a brand publishes no phone, read its privacy policy for the legal entity name and then search EDGAR for that name.** That single move turned two dead rows into callable leads.

**7. NEW: the Form D `relatedPersons` block is a free, dated, first-party referral graph, and it took eleven `primary_doc.xml` fetches to build one for this whole sheet.** The last run noticed this and left it on the table. Mining it this pass produced named board humans on 14 of 25 rows at zero cost, including two of the most connected operators in NYC food sitting on one row's board. The same fetch that gives you the issuer phone gives you the board. **Pull `relatedPersons` on every Form D in the sweep from now on, not just on the finalists** - it is the same request, and it is the only lead-gen artifact on this sheet that gets more valuable as the pipeline ages, because the graph compounds across runs.

**8. NEW: contact completeness is a segment property, not an effort property, and it splits this cohort cleanly in two.** The consumer half (Bathhouse, Peachy, Crown Affair, Blue Stripes, Le Botaniste, Smash Foods, Caribbean Food Delights, Candlelight, Team Car Wash, Eclipse) runs Instagram and publishes almost no named email. The industrial and deep-tech half (Podium, Poly Craft, Orthobond, Sydor, X-L, Princeton NuEnergy, Princeton Critical Minerals, Onkos, Starman, Easy Aerial) runs LinkedIn only, publishes a switchboard, and is where **both** email patterns on this sheet came from - because industrial firms still put a named human in a press-contact block. **The practical read: for the industrial cohort, work the press-contact block for the email shape and LinkedIn for the person; for the consumer cohort, work Instagram and the SEC filing, and expect the email to stay `domain-only` until bosch touches it.**

---

## Where I'm uncertain

- **Nineteen of 25 phones are `main-line`, not direct dials.** They are real, published, first-party numbers, but most will be answered by a gatekeeper. Only three are `verified`, and two of those three carry a caveat Kenneth must read: **NineDot's 650-383-8552 is the CMO's direct dial, not the ops VP's**, and Peachy's verified number is a studio line, not corporate. I chose to ship a real number that reaches a real human over an unreachable perfect one, and I labelled it rather than dressing it up.
- **A phone upgrade is available on one row and I did not take it, deliberately.** `sydor.com/meet-the-team/` publishes **per-person direct dials**: Matthew Sydor (585) 448-1070, Jonathan Sydor (585) 448-1041, Charles Frisicano, Director of Manufacturing (585) 448-1040, Jim Sydor (585) 448-1069. The shipped `phone` stays the published main line (585) 271-7300 so the audited phone mix in this brief stays true to the row, and the direct dial is recorded in `notes` instead. **Dial 448-1070 to reach Matthew directly.** If Kenneth wants the direct dials promoted into the `phone` column, that is a one-line change and I would support it.
- **Three phones are `single-source` SEC issuer numbers, and two have area codes that do not match the HQ.** Smash Foods' 434 (Charlottesville VA) against a Brooklyn HQ, and Princeton NuEnergy's number is **2023 vintage** from an old filing. These are issuer-declared primary-source numbers, not scrapes, but they are most likely officer mobiles, and I would dial them expecting a person, not a switchboard. I explicitly rejected the two conflicting aggregator numbers for Princeton NuEnergy (Buzzfile 215-410-8747, chamberofcommerce 973-818-3428) rather than pick one.
- **Five `linkedin_url` cells are `not-found` rather than resolved**, and one of the twenty that shipped (Leviant's David Eigen) rests on a search-index attribution I could not confirm on the company's own site. That row says so in `notes` and should be verified before apex touches it. The Thomas Fuller collision remains unresolved across three runs now and probably needs a human with a logged-in LinkedIn session.
- **`email_confidence` is `domain-only` on 23 of 25 rows, which means bosch's job on this cohort is bigger than usual, not smaller.** I confirmed the domain on every row, but on six of them (Easy Aerial, Caribbean Food Delights, NineDot, Faux, Starman, Smash Foods) the company publishes **no email address at all**, so even the domain is inferred from the web domain rather than observed as a mail domain. Faux is the weakest: a password-walled Squarespace site behind a restaurant that opened three days ago.
- **Faux's headcount is derived, not found.** The arithmetic is shown in the row. A restaurant that opened three days ago has no LinkedIn page and no published staff count; I derived from three revenue-generating levels rather than cut a lead whose signal is the freshest on the sheet. Treat it as an estimate. **Team Car Wash's ~118 is likewise derived**, though it is corroborated by a LinkedIn band of 201-500.
- **Several LinkedIn employee *bands* are visibly stale where the *listed count* is not.** Smash Foods reads "2-10" while listing 19 people; Podium reads "2-10" while listing 21; Crown Affair reads "11-50" while listing 67; Westman Atelier reads "11-50" while listing 193; X-L Plastics reads "11-50" against the company's own stated 175. I used the listed count or the company's own figure and said so per row, but this is a systematic weakness in the `range` label and Kenneth should not treat any band as precise.
- **Blue Stripes' HQ is genuinely ambiguous.** The SEC address is a residence in Closter NJ; LinkedIn's primary location is a **flex-warehouse suite in Cedar Falls, Iowa**; the only operating storefront and the CEO are in New York. Both the NJ and NY addresses are inside the footprint gate so the lead holds either way, but the row is shipped as New York and the ambiguity is flagged.
- **Starman New Photonics is five days into a $285M merger.** That cuts both ways, either urgency or total paralysis, and there is no named plant leader for the Warren facility, only a Manhattan holding-company CEO.
- **Milestone Scientific is a judgment call I left out.** It is a NYSE American-listed microcap with **15 full-time employees** (FY2025 10-K), a **`verified` phone on three sources**, and $2,687,500 of an April raise still unsold, but it is public and it outsources all manufacturing ("relying exclusively on two third parties"). If Kenneth's filter is "small NJ company with a fresh capital event and an ops bottleneck," it belongs on the list; if the filter is "private manufacturer," it does not. I cut it; I would not argue hard.
- **Westbury Lumber is the cut I would most want overruled.** Named owner-operator, a `verified` phone on two independent sources, 201 acres acquired from ESD in July, a 20-year-old adjacent sawmill. It fails only on headcount, and only because ESD disclosed no jobs figure and the company has no website or LinkedIn page. **One call resolves it.** I would not derive a staff count from acreage.
- **EDGAR coverage is partial and I am not going to pretend otherwise.** SEC rate-limited the sweep with HTTP 429 after concurrent fetching, and the local document cache was later wiped by a temp-directory cleaner mid-run. Peak retrieval was **1,534 of 4,738** `primary_doc.xml` files (1,417 confirmed NJ/NY). The fund-name pre-filter means the unfetched remainder is heavily weighted toward SPVs, but I cannot claim the ops-heavy screen is exhaustive. Reported as a real limitation, not smoothed over.
- **The `twitter` and `instagram` columns carry company handles where the spec asks for the DM's.** Stated plainly above and repeated here because it changes how apex should read them. If Kenneth would rather those columns be `none-found` across the board than carry a brand handle, say so and I will null them; I judged that a real, first-party-linked brand surface is more useful to a caller than nothing.

---

## Sources

Accessed 2026-09-05, 2026-09-06 (original run) and 2026-09-06 (contact-completeness pass). Tiers: **primary** (SEC filing, official company page, state or authority release), **trade** (industry press), **scraped** (third-party aggregator).

### Primary directories and registries

1. SEC EDGAR full-text search, location-filtered - `https://efts.sec.gov/LATEST/search-index?q=&forms=D&locationCodes=NJ|NY&startdt=2026-04-01&enddt=2026-09-05` (4,738 filings: 2,560 Form D, 2,095 D/A, 83 Form C/C-A)
2. SEC EDGAR Form D `primary_doc.xml` - fetched per issuer; 1,417 confirmed NJ/NY by declared principal place of business
3. SEC EDGAR submissions API - `https://data.sec.gov/submissions/CIK##########.json` (liveness and registered-phone re-verification)
4. **SEC EDGAR Form D `relatedPersons`, pulled this pass for the referral graph** - eleven filings by CIK: Team Car Wash 0001925965; Cresilon 0001728054; Onkos Surgical 0001654928; EVMS Holdco 0002134859; Le Botaniste 0001942198; Blue Stripes 0001819153; Bathhouse 0002064497; Crown Affair 0001795606; Oswald Co. Ltd. 0001869479; Leviant 0002150961; Peachy 0001938986
5. SEC EDGAR - Oswald Co. Ltd. Form D (the Smash Foods entity cross-reference) - https://www.sec.gov/Archives/edgar/data/1869479/000186947926000003/primary_doc.xml
6. SEC EDGAR - GoPro Exhibit 99.1, Starman Optical merger - https://www.sec.gov/Archives/edgar/data/1500435/000162828026059839/gpro2026-09x01exhibit991.htm
7. Milestone Scientific FY2025 Form 10-K (employee count, outsourced-manufacturing disclosure)
8. NASAA Electronic Filing Depository - Form D state notices (the "promote" language that disqualified RSA HoldCo; GDP Holding filing #594070)
9. New York Department of State corporate registry / public-inquiry API (Vine Enterprises, A Slight Ache LLC, Oswald Co. Ltd., Crown Affair #5595424)
10. FMCSA SAFER carrier snapshot (Dollaride, USDOT 4591930)
11. NYSDEC Environmental Notice Bulletin - Poly Craft air permit 3-3309-00187/00001 (the 89,539 lb/yr VOC ceiling)
12. FDA 510(k) K213652 - names Hassaan Ahmad as a Cresilon Vice President (used to lock his LinkedIn identity)

### State authority and economic-development releases (primary)

1. https://www.njeda.gov/njeda-board-approves-79m-for-large-scale-building-decarbonization-projects-through-retrofit-nj-program/ - X-L Plastics, $10M, 2026-06-11
2. https://www.njeda.gov/njeda-approves-first-award-under-next-new-jersey-manufacturing-program/ - Starman New Photonics, $37.5M, 2026-06-18
3. https://esd.ny.gov/esd-media-center/press-releases/empire-state-development-joins-caribbean-food-delights-celebrate - $2.75M, 2026-06-10
4. https://esd.ny.gov/esd-media-center/press-releases/empire-state-development-announces-more-32-million-expansion - Sydor Optics, 2026-07-30
5. https://esd.ny.gov/esd-media-center/press-releases/esd-announces-poly-craft-industries-expands-manufacturing-operations-orange-county - 2026-05-13
6. https://www.esd.ny.gov/esd-media-center/press-releases/governor-hochul-announces-re-opening-lockport-cabinet-factory-acquisition-candlelight-curated - 2026-05-14 (also the source naming co-investors Aaron Santarosa and Jon Ebel)
7. https://www.nyserda.ny.gov/About/Newsroom/2026-Announcements/2026-05-21-NYSERDA-Announces-Over-6-Million-Awarded-To-Integrate-EVs-Into-NY-Grid - Pvilion (reserve), 2026-05-21
8. https://www.esd.ny.gov/esd-media-center/press-releases/cheers-major-win-new-yorks-wine-industry-governor-hochul-announces - Vine Enterprises (cut on footprint)
9. https://www.njeda.gov/5-new-jersey-businesses-receive-funding-through-nj-innovation-evergreen-fund/ and https://www.njeda.gov/3-new-jersey-businesses-secure-investments/ - NJIEF rounds

### Company pages (primary)

1. https://eclipsevetcare.com/contact/ and /our-founders/ - the three-lock identity resolution on EVMS Holdco; also info@ and talent@ (the only published mailboxes)
2. https://oishii.com/pages/terms-conditions, /pages/accessibility-statement, /pages/our-farms - corporate address, both phones, 237,500 sq ft
3. https://www.cfdnyinc.com/contact/ - Caribbean Food Delights (note: caribbeanfooddelights.com 301-redirects here; the page runs a form and publishes **no** email address)
4. **https://sydor.com/meet-the-team/** - the highest-yield first-party page found this pass: 12 named people, each with a **direct dial** and a **linked `/in/` profile**
5. https://sydor.com/contact/ - sales@ and accountsreceivable@; footer links twitter.com/sydoroptics
6. https://polycraftind.com/ - address, phone, CEO
7. https://candlelightcab.com/contact-us/ - the *correct* number, vs the dead predecessor's; info@candlelightcab.com
8. https://cresilon.com/management/ and /contact-us/ - 13 named, COO identified; five mailboxes, four social links
9. https://onkossurgical.com/company/our-leadership/ and /our-team/gordon-ballard/ - the working paths; /leadership/ and /about/leadership/ both 404
10. https://www.podiumautomation.com/contact and /about - address, phone, Jamie Niu
11. https://easyaerial.com/ - `tel:+18333279828`; **no email address anywhere on the site**
12. https://www.abathhouse.com/contact - three venues; hello@abathhouse.com in the schema.org `sameAs` block
13. https://www.peachystudio.com/pages/nomad - the verified studio line
14. https://www.bluestripes.com/pages/about-us and https://bluestripescacao.square.site/
15. https://www.leviant.com/about-us - 11 named, the sector correction, connect@leviant.com, 12 Skyline Drive Hawthorne NY
16. https://pnecycle.com/about/ - NJ corporate HQ vs the Georgia plant
17. **https://www.pcmtech.com/about** - 12 named staff **plus the board**: Duncan Turner (General Partner, SOSV) and Ashwath Mehra (Board Chair)
18. https://pnecycle.com/u-s-department-of-energy-selects-princeton-nuenergy-for50-million-grant-to-build-closed-loop-cathode-to-cathode-facility/ - the press-contact block carrying `arsalan_khan@pnecycle.com`, the only first-party named address that established an email shape on this sheet
19. https://nine.energy/contact, /about/team, /projects - 8 operational + 13 under construction; the contact page is a form with **no** address or phone
20. https://www.strideconsumer.com/founder/dianna-cohen-and-elaine-choi/ - the Crown Affair CEO correction; **no Stride partner is named on it**
21. https://x-lplastics.com/ - 175 staff, 250,000 sq ft, 18 extruders, letstalk@, twitter link (note: expired TLS certificate, HTTP-only)
22. https://orthobond.com/pages/press-events - contact@orthobond.com, the only address published
23. https://www.lebotaniste.us/ - info@lebotaniste.us; the live domain (lebotaniste.com is a 114-byte stub)
24. https://www.theteamcarwash.com/about/ - 18 locations; publishes **no** email or phone on the About page itself
25. https://thea.energy/contact-us/ - documented as the reason Thea Energy was cut (no phone published)
26. https://www.starmanholding.com/charlietebele - Charles Tebele's own bio page under the Starman holding company

### Trade press / industry confirmations

1. https://www.forbes.com/sites/andrewwatman/2026/07/23/smash-foods-closes-18-million-funding-round-led-by-l-catterton-to-boost-jam-and-protein-bites-momentum/
2. https://www.prnewswire.com/news-releases/oishii-announces-first-closing-of-150m-in-series-c-financing-as-it-scales-its-indoor-smart-farm-model-302770199.html
3. https://finance.yahoo.com/technology/articles/easy-aerial-completes-20-million-130000624.html and https://www.axios.com/2026/09/01/easy-aerial-brooklyn-protests - the second also carries Mike Hayes of Insight Partners
4. https://www.podiumautomation.com/insights/podium-automation-raises-18m-series-a
5. https://www.beautyindependent.com/bathhouse-raises-35m-imaginary-ventures-others-sauna-wars/ and https://athletechnews.com/bathhouse-raises-35-million-plots-expansion-as-social-sauna-boom-scales/
6. https://www.prnewswire.com/news-releases/peachy-the-multi-unit-beauty-services-brand-takes-on-minority-investment-from-stride-consumer-partners-302729020.html
7. https://www.prnewswire.com/news-releases/crown-affair-announces-series-c-investment-led-by-stride-consumer-partners-302766290.html
8. https://ny.eater.com/news/413619/nyc-restaurant-news-september-2026 and https://www.theinfatuation.com/new-york/reviews/faux - Faux opened 2026-09-03
9. https://www.woodworkingnetwork.com/news/woodworking-industry-news/new-candlelight-cabinetry-weeks-away-reaching-full-production - ~20 employees, 2026-06-18
10. https://www.businesswire.com/news/home/20260817976950/en/ - Princeton Critical Minerals $16M (note: Businesswire now returns HTTP 403 to retrieval; re-confirmed against pcmtech.com)
11. https://njbiz.com/thea-energy-100m-fusion-power-expansion/ - Thea Energy $100M (cut on phone)
12. https://www.alleywatch.com/2026/09/the-august-2026-new-york-venture-capital-funding-report/ plus the April-to-July editions - 308 deals, ~50% AI-native
13. https://www.beautyindependent.com/westman-atelier-prelude-growth-partners-imaginary-ventures/ - Westman Atelier (reserve)
14. https://www.nrn.com/emerging-chains/bakery-cafe-maman-plots-next-level-growth-with-new-infusion-of-capital - Maman (cut on size)
15. https://amogy.co/news/... - the correction that Amogy's Kinetics round is December 2025, not May 2026
16. https://www.photonics.com/Articles/Sydor_Optics_Announces_Leadership_Change/a70973 - the April 2025 co-president appointment (Matthew and Jonathan Sydor)
17. https://www.prnewswire.com/news-releases/onkos-surgical-receives-fda-510k-clearance-for-application-of-nanocept-antibacterial-technology-to-titanium-implants-in-the-eleos-limb-salvage-system-302795409.html - the media-contact block carrying `scurry@onkossurgical.com`
18. https://www.wnypapers.com/news/article/current/2026/05/18/166114/ortt-and-bologna-announce-candlelight-cabinetry-transition and https://www.btpm.org/local/2026-05-15/candlelight-cabinetry-to-reopen-with-new-name-owners-after-state-private-investment - the Demakos / Santarosa / Ebel / Cuisine Ideale syndicate

### Job-board signal sources (scraped)

1. Oishii Paycom careers portal, job 237604 - **General Manager of Operations, Phillipsburg** (the vacant-seat signal)
2. easyaerial.com careers - open reqs for **Head of Manufacturing Operations**, Quality Engineer (Mfg Test & Inspection), Production Technician
3. Podium Automation careers - **Procurement Analyst**, **Inventory Coordinator**
4. Cresilon - Director of R&D req posted ~2026-09-01 (liveness corroboration)
5. Nuro/Ultra - open **Director of Operations** req (reserve lead; the ops seat is empty)

### Email pattern verification

1. **Primary, used**: the PNE press-contact block (`arsalan_khan@pnecycle.com`) and the Onkos press-release media contacts (`scurry@onkossurgical.com`, `ltokish@onkossurgical.com`). These two are the entire basis of the two `pattern-matched` rows.
2. **Primary, domain-confirming only**: published generic mailboxes on 17 company sites - info@ / talent@ (Eclipse), team@ (Team Car Wash), hello@ (Podium, Bathhouse), letstalk@ (X-L), info@ / quotes@ (Poly Craft), sales@ / accountsreceivable@ (Sydor), info@ (Candlelight), info@ / invest@ / sales@ / customerservice@ (Cresilon), contact@ (Orthobond), connect@ (Leviant), info@ (Le Botaniste), press@ (Crown Affair). Each confirms a mail domain and **nothing about the local-part shape**.
3. **Scraped, examined and REJECTED**: prospeo.io and LeadIQ "email format" percentage tables for nine.energy, easyaerial.com and polycraftind.com; ZoomInfo masked fragments `g***@onkossurgical.com`, `h***@oishii.com`, `m***@xlplastics.com`, `d***@polycraftind.com`. A percentage table is a model output and a masked first letter is not a shape. Recorded here so the rejection is auditable rather than invisible.

### Social handle verification (primary, first-party links)

Every handle below was taken from a link in the company's **own HTML** (footer, header social row, or schema.org `sameAs`); the platform profiles themselves are login-walled to non-browser clients.

1. X (6): x-lplastics.com -> x.com/XLPlastics; sydor.com -> x.com/sydoroptics; cresilon.com -> x.com/Cresilon; onkossurgical.com -> x.com/onkossurgical; nine.energy -> x.com/ninedotenergy; leviant.com/contact -> x.com/Leviant_Inc
2. Instagram (14): eclipsevetcare.com, oishii.com, theteamcarwash.com, cfdnyinc.com, abathhouse.com, peachystudio.com, candlelightcab.com, cresilon.com, smashfoods.com, onkossurgical.com, nine.energy, bluestripes.com, lebotaniste.us, crownaffair.com
3. LinkedIn-only, no X and no Instagram anywhere on their own site (5): easyaerial.com, podiumautomation.com, polycraftind.com, orthobond.com, pcmtech.com
4. No verifiable social presence from their own site (3): pnecycle.com, starmanholding.com, fauxny.com (the last is a password wall, so absence is not evidence of absence)

### LinkedIn (profile-level)

All twenty are personal `/in/` profiles. **No `/company/` page was used as a `linkedin_url`** - apex drops those at ingest. Company pages were used *only* as headcount sources, which is their permitted role.

Carried from the prior version (13):

1. https://www.linkedin.com/in/stevehbaker - Steve Baker, Eclipse
2. https://www.linkedin.com/in/brendansomerville - Brendan Somerville, Oishii
3. https://www.linkedin.com/in/shahar-abuhazira-40b99919 - Shahar Abuhazira, Easy Aerial
4. https://www.linkedin.com/in/jamie-niu/ - Jamie Niu, Podium Automation (URL published on Podium's own About page)
5. https://www.linkedin.com/in/jason-goodman-422780192 - Jason Goodman, Bathhouse
6. https://www.linkedin.com/in/carolyn-treasure-md - Dr. Carolyn Treasure, Peachy
7. https://www.linkedin.com/in/anna-peck - Anna Peck, Smash Foods
8. https://www.linkedin.com/in/pengzhao-pne - Peng Zhao, Princeton NuEnergy
9. https://www.linkedin.com/in/seanzheng-pureli/ - Sean Zheng, Princeton Critical Minerals
10. https://www.linkedin.com/in/giuseppe-zeppieri-37b5784a - Giuseppe Zeppieri, NineDot Energy
11. https://www.linkedin.com/in/oded-brenner-6b565a88 - Oded Brenner, Blue Stripes
12. https://www.linkedin.com/in/profilelaurentfrancois/ - Laurent Francois, Le Botaniste
13. https://www.linkedin.com/in/ech0i - Elaine Choi, Crown Affair

Resolved on this pass (7):

14. https://www.linkedin.com/in/matthew-sydor-15618614b/ - Matthew Sydor, Sydor Optics (**first-party**, published on sydor.com/meet-the-team/)
15. https://www.linkedin.com/in/hassaanwahmad/ - Hassaan Ahmad, Cresilon
16. https://www.linkedin.com/in/ezralebowitz/ - Ezra Lebowitz, Poly Craft Industries
17. https://www.linkedin.com/in/david-nichols-4b048933/ - David Nichols, Orthobond
18. https://www.linkedin.com/in/sabrina-hosang-jordan-a989bb/ - Sabrina HoSang Jordan, Caribbean Food Delights
19. https://www.linkedin.com/in/charlietebele/ - Charles Tebele, Starman New Photonics
20. https://www.linkedin.com/in/david-eigen-466566/ - David Eigen, Leviant (**single-source**, search-index attribution only; verify before use)

Sentinelled `not-found` (5), with the profiles that were examined and rejected:

21. Team Car Wash / Thomas M. Fuller - rejected `/in/thomas-fuller-9288b118b/` (American Eagle Truck Wash I-35, different company)
22. X-L Plastics / Melvin Fischman - no profile; adjacent alternates are `/in/arnold-fischman-03230868` (VP) and `/in/abe-fischman-0601a6133/` (GM)
23. Candlelight Curated / Peter Demakos - `/in/peter-demakos-pe-017088101/` is plausible on background but unlinked to the company; not shipped
24. Faux / George McNally - three same-named profiles, all different people
25. Onkos Surgical / Gordon Ballard - rejected `/in/gordon-ballard-417000ba` (UK energy-industry NED)

### Notes on data hygiene

- **The audit numbers in this brief are script output, not claims.** The checker lives at `%TEMP%\bmwfix\audit.py` and reads the finished CSV directly; the enrichment writer (`enrich.py`) refuses to write if any cell is empty or any character exceeds ASCII 127, so the "zero empty cells / zero non-ASCII" property is enforced at write time rather than asserted afterwards.
- **SEC rate-limiting and a cache wipe, reported not smoothed.** Concurrent fetching triggered HTTP 429 blocks lasting roughly 40 minutes; a later temp-directory cleaner wiped part of the local document cache mid-run. Peak retrieval was 1,534 of 4,738 `primary_doc.xml` files, 1,417 confirmed NJ/NY. The fund-name pre-filter means the unfetched remainder skews heavily to SPVs, but the ops-heavy screen is **not** exhaustive and I am not claiming it is. Next run: single-threaded at ~6 req/s from the start, and write the cache outside `%TEMP%`.
- **Three errors in the version this file replaces, corrected here.** (1) **Luxe Supply shipped as Rye Brook, NY** and is operationally **Stamford, CT**, a footprint failure; cut. (2) **Leviant shipped as a lubricants/chemicals distributor** and is a UV-C disinfection systems manufacturer, same company, wrong sector. (3) **Team Car Wash's "~13 employees"** is a mislabelled *location* count from a stale chamber directory that an aggregator read into the employee field; the real band is 201-500. Also: **Episteme Prognostics** (2-10) and **PRP Concepts** (management page is mostly outside consultants) were both shipped on unexamined size and are cut here.
- **Two `verified` phones that reach the wrong seat, labelled as such.** NineDot's 650-383-8552 is the CMO's direct dial; Peachy's (917) 694-8623 is the NoMad studio line. Both are real and both reach the company. Neither is the decision-maker's desk, and the notes say so.
- **One number explicitly blacklisted.** Candlelight Curated: **do not dial (716) 434-6543**. It is all over chamberofcommerce.com, 411.info, superpages and even woodproducts.ny.gov, and it belongs to the **foreclosed predecessor**. The live entity publishes (716) 415-4382. **The same provenance problem now extends to the social handle**: `instagram.com/candlelight_cabinetry` is the legacy brand's account and carries the same risk.
- **Aggregator poisoning and masked data rejected, not reconstructed.** A masked ContactOut fragment for Smash Foods, "(212) ***-*586", was discarded rather than pattern-completed. Two conflicting uncorroborated numbers for Princeton NuEnergy were discarded rather than picked between. Four masked email fragments and three broker "email format" percentage tables were discarded this pass on the same principle. The prior run's placeholder catch (The Halal Shack, "(212) 555-1234", "123 ABC, Albany") remains the standing example of why aggregator data never reaches `verified`.
- **Three name-collision traps caught by fetching the wrong site first.** `xlplastics.com` = an unrelated machinery maker in Vadodara, India (the NJ company is `x-lplastics.com`); `bathhousestudios.com` = an unrelated East Village event venue (the funded company is `abathhouse.com`); `ninedot.com` = an unrelated Rhode Island web agency (the live domain is `nine.energy`). Also: `3dktech.com` now redirects to `matterwave.us` (Philadelphia), `popwheels.bike` is a parked for-sale domain, and **`lebotaniste.com` is a 114-byte stub against the live `lebotaniste.us`**.
- **Five person-level name collisions caught and resolved or sentinelled this pass**: Thomas Fuller (three people, one at a truck wash; sentinelled), Gordon Ballard (LinkedIn's own disambiguation page returns "10+ profiles"; sentinelled), Peter Demakos (a plausible Buffalo engineer with no link to the company; sentinelled), George McNally (three unrelated professionals; sentinelled), David Eigen (resolved against the Clarifai ML researcher, shipped single-source).
- **A funding premise corrected before it could burn a call.** Amogy's widely-repeated "Kinetics Energies round, ~May 2026" is dated **2 to 3 December 2025** by three independent primary sources; Amogy's own news index shows no 2026 funding event at all.
- **Dedupe method.** Exact-name plus normalised-stem matching (lowercased, punctuation stripped, corporate suffixes removed) against **all 40 prior BMW CSVs** and **1,027 `deals.json` company stems**. Result: 18 net-new, 7 explicitly-labelled re-ships from the file being replaced, **0 collisions** with any other prior run. The DM-level dedupe earned its keep: **Bergen Burgers Hospitality files under the same phone (917-710-8886) as VCR Group**, the same operator behind both entities, so it was cut on the DM rule, not the company rule.
- **Retrieval failures recorded rather than worked around:** ROI-NJ returns HTTP 403 (every ROI-NJ claim was re-confirmed against Businesswire or NJBIZ); **Businesswire now also 403s**; **crunchbase.com 403s**; **cwonj.com/officers-members/ 403s**, which is why Team Car Wash's association path ships without a named fellow officer; **DuckDuckGo's HTML endpoint now serves a CAPTCHA to non-browser clients**, so the `site:linkedin.com/in` route ran through a search API with a domain filter instead; LinkedIn personal `/in/` pages return HTTP 999 unauthenticated (which is why every profile above was identity-matched on a headline, a location, a post or a first-party link rather than a rendered page); BevNET and NOSH article bodies are paywalled (every name sourced there was re-verified against a non-paywalled primary); `bizjournals.com` blocks fetching; `newlab.com/companies` and `futurelabs.nyc/portfolio` 404 or refuse connections, so those portfolios are unswept; `easyaerial.com/contact`, `onkossurgical.com/leadership/`, `bluestripes.com/pages/contact-us` and `oishii.com/pages/contact` all 404 or publish nothing, each worked around via a different first-party page and each documented in the affected row.
- **Reserve leads, gate-cleared but not shipped (the 26th through 32nd):** Amogy (Brooklyn, VP Manufacturing named, 142 staff; cut only because its freshest signal is a technical milestone, not a dated capital event in the window), Pvilion, PopWheels, Milestone Scientific, PolyGone Systems, Westman Atelier, Dollaride. All carry a named DM and a phone; say the word and they ship.
- **No `deals.json` or `log.csv` written.** The CSV is the only intake artifact, per the ingest contract.
