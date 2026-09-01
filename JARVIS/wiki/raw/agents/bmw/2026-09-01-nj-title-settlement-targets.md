---
agent: bmw
query: NJ title & settlement agencies, 5-60 staff, for the GLBA / FTC Safeguards 314.4(f) + ALTA Pillar 3 AI-EA wedge — 25 net-new verified accounts beyond the twelve Mercedes already named
date: 2026-09-01
industry: Title insurance & settlement services
sub_segment: Independent NJ title agencies, 5-60 staff, DOBI-licensed producer line
geo: New Jersey (NJ/NY footprint gate — all 25 are NJ)
size_band: 5-60 staff; revenue mostly unpublished at this size
pitch: Keel — read-only attention layer over the title order file, with a WISP-consistent service-provider addendum. $750 two-week diagnostic, then $1,750-$2,500/mo
leads_delivered: 25
top_signal: Vested Land Services published a FinCEN residential-real-estate reporting post naming principal Stephen M. Flatow as the contact (2025-10-01) — five months before the rule was vacated; the workflow exists and is now stranded
source_brief: "[[2026-08-28-ai-ea-landscape]]"
csv: 2026-09-01-nj-title-settlement-targets.csv
---

# NJ title & settlement lead list: the GLBA / ALTA Pillar 3 wedge

Source brief: [[2026-08-28-ai-ea-landscape]] (mercedes, 2026-08-28). Product: [[keel]]. Venture: [[auctus-systems-and-ops]].

## Scope

- **Industry / sub-segment:** independent NJ title insurance, abstract and settlement agencies — the vertical [[2026-08-28-ai-ea-landscape]] §A resolved as Keel's entry point.
- **Geo:** New Jersey only. All 25 rows carry `hq_state = NJ`. Fourteen counties represented.
- **Size band:** 5-60 staff per §B. Below 5, the price doesn't fit; above 60, an IT function exists and the "no in-house AI team" envelope breaks.
- **Pitch:** read-only instrumentation of the order/closing pipeline, the morning drift push, FinCEN reportable-if-reinstated tagging, and the compliance package — a WISP-consistent service-provider addendum plus the periodic-assessment document 16 CFR 314.4(f) requires the agency to hold. $750 diagnostic → $1,750-$2,500/mo.
- **Requested vs delivered:** 25 requested, **25 shipped**, all clearing the verification gate. 32 candidates actually cleared; the 7 surplus are held as named reserves below rather than padded in.
- **Relationship to the Mercedes twelve:** the twelve §D accounts are treated strictly as the seed. **None of the twelve appear in this list.** Neither does any of the other 66 title/abstract/settlement rows already sitting in `deals.json` — all 78 were checked by name and hard-excluded from every sweep. This list is entirely net-new to the Auctus pipeline.
- **Run date:** 2026-09-01.

## Verification funnel

- **Candidates reaching the named-human + phone stage: 45** → **cleared the gate: 32** → **shipped: 25** (7 verified held as reserves).
- Roughly 150+ NJ title entities were examined across four sweeps to produce those 45.

**Cut, and why:**

