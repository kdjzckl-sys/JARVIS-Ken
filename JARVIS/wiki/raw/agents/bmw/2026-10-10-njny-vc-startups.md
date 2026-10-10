---
agent: bmw
query: NJ/NY VC- and growth-equity-funded operators in ops-heavy NON-software sectors, plus the VC-firm operating-partner seat - Saturday nightly vertical rotation, first pass since 2026-09-12
date: 2026-10-10
industry: Venture Capital + Startups (portfolio-company side + VC platform seat)
sub_segment: NJ/NY funded operators in ops-heavy non-engineering sectors - life-sciences services (CDMO), med-device and electronics manufacturing, CEA/packaged foods; one growth-equity operating partner
geo: New Jersey / New York only (hard gate)
size_band: 10-500 headcount (Kenneth override, 2026-08-27); revenue not enforced
pitch: Operational AI infrastructure for a company that just took on capital and the ops load that came with it - $2,500 flagship build
leads_delivered: 5
top_signal: Stira Pharmaceuticals (Fairfield NJ) - NJEDA took a $3.51M participation in an $8.34M Kearny Bank loan (Aug 2026) to buy a sterile-injectable manufacturing site and grow from 33 to 113 employees in two years; CEO Dr. Satya Valiveti, 862-210-8458
csv: 2026-10-10-njny-vc-startups.csv
prompt_template: bmw-nightly-verticals.md
---

# NJ/NY Venture Capital + Startups lead list: five verified, and the lane name no longer matches what clears

## Scope
- **Industry / sub-segment:** VC + startups. Portfolio companies in ops-heavy non-software sectors (healthcare services, logistics, F&B, consumer brands, life-sciences services), plus the VC firm's platform/operating-partner seat.
- **Geo:** NJ/NY HQ only. All 5 shipped rows are NJ (3) or NY (2).
- **Size band:** 10-500 headcount (2026-08-27 override). Every other check in the bmw.md gate holds.
- **Pitch:** an operational AI layer for a company that just took on capital and the ops load that came with it.
- **Requested vs delivered:** up to 15 requested, 5 delivered.
- **Run date:** 2026-10-10. This is the first sweep of this lane since 2026-09-12; the 2026-10-03 run never executed.
- **How it ran:** Saturday nightly rotation, run in-thread as bmw. I ran a deterministic SEC Form D sweep myself, then sent three general-purpose workers out in parallel: the Form D shortlist, the NJ state and press side, and the NY side plus VC seats. I applied the gate to the merged results.

## Verification funnel
- **Candidates sourced: ~229 → deep-checked: 27 → cleared the gate: 5 → shipped: 5.**
  - **SEC Form D/D-A, filed 2026-09-05..10-09:** 6,846 filings → 1,163 NJ/NY-tagged → 133 non-fund operating issuers. To get to 133 I cut 981 filings in pooled-fund, finance or real-estate industry groups, 33 whose filing address was outside NJ/NY, and 16 with fund-style names. That left a 24-name shortlist; 4 were deep-checked and **2 cleared** (Acuitive, Orbit).
  - **NJ side** (NJEDA board books, ROI-NJ, NJBIZ, wires, NJ CSIT): about 55 sourced, 9 deep-checked, **2 cleared** (Stira, Edible Garden).
  - **NY side + VC seats** (AlleyWatch, ESD, wires and trade press, Form ADV): about 150 surfaced, 14 deep-checked, **1 cleared** (Stripes).
