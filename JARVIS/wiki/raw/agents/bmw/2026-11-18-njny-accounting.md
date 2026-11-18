---
agent: bmw
query: NJ/NY regional CPA / tax / audit / advisory firms with dated integration signals — nightly vertical rotation (Wed)
date: 2026-11-18
industry: Accounting
sub_segment: regional CPA / tax / audit / advisory firms
geo: NJ/NY only (hard gate)
size_band: $5M-$250M revenue, 25-600 headcount (Kenneth's 2026-08-27 override)
pitch: AI ops infrastructure for post-merger / growth-stage CPA firm operations
leads_delivered: 0
top_signal: none net-new. Best same-day touch is an EXISTING sourced deal - hfco (Maple Shade NJ), Jim Haefele's 2026-10-05 CPA Practice Advisor byline on reinvesting in "technology, AI, talent"
csv: 2026-11-18-njny-accounting.csv
prompt_template: bmw-nightly-verticals.md
---

# Accounting / NJ-NY regional CPA firms: post-merger integration pain

## Scope
- **Industry:** Accounting (regional CPA, tax, audit and advisory firms).
- **Geo:** NJ/NY HQ only. **Size band:** $5M–$250M revenue, 25–600 heads.
- **Pitch:** AI ops for integration and growth-stage operations pain.
- **Count:** up to 15 requested, **0 delivered**. The CSV is header-only on purpose; the ingest skips files with fewer than two rows.
- **Run date:** 2026-11-18. This is the 10th sweep since 2026-08-27 and the first since 10-28, because the 11-04 and 11-11 Wednesday runs did not fire.
- **Window:** 2026-10-21 to 2026-11-18, about four weeks. That is the largest refill window this lane has had since September.
- **Design:** two Sonnet workers (held at two because the box was under memory pressure, ~3.8 GB free), plus an inline gap-close pass by the coordinator.
  - **(A) M&A delta:** Accounting Today and CPA Practice Advisor M&A coverage, ROI-NJ and NJBIZ, items dated 10-21 to 11-18.
  - **(B) Non-M&A signals:** leadership changes, expansions, and the NJBIZ/NJCPA directory refill, items dated 09-01 to 11-18.
  - **Inline:** CPA Practice Advisor 10-21 to 11-10 re-check, then a four-firm directory screen.

## Verification funnel
- **Candidates:** ~35 evaluated, made up of 16 dated deal events, ~14 leadership/expansion items and 5 inline screens → **0 cleared the gate → 0 shipped**.
- **Cut and why:**
  - **Sponsor-backed or national acquirer (NJ/NY-touching deals): 5.**
    - HBK / Curchin Group (Red Bank NJ), 2026-10-19. HBK is H.I.G.-backed, and Curchin is already in the corpus.
    - Prosperity Partners / FHHP (Egg Harbor Twp NJ), 2026-10-20. Both are settled cuts.
    - Grant Thornton completes its CBIZ (Marcum) acquisition, 2026-11-02. National.
    - EisnerAmper takes RSM's Sage Intacct practice, 2026-11-04. TowerBrook-backed, and a practice carve-out rather than a firm.
    - Current (formerly Crete) / Greenback Expat Tax, 2026-11-11. PE platform.
  - **Out of footprint: 12.**
    - Eleven in-window deals with non-NJ/NY targets and acquirers:
      - Cherry Bekaert / Sansiveri Kimball (RI)
      - Aprio / Garner (TX)
      - HBK / McDirmit Davis + Gary Sanders (FL)
      - Smith + Howard / Hagler & Brocato + Byrne|Zizzi (AL/MS)
      - Marshall & Stevens / Baumann Moreau (FL)
      - Katz Sapper & Miller / Blackink IT (IN)
      - Eide Bailly / JTaylor (TX)
      - Larson Gross / Petersen (WA)
      - DHJJ / WSR (MI)
      - SingerLewak / Egami & Ichikawa (HI)
      - Capstone / O2 (NM)
    - Lanigan Ryan's new MP (CPA Practice Advisor, 2026-10-16) resurfaced. It stays cut on footprint: the 10-28 run placed it in Gaithersburg, MD.
  - **Duplicate (already in the corpus): 6.**
    - Nisivoccia (MP change effective 2026-01-01, outside the window)
    - Dannible & McKee
    - Firley Moran / FMF&E (dd.py false negative)
    - RRBB (dd.py false negative; COO news dated 2025-11)
    - Smolin Lupin (HQ move around 2026-04)
    - hfco, which has a fresh signal; see below
  - **Absorbed: 5.**
    - Sciarabba Walker (into Bowers, expected close 2026-07-01)
    - McCarthy & Co. (into Marcum, 2023)
    - SobelCo (into CLA; Alan Sobel is now CLA's Managing Principal for its NJ offices)
    - RotenbergMeril (into Marcum, 2022-02-01)
    - Untracht Early (into Citrin Cooperman, 2022)
  - **Out of band or PE (leadership news only): 4.**
    - Withum (Red Bank to Holmdel office move, 2026-11-09)
    - Prager Metis (Roth named national MP effective 11-01)
    - CohnReznick
    - PKF O'Connor Davies
  - **DM unresolved / no signal: 1.** DLA LLC (Fairfield NJ, ~130 US heads per Top Workplaces).
    - Sources disagree on the top seat: David Landau is listed as Founder & CEO, while ZoomInfo lists Philip Ramacca as President.
    - The phone (973-575-1565) appears only on aggregators.
    - The last dated event is an MD-hire release from 2024-12.
    - It is an internal-audit and accounting-advisory shop rather than a CPA practice, so the sub-segment fit is marginal.
- **Job boards: not swept.** Named-firm ops postings need a logged-in browser seat, as logged 10-28.

## Top leads (ranked by fit × signal × reachability)
None tonight. Nothing cleared the gate, and nothing was padded to a count.

## Signals worth a same-day touch
- **hfco (Haefele Flanagan & Co., PC), Maple Shade NJ. This is an existing pipeline deal, not a new lead.**
  - **Deal state:** it sits at `sourced` in deals.json and has not been updated since 2026-10-01.
  - **New signal:** on 2026-10-05, Leading Partner Jim Haefele published a CPA Practice Advisor byline, "Why Independence is Becoming a Strategic Choice for CPA Firms." In it he writes that independent firms "need more discipline about putting money into technology, AI, talent" and that "Staying independent calls for active reinvestment."
  - **Why it matters:** this is the DM saying in public, in his own words, the thing Auctus sells. The Mig Murphy Sistrom tuck-in (2026-02-20, logged on the 09-30 run) is the integration surface.
  - **Reach:** Jim Haefele at **856-722-5300** (firm main line, from the 09-30 run).
  - **Source:** https://www.cpapracticeadvisor.com/2026/10/05/why-independence-is-becoming-a-strategic-choice-for-cpa-firms/191059/
  - BMW does not write deals.json. Surfacing it here is the hand-off to Lambo and the board.

## Patterns I noticed
- **The four-week window produced zero independent NJ/NY acquirers.** That was the biggest refill this lane has had since September. Every NJ/NY-touching deal dated 10-13 to 11-18 had a sponsor or national buyer, which makes this the third straight sweep with that result.
- **The lane's mechanic now points the wrong way.** "A merger is the signal" still holds, but the buyers are now the PE platforms the lane note disqualifies by design. On the sell side, the targets get absorbed.
- **Directory refill turns up absorbed names.** All three mid-size NJ independents screened inline had been absorbed between 2022 and 2026 (SobelCo, RotenbergMeril, Untracht Early). The fourth, DLA, was off-segment.
  - Workable unclaimed independents would sit in the tail of the NJBIZ 2026 Top NJ Accounting Firms ranking, roughly ranks 10–25 (about 35–100 NJ CPAs). That page returns 403 to fetch, so it needs a browser seat or a manual pull.
- **The fresh signals are landing on deals already in the pipeline.** hfco is the clearest case. A periodic re-signal pass over existing `sourced` accounting deals would likely out-yield another net-new sweep (inference).
- **Recommendation, logged for the fourth time:** move Accounting to monthly in `bin/loops/nightly-vertical.py`, or swap the Wednesday slot to a lane that refills. The clear-rate trend is 30% (09-16) → 6% → 1.4% → 1 lead → 1 name-only → 0. That is Kenneth's call; this run does not edit the rotation.

## Where I'm uncertain
- **Coverage gaps in the M&A window:**
  - Accounting Today was read on its listing's page 1 only, covering items 10-28 to 11-16. Items from 10-21 to 10-27 were not separately confirmed.
  - CPA Practice Advisor 10-21 to 11-10 was covered by two site-scoped searches rather than a page-by-page read. Both returned only deals already known.
  - Neither gap is likely to hide an independent NJ/NY acquirer, given the base rate, but neither was read end to end.
- **Blocked sources:** NJBIZ returned 403 (both the ranking and the tag pages), and LIBN (Long Island Business News) blocks the crawler. Long Island deal coverage comes only through the trade press.
- **dd.py false negatives:** it returned net-new on "Firley Moran", "RRBB" and "Wilkin", which match corpus rows "Firley, Moran, Freer & Eassa", "RRBB (Rosenberg Rich Baker Berman)" and "WilkinGuttenplan". Token-subset matching misses compound tokens and initialisms. The workers caught all three by reading the corpus list, but the tool itself needs an alias/initialism pass.
- **hfco:** the 10-05 byline is general commentary, not an hfco-specific plan. Treat it as an opening line ("you wrote that…"), not as evidence of a budget.

## Sources

Accessed 2026-11-18. Tiers: **primary** (state regulator directory, official org leadership page, SEC filing), **trade** (industry press, conference release), **scraped** (third-party aggregator).

### Primary directories and registries
1. NJBIZ Top NJ Accounting Firms 2026 (published 2026-06-24). Fetch blocked (403); not read.

### Practice / org leadership pages (primary)
1. CLA directory profile, Alan Sobel (Managing Principal, NJ offices): https://claconnect.com/en/directory/s/sobel-alan
2. Marcum press release, "RotenbergMeril CPAs Joins Marcum LLP" (2022-02-01): https://marcumllp.com/press-releases/rotenbergmeril-cpas-joins-marcum-llp
3. Citrin Cooperman specialist page, David Untracht (joined in 2022): https://citrincooperman.com/Specialists/David-Untracht

### Trade press / industry confirmations
1. CPA Practice Advisor, Jim Haefele (hfco), "Why Independence is Becoming a Strategic Choice for CPA Firms," 2026-10-05: https://www.cpapracticeadvisor.com/2026/10/05/why-independence-is-becoming-a-strategic-choice-for-cpa-firms/191059/
2. CPA Practice Advisor, "HBK Adds Curchin Group in New Jersey," 2026-10-19: https://www.cpapracticeadvisor.com/2026/10/19/hbk-adds-curchin-group-in-new-jersey/191949/
3. CPA Practice Advisor, "Prosperity Partners Acquires FHHP in New Jersey," 2026-10-20: https://www.cpapracticeadvisor.com/2026/10/20/prosperity-partners-acquires-fhhp-in-new-jersey/192089/
4. CPA Practice Advisor, "CohnReznick Acquires Top 100 Accounting Firm Aldrich," 2026-10-13: https://www.cpapracticeadvisor.com/2026/10/13/cohnreznick-acquires-top-100-accounting-firm-aldrich/191599/
5. CPA Practice Advisor, UHY / Merki & Associates (TX), 2026-11-05: https://www.cpapracticeadvisor.com/2026/11/05/uhy-continues-national-expansion-with-addition-of-merki-associates/193275/
6. CPA Practice Advisor, Larson Gross / Petersen (WA), 2026-11-16: https://www.cpapracticeadvisor.com/2026/11/16/larson-gross-and-petersen-cpas-and-advisors-combine/194021/
7. CPA Practice Advisor, "Aline Accounting Partners Gets $206M in Financing," 2026-11-16 (PE platform capital, context only): https://www.cpapracticeadvisor.com/2026/11/16/aline-accounting-partners-gets-206m-financing/194008/
8. CPA Practice Advisor M&A section index: https://www.cpapracticeadvisor.com/section/mergers-acquisitions/
9. Accounting Today M&A listing, page 1 (items 10-28 to 11-16, including the 11-05 "M&A Watch" column), read by worker A. Per-item URLs were not returned.
10. Accounting Today, "Marcum merges in RotenbergMeril": https://accountingtoday.com/news/marcum-merges-in-rotenbergmeril
11. ROI-NJ, SobelCo / Weber Shapiro merger (2018-12-17, historical): https://www.roi-nj.com/2018/12/17/finance/accounting-firm-sobelco-growing-through-merger-with-weber-shapiro
12. NJCPA, "The Rapid Growth of Private Equity Investment in Public Accounting," 2026-07-17: https://www.njcpa.org/learn/article/2026/07/17/the-rapid-growth-of-private-equity-investment-in-public-accounting
13. NJBIZ, "Private equity reshapes New Jersey's accounting firms," about 2026-10-12: https://njbiz.com/private-equity-new-jersey-accounting-firms/ (not fetched; 403 on the domain)

### Job-board signal sources (scraped)
- Not swept this run. These need a logged-in browser seat, and headless runs are barred.

### Email pattern verification (scraped)
- None. No leads shipped.

### LinkedIn (scraped, profile-level)
- None.

### Notes on data hygiene
- **DLA LLC:** Top Workplaces (https://topworkplaces.com/company/dla-llc/newjersey) gives about 130 US employees. ZoomInfo, LeadIQ and SignalHire disagree: 51–200, about 384 and 200–500. Top-seat DM sources also conflict. The phone is aggregator-only. Cut rather than shipped single-source.
- **hfco** dedupes against the corpus row "hfco (Haefele Flanagan & Co., PC)" (09-30 CSV) and against deals.json id `hfco-haefele-flanagan-co-pc`.
- **Worker B** proposed re-opening Lanigan Ryan on its new MP. It stays cut: the 10-28 run established the footprint is MD.