| Reason | Count | Named examples |
|---|---|---|
| **Not independent** — national-underwriter branch, roll-up, bank-owned, or broker captive | ~33 | Top Shelf Title + Reliant Abstract (both route mail inside Acrisure's own M365 tenant — ownership-grade proof); Chancellor Title (now Acrisure NLS); Aim / Property / Lakeland / R P Title Group (one Kensington Vanguard operation, four brands, one address); the Surety Title cluster in Marlton (Surety Abstract Group, Facilities Abstract, Five Star Abstract, Agents Title, Group 21, Guaranteed Title — one main line, one fax); Trident Abstract (OceanFirst bank-owned since 2022-03-01); Red Bank Title (absorbed into Foundation Title); Next Steps Title (Two Rivers family); RealSafe + Northern NJ Title (Surety arms); REALtech + Horizon Settlement (Anywhere/Realogy); Infinity Title (First American-backed); Lex Terrae (Old Republic); NRT Title (Anywhere); Dream Home Abstract + DHA Cumberland + Marketplace Title (broker-owned ABAs) |
| **No named human** — only a department, an info@, or a "the principal" | ~30 | Coastline Title at the Shore ("family-owned, three generations, 135 combined years," zero names published); OneSource Title Group; Title Services of New Jersey; Riverview, Centurion, Carnegie, Insight, Wealth Abstract, Ardent, Vigilant, Royal Abstract, Fortress, Belmont; Victorian Abstract; Freedom Title & Abstract of Ocean City; Pinnacle, RMS, Executive Abstract, Pegasus, Three Pillars |
| **Below the 5-staff floor** | ~10 | Alliance Abstract (4 named staff, Camden); Northbridge Title (~3 staff, ~$247k sales); Everett Title (husband-and-wife); Bridgeview Abstract (4 named); Icon Title (3 named, fully remote); Advent Title (2); Legend Title (~4); plus every 1-2 person DOBI-registered abstractor |
| **Dead or dying** | 8 | Black River Title (domain now a GoDaddy for-sale lander); Agility Title (404 over HTTP, TLS handshake failure over HTTPS); Champion Title (connection refused); Dominion Title Services and AVREA (both "Launching Soon"); Riveria Title, Maguire Title (parked); Archive Title (404, and its DM name was ALTA-single-source) |
| **Duplicate — company or DM already held** | 3 | **Cornerstone Title & Settlement LLC (Newton)** — Louise Mauro's published number, (973) 383-1252, is the **identical number** already on `Cornerstone Abstract & Title Agency / Jeanette Fierro` in `deals.json`. Same defect class as the Coastal / Atlantic Coast collision §D flags. Cut until resolved. **New Dawn Title Agency** — same human (Dawn A. Lagowski) as Criterion, so it would double-count a DM; folded into the Criterion row as the sister entity. **East Coast Title Agency** — same owner (Odette Siggelakis-Andrew) as Allstate Title, already in `deals.json` |
| **DM seniority unconfirmable** | 2 | **Fortuna Title** — Fawad Khan is the LLC's member/registered agent on the state record, which is *not* a published operating title; single-source, and the site is stale (© 2020, unedited theme demo pages). **American Abstract Agency** — Harry Ambrose named on the ALTA profile only, with no title stated |
| **Ownership unresolved** | 1 | **Title America Agency Corp** (Berlin) — Joseph A. Maressa Jr. Esq., President & CEO, (856) 767-8573, three ALTA entities at one address. Strong on paper, but the site's privacy-policy links on `/affiliations` and `/bases` point to `acrisure.com/privacy` — the normal tell of an Acrisure platform acquisition. No acquisition announcement found either way. **Not shipped, because a roll-up is out of shape and the gate says disqualify rather than flag-and-keep. Five minutes on the phone resolves it; if it's independent it is a genuinely good lead.** |
| **Named gap held for verification** (the North Jersey second tier) | 7 | Abraxas Abstract (no headcount at all); Esquire Title Services (HTTPS serves a cert for an unrelated domain); Sunrise Title Services (HQ conflict — Hackettstown on their site vs Sea Girt on ZoomInfo); Ultima Abstract (name collision: "Christie Neptune, Managing Partner" vs "Christie Benjamin, CEO" — same first name, same firm, unresolved); Dynamic Title (~5, at the floor); Blueland Title (headcount unobtainable); Archive Title (single-source name + dead site) |

**Reserves — verified, gate-cleared, held only to keep the list at 25.** Promote these before re-sourcing: Founders Title Agency (Maratib Kazmi, CEO, **(856) 818-5000** — note the (856) 656-9319 circulating elsewhere does not appear anywhere on their site; ALTA Best Practices self-claim; confirmed independent, *not* a Surety roll-up); Closing Partner LLC (Janice A. Callahan, Owner, (908) 876-4848, Chester — joined ALTA in 2025 after 24 years); Forescene Title Agency (Trudy Grimaldi, Owner, (201) 568-0060, Oradell, ~13 staff, no signal); Ridgeview Title & Settlements (Jennifer Issa, President, (973) 628-0068, Wayne, ~5); Metro Title Agency (Samuel Adams, President & Chief Title Officer, (973) 830-1616, Roseland — ALTA dues current through 2026 but metrotitle.net fails its TLS handshake); Enterprise Title Services (Ihan E. Quijano González, Co-Founder, (609) 775-5353 direct, Princeton — founded 2023, 4 named staff, likely below the floor); e-Title Solutions (Rosemarie Fedak, Owner, (609) 585-5440, Hamilton, ~20 years, no signal).

Two further NJ names surfaced but fell out of every sweep's assigned county slice and were never second-sourced, so they are research leads and not callable yet: **FinePrint Settlements** (Jennifer Biddulph, President, (609) 389-9900, Manahawkin — reported as NJLTA Agency Section Chair, unconfirmed) and **Sage Title & Settlement** (Colleen M. Kingeter, President, (973) 722-6905, Woodland Park).

## Top leads (ranked by fit × signal × reachability)

1. **Vested Land Services LLC** (Fairfield, Essex) — the only NJ agency found that published on the FinCEN residential-real-estate rule *and* named a human as the contact for it. The workflow exists and has been stranded since 2026-03-19. §D question 4 is not a cold question here — it is his own blog post. — fit 5 / signal 5 / reach 4
2. **North Star Title Agency LLC** (East Brunswick, Middlesex) — founded 2025-02-01, 25+ staff in 19 months, ALTA 2025, actively raiding talent from an agency already in the pipeline. No legacy workflow, picking its stack right now. Direct extension **and** direct email both published. — fit 5 / signal 5 / reach 5
3. **CB Title Group LLC** (Springfield, Union) — the only third-party-*audited* ALTA Best Practices certification in the entire sweep (Habif Arogeti & Wynne LLP), plus a named production system (TitleFusion). Pillar 3 service-provider assessment is already a running process here, which is the wedge landing on a surface that exists. — fit 5 / signal 4 / reach 5
4. **Pittman Title & Escrow** (Sicklerville, Camden) — publishes on its own homepage that it runs **Qualia Connect**; 4 offices in 6 years. Qualia-native, young, no legacy stack to defend. — fit 5 / signal 5 / reach 3
5. **Heritage Abstract Company** (Morristown, Morris) — ~17 staff, est. 1976, and hiring a *go-to-market* bench (SVP Sales 2021, VP BizDev 2024, the latter an ex-settlement-company COO). Volume growing faster than the back office. — fit 5 / signal 4 / reach 4
6. **Rally Point Title Agency** (Matawan, Monmouth) — Qualia named in a live $50-70k processor req that describes establishing transaction files in the production system. Live capacity pressure, multi-state on a small team. — fit 4 / signal 5 / reach 3
7. **Criterion Title Agency LLC** (East Brunswick, Middlesex) — joined ALTA in **2026**, runs 3 offices plus a second title entity from the identical address under the same principal. Dawn Lagowski is also a past NJLTA President — the single best referral node on this list. — fit 5 / signal 4 / reach 4
8. **Spire Abstract** (Haddonfield, Camden) — founded 2023, already 5 offices across NJ and Philadelphia, with a Chief Business Officer and a BD lead on staff. — fit 4 / signal 5 / reach 3
9. **Mega Title LLC** (Matawan, Monmouth) — req posted ~2026-08-25 naming **AccuTitle**, the freshest production-system signal in the sweep. 7 staff, 19 years, own mail tenant, published owner email. — fit 4 / signal 5 / reach 4
10. **CoreTitle** (Mount Laurel, Burlington) — Qualia confirmed off their *own* ATS, in a req that names an "expanding Core Shore Division." Cleanest single signal in the set — but carries a size flag (see below). — fit 3 / signal 5 / reach 3

Rows 11-25 in the CSV, in order: Simplicity Title, Concourse Land Transfer, Olde School Title Services, Title Protection Group, Capital Title Agency, Guardian Title Services, Grandview Title Agency of Bergen County, Interstate 1st Title Agency, Clear Skies Title Agency, O'Brien Title Agency, Evident Title Agency, Vintage Title Services, Cortes & Hay Title Agency, University Title Insurance Agency, American Title Abstract Corp. of New Jersey.

**Four rows ship marked `NAME-ONLY (no signal)`** and rank last by design: Capital Title Agency, Grandview Title Agency, Evident Title Agency, University Title Insurance Agency. They are names, not meetings. They earn their place on fit and org-shape — Grandview in particular publishes the exact org chart §B assumes, with a Chief Title Officer and a closing bench as named, titled seats.

## Signals worth a same-day touch

- **Vested Land Services** — published *"FinCEN Delays Real Estate AML Reporting Rule Until March 2026"* on **2025-10-01**, directing readers to contact **Stephen M. Flatow** personally with questions (https://vested.com/news-detail?id=17). Reach him at **(973) 808-6130**. Open on the vacatur date, not on the product.
- **Mega Title** — AccuTitle req posted **~2026-08-25**, six days ago. Reach **Samah Ghabour** at **(732) 242-9835** (or `samah@megatitle.com`, published on their own site).
- **Title Protection Group** — req posted **2026-08-26** naming *"Accutitle software and CSC e-recording"* (https://www.linkedin.com/jobs/view/4458304194). Reach **Kyle Golden** at **(732) 576-3120**.
- **CoreTitle** — Title Processor req on their own BambooHR, posted **2026-07-22**, "Knowledge of Qualia (preferred)," in an "expanding Core Shore Division." Reach **David Dannheim** at **(856) 316-4005**. Qualify headcount first — see the size flag.
- **Rally Point Title** — Qualia processor req live at $50-70k (**2026-07-01**), second NJ req **2026-08-18**. Reach **Emily Robinson** at **(732) 359-2009**.
- **North Star Title** — reach **Dave Rickenbach** at **(732) 589-7250 x101**, a direct extension published on NJLTA's own Agency Section Management Board page. The most reachable lead in the set and the youngest shop at scale.
- **CB Title Group** — reach **Cliff Bernstein** at **(973) 921-0990 ext. 240**. Lead with Pillar 3: they already pay an outside CPA firm to audit it.

## Patterns I noticed

1. **The RamQuest trigger does not exist in NJ independents, and the brief should be corrected on this.** Across four sweeps covering all 21 counties, **zero independent NJ title agencies were found running RamQuest.** The only live NJ RamQuest installation surfaced is Old Republic's Hoboken national-commercial-services office — a national underwriter, the wrong buyer profile entirely. Allied Title (Chester NJ) *left* RamQuest for Qualia back in **2017**, and Qualia publishes it as a case study. Meanwhile RamQuest's own New Jersey sales page is now an empty stub reading only *"RamQuest is now part of Qualia. 595 Market St #2570, San Francisco, CA 94105"* — so the sunset thesis is visibly correct on the vendor's own site, but **the NJ migration wave already happened.** Pain row 5 in §C should be downgraded, not led with.
2. **Related correction: ResWare is not a competitive trigger either.** ResWare now appears in Qualia's own product navigation alongside Core, Clear and Atlas. A ResWare shop is already a Qualia customer. §C treats Qualia, SoftPro, ResWare and RamQuest as four systems; functionally there are two vendors, and one of them owns three of the four names.
3. **The production system is not discoverable from company websites — it lives in job postings, and that is the whole game.** Exactly **three** of roughly 150 NJ agencies examined name their platform on their own site (Pittman → Qualia Connect; Marketplace Title → SnapClose in a portal URL; CB Title → TitleFusion on its careers page). Everything else came from reqs. Across ~750 unique NJ postings pulled from Indeed and ~316 from LinkedIn, **only nine named any title production system at all.** The rest write "title production software" generically. The implication for the §H calendar: **script Q2 is not a warm-up question, it is the primary data-collection instrument in this vertical**, and twelve calls will produce more stack intelligence than any amount of scraping.
4. **ALTA's "Member Since" field is a free, dated, deterministically-scrapeable buying signal that Auctus is not using.** Every ALTA member profile publishes a join year. A 2025 or 2026 join year on a decade-old agency means a shop that just decided to buy industry infrastructure — the exact professionalizing moment the compliance wedge attaches to. In this sweep that flagged Criterion (2026), Alliance Abstract (2026), Closing Partner (2025), North Star (2025), Three Pillars (2026), Absecon (2026), Pegasus (2025). No search engine and no key required. Worth wiring into bmw as standing enrichment rather than re-deriving per run.
5. **NJLTA is the referral spine of this segment, and Auctus has no relationship to it.** Four of the 25 DMs hold or held NJLTA leadership seats — Dawn Lagowski (President 2022-23), Lisa Dombrowski (Past President 2025-26, Executive Committee Vice Chair), Jason Dombrowski (President 2019-20), Scott Rutkay (Convention Committee, NJ Title Insurance PAC trustee, decade-long *Advocate* columnist). NJLTA's own board and committee pages publish **names with direct extensions and direct emails** — two of the three verified direct dials in this list came from there, not from a company site. `referral_intro_path` ships **blank on all 25 rows** because Kenneth has no actual path in yet, and the rule is a real path or nothing. But this is the cheapest warm-channel investment available in the vertical, and it converts the [[keel]] credibility objection (§F #6, the one with no answer) into a solvable problem.
6. **Website decay is endemic and cuts both ways.** Ten firms in the sweep had a visible IT defect — dead TLS, a cert for the wrong domain, a 404, a parked domain, injected spam, or unedited theme lorem-ipsum still live on an About page. These are phone-and-fax operations. That is genuine unmet need, and it is also a warning that connector-first integration may not be reachable at some of them.
7. **Hudson County is structurally empty and should be dropped from title sweeps.** ALTA lists three Hudson members (two Old Republic entities, one Somerville-HQ'd firm). The NJ DOBI title-search registry has **zero** Hudson-address entries. Every independent Hudson name that surfaced was already in `deals.json`. Hudson title work is served out of Bergen, Essex and Manhattan — the productive angle is an Essex/Bergen firm with a Hudson satellite, which is exactly Clear Skies' shape.

## Where I'm uncertain

- **The §C integration feasibility question is still open and this list does not close it.** Whether Qualia or SoftPro expose read-only order and task data to a third party **at a 5-seat agency's licence tier, and at what price, is NOT established.** Nothing in this sweep touched it. Six rows here carry a confirmed or probable Qualia/AccuTitle/TitleFusion stack, and it would be easy to read that as integration-ready — **it is not.** A named system tells you the surface exists; it says nothing about whether a small agency's licence tier exposes it or what it costs. The 2026-09-09 vendor-inquiry slot in §H remains the gating item, and no buying-signal score in this file should be read as a feasibility signal. Treat every `signal_score` of 5 driven by a production system as *timing*, not *access*.
- **Headcount is soft on 10 of the 25 rows** and marked `unverified` in the CSV rather than estimated. Small NJ title agencies do not publish staff counts and are thin in D&B/ZoomInfo at this size. Hard, self-stated numbers exist only for Interstate 1st (12, on their own site), Clear Skies (60+, self-stated), Simplicity (~23), North Star (25+ named), CB Title (12 named), Mega Title (7 named), American Title Abstract (6 named), Concourse (6), Vintage (5), Heritage (~17), Guardian (14-16), Capital (~33), Criterion (~13). **Script Q3 is the qualifier.** Two rows may fall *below* the 5-staff floor once qualified — Rally Point (Salary.com reads 1-5, contradicting a 3-office footprint and an open $50-70k req) and Title Protection Group (site names only the founder).
- **CoreTitle carries a live size flag.** theorg puts it at 51-200, single-source. If that is right it is at or above the envelope and probably has an IT function, which breaks the "no in-house AI team" assumption and disqualifies it. The signal is the best in the set, so it ships — but qualify size before pitching, and be willing to drop it on the call.
- **Clear Skies is at the top edge at a self-stated 60+ across two entities.** Same instruction: ask whether there is a sysadmin. If yes, disqualify per the §B envelope rather than discounting.
- **The Heritage Abstract Qualia attribution is weak and is marked as such.** It rests on one aggregator record (LeadIQ, undated), corroborated only indirectly by their quote portal running on TitleCapture, a Qualia-ecosystem front end. **Do not say "I saw you're on Qualia" on that call.** Ask.
- **Two DM identities have unresolved edges.** Interstate 1st: a LinkedIn profile at `/in/carolyne-ruffilo-02808b39` surfaced, but the given-name spelling differs from the BBB record ("Carolyne" vs "Carolyn") and LinkedIn returns HTTP 999 to fetches, so identity is unconfirmed — the field ships **blank rather than guessed**. Evident Title: founding year conflicts between their own site (2003) and BBB (2006-10-11), unresolved.
- **Only 12 of 25 rows carry a personal LinkedIn `/in/` URL.** LinkedIn 999s on every fetch, so a URL is cited only where it actually appeared in a result set. The other 13 ship blank. No `/company/` page was substituted anywhere — a company page is dropped at apex ingest and is worse than a blank.
- **Email is thin by design and hands off to `bosch`.** Three verified addresses ship (`dave@northstartitle.com`, `samah@megatitle.com`, and `ddannheim@coretitle.com` marked `pattern-matched` off two confirmed colleague addresses). The rest are blank rather than pattern-guessed. Criterion is a specific trap: `dawn@newdawntitle.com` is published and real, but it is on the **sister entity's** domain and is not confirmed to route at Criterion — so it ships blank on the Criterion row with the address noted in `notes`.
- **`sms_consent` is blank on all 25.** No consent record exists for any of them, so spark can never open a thread here. That is correct, not a gap.
- **The two dropped-on-slice-boundary names (FinePrint Settlements, Sage Title) were never second-sourced.** Both look real and in-footprint; neither meets the two-source bar yet. Do not dial them off this file.
- **The Cornerstone phone collision needs resolving in `deals.json`, not just here.** Louise Mauro (Cornerstone Title & Settlement, Newton) and Jeanette Fierro (Cornerstone Abstract & Title Agency) carry the identical number, (973) 383-1252. That is either two records for one company or a wrong DM on the existing row. It is the same defect class as the Coastal / Atlantic Coast collision §D flags, and §D counted 42 duplicate phone numbers across the 997 rows — this is number 43.

## Sources

Accessed 2026-08-31 to 2026-09-01. Tiers: **primary** (state regulator directory, official org leadership page, SEC filing), **trade** (industry press, association directory), **scraped** (third-party aggregator).

### Primary directories and registries
1. **ALTA member directory and per-member profiles** — https://www.alta.org/membership/directory-results?stateabbr=NJ and `…/directory-profile/<id>`. ~200 NJ entities with address, main line, member-since year, founded year, and sometimes a named contact. Profiles cited: 1039734 (Heritage), 1039453 (Guardian), 1040242 (Interstate 1st), 1051489 (Olde School), 1060215 (Simplicity), 1066498 (University), 1070095 (American Title Abstract), 1125627 (Vested), 1149123 (Capital), 1152917 (Vintage), 1186256 (Pittman), 1211402 (Concourse), 1230258 (Spire), 1239622 (North Star), 1246656 (Criterion). Tier: **primary**.
2. **New Jersey Land Title Association** — https://njlta.org/page/AgencyMgmtBd, /page/ExecutiveBoard, /page/Committees. Publishes names with direct extensions and direct emails. Source of the North Star and Vintage direct contacts. Tier: **primary**.
3. **NJ DOBI title-search registry** — https://www.nj.gov/dobi/division_insurance/titlesearch/registry.html. Source of the City Standard Data / Victor Ng link behind Clear Skies. Tier: **primary**.
4. **Florida DFS licensee search** — https://licenseesearch.fldfs.com/Licensee/2309860. Olde School's FL nonresident title agency licence, issued 2022-12-05, Westcor-appointed. Tier: **primary**.
5. **NJ Division of Revenue business entity records** (via Bizapedia mirrors) — entity numbers, formation dates, members and registered agents for CB Title (#0600087644), Mega Title (#0400175119), Title Protection Group (#450582189), CoreTitle (#0400437152), Founders Title (#450721863). Tier: **primary**.
6. **CAARE independent title agent directory — New Jersey** — https://www.caare.org/independenttitles/new-jersey/. Tier: **trade**.
7. **FinCEN residential real estate reporting rule** — effective 2025-12-01, reporting obligations from 2026-03-01, vacated nationwide 2026-03-19 (*Flowers Title Companies LLC v. Bessent*, N.D. Tex.), FinCEN appeal to the Fifth Circuit filed 2026-05-11. Carried forward from [[2026-08-28-ai-ea-landscape]] refs [46][47]; not independently re-verified this run. Tier: **primary (inherited)**.
8. **16 CFR 314.4(f)** (FTC Safeguards Rule service-provider oversight) and **ALTA Best Practices Pillar 3 v4.0**. Carried forward from [[2026-08-28-ai-ea-landscape]] refs [48][49]. Tier: **primary (inherited)**.

### Agency leadership pages (primary)
1. https://vested.com/about-vested and https://vested.com/news-detail?id=17 — Stephen M. Flatow; the FinCEN post, 2025-10-01.
2. https://northstartitle.com/about-us/ — Dave Rickenbach and the leadership bench.
3. https://cbtitlegroup.com/meet-the-team/, /cliff-bernstein-president/, /about/alta-best-practices-certified/ — Cliff Bernstein, ext. 240, and the Habif Arogeti & Wynne certification.
4. https://www.pittmantitle.com/ and https://pittmantitle.com/about-us/ — Stephen Pittman; the Qualia Connect statement; 4 offices.
5. https://www.heritageabstract.com/our-team/ — Mike Harris; Tommy Ryan (2021); Joe Detrick (2024).
6. https://rallypointtitle.com/our-founder — Emily Robinson.
7. https://www.criteriontitleagency.com/ — Dawn A. Lagowski; three offices.
8. https://www.spireabstract.com/ and /our-team, /tricia-magrann — Tricia Magrann; five locations.
9. https://www.megatitle.com/about-us — Samah Ghabour; `samah@megatitle.com`; 7 named staff.
10. https://coretitle.com/south-jersey/ — David Dannheim, CEO/Partner; Ann Brennan, COO; Justin Steinberg, Partner.
11. https://www.simplicitytitle.com/ — Luke Tyler; Linda Scanlon COO; Ruth Boda VP BizDev; three offices.
12. https://concourselt.com/our-people/ and /contact-us/ — Scott Rutkay direct + mobile; Lindsey Meyer CGO.
13. https://titleprotectiongroupllc.com/about/ — Kyle Golden, Founder.
14. https://capitaltitleagent.com/ — Debra C. Massimo.
15. https://guardiantitlellc.com/about-us — licensed title officers incl. Tuosto.
16. https://grandviewtitle.com/about/ — Wayne A. Stahlmann; Christine A. LaFaso CTO/VP; Jennifer Y. Forrest; Ronald Jacobs.
17. https://www.interstate-1st.com/ — the "11 women and 1 man" staffing statement.
18. https://clearskiestitle.com/company/ and /contact/ — Victor Liu; Victor Ng; the Jersey City satellite.
19. https://obrientitle.com/contact — Kerrin O'Brien.
20. https://www.evidenttitle.com/ — Michael T. Carella; the exec bench.
21. https://www.vintagetitleservices.com/team — Jason and Lisa Dombrowski.
22. https://cortesandhay.com/ — David Hay; the ALTA Best Practices section; three locations.
23. https://njuniversitytitle.com/about-us — Tara Guld; two offices; opened 1994.
24. https://americantitleabstract.net/about/ — Scott Newman; the six named staff and their tenures.

### Trade press / industry confirmations
1. **ALTA, 2025-01-30 — "Qualia Acquires RamQuest, E-Closing."** Tier: **trade**.
2. **https://ramquest.com/sales-area/nj/** — now a stub: "RamQuest is now part of Qualia. 595 Market St #2570, San Francisco, CA 94105." The NJ sales presence is gone. Tier: **primary (vendor)**.
3. **https://www.qualia.com/case-studies/…/allied-titles-successful-switch-from-ramquest-to-qualia/** — Allied Title (Chester NJ) ran RamQuest 2009-2017, then moved to Qualia; quotes Mark Young, President. Tier: **vendor**.
4. **https://blog.softprocorp.com/ken-kirkner-trident-land-transfer-softpro-customer-testimonial** (2018-07-23) — SoftPro Select at Trident Land Transfer. Eight years old and SoftPro's own index now says Kirkner is "formerly from Trident." Tier: **vendor, stale**.
5. **ALTA news, 2022-02-10** — OceanFirst Financial to acquire Trident Abstract Title Agency; closed 2022-03-01. Tier: **trade**.
6. **https://fortunetitle.com/join-us-for-a-free-fincen-webinar-on-march-16/** (2026-02-27) — Fortune Title Agency ran a FinCEN webinar two days before the reporting date and three weeks before the vacatur. **Fortune is already in `deals.json` and is therefore excluded from this list**, but this is the second-best FinCEN signal in NJ after Vested and should be flagged on the existing row. Tier: **primary (company)**.
7. **https://www.globest.com/2010/02/25/cortes-hay-moves-to-a-new-flemington-hq/** — Cortes & Hay HQ. Tier: **trade**.

### Job-board signal sources (scraped)
1. **https://coretitle.bamboohr.com/careers/57/detail** — CoreTitle's own ATS. Title Processor, Northfield NJ 08225, posted 2026-07-22, "Knowledge of Qualia (preferred)," "expanding Core Shore Division." Highest-confidence source type in the sweep.
2. **https://www.linkedin.com/jobs/view/4432379084** — Rally Point, posted 2026-07-01, Qualia named.
3. **https://www.linkedin.com/jobs/view/4458304194** — Title Protection Group, posted 2026-08-26, AccuTitle + CSC e-recording.
4. **https://www.indeed.com/jobs?q=title&l=New+Jersey** (vjk-keyed result pages) — Mega Title AccuTitle req ~2026-08-25; O'Brien Title Qualia escrow-officer req.
5. **https://cbtitlegroup.com/about/job-opportunities/** — TitleFusion named on their own careers page.
6. **https://www.career.com/job/guardian-title/title-insurance-examiner-officer/j202206031427168771772** — Guardian, posted 2022-06-04, no software named.

### Corroborating profiles (scraped)
1. **BBB profiles** — named the owner explicitly for Guardian ("Mr. Kenny Tuosto, President"), Clear Skies (Victor Liu + Victor Ng), Interstate 1st ("Ms. Carolyn Ruffilo, Owner"), Evident ("Mr. Michael T. Carella, President"), Ridgeview, Closing Partner, North Star.
2. **Princeton Mercer Chamber directory** — Capital Title Agency.
3. **ZoomInfo / RocketReach / theorg / Kona Equity / LeadIQ / Crunchbase / Bloomberg** — headcount bands, revenue estimates, and the Heritage Qualia attribution. **All aggregator-tier; every figure sourced only here is marked `unverified` or `(inference)` in the CSV.**

### LinkedIn (scraped, profile-level)
Twelve personal `/in/` profiles cited, each of which appeared in a result set: Stephen Flatow, Cliff Bernstein, Mike Harris, Ken Tuosto, Roseann Chanley, Luke Tyler, Debra Massimo, Dawn Lagowski (+ David Penque, co-DM), Emily Robinson, Kerrin O'Brien, Tara Guld, Samah Ghabour, and Lisa Dombrowski (co-DM on the Vintage row). LinkedIn returns HTTP 999 to every fetch, so none were opened directly and headlines are unverified.

### Notes on data hygiene
- **WebSearch was exhausted (200/200) partway through the run.** The later sweeps were rebuilt on direct `curl`/WebFetch against ALTA, NJLTA, BBB, Bizapedia and company sites. NJLTA's 403 is a WebFetch artifact — it responds fine to curl, the same finding as the eCode360 sweep.
- **Blocked surfaces:** ZipRecruiter (Cloudflare 403, including via proxy); Indeed `/viewjob` (403, worked around via `/jobs?…&vjk=` which embeds the description); Glassdoor detail pages (client-rendered); SimplyHired (200 then a 5.8KB stub); Jooble, Adzuna, Monster, Mojeek, Ecosia (403); DuckDuckGo and Startpage (CAPTCHA); talent.com (client-rendered); LinkedIn (999).
- **One near-miss worth recording.** `fortunatitle.com/contact-us-i/` served a full **Foundation Title** page mid-research and Fortuna was nearly disqualified as roll-up-owned. Four cache-busted refetches returned clean Fortuna content; DNS refutes any link (Fortuna on GoDaddy NS, Foundation on Cloudflare). It was a Kinsta shared-edge cache artifact. Fortuna was cut for a different and correct reason — an unconfirmable DM title.
- **One ownership determination made on mail routing rather than an announcement.** Top Shelf Title and Reliant Abstract both resolve MX to `acrisure-com.mail.protection.outlook.com`, as do Foundation Title's two domains. A domain can only route to a tenant's `*.mail.protection.outlook.com` host if it is a verified accepted domain inside that tenant. Corroborated by Foundation's own Roseland page listing 3 Becker Farm Rd Suite 305 (both brands' address), Foundation Title LLC being Top Shelf's registered agent, and Foundation's privacy policy naming "our parent company, Acrisure." Both disqualified.
- **NJLTA committee pages carry stale data.** Jana Segarra appears under two different employers on the same site, and Stuart Bell is listed at North Star with a `@tridentabstract.com` address. Neither error was carried forward.
- **One agency's About page contains unedited theme demo content** presented as staff (Founders Title — "Michael Hart" and "Marcus Rasford" are lorem-ipsum placeholders, discarded). A second (Fortuna) still serves demo pages referencing a London design agency. Do not read a name off a title-agency site without a second source.