- **Cut and why:**
  - **Software, AI, in-house engineering, or pure drug R&D: ~100, the dominant cut.** About 70 AlleyWatch names. Wally (dental studios, but runs its own AI ops platform). Biotia, Evvy, Polyphron and Tectora. Norbert Health, Beyond Reach Labs, Tangent Robotics and Precision Neuroscience. 18 NJEDA NOL-program approvals (Beable, BioAegis, Celularity, electroCore, Princeton NuEnergy and others). Capacity LLC (its deal release cites "engineering resources"). IMA Life (designs its own equipment, part of a 7,400-person group). From Form D: Eve Nexus, Vulcan Infrastructure & Power (ex-Greenidge, now an AI/HPC data-center pivot), Fairfield Bio, HTD Health, Ritrova, Liife and Prevalence.
  - **Vehicles, shells or no footprint: ~30.** About 20 Broadway and film SPVs in the Form D "Other" bucket. Compass Management Holdco, Sky Holdco (c/o Permira), Vital Holdings Group, Trimtab Impact, 213 Management Group, Optimize Mind Performance, Futures Music Group, OceanTailer, Atmos Clinic (incorporated 2026) and GevRx (pre-revenue).
  - **Under the 10-head floor or headcount unsourced: 11.** Peak Valley Pure Water (2), Cypress Tree Service (4), More Group Fire Protection (1), Apollo Accounting (1), iSmash/Smash Franchising (1-10 per ZipRecruiter), AmorSui, Kiddieprise, Nature's Storehouse, Mercer Center for Implants (10 heads, and its loan refinances credit cards, which is distress, not a signal).
  - **Over the band or enterprise: 9.** WTEC (12+ plants), Bergen Logistics, Veolia, BD, Ryder, Merck, Solstice Advanced Materials, Wells Enterprises/Ferrero, Fairlife/Coca-Cola and GE Aerospace.
  - **Out of footprint: 7.**
    - Royal Oak Recycling is the sponsor-address trap again. Its Form D lists 445 Park Ave / 212-430-8400, which is Tamarix, the sponsor; the operating HQ is in Royal Oak, MI.
    - Forward Consumer Partners (CT), Align Ventures (FL per IAPD), Petit Pot, Lioness and Mid-Day Squares.
  - **No named DM: 5.** Morris County Surgical Center, Source Flooring USA, Novo Marble, Prelude Growth Partners (no operating seat) and Silas Capital (no operating seat, last fund Form D in 2024).
  - **No phone: 1.** Made Scientific.
  - **Corpus duplicates: 2.** Topspin Consumer Partners. Le Botaniste Finance Co, which the stem match flagged as NEAR to the prior-shipped Le Botaniste Corp; I cut it by hand.
  - **Not a buying signal or out of window:** Q2 2026 NJ Manufacturing Voucher approvals (Make USA, GKA Snacks, Astro Precision, Edker, G&J Steel & Tubing) and the energy sales-tax renewals (Union Beverage Packers, B&B Poultry, F&S Produce).

## Top leads (ranked by fit x signal x reachability)
1. **Stira Pharmaceuticals LLC** (Fairfield, NJ). A sterile-injectable CDMO taking an $8.34M bank+NJEDA loan to buy a plant and nearly quadruple headcount, 33 to 113. **Fit 5 / signal 5 / reach 3.**
2. **Acuitive Technologies, Inc.** (Allendale, NJ). Resorbable orthopedic implant maker with an **open** $3M Reg D: $1.125M unsold, filed 2026-09-24, ten months after its first commercial surgery. It has a Director of Manufacturing and a Director of Supply Chain on staff. **Fit 4 / signal 4 / reach 4.**
3. **Orbit International Corp.** (Hauppauge, NY). A 125-person defense electronics manufacturer. It closed a $4.075M placement (Form D filed 2026-10-07) and a new $6M ABL. **Fit 4 / signal 3 / reach 3.**
4. **Edible Garden AG Inc.** (Belvidere, NJ). A 95-person CEA grower and packaged-foods company. It has a new CFO (2026-08-17) and NJEDA NOL-sale approval (2026-10-09). It is distressed. **Fit 3 / signal 3 / reach 3.**
5. **Stripes, LLC** (New York, NY). This is the **vc-platform-seat** row. Operating Partner Sharon Rothstein sits on the Levain, Califia and PopUp Bagels boards; the firm has a ~$1.05B fund. The signal is 6 months old. **Fit 3 / signal 2 / reach 3.**

