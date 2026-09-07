---
agent: bmw
query: NJ/NY VC-backed and growth-equity-funded operating companies in ops-heavy NON-software sectors — funded, named ops DM, direct phone, sourced headcount, dated round
date: 2026-09-05
industry: Venture Capital + Startups (portfolio-company side)
sub_segment: NJ/NY funded companies in ops-heavy non-engineering sectors — F&B, multi-site consumer services, CPG, apparel, distribution, medical device, materials, light manufacturing, healthcare services
geo: New Jersey / New York only (hard gate)
size_band: 10–500 headcount (Kenneth override, 2026-08-27); revenue band not enforced this run
pitch: Operational AI infrastructure for a company that just took on capital and the ops load that came with it — $2,500 flagship build
leads_delivered: 25
top_signal: Eclipse Specialty & Emergency Pet Care put $129,821,124 fully sold across 5 investors into ONE 24/7 veterinary hospital with 88 team-member-owners — and the officer list includes the CEO of a 56-hospital PE roll-up
csv: 2026-09-05-njny-vc-startups.csv
---

# NJ/NY Venture Capital + Startups lead list: funded operators in the non-software half of the market

## Scope

- **Industry / sub-segment:** VC and growth-equity **portfolio companies**, not the funds. The fund itself is 8–25 people and buys almost nothing; the portfolio company is the account. A funded *software* startup fails the gate because it already owns the engineering bench Auctus sells instead of. The screen: **funded NJ/NY companies in ops-heavy NON-software sectors** — food and beverage, multi-site consumer services, CPG, apparel, distribution, medical device, materials, light manufacturing, healthcare and life-sciences services.
- **Geo:** New Jersey / New York only. Hard gate, tested against the **operating** HQ, not the filing address.
- **Size band:** 10–500 headcount (Kenneth's 2026-08-27 override).
- **Requested vs delivered:** 25 requested → **25 shipped**. Not padded; 76 companies were researched by hand to get here.
- **Run date:** 2026-09-05 (rewrite executed 2026-09-06).

**What changed from the version this file replaces.** That run shipped 14 against a 25-account target and left headcount unknown or explicitly unverified on 10 of those 14 — which means those rows never actually cleared the size gate, since the band *is* the qualification. This run widened the source funnel, closed the headcount gap on every row, and caught three errors in the prior list that would have burned calls (below). Seven leads are re-shipped from the prior version, each explicitly labelled and each carrying either a newer signal or a closed gap; eighteen are net-new.

---

## Verification funnel

- **Candidates sourced: 4,784** → **hand-researched: 76** → **cleared the gate: 25** → **shipped: 25**.

How the pool was built — the prior run swept SEC Form D daily indexes only, 2026-07-01 → 2026-09-04. This run widened it on four axes:

| Stage | Count |
|---|---|
| SEC EDGAR full-text sweep, **NJ + NY**, **2026-04-01 → 2026-09-05** (5 months, vs 2 previously) | **4,738 filings** |
| — of which Form D | 2,560 |
| — of which **Form D/A amendments** (missed entirely by the prior run) | 2,095 |
| — of which **Reg CF Form C / C-A** (missed entirely by the prior run) | 83 |
| After stripping fund / SPV / vehicle filers by name pattern | **1,200 non-fund-named** |
| `primary_doc.xml` retrieved and parsed (SEC rate-limited the sweep — see data hygiene) | 1,534 fetched → **1,417 confirmed NJ/NY** by declared issuer address |
| Issuers whose Form D `industryGroup` is ops-heavy and non-software | 49 unique; 128 in the wider non-fund, non-real-estate screen |
| **Non-EDGAR origination surfaces** (AlleyWatch ×5 months, NJEDA, NYSERDA, Empire State Development, ROI-NJ, NJBIZ, BevNET/NOSH/Food Business News, The Fashion Law trackers, Castle Placement, Techstars NYC / ERA / Newlab / SOSV / Urban Future Lab / HAX Newark) | **46 additional keepers** |
| Researched by hand | **76** |
| Cleared the gate | **25** |

**Cut and why — the 51 hand-researched companies that did not ship:**

- **11 — out of footprint.** The single most valuable category, because every one of these *looks* like a clean NJ/NY lead. **Apothékary** — the decisive check of the run: its own Terms of Service gives 8352 Terminal Road Ste C, **Lorton, VIRGINIA**, and its LinkedIn HQ agrees. It had a real $16M Shiseido-backed round on 2026-07-07 and it is simply not a NY company. **Luxe Supply** — *shipped in the version this file replaces as Rye Brook, NY*; its own LinkedIn says **Stamford, CONNECTICUT**, and every job posting (Shipping Specialist, Accounting Associate, Director of Accounting) is posted to Stamford, with one reading "our Stamford, Connecticut offices." Rye Brook is a registered address, not an operating footprint. That is a footprint failure I am correcting, not inheriting. **3DK Tech** — 3dktech.com now 301-redirects to matterwave.us and the footer reads "3DK Tech Inc. (d/b/a MatterWave) · Advanced manufacturing · **Philadelphia, PA**"; the Newark association is a historical HAX-accelerator artifact. **Urologic Health** — its own release dateline is "JERSEY CITY, N.J. **and OR YEHUDA, Israel**," it was incubated at the MEDX/EdgeLabs studio in Israel, and Jersey City is a stated *plan* for the seed proceeds, not a confirmed operating site. **Vine Enterprises** — a $12M ESD award and 69 jobs, but both name-matching entities in the NY Department of State registry carry **only** an address in Carmel, Indiana, and syracuse.com reported the CEO "could not be reached." **Premier Lacrosse League** — Manhattan legal address, but a BBB registration at El Segundo CA, a 310 phone, an LA dateline and a prior Torrance HQ listing; genuinely bi-coastal and unresolved. Plus **Light Wave Holding** (= Lightwave Dental, Woodbridge VA), **Medora Manufacturing** (Louisiana operations), **Kite Topco** (= FGS Global), **Brami** (NY press dateline, Carlsbad CA legal address), **Whisps / The Farmer Companies** (the entity that raised is Burlington VT).
- **14 — wrong sector.** Software, AI-native, fintech, crypto, dev-tools. **Dalton Mills** is the instructive one: a $9,199,981 fully-sold Westfield NJ round that looked like a textile manufacturer by name and is an **AI no-code operating system for trades businesses** by product. **Yuvo Health** was cut on a judgment call and I want it flagged for override — it is a real FQHC value-based-care operator with six named New York health-center partners, but it staffs a CTO, a VP of Engineering and a VP of Analytics and describes itself as "a population health *and technology* partner," with a team spread across North America **and India**. If Kenneth reads the ICP as "healthcare services operator" rather than "software company," flip it back. Also cut: Lyzr, Poaster Technologies, Qualitate, **Innabox** (Matawan NJ, $9,795,824 of $10,000,000 — a genuinely strong signal, but an AI SDR tool), K Health, Modal Labs, Nomos AI, Cover Genius, Taktile, Ramp, Circle.
- **9 — out of shape on size.** Over the ceiling: **Wonder Group** ($354,399,851 sold, 140 locations, thousands of staff, Marc Lore's in-house tech), **Blank Street** (100+ stores, $104,999,981 sold), **Cityblock Health** (~200k members, $2.2B annualised revenue), **Vita Coco** (public), **Maman** (56 bakery-café units across 9 states, ~$90M sales). Under the floor: **Episteme Prognostics** (LinkedIn 2–10, four people publicly listed — it shipped in the prior version and should not have), **Smearcase** (2–10 band, four listed, no ops or supply-chain hire on the roster), **Dreamcatcher Holdco** (2–10), **PRP Concepts** — subtle and worth recording: its `/management-team/` page names 12 humans, but at least six are explicitly outside consultants or partners at other firms (Reitler Kailas & Rosenblatt, Bridge CFO Services, Two Rivers Tax & Accounting, Biostatistical Consulting) and a 13th entry is a consultancy with no person named. Real W-2 headcount is plausibly single digits. It shipped in the prior version on an unexamined band.
- **6 — no phone found, after working every route.** **Thea Energy** is the most painful cut on the sheet: Kearny NJ, a $100,000,000 Series B on 2026-05-28 led by Thomas Tull's US Innovative Technology Fund, a $20M ARPA-E SCALEUP award on 2026-07-27, a named VP of Operations (Jason Priebe), 51–200 staff, a 15,000 sq ft purpose-built magnet lab and a second North Jersey facility announced. They publish **no phone anywhere** — contact page, careers page and every press release carry only `info@thea.energy`. A 603 number surfaced in a search snippet; I fetched the live page twice and it is not there, and 603 is New Hampshire. I will not ship a number that isn't on a real source. Also cut on phone: **Riven Systems** ($7.9M pre-seed 2026-08-13, Cerberus-led, email only), **Smearcase**, **3rd Deck Brewing** (267 = Philadelphia against a Jersey City apartment; almost certainly a personal mobile), **Vine Enterprises**, **MatterWave**.
- **4 — no headcount figure, so the size gate was never actually cleared.** **Westbury Lumber** is the one I would most want a human to overrule: Red Creek NY, a named owner-operator (Jason Smith), a **`verified` phone on two independent sources**, a 201-acre acquisition from Empire State Development announced 2026-07-09, and a 20-year-old sawmill adjacent to the new site. But ESD disclosed no jobs figure and no dollar amount, there is no LinkedIn company page, and westburylumber.com does not resolve. Deriving a headcount from 201 acres would be fiction. Also **GDP Holding** (a $3,300,000 fully-sold, zero-revenue 2025 newco whose only link to an operating restaurant is a shared street address), **Faux** — retained on a *shown-arithmetic* derivation rather than cut, flagged in its row — and **Conamix**.
- **3 — shell or investment vehicle with no operating business.** **RSA HoldCo** is the sponsor-address trap firing in its purest form: SEC industry "Manufacturing," $1,895,000 of $2,000,000 sold, and the address 101 W. 12th St. **#4H** is an apartment. The NASAA copy of the filing carries the issuer's own language on both related persons — *"An entity controlled by Mr. Patel will receive a **promote** related to this transaction"* — which is independent-sponsor / search-fund economics, not an operating company. I could not identify what "RSA" manufactures, where a plant is, or whether an acquisition has closed. Also the Broadway-show SPVs (four filings sharing the phone 646-779-4882 — one theatrical GM's office) and **Maisonette World** (2025-incorporated, original founders listed, Arizona phone — reads like an asset purchase of a business that ran out of road).
- **4 — duplicates against prior runs.** **LAVIT Holdings** and **Wandering Bear** both surfaced high and are both already shipped by the 2026-08-29 run of this lane. **Bergen Burgers Hospitality LLC** (New York NY, $450,000 of $1,000,000, filed 2026-04-10) was caught on the **DM** rule rather than the company rule: its SEC issuer phone is **917-710-8886 — the identical number VCR Group files under**, i.e. the same operator behind both entities. **Chica Chida** — sole officer Samuel Hirsch is already the shipped DM on Piermont Brands.
- **0 — closed or dead.** Every shipped company was liveness-checked.

---

## Top leads (ranked by fit × signal × reachability)

1. **Eclipse Specialty & Emergency Pet Care** (Whippany, NJ) — $129,821,124 fully sold across **five** investors, into **one** 24/7 hospital with 88 team-member-*owners*. The only `verified` phone that also reaches the CEO. — fit 5 / signal 5 / reach 5
2. **Oishii Farm Corporation** (Jersey City, NJ) — $150M Series C first close, three NJ grow sites, 300+ retail doors — and the **GM of Operations seat is vacant**, so the COO is personally carrying plant ops. — fit 5 / signal 5 / reach 5
3. **Easy Aerial** (Brooklyn, NY) — $20M Series B (Insight) on 2026-08-31, and the **Head of Manufacturing Operations req is open** while Series B money doubles output on a production floor they moved into under duress. — fit 5 / signal 5 / reach 4
4. **Team Car Wash** (Westfield, NJ) — 18 NJ sites and **$18,700,000 of a $22M authorisation still unsold**. The "~13 employees" that made it unqualified last run was a mislabelled *location* count. — fit 5 / signal 5 / reach 4
5. **Podium Automation** (Brooklyn, NY) — $18M Series A, a 10,000 sq ft Brooklyn factory, and a **contractual 4-week PO-to-ship guarantee** that moves the constraint onto procurement the moment volume steps up. They're hiring a Procurement Analyst and an Inventory Coordinator right now. — fit 5 / signal 5 / reach 4
6. **X-L Plastics** (Clifton, NJ) — 175 staff, 250,000 sq ft, **18 extruders running 24 hours a day**, and a $10M grant to electrify the plant without stopping it. — fit 5 / signal 4 / reach 4
7. **Caribbean Food Delights** (Tappan, NY) — 40,000 patties/hour in 103,000 sq ft; a $17M expansion added ~30% more headcount inside the same building, against an annual SQF audit. — fit 5 / signal 4 / reach 5
8. **Bathhouse** (Brooklyn, NY) — $35M, three venues at ~62 staff each, going to ten by 2028 on licensed labour — and recruiting currently runs through a co-founder's personal LinkedIn feed. — fit 5 / signal 4 / reach 5
9. **Peachy** (New York, NY) — 16 studios in 6 cities, every treatment delivered by a board-certified NP against a lot-tracked refrigerated drug and a fixed $425 price. — fit 5 / signal 4 / reach 5
10. **Poly Craft Industries** (Middletown, NY) — a **hard 89,539 lb/year VOC ceiling** computed monthly across four flexo presses on one shared RTO, with Phases 2 and 3 adding capacity against a ceiling that does not move. — fit 5 / signal 4 / reach 5
11. **Sydor Optics** (Rochester, NY) — 128 staff, standing up a second 100,000 sq ft plant by Fall 2027 while the original line keeps shipping. — fit 5 / signal 4 / reach 5
12. **Candlelight Curated** (Lockport, NY) — restarting a made-to-order cabinetry plant from a **cold stop** at ~20 of 100 target heads. Maximum pain, zero incumbent system. — fit 5 / signal 4 / reach 5
13. **Cresilon** (Brooklyn, NY) — $28,999,199 of $29,000,000 across 217 investors, federally filed and never press-released; ISO 13485 QMS. — fit 5 / signal 4 / reach 5
14. **Faux** (New York, NY) — **opened three days ago**; offering went fully sold the day after. Two businesses in one building in week one. — fit 5 / signal 5 / reach 4
15. **Orthobond** (Monmouth Junction, NJ) — Form D filed **five days ago**, $1,654,000 still open. — fit 4 / signal 5 / reach 5
16. **Smash Foods** (Brooklyn, NY) — **6,000 → 10,000 retail doors in twelve months** on a 19-person team. — fit 5 / signal 5 / reach 3
17. **Princeton NuEnergy** (Monmouth Junction, NJ) — $50M DOE grant, four sites in four states on an 11–50 ops bench. — fit 4 / signal 5 / reach 3
18. **Princeton Critical Minerals** (Newark, NJ) — $16M including NJEDA Evergreen; 12 people scaling field deployments and US manufacturing at once. — fit 4 / signal 5 / reach 4
19. **Onkos Surgical** (Parsippany, NJ) — $37,245,260; 12 miles from Orthobond and already a commercial partner. — fit 5 / signal 3 / reach 5
20. **NineDot Energy** (Brooklyn, NY) — 28 BESS projects funded at once, where a slipped permit is a **covenant event**. — fit 5 / signal 4 / reach 3
21. **Starman New Photonics** (New York, NY / Warren NJ plant) — NJEDA's first-ever Next NJ Manufacturing award, **plus a $285M GoPro merger signed five days ago**. — fit 4 / signal 5 / reach 3
22. **Blue Stripes** (New York, NY) — $7,650,002 still unsold; just stepped from natural channel into Target nationwide with 35 people. — fit 4 / signal 4 / reach 4
23. **Le Botaniste** (New York, NY) — 6–7 units across two countries on one thin management layer, open-ended offering still taking money. — fit 5 / signal 3 / reach 5
24. **Leviant** (Hawthorne, NY) — $2,799,972 still unsold; nine operating staff selling hardware into hospital procurement. — fit 4 / signal 4 / reach 4
25. **Crown Affair** (New York, NY) — all Sephora doors nationwide on a ~68-person team, under an EDI regime that fines you for forecast error. — fit 4 / signal 4 / reach 3

---

## Signals worth a same-day touch

- **Eclipse Specialty & Emergency Pet Care** — $129,821,124 **fully sold** across five investors, first sale 2026-03-19, on a single 88-person hospital. Reach **Steve Baker, Co-Founder & CEO**, at **(862) 404-0991** — the only number on this sheet corroborated on the company's own contact page, its Facebook, Yelp *and* the SEC filing. [Form D](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0002134859&type=D) · [founders](https://eclipsevetcare.com/our-founders/)
- **Faux** — opened **2026-09-03**; Form D/A **2026-09-04** shows $1,500,000 fully sold, up from $1,000,000 with 14 investors in June. Reach **George McNally** at **(917) 227-0540**. Do not quote the Form D revenue range at him — it is mis-selected and he will know. [Eater](https://ny.eater.com/news/413619/nyc-restaurant-news-september-2026)
- **Starman New Photonics** — **2026-09-01**, GoPro signed a definitive agreement to merge with Starman Optical: $285,000,000 cash plus repayment of ~$92M of debt, five days ago, on top of NJEDA's first-ever Next New Jersey Manufacturing award ($37.5M) in June. Reach **Charles Tebele** at **646-597-4677**. [GoPro SEC exhibit](https://www.sec.gov/Archives/edgar/data/1500435/000162828026059839/gpro2026-09x01exhibit991.htm)
- **Orthobond** — Form D **2026-09-01**, $8,346,000 of $10,000,000, **$1,654,000 still open**. Reach **David Nichols** at **848-274-0510** (double-corroborated: company contact page + Form D issuer phone).
- **Easy Aerial** — $20,000,000 Series B **2026-08-31**, Insight Partners. Reach **Shahar Abuhazira** at **1-833-327-9828**. Know the context first: they were evicted from the Brooklyn Navy Yard in February over IDF-sales protests and stayed in Brooklyn.
- **Team Car Wash** — Form D 2026-07-08: $3,300,000 of $22,000,000, **$18,700,000 still unsold**, 18 NJ sites. Reach **Thomas M. Fuller** at **(732) 624-9090** — the Piscataway flagship line; ask for Tom by name.
- **Oishii** — $150M Series C first close 2026-05-13 and a **vacant GM of Operations seat** at the 237,500 sq ft Phillipsburg farm. Reach **Brendan Somerville, COO**, at **908-800-2437**.

---

## Patterns I noticed

**1. The state economic-development agencies are a better lead source than the venture press, and nobody in this lane works them.** Five of the top twelve leads — Caribbean Food Delights, Poly Craft, Sydor Optics, Candlelight Curated, X-L Plastics — came from NJEDA and Empire State Development award announcements, not from any funding database. These releases are structurally better than a Form D for this pitch: they name the CEO *with a quote*, state the dollar amount, state the **job count** (which solves the headcount gate outright — "36 new / 92 retained" is a `verified` figure), describe the physical expansion, and are dated. And the recipients are exactly the shape Auctus wants — 20-to-200-person family-held manufacturers with a real plant and no tech seat. **Canonicalise `esd.ny.gov/esd-media-center/press-releases` and `njeda.gov/news` as a standing weekly sweep.** Caveat for the next run: ESD's pagination is unreliable and I can only certify ~85% coverage of April–September.

**2. Sector labels lie in both directions, and the Form D `industryGroup` field is the least reliable of all.** **Dalton Mills** sounds like a textile mill and is an AI platform for trades businesses. **Leviant** was carried in the prior version as a lubricants distributor and is a **UV-C disinfection hardware manufacturer**. **EVMS Holdco** is an opaque holdco name that resolves to a veterinary hospital — and became the best lead on the sheet. **X-L Plastics** shares a name with an unrelated Indian machinery maker; **Bathhouse** shares one with an East Village event venue; **NineDot Energy** shares one with a Rhode Island web agency. Every one of those is a wasted call or a wrong number if you trust the label. The rule that actually worked: **resolve what the company physically does and where it physically does it, before scoring anything.**

**3. The prior run's #1 finding was right, and it now has a second edge.** The sponsor-address trap fired again — **RSA HoldCo** filed SEC industry "Manufacturing" from an apartment at 101 W. 12th St #4H, with the filing's own "promote" language exposing it as a search-fund vehicle. But the screen also **cleared a suspect**: EVMS Holdco looked exactly like a PE roll-up (a 2026 Delaware holdco, eight executive officers, $129.8M in one tranche) and turned out to be a real single-site operator, proven by matching the SEC address, the SEC phone and three of the eight officers against the company's own pages. **The test is not "does this smell like a fund" — it's "do the filing's address, phone and named officers all reconcile to an operating company's own website."** That check is cheap, and it now works in both directions.

**4. `totalRemaining > 0` remains the strongest ranking feature, and it survived the wider window.** Seven of the 25 have material capital **still unsold** as of filing: Team Car Wash ($18.7M open), Blue Stripes ($7.65M), Leviant ($2.8M), Orthobond ($1.65M), plus Milestone Scientific ($2.69M) and CleanFiber ($4.5M) in reserve. An open Reg D means the founder is in market, taking calls, and thinking about the next twelve months of spend — strictly better than four weeks after a close-and-announce. Extending the window back to April did **not** dilute this: the April–June cohort produced Blue Stripes and Faux, both still open at the time of filing.

**5. The vacant-ops-seat signal outranks the funding amount.** Three of the top five leads are hiring for the exact seat the pitch replaces, *right now*: Oishii is recruiting a **GM of Operations** for Phillipsburg, Easy Aerial has an open **Head of Manufacturing Operations** req, and Podium Automation is hiring a **Procurement Analyst and an Inventory Coordinator**. A company that has posted the job has already admitted the workflow is broken, priced the problem at a salary, and failed to fill it — which is a strictly stronger buying signal than a press release about money. **Next run: scrape the careers page of every candidate that clears the footprint gate, and rank an open ops req above round size.**

**6. DTC-native consumer brands have structurally removed the phone from the web — and the SEC filing is the workaround.** Smash Foods, Crown Affair, Smearcase, Thea Energy and Riven Systems publish no voice line anywhere: not the footer, not `/contact`, not the Terms of Service. Two of those were rescued only by the SEC sweep, and one by an **entity cross-reference** — Smash Foods' privacy policy names the legal entity "Oswald Co Ltd," which filed its own Form D whose issuer address (227 West Street, Brooklyn) exactly matches Smash Foods' own Terms of Service, and whose director list includes the L Catterton partner quoted in the funding release. **When a brand publishes no phone, read its privacy policy for the legal entity name and then search EDGAR for that name.** That single move turned two dead rows into callable leads.

---

## Where I'm uncertain

- **Nineteen of 25 phones are `main-line`, not direct dials.** They are real, published, first-party numbers, but most will be answered by a gatekeeper. Only three are `verified` — and two of those three carry a caveat Kenneth must read: **NineDot's 650-383-8552 is the CMO's direct dial, not the ops VP's**, and Peachy's verified number is a studio line, not corporate. I chose to ship a real number that reaches a real human over an unreachable perfect one, and I labelled it rather than dressing it up.
- **Three phones are `single-source` SEC issuer numbers, and two have area codes that do not match the HQ.** Smash Foods' 434 (Charlottesville VA) against a Brooklyn HQ, and Princeton NuEnergy's number is **2023 vintage** from an old filing. These are issuer-declared primary-source numbers, not scrapes — but they are most likely officer mobiles, and I would dial them expecting a person, not a switchboard. I explicitly rejected the two conflicting aggregator numbers for Princeton NuEnergy (Buzzfile 215-410-8747, chamberofcommerce 973-818-3428) rather than pick one.
- **Twelve of 25 `linkedin_url` fields are blank.** That is a real gap for **apex**, and it is deliberate: LinkedIn returns HTTP 999 on personal profiles to unauthenticated fetchers, so a profile I could not identity-match ships blank. The Thomas Fuller collision (three distinct Thomas Fullers, one at a truck wash) is still unresolved from the prior run.
- **Faux's headcount is derived, not found.** The arithmetic is shown in the row. A restaurant that opened three days ago has no LinkedIn page and no published staff count; I derived from three revenue-generating levels rather than cut a lead whose signal is the freshest on the sheet. Treat it as an estimate. **Team Car Wash's ~118 is likewise derived**, though it is corroborated by a LinkedIn band of 201–500.
- **Several LinkedIn employee *bands* are visibly stale where the *listed count* is not.** Smash Foods reads "2–10" while listing 19 people; Podium reads "2–10" while listing 21; Crown Affair reads "11–50" while listing 67; Westman Atelier reads "11–50" while listing 193; X-L Plastics reads "11–50" against the company's own stated 175. I used the listed count or the company's own figure and said so per row — but this is a systematic weakness in the `range` label and Kenneth should not treat any band as precise.
- **Blue Stripes' HQ is genuinely ambiguous.** The SEC address is a residence in Closter NJ; LinkedIn's primary location is a **flex-warehouse suite in Cedar Falls, Iowa**; the only operating storefront and the CEO are in New York. Both the NJ and NY addresses are inside the footprint gate so the lead holds either way, but the row is shipped as New York and the ambiguity is flagged.
- **Starman New Photonics is five days into a $285M merger.** That cuts both ways — either urgency or total paralysis — and there is no named plant leader for the Warren facility, only a Manhattan holding-company CEO.
- **Milestone Scientific is a judgment call I left out.** It is a NYSE American-listed microcap with **15 full-time employees** (FY2025 10-K), a **`verified` phone on three sources**, and $2,687,500 of an April raise still unsold — but it is public and it outsources all manufacturing ("relying exclusively on two third parties"). If Kenneth's filter is "small NJ company with a fresh capital event and an ops bottleneck," it belongs on the list; if the filter is "private manufacturer," it does not. I cut it; I would not argue hard.
- **Westbury Lumber is the cut I would most want overruled.** Named owner-operator, a `verified` phone on two independent sources, 201 acres acquired from ESD in July, a 20-year-old adjacent sawmill. It fails only on headcount, and only because ESD disclosed no jobs figure and the company has no website or LinkedIn page. **One call resolves it.** I would not derive a staff count from acreage.
- **EDGAR coverage is partial and I am not going to pretend otherwise.** SEC rate-limited the sweep with HTTP 429 after concurrent fetching, and the local document cache was later wiped by a temp-directory cleaner mid-run. Peak retrieval was **1,534 of 4,738** `primary_doc.xml` files (1,417 confirmed NJ/NY). The fund-name pre-filter means the unfetched remainder is heavily weighted toward SPVs, but I cannot claim the ops-heavy screen is exhaustive. Reported as a real limitation, not smoothed over.
- **`email_pattern`, `referral_intro_path`, `referral_mutuals` and `sms_consent` are blank on all 25 rows by design.** No DM email was caught on a real source; no warm path exists; no consent record exists. These hand off to **bosch**. A row with a named DM, a real phone and an honest empty email column is a complete bmw deliverable — inventing an address would hand bosch a lie to inherit and cruise a bounce.

---

## Sources

Accessed 2026-09-05 / 2026-09-06. Tiers: **primary** (SEC filing, official company page, state/authority release), **trade** (industry press), **scraped** (third-party aggregator).

### Primary directories and registries

1. SEC EDGAR full-text search, location-filtered — `https://efts.sec.gov/LATEST/search-index?q=&forms=D&locationCodes=NJ|NY&startdt=2026-04-01&enddt=2026-09-05` (4,738 filings: 2,560 Form D, 2,095 D/A, 83 Form C/C-A)
2. SEC EDGAR Form D `primary_doc.xml` — fetched per issuer; 1,417 confirmed NJ/NY by declared principal place of business
3. SEC EDGAR submissions API — `https://data.sec.gov/submissions/CIK##########.json` (liveness + registered-phone re-verification)
4. SEC EDGAR — Oswald Co. Ltd. Form D (the Smash Foods entity cross-reference) — https://www.sec.gov/Archives/edgar/data/1869479/000186947926000003/primary_doc.xml
5. SEC EDGAR — GoPro Exhibit 99.1, Starman Optical merger — https://www.sec.gov/Archives/edgar/data/1500435/000162828026059839/gpro2026-09x01exhibit991.htm
6. Milestone Scientific FY2025 Form 10-K (employee count, outsourced-manufacturing disclosure)
7. NASAA Electronic Filing Depository — Form D state notices (the "promote" language that disqualified RSA HoldCo; GDP Holding filing #594070)
8. New York Department of State corporate registry / public-inquiry API (Vine Enterprises, A Slight Ache LLC, Oswald Co. Ltd., Crown Affair #5595424)
9. FMCSA SAFER carrier snapshot (Dollaride, USDOT 4591930)
10. NYSDEC Environmental Notice Bulletin — Poly Craft air permit 3-3309-00187/00001 (the 89,539 lb/yr VOC ceiling)

### State authority and economic-development releases (primary)

1. https://www.njeda.gov/njeda-board-approves-79m-for-large-scale-building-decarbonization-projects-through-retrofit-nj-program/ — X-L Plastics, $10M, 2026-06-11
2. https://www.njeda.gov/njeda-approves-first-award-under-next-new-jersey-manufacturing-program/ — Starman New Photonics, $37.5M, 2026-06-18
3. https://esd.ny.gov/esd-media-center/press-releases/empire-state-development-joins-caribbean-food-delights-celebrate — $2.75M, 2026-06-10
4. https://esd.ny.gov/esd-media-center/press-releases/empire-state-development-announces-more-32-million-expansion — Sydor Optics, 2026-07-30
5. https://esd.ny.gov/esd-media-center/press-releases/esd-announces-poly-craft-industries-expands-manufacturing-operations-orange-county — 2026-05-13
6. https://www.esd.ny.gov/esd-media-center/press-releases/governor-hochul-announces-re-opening-lockport-cabinet-factory-acquisition-candlelight-curated — 2026-05-14
7. https://www.nyserda.ny.gov/About/Newsroom/2026-Announcements/2026-05-21-NYSERDA-Announces-Over-6-Million-Awarded-To-Integrate-EVs-Into-NY-Grid — Pvilion (reserve), 2026-05-21
8. https://www.esd.ny.gov/esd-media-center/press-releases/cheers-major-win-new-yorks-wine-industry-governor-hochul-announces — Vine Enterprises (cut on footprint)
9. https://www.njeda.gov/5-new-jersey-businesses-receive-funding-through-nj-innovation-evergreen-fund/ and https://www.njeda.gov/3-new-jersey-businesses-secure-investments/ — NJIEF rounds

### Company pages (primary)

1. https://eclipsevetcare.com/contact/ and /our-founders/ — the three-lock identity resolution on EVMS Holdco
2. https://oishii.com/pages/terms-conditions, /pages/accessibility-statement, /pages/our-farms — corporate address, both phones, 237,500 sq ft
3. https://www.cfdnyinc.com/contact/ — Caribbean Food Delights (note: caribbeanfooddelights.com 301-redirects here)
4. https://sydor.com/contact/ and /meet-the-team/
5. https://polycraftind.com/ — address, phone, CEO
6. https://candlelightcab.com/contact-us/ — the *correct* number, vs the dead predecessor's
7. https://cresilon.com/management/ — 13 named, COO identified
8. https://onkossurgical.com/company/our-leadership/ — the working path; /leadership/ and /about/leadership/ both 404
9. https://www.podiumautomation.com/contact and /about — address, phone, Jamie Niu
10. https://easyaerial.com/ — `tel:+18333279828`
11. https://www.abathhouse.com/contact — three venues
12. https://www.peachystudio.com/pages/nomad — the verified studio line
13. https://www.bluestripes.com/pages/about-us and https://bluestripescacao.square.site/
14. https://www.leviant.com/about-us — 11 named; the sector correction
15. https://pnecycle.com/about/ — NJ corporate HQ vs the Georgia plant
16. https://www.pcmtech.com/about — 12 named
17. https://nine.energy/contact, /about/team, /projects — 8 operational + 13 under construction
18. https://www.strideconsumer.com/founder/dianna-cohen-and-elaine-choi/ — the Crown Affair CEO correction
19. https://x-lplastics.com/ — 175 staff, 250,000 sq ft, 18 extruders (note: expired TLS certificate)
20. https://thea.energy/contact-us/ — documented as the reason Thea Energy was cut (no phone published)

### Trade press / industry confirmations

1. https://www.forbes.com/sites/andrewwatman/2026/07/23/smash-foods-closes-18-million-funding-round-led-by-l-catterton-to-boost-jam-and-protein-bites-momentum/
2. https://www.prnewswire.com/news-releases/oishii-announces-first-closing-of-150m-in-series-c-financing-as-it-scales-its-indoor-smart-farm-model-302770199.html
3. https://finance.yahoo.com/technology/articles/easy-aerial-completes-20-million-130000624.html and https://www.axios.com/2026/09/01/easy-aerial-brooklyn-protests
4. https://www.podiumautomation.com/insights/podium-automation-raises-18m-series-a
5. https://www.beautyindependent.com/bathhouse-raises-35m-imaginary-ventures-others-sauna-wars/ and https://athletechnews.com/bathhouse-raises-35-million-plots-expansion-as-social-sauna-boom-scales/
6. https://www.prnewswire.com/news-releases/peachy-the-multi-unit-beauty-services-brand-takes-on-minority-investment-from-stride-consumer-partners-302729020.html
7. https://www.prnewswire.com/news-releases/crown-affair-announces-series-c-investment-led-by-stride-consumer-partners-302766290.html
8. https://ny.eater.com/news/413619/nyc-restaurant-news-september-2026 and https://www.theinfatuation.com/new-york/reviews/faux — Faux opened 2026-09-03
9. https://www.woodworkingnetwork.com/news/woodworking-industry-news/new-candlelight-cabinetry-weeks-away-reaching-full-production — ~20 employees, 2026-06-18
10. https://www.businesswire.com/news/home/20260817976950/en/ — Princeton Critical Minerals $16M
11. https://njbiz.com/thea-energy-100m-fusion-power-expansion/ — Thea Energy $100M (cut on phone)
12. https://www.alleywatch.com/2026/09/the-august-2026-new-york-venture-capital-funding-report/ plus the April–July editions — 308 deals, ~50% AI-native
13. https://www.beautyindependent.com/westman-atelier-prelude-growth-partners-imaginary-ventures/ — Westman Atelier (reserve)
14. https://www.nrn.com/emerging-chains/bakery-cafe-maman-plots-next-level-growth-with-new-infusion-of-capital — Maman (cut on size)
15. https://amogy.co/news/... — the correction that Amogy's Kinetics round is December 2025, not May 2026

### Job-board signal sources (scraped)

1. Oishii Paycom careers portal, job 237604 — **General Manager of Operations, Phillipsburg** (the vacant-seat signal)
2. easyaerial.com careers — open reqs for **Head of Manufacturing Operations**, Quality Engineer (Mfg Test & Inspection), Production Technician
3. Podium Automation careers — **Procurement Analyst**, **Inventory Coordinator**
4. Cresilon — Director of R&D req posted ~2026-09-01 (liveness corroboration)
5. Nuro/Ultra — open **Director of Operations** req (reserve lead; the ops seat is empty)

### Email pattern verification (scraped)

1. None. `email_pattern` and `email_confidence` ship **blank on all 25 rows** — no DM address was caught on a real source, and an invented address is worse than an empty field. Deliberate hand-off to **bosch**.

### LinkedIn (scraped, profile-level)

1. https://www.linkedin.com/in/stevehbaker — Steve Baker, Eclipse
2. https://www.linkedin.com/in/brendansomerville — Brendan Somerville, Oishii
3. https://www.linkedin.com/in/shahar-abuhazira-40b99919 — Shahar Abuhazira, Easy Aerial
4. https://www.linkedin.com/in/jamie-niu/ — Jamie Niu, Podium Automation (URL published on Podium's own About page)
5. https://www.linkedin.com/in/jason-goodman-422780192 — Jason Goodman, Bathhouse
6. https://www.linkedin.com/in/carolyn-treasure-md — Dr. Carolyn Treasure, Peachy
7. https://www.linkedin.com/in/anna-peck — Anna Peck, Smash Foods
8. https://www.linkedin.com/in/pengzhao-pne — Peng Zhao, Princeton NuEnergy
9. https://www.linkedin.com/in/seanzheng-pureli/ — Sean Zheng, Princeton Critical Minerals
10. https://www.linkedin.com/in/giuseppe-zeppieri-37b5784a — Giuseppe Zeppieri, NineDot Energy
11. https://www.linkedin.com/in/oded-brenner-6b565a88 — Oded Brenner, Blue Stripes
12. https://www.linkedin.com/in/profilelaurentfrancois/ — Laurent Francois, Le Botaniste
13. https://www.linkedin.com/in/ech0i — Elaine Choi, Crown Affair

All thirteen are personal `/in/` profiles. **No `/company/` page was used as a `linkedin_url`** — apex drops those at ingest. LinkedIn `/company/` pages were used *only* as headcount sources, which is their permitted role.

### Notes on data hygiene

- **SEC rate-limiting and a cache wipe, reported not smoothed.** Concurrent fetching triggered HTTP 429 blocks lasting roughly 40 minutes; a later temp-directory cleaner wiped part of the local document cache mid-run. Peak retrieval was 1,534 of 4,738 `primary_doc.xml` files, 1,417 confirmed NJ/NY. The fund-name pre-filter means the unfetched remainder skews heavily to SPVs, but the ops-heavy screen is **not** exhaustive and I am not claiming it is. Next run: single-threaded at ~6 req/s from the start, and write the cache outside `%TEMP%`.
- **Three errors in the version this file replaces, corrected here.** (1) **Luxe Supply shipped as Rye Brook, NY** and is operationally **Stamford, CT** — a footprint failure; cut. (2) **Leviant shipped as a lubricants/chemicals distributor** and is a UV-C disinfection systems manufacturer — same company, wrong sector. (3) **Team Car Wash's "~13 employees"** is a mislabelled *location* count from a stale chamber directory that an aggregator read into the employee field; the real band is 201–500. Also: **Episteme Prognostics** (2–10) and **PRP Concepts** (management page is mostly outside consultants) were both shipped on unexamined size and are cut here.
- **Two `verified` phones that reach the wrong seat, labelled as such.** NineDot's 650-383-8552 is the CMO's direct dial; Peachy's (917) 694-8623 is the NoMad studio line. Both are real and both reach the company. Neither is the decision-maker's desk, and the notes say so.
- **One number explicitly blacklisted.** Candlelight Curated: **do not dial (716) 434-6543** — it is all over chamberofcommerce.com, 411.info, superpages and even woodproducts.ny.gov, and it belongs to the **foreclosed predecessor**. The live entity publishes (716) 415-4382.
- **Aggregator poisoning and masked data rejected, not reconstructed.** A masked ContactOut fragment for Smash Foods — "(212) ***-*586" — was discarded rather than pattern-completed. Two conflicting uncorroborated numbers for Princeton NuEnergy were discarded rather than picked between. The prior run's placeholder catch (The Halal Shack, "(212) 555-1234", "123 ABC, Albany") remains the standing example of why aggregator phones never reach `verified`.
- **Three name-collision traps caught by fetching the wrong site first.** `xlplastics.com` = an unrelated machinery maker in Vadodara, India (the NJ company is `x-lplastics.com`); `bathhousestudios.com` = an unrelated East Village event venue (the funded company is `abathhouse.com`); `ninedot.com` = an unrelated Rhode Island web agency (the live domain is `nine.energy`). Also: `3dktech.com` now redirects to `matterwave.us` (Philadelphia), and `popwheels.bike` is a parked for-sale domain.
- **A funding premise corrected before it could burn a call.** Amogy's widely-repeated "Kinetics Energies round, ~May 2026" is dated **2–3 December 2025** by three independent primary sources; Amogy's own news index shows no 2026 funding event at all.
- **Dedupe method.** Exact-name plus normalised-stem matching (lowercased, punctuation stripped, corporate suffixes removed) against **all 40 prior BMW CSVs** and **1,027 `deals.json` company stems**. Result: 18 net-new, 7 explicitly-labelled re-ships from the file being replaced, **0 collisions** with any other prior run. The DM-level dedupe earned its keep: **Bergen Burgers Hospitality files under the same phone (917-710-8886) as VCR Group** — the same operator behind both entities — so it was cut on the DM rule, not the company rule.
- **WebFetch failures recorded rather than worked around:** ROI-NJ returns HTTP 403 (every ROI-NJ claim was re-confirmed against Businesswire or NJBIZ); LinkedIn personal `/in/` pages return HTTP 999 unauthenticated (which is why 12 `linkedin_url` fields ship blank); BevNET and NOSH article bodies are paywalled (every name sourced there was re-verified against a non-paywalled primary); `bizjournals.com` blocks fetching; `newlab.com/companies` and `futurelabs.nyc/portfolio` 404 / refuse connections, so those portfolios are unswept; `easyaerial.com/contact`, `onkossurgical.com/leadership/`, `bluestripes.com/pages/contact-us` and `oishii.com/pages/contact` all 404 or publish nothing — each worked around via a different first-party page, and each documented in the affected row.
- **Reserve leads, gate-cleared but not shipped (the 26th through 32nd):** Amogy (Brooklyn, VP Manufacturing named, 142 staff — cut only because its freshest signal is a technical milestone, not a dated capital event in the window), Pvilion, PopWheels, Milestone Scientific, PolyGone Systems, Westman Atelier, Dollaride. All carry a named DM and a phone; say the word and they ship.
- **No `deals.json` or `log.csv` written.** The CSV is the only intake artifact, per the ingest contract.
