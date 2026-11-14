---
agent: bmw
query: Nightly vertical rotation (Sat) - Venture Capital + Startups, NJ/NY funded operators in ops-heavy non-software sectors, plus the VC operating-partner seat
date: 2026-11-14
industry: Venture Capital + Startups
sub_segment: NJ/NY funded operators (Form D raises, NMTC/CDFI financing) in manufacturing, cold-chain logistics, clinical nutrition; VC-firm operating-partner seat (0 found)
geo: NJ / NY only (hard gate)
size_band: 10-500 headcount (Kenneth's 2026-08-27 override)
pitch: AI ops layer (scheduling, QA and compliance documentation, inventory and dispatch, back office) for operators who just raised money to add capacity faster than they add systems; paid diagnostic as the entry
leads_delivered: 4
top_signal: ResinTech (Camden NJ, ~368-400 heads). New Jersey Community Capital closed a $15M NMTC financing on 2026-10-22 for a plant extension adding 100+ jobs. Jeffrey Gottlieb, CEO, 856-768-9600 (main line).
csv: 2026-11-14-njny-vc-startups.csv
prompt_template: bmw-nightly-verticals.md
---

# VC + Startups (NJ/NY) lead list: AI ops capacity for operators who just raised money to grow

## Scope
- **Lane:** Venture Capital + Startups, Saturday nightly rotation, resolved by `bin/loops/nightly-vertical.py` (exit 0). This is the first pass in the lane since 2026-10-17. The state log has no vc-startups entry for 10-24, 10-31 or 11-07.
- **Sub-segments:** NJ/NY funded companies in ops-heavy non-software sectors, plus the VC/growth-equity firm's platform or operating-partner seat.
- **Geo:** NJ/NY HQ only. **Size band:** 10-500 headcount.
- **Pitch:** an AI operations layer for companies that just raised capital to add capacity (plant, facilities, headcount) faster than their back office scales.
- **Requested:** up to 15. **Delivered:** 4, all NJ except MEND (NY).
- **Run date:** 2026-11-14. The Form D window was 2026-10-10 to 2026-11-13. The non-EDGAR window ran to 2026-11-14.

## Verification funnel
- **SEC Form D + D/A (deterministic, no model):** 6,096 filings, then 1,015 with an NJ/NY address.
  - 905 were cut at the filter: 865 by industry type (pooled funds, real estate, banking, energy), 23 with no NJ/NY address, 16 fund-named and 1 corpus duplicate.
  - That left 110 operating issuers. 48 were cut as tech by declared industry (Other Technology 43, Biotech 4, Computers 1).
  - The remaining 55 unique names were triaged by hand. 29 were cut: theatre, film and Broadway LLCs, real-estate development LLCs, SPVs, Warner Music (enterprise), Apollo Infrastructure (fund) and a German-phone biotech.
  - **26 were researched, 3 cleared.**
- **Non-EDGAR origination:** 22 screened, 1 cleared. Sources were the NJEDA board book and press releases, ROI-NJ, the NJIEF batch, ESD/Excelsior, AlleyWatch, CDFI/NMTC closings and firm-side fund news.
- **Total:** 48 researched, 4 cleared, 4 shipped.
- **Why the 44 were cut:**

| Reason | n | Names |
|---|---|---|
| Software / AI / biotech / R&D-heavy | 12 | ELK Holdco (= ELLKAY healthcare-data software), Less Noise More Signal, Upright Education, Enthos, NBO Pharma, NJIEF 10-16 batch x7 (Cranium AI, Elligint Health, Sena Health, AstraNu, TangGene, Princeton Critical Minerals, Urologic Health) |
| PE sponsor vehicle (Topco/Parent/Holdco); operating company unresolved, out of footprint or enterprise | 8 | Eagle Family Foods Group Mgmt Holdings (Kelso), Cowboy Parent, Axe Topco and Sky Holdco (Permira, 212-386-7480), Kite Topco, SG QC Holdings, R0 Intermediate, Prime Delta |
| Under the 10-head floor / no web footprint | 8 | Energetic Events, Defiance Hospitality, Flor de Azar, Parallel Distribution, LC Ventures, Nightingale NJ (7 heads), Exercise Coach Paramus (4), Shoreline Dance (1) |
| Stale or out-of-window signal | 5 | Trenton Corrugated (2019), Topspin Consumer Partners (Apr 2026), FemHealth Ventures (Dec 2025), 1435 Capital (Feb 2026), unnamed ESD pasta producer (May 2026) |
| Enterprise | 3 | Amneal, Reckitt Nutley, fairlife |
| Headcount / fit unverifiable | 2 | MOCEAN Holdings, RarePh8 |
| Media / celebrity entity | 2 | Longplay Media, Brown Brown & Brown |
| No DM / no verifiable phone | 2 | ChorusRx/GalenusCare (no named DM, CA PR number only, sells its own medication-risk tech), JLD Tax (phones belong to related entities, at the floor, single-source) |
| Duplicate | 1 | Ascendia Pharmaceutical Solutions (only mid-size operator in the 10-22 NJEDA book; shipped 08-29) |
| Merged | 1 | CORE X SRS Regional LLC folded into the CORE X Partners row (same company, same officers) |

## Top leads (ranked by fit × signal × reachability)
1. **ResinTech, Inc.** (Camden, NJ). An NMTC-financed plant extension adding 100+ jobs, closed 2026-10-22. That means 100 new hires to schedule, train and track, plus a production ramp. Fit 4 / signal 5 / reach 3.
2. **CORE X Partners LLC** (Mount Laurel, NJ). A cold-chain storage platform that raised $14.26M across three Form Ds in October 2026. The corporate team in NJ runs a multi-state facility network. Fit 3 / signal 4 / reach 3.
3. **ADM Tronics Unlimited, Inc.** (Northvale, NJ). A 27-30-person regulated contract manufacturer that filed a Form D on 2026-11-04, with $3.85M of the round still open. The CEO is also the CFO. Fit 2 / signal 3 / reach 4. Fit is held down by $3.35M revenue and a reported going-concern flag.
4. **MEND Nutrition Inc.** (Long Island City, NY). A clinical-nutrition company with $1.5M of a $3M round still open (Form D 2026-10-19) under a CEO appointed in April 2025. Fit 3 / signal 3 / reach 2.

## Signals worth a same-day touch
- **ResinTech.** New Jersey Community Capital closed a $15M New Markets Tax Credit financing on 2026-10-22, with JPMorgan Chase as the tax-credit investor. It funds a 34,500 sq ft Camden plant extension. CEO Jeff Gottlieb is quoted: the expansion will "create more than 100 local jobs" and raise PFAS-removal output ([iGrow News](https://igrownews.com/resintech-latest-news/)). Combined Camden employment with its ActionPak affiliate was 368 in H1 2026 ([JerseyDigs](https://jerseydigs.com/?p=101358)). Reach **Jeffrey Gottlieb, CEO, at 856-768-9600** (main line, [contact page](https://www.resintech.com/contact-us/)). Alt seat: Larry Gottlieb, President.
- **CORE X Partners.** CORE X SRS Regional LLC sold $10,574,977 and CORE X Partners LLC sold $3,524,992, both with first sale 2026-10-05 and both filed 2026-10-20. A follow-on $162,249 was filed 2026-11-02 ([EDGAR](https://www.sec.gov/Archives/edgar/data/2144437/000214443726000001/primary_doc.xml)). Reach **Tom Casey, Co-Founder, at 800-759-8585** (main line, toll-free). Ask for him by name, not by title (see uncertainty below).
- **ADM Tronics.** Form D filed 2026-11-04: $1,550,000 sold of a $5,400,000 equity offering, first sale 2026-10-26 ([EDGAR](https://www.sec.gov/Archives/edgar/data/849401/000084940126000003/primary_doc.xml)). Reach **Andre' DiMino, President/CEO/CFO, at 201-767-6040** (main line).
- **MEND Nutrition.** Form D filed 2026-10-19: $1,500,000 sold of $3,000,000, first sale 2026-10-09 ([EDGAR](https://www.sec.gov/Archives/edgar/data/1781547/000178154726000002/primary_doc.xml)). Reach **Paul Roscoe, CEO, at 917-488-9897** (Form D issuer phone only).

## Patterns I noticed
- **Four dark weeks refilled the EDGAR pool, but only to about 3.** A 5-week window on 10-10 cleared 2 Form D issuers. A 1-week window on 10-17 cleared 0. Tonight's 5-week window (4 weeks since the last run) cleared 3. The lane's EDGAR yield is roughly 3 shippable a month. `nightly-vertical.py` still schedules it every Saturday, so the 11-21 run will most likely find nothing new in EDGAR. (inference, based on three data points)
- **Fifth straight run where the seam is non-VC funded operators.** None of the 4 shipped is a classic VC portfolio company. They are an NMTC/CDFI-financed family manufacturer, a cold-chain platform raise, a microcap private placement and a small Reg D. The VC-backed names in the window were software, AI or biotech (the whole NJIEF batch and every AlleyWatch round). **New source: CDFI/NMTC closings.** New Jersey Community Capital produced the night's best lead. Add NJCC, the NMTC Coalition project pages and other NJ/NY CDEs to the lane's source list.
- **Sponsor Topco/Parent/Holdco filings are the biggest false-positive class in NY Form D "Other".** They made up 8 of the 26 researched. Permira's Axe Topco and Sky Holdco share 212-386-7480. Kelso's Eagle Family Foods filed at a NY address while the business operates elsewhere. A deterministic name filter (`topco|parent|holdco|intermediate`) plus a shared-sponsor-phone check in `filter.py` would save the most research time next run. The same goes for a `Ltd Liability Co|Musical|Movie|Broadway` filter for theatre and film LLCs.
- **The firm-side seat came up empty again.** No NJ/NY VC or growth-equity firm with a named operating partner had an in-window signal. AlleyWatch is now at five straight zeros for this pitch, and the NJEDA 10-22 board book was bonds, tax credits and enterprise projects; its delegated-authority memo covered only 1-10-employee micro-loans.

## Where I'm uncertain
- **ResinTech dollar figures don't reconcile.** Sources give a $15M NMTC, an $18M total allocation and a "$30M expansion" headline. The financing detail comes from one aggregator (iGrow News) and was not checked against an NJCC primary release. On the call, quote the 100 jobs and the October close, not a dollar figure. CB Insights still lists founder Michael Gottlieb as president/owner. Jeff Gottlieb is CEO in both the Oct 2026 and 2025 coverage.
- **CORE X title conflict.** The company site, Datanyze and Village say Co-Founder & CEO. The 2026-10-20 Form D, CB Insights and the 2023 releases say Chief Investment Officer. Corporate headcount is unconfirmed: third-party estimates run 16 to 101-200, all inside the band, but none is primary. Both numbers are toll-free. COO Tim Cox is the alternate.
- **ADM Tronics fit.** A Q2 FY2026 going-concern warning was reported by panabee.com and not checked against the 10-Q. FY2026 revenue was $3.35M, below bmw.md's $5M default floor. It ships because the lane band is headcount and it clears every gate check, but it ranks third on fit, not reach.
- **MEND reachability.** The phone comes from the Form D only. The address is a PMB. Older profiles still show the founder as CEO, but the 2026 Form D says Roscoe. The product includes remote digital support, so check for in-house engineering before pitching.
- **No email and no personal LinkedIn on any row.** Identity-matched `/in/` searches for Gottlieb, Casey and DiMino returned nothing usable. Per the GT lessons (unreachable is now the top dyno block cause), expect dyno to hold all 4 until **bosch** fills a cold channel. The phone is still live for Kenneth's direct calls.
- **Not rechecked:** last month's near-misses (Novo Marble, Made Scientific, Source Wood, MCSC, Eve Nexus), NJ CSIT, NJ Ignite, NJBIZ and the NJ Tech Council / NY Tech Alliance member lists. The NJEDA 11-16 board book posts after that meeting and is the first non-EDGAR source for the next pass.

## Sources

Accessed 2026-11-14. Tiers: **primary** (SEC filing, official org page, state agency), **trade** (industry press), **scraped** (third-party aggregator).

### Primary directories and registries
1. SEC EDGAR full-text search index, Form D and D/A, 2026-10-10 to 2026-11-13 (6,096 filings swept; `runtime/bmw-1114/sweep.py`, `filter.py`).
2. ADM Tronics Form D, accession 0000849401-26-000003: https://www.sec.gov/Archives/edgar/data/849401/000084940126000003/primary_doc.xml
3. CORE X Partners Form D, accession 0002144437-26-000001: https://www.sec.gov/Archives/edgar/data/2144437/000214443726000001/primary_doc.xml
4. CORE X Partners Form D, accession 0002144437-26-000002 (filed 2026-11-02): https://www.sec.gov/Archives/edgar/data/2144437/000214443726000002/primary_doc.xml
5. CORE X SRS Regional Form D, accession 0002144077-26-000001: https://www.sec.gov/Archives/edgar/data/2144077/000214407726000001/primary_doc.xml
6. MEND Nutrition Form D, accession 0001781547-26-000002: https://www.sec.gov/Archives/edgar/data/1781547/000178154726000002/primary_doc.xml
7. NJEDA October 22, 2026 board meeting book (parsed in full; dry for this shape): https://www.njeda.gov/october-22-2026-eda-board-meeting-book/
8. NJEDA press room, 10-10 to 11-14 (dry): https://www.njeda.gov/press-room/

### Company leadership pages (primary)
1. ResinTech contact page: https://www.resintech.com/contact-us/
2. CORE X Partners, Who We Are: https://www.corexpartners.com/about-us/who-we-are
3. MEND CEO appointment (2025-04-21): https://mend.me/blogs/the-blog/mend-appoints-acclaimed-digital-health-leader-paul-roscoe-as-ceo-founder-eziah-syed-to-focus-on-growth-and-innovation

### Trade press / industry confirmations
1. iGrow News, ResinTech NMTC close (2026-10-22): https://igrownews.com/resintech-latest-news/
2. JerseyDigs, ResinTech expansion and 368 Camden employment: https://jerseydigs.com/?p=101358
3. Informed Infrastructure, ResinTech executive appointments (2025): https://informedinfrastructure.com/post/resintech-inc-strengthens-executive-leadership-team-with-three-key-appointments
4. NMTC Coalition ResinTech project page: https://nmtccoalition.org/project/resintech/
5. Business Wire, RLS Partners rebrands as CORE X Partners (2023-07-13): https://www.businesswire.com/news/home/20230713512968/en/RLS-Partners-announces-rebranding-as-CORE-X-Partners
6. ROI-NJ, NJEDA invests $16.5M in 8 startups (2026-10-19; all software/biotech/medtech): https://www.roi-nj.com/2026/10/19/politics/new-jersey-economic-development-authority-invests-16-5m-to-support-8-startups/
7. AlleyWatch October 2026 rounds (fintech/AI/robotics/biotech; dry): https://alleywatch.com/

### Scraped profiles (headcount / title corroboration)
1. stockanalysis.com ADMT profile (27 employees, CEO): https://stockanalysis.com/stocks/admt/company
2. roic.ai ADMT (30 employees): https://www.roic.ai/quote/ADMT
3. panabee.com ADMT Q2 FY2026 (going-concern mention): https://www.panabee.com/news/adm-tronics-unlimited-earnings-q2-2026-report
4. MarketScreener, Andre DiMino: https://uk.marketscreener.com/insider/ANDRE-DIMINO-A0C5GO/
5. CB Insights, CORE X Partners (HQ 1120 NJ-73 Suite 310): https://www.cbinsights.com/company/core-x-partners
6. Datanyze, Tom Casey (Co-Founder & CEO): https://www.datanyze.com/people/Tom-Casey/1894718407
7. Village, Tom Casey (CEO since Apr 2020): https://village.ai/person/tom-casey-MzMwNjY1NjQ
8. CB Insights, Mend Nutrition: https://www.cbinsights.com/company/mend-nutrition
9. vcbeast, Mend Form D 2026-10-09: https://vcbeast.com/deals/mend-nutrition-form-d-2026-10-09

### Email pattern verification (scraped)
1. None. No email published or pattern-corroborated for any row, so every email field is blank and the rows hand off to bosch.

### LinkedIn (scraped, profile-level)
1. None identity-matched. Searches for Jeffrey Gottlieb (ResinTech), Andre DiMino (ADM Tronics) and Tom Casey (CORE X) returned no `/in/` profile tied to the company.

### Notes on data hygiene
- SEC requests used a generic client User-Agent with no personal contact details. 0 fetch errors across 1,015 primary docs.
- Dedupe used exact-name plus normalized-stem matching (`runtime/bmw-1114/dedupe_check.py`, 1,545 corpus stems from 75 CSVs + deals.json), plus a raw grep of the corpus. All 4 are CLEAR.
- Two Sonnet workers (W1 Form D, W2 non-EDGAR). The gate was re-applied at merge: ADM Tronics fit was lowered 4→2 on the going-concern flag, and MEND signal 4→3 because the CEO change is 18 months old.