## Signals worth a same-day touch
- **Stira Pharmaceuticals**
  - **Signal:** NJEDA approved, under August 2026 delegated authority, a 42.11% / $3.51M participation in an $8,336,934 Kearny Bank loan. The money buys a Fairfield property for sterile-injectable manufacturing, packaging, warehousing and office expansion. The plan goes from 33 to 113 employees in two years ([NJEDA 2026-09-16 board book](https://www.njeda.gov/september-16-2026-eda-board-book/)).
  - **Contact:** **Dr. Satya Valiveti, CEO, at 862-210-8458** (main line).
  - **Why call:** 80 hires plus a new GMP site is the exact moment SOPs, batch records, onboarding and scheduling break.
  - **Confirm first:** he is still CEO. The newest primary source naming him is from 2022.
- **Acuitive Technologies**
  - **Signal:** SEC Form D filed 2026-09-24 (CIK 1864239). $1,875,000 sold of $3,000,000 across 11 investors, first sale 2026-08-14, $1,125,000 still open. The founders are raising right now.
  - **Contact:** **David S. Washburn, COO & CFO, at 201-661-2680** (main line). The Form D also lists 201-661-2673; Washburn signed that filing. Try it second.
- **Orbit International**
  - **Signal:** SEC Form D filed 2026-10-07 (CIK 74818), $4,075,000 sold at $2.50/share, plus the $6M ABL announced 2026-10-02.
  - **Contact:** **Mitchell Binder, President & CEO, at (631) 435-8300.**
  - **Lead with:** working-capital efficiency, not growth. Part of the money goes to litigation costs and paying down debt.

## Patterns I noticed
- **The lane name and the clearing set have come apart.** 4 of 5 shipped leads are not VC-backed: Stira is bank+NJEDA, Acuitive is angel/strategic Reg D, Orbit is an OTC private placement and Edible Garden is a Nasdaq microcap. The only native VC row is an operating-partner seat. Across four passes, the NJ/NY *venture* tape has produced almost nothing for an ops-AI pitch. What clears is **funded ops-heavy operators, whatever the capital source.** (inference) Rename the Saturday lane "NJ/NY funded operators" and treat VC as one capital source among four. Otherwise the resolver keeps sending the run to sources that return zero.
- **The Form D vein needs a longer refill window than four weeks.**
  - The 08-29 and 09-05 passes covered 2-5-month windows and got 8 of 12 and 9 of 14 of their leads from Form D. Tonight's 5-week window yielded 2 of 133 operating issuers.
  - The NJ/NY Reg D tape for Sept-Oct is mostly Broadway/film SPVs, software and biotech.
  - This confirms the 09-12 recommendation to run this lane **monthly at most**. The missed 10-03 run made tonight effectively monthly by accident.
- **New primary source: NJEDA board books, specifically the "Credit and Finance Projects Approved Under Delegated Authority" memos.**
  - Each memo names the operating company, its **current headcount**, its **planned new jobs** and the loan amount. That clears the size gate and supplies a dated signal in one document.
  - NJEDA's in-window *press releases* named no individual companies at all.
  - The next board meeting is **2026-10-22**, and its book carries September approvals.
  - Canonicalize the board book as the first NJ source for this lane. It replaces press releases the way the SEC ADV roster replaced team pages on the IB/PE lane.
- **AlleyWatch: fourth consecutive zero.** About 70 names from 9/17-10/9; one passed the sector test (Wally) and it runs its own AI platform. ESD's in-window releases were all large corporates (Solstice, Wells/Ferrero, Fairlife/Coca-Cola, GE Aerospace, IMA Life). Both sources are on the lane spec, and both should drop to a skim or come off.

## Where I'm uncertain
- **Stira:** CEO tenure rests on a 2022 release, a LinkedIn post and ZoomInfo. Liveness is certain because NJEDA approved the loan in August 2026; the name on the door is less certain.
- **Acuitive:** headcount is aggregator-only (SignalHire 10-50, Prospeo 21-50/15). I couldn't confirm whether manufacturing is in-house or contracted out. It clears the 10-head floor on two independent aggregators, but that is the weakest headcount source on the sheet.
- **Orbit:** proceeds include litigation expenses and debt paydown, so buying power is real but contested.
- **Edible Garden:** a distressed microcap with in-house proprietary growing tech (GreenThumb 2.0). It passes every gate check, but expect a cash-constrained buyer. It ranks 4th for that reason.
- **Stripes:** the signal is a 6-month-old Form D/A running total, not an announced close. The firm is about half software. The pitch goes to Rothstein's food & beverage boards, not to the firm.
- **No DM emails and only one personal LinkedIn across the sheet.** This is a phone-first list; bosch owns the channel gap. Per lesson les-00003/00007, dyno will block these on reachability until bosch finds an email or social handle. Acuitive's Prospeo pattern ({first}{last}@acuitivetech.com, 61.5%) is noted for bosch and deliberately NOT shipped.
- **Referral fields are blank on purpose.** Form D board members (Acuitive: Vince Forlenza, Gary Fischetti; Orbit: Wayne Cadwallader, William Collins, Marshall Sterman) are listed in notes for context only. None is a known mutual of Kenneth's, and paddock would treat a name in that column as a real intro path.
- **Budget:** the run spent about $12, over bmw's $8.00/day sub-budget. The three-worker fan-out cost about $10 of that, and it was the overrun.

### Near-misses (one human call clears each)
- **Morris County Surgical Center** (Parsippany NJ ambulatory surgery center).
  - **Have:** open Form D filed 2026-09-28 ($140,380 sold of $404,943). Phone (973) 265-7200, confirmed on its own contact page and Virtua's listing.
  - **Missing:** the DM's title and the headcount. Also check whether Surgical Care Affiliates, its partner, controls ops and IT spend.
- **Source Flooring USA (Source Wood Distribution LLC, Lakewood NJ).**
  - **Have:** NJEDA $3M direct loan, August 2026, for a second location taking it from 20 to 47 heads. Main line (732) 415-8333.
  - **Missing:** the owner. D&B says Jeffrey Hoffberg; Manta says Jonathan Sebag.
- **Made Scientific (Princeton NJ cell-therapy CDMO).**
  - **Have:** CEO Syed T. Husain, confirmed. It closed the purchase of an 85k sq ft PA plant from National Resilience on 2026-09-18.
  - **Missing:** any published phone, and a sourced headcount.
- **iSmash / Smash Franchising (Rochester NY).**
  - **Have:** CEO Steven Shortino. Phone 585-601-2247. Form D filed 2026-10-01 for $1.8M.
  - **Missing:** a headcount of 10 or more. The only source says 1-10.
- **Novo Marble LLC (stone fabrication).**
  - **Have:** $3.06M First Bank / NJEDA loan, July 2026, for an Allendale manufacturing hub taking it from 66 to 76 heads.
  - **Missing:** a named DM and a phone.
- **Prelude Growth Partners (NYC consumer growth equity).**
  - **Have:** 12 heads, ADV phone 917-409-0120, and the MadeGood exit in October 2026.
  - **Missing:** an operating seat. Find out whether Head of Talent Jess Weber runs portfolio-wide vendor programs.

## Sources

Accessed 2026-10-10. Tiers: **primary** (state regulator directory, official org leadership page, SEC filing), **trade** (industry press, conference release), **scraped** (third-party aggregator).

### Primary directories and registries
1. SEC EDGAR full-text index, Form D + D/A filed 2026-09-05..2026-10-09 (6,846 filings; per-filing primary_doc.xml for all 1,163 NJ/NY-tagged). Script: `runtime/bmw-1010/sweep.py`, filter `runtime/bmw-1010/filter.py`.
2. SEC Form D, Acuitive Technologies, CIK 1864239, accession 0001864239-26-000004, filed 2026-09-24.
3. SEC Form D, Orbit International Corp., CIK 74818, accession 0000074818-26-000004, filed 2026-10-07.
4. SEC Form D/A, Stripes VII, LP: https://www.sec.gov/Archives/edgar/data/2051803/000205180326000003/primary_doc.xml (filed 2026-04-08).
5. SEC Form ADV, Stripes, LLC (SEC 157553): https://reports.adviserinfo.sec.gov/reports/ADV/157553/PDF/157553.pdf (Item 1.F phone, Item 5.A headcount, Schedule A).
6. Edible Garden AG FY2025 10-K: https://www.sec.gov/Archives/edgar/data/1809750/000147793226001867/edbl_10k.htm, plus 8-K filed 2026-08-17 (CFO appointment).
7. NJEDA board book, 2026-09-16: https://www.njeda.gov/september-16-2026-eda-board-book/ (delegated-authority approvals, August 2026; NOL Attachment A). Also the 2026-08-20 board book (near-misses Source Flooring, Novo Marble).

### Practice / org leadership pages (primary)
1. https://www.stirapharma.com/ (main line, info@)
2. https://www.acuitivetech.com/contact-us and the team and news pages
3. https://orbitintl.com/contact/
4. https://stripes.co/team/sharon-rothstein (title, boards, LinkedIn link)

### Trade press / industry confirmations
1. ROI-NJ, 2026-10-09, Edible Garden NOL approval: https://www.roi-nj.com/2026/10/09/lifestyle/food-hospitality/edible-garden-gets-preliminary-approval-to-sell-tax-credits-via-njeda-program/
2. GlobeNewswire, 2026-10-02, Orbit International financing (mirror): https://fooddigital.com/globenewswire/3373809
3. Accesswire, 2022-01-24, Stira / Xybion lab software (quotes Dr. Satya Valiveti, CEO)
4. ROI-NJ, 2026-09-21, Made Scientific plant acquisition (near-miss)
5. AlleyWatch daily feed 9/17-10/9 and weekly reports 9/28 and 10/5; Tech:NYC September Series A roundup; Empire State Development press releases 8/11-10/9 (pages 1-4). All zero-yield.

### Job-board signal sources (scraped)
1. Careers pages checked on every cleared lead: Stira (none open), Acuitive (no careers page), Orbit (none open), Edible Garden (links out to Indeed), Stripes (Greenhouse root 404s; only a Summer 2026 MBA intern posting seen). **No open ops req on any shipped lead.**

### Email pattern verification (scraped)
1. Prospeo, Acuitive Technologies pattern distribution. Noted for bosch, not shipped.

### LinkedIn (scraped, profile-level)
1. Sharon Rothstein: https://www.linkedin.com/in/sharon-rothstein-39351210/ (linked from her first-party stripes.co bio).
2. Other DMs: no personal /in/ URL surfaced in search results or on company sites. Left blank; nothing was constructed.

### Notes on data hygiene
- EDGAR's search-index `forms=D` already returns D/A amendments (528 of 1,163). The separate D/A pass added zero.
- Stem dedupe ran against 1,351 corpus stems (57 BMW CSVs + 1,352 deals.json). It flagged 0 exact dupes among the 133 operating issuers and 1 NEAR (Le Botaniste Finance Co = Le Botaniste Corp), cut by hand. Stripes' NEAR hit on "Blue Stripes" (a cacao brand) is a different company.
- Edible Garden: an earlier draft of this row named the NOL program by a title the sources did not use. Corrected before ship to the sources' own wording.
- GlobeNewswire returned 403 and PR Newswire listings carry no datelines, so wire coverage for fall 2026 is thin. Some in-window non-software rounds may have been missed there.
- One worker made a stray `cd /tmp` in Bash. It changed nothing.
