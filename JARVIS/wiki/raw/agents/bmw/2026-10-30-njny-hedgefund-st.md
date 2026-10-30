---
agent: bmw
query: Friday nightly vertical - Hedge Funds + S&T, NJ/NY independent broker-dealers (compliance-bound ops automation)
date: 2026-10-30
industry: Hedge Funds & Sales/Trading
sub_segment: independent broker-dealers (agency/execution, IB/BD); prop + muni + fund-services slices swept thin or not run
geo: NJ / NY only (hard gate)
size_band: 10-500 headcount (2026-08-27 override)
pitch: compliance/surveillance/reporting automation under FINRA/MSRB books-and-records
leads_delivered: 3
top_signal: E.F. Hutton & Co. promoted Geoffrey D. Liddy to COO to build out operations + compliance (2026-06) - CEO Joseph T. Rallo, 212-970-3707 direct, email on the SEC cover page
csv: 2026-10-30-njny-hedgefund-st.csv
prompt_template: bmw-nightly-verticals.md
---

# Hedge Funds + S&T / NJ-NY independent broker-dealers: compliance-bound ops automation

## Scope
- **Industry:** Hedge Funds & Sales/Trading. The qualifying shape is the independent BD, not the fund (lane note).
- **Geo:** NJ/NY, BrokerCheck main office only.
- **Size band:** 10–500.
- **Requested vs delivered:** up to 15 requested, **3 delivered** (NJ 2 / NY 1).
- **Run:** 2026-10-30, Friday nightly rotation. This is the 4th pass on this lane (09-11, 09-18, 10-23).
- **Workers:** W2 (NJ BDs off X-17A-5) and W3 (NY news-first) ran. **W1 (enforcement-first) did not run.** The RAM-floor hook refused it twice, at 1,363 MB and 1,054 MB free against a 1,500 MB floor. I did part of its work inline; see below.

## Verification funnel
- **Candidates sourced: about 30.** W2 had about 22 NJ-main-office BDs from an EDGAR X-17A-5 full-text sweep. W3 had 6 NY candidates from news. Inline, I checked the 2 best near-misses and the snippets from 3 enforcement searches.
- **Cleared the gate: 3. Shipped: 3.** All 3 were re-checked in-thread:
  - BrokerCheck confirmed active status, main-office state, business phone and rep count.
  - `corpus.py` exact-name plus stem dedupe returned net-new for both the full name and the short name.
- **Cut, and why:**
  - **Absorbed or inactive, 4:**
    - SumRidge Partners was acquired by Raymond James in 2022.
    - Golden Gate Global and KR Securities are INACTIVE on BrokerCheck.
    - Ticonderoga Securities has no active BrokerCheck hit.
  - **No DM in the title family, 4:**
    - ANOS Capital (Abel/Noser, NY, 29 reps): the FY2025 X-17A-5 signer and contact is John Papatsos, **CFO**, at 646-432-4120. CFO is outside the title family, and no CEO or COO source was found.
    - Broad Street Capital Markets (Holmdel NJ): FINTRX names two different CEOs, and web search gave no tiebreaker.
    - The Vertical Trading Group (Red Bank NJ): the cover contact isn't a DM.
    - MAGV Securities (Jersey City): 6 reps, and its operations address is in New Delhi.
  - **Out of shape or band, about 13:**
    - Pershing, Corebridge, NYLIFE, Pruco, Prudential, DealerWeb, eToro, Moomoo, DriveWealth and tZERO are subsidiaries or over the band.
    - B. Riley and BTIG are over the band.
    - Lightspeed is a prop platform with in-house dev.
  - **Not worked, 10:** NJ retail/wealth BDs that W2 ran out of budget for. They are First Brokers, Essex, NCG, President Street, Jeffrey Matthews, PAG, APW, BCG, R.W. Smith and Hartfield Titus & Donnelly.
  - **Main office not verified, 2:** STG Securities and O'Neil Securities. Both are NY-desk news items, but O'Neil may be headquartered in California.
  - **Duplicate, 1:** Ardea Partners.
  - **Enforcement respondents found by search, 3, all dead:**
    - BNY Mellon Capital Markets (Jan 2026 AWC) and BNP Paribas Securities (Jan 2026 AWC) are bank subsidiaries, so out of shape.
    - Reid & Rudiger was expelled in June 2026.
- **Honest read:** this is a thin night. **2 of 3 leads are name-only.** Only E.F. Hutton has a reason to pick up. The enforcement slice, which last week called the only hot signal, did not get a real sweep. That gap is the run's main shortfall.

## Top leads (ranked by fit × signal × reachability)
1. **E.F. Hutton & Co. LLC** (New York, NY): the new COO was promoted specifically to build out operations and the compliance framework. That is the exact seat and mandate Auctus sells into. Fit 4 / signal 3 / reach 4.
2. **Watermill Institutional Trading LLC** (Jersey City, NJ): institutional agency/execution BD, 15 reps, COO is the DM. Name-only. Fit 3 / signal 1 / reach 2.
3. **ACS Execution Services, LLC** (Red Bank, NJ): agency/execution BD, 12 reps, CCO is the DM. Single-source, name-only, and the CCO may be outsourced. Fit 3 / signal 1 / reach 2.

## Signals worth a same-day touch
- **E.F. Hutton & Co.**
  - **Signal:** COO Geoffrey D. Liddy was promoted in June 2026 to build out operations and compliance during an expansion ([globalfintechseries repost](https://globalfintechseries.com/investment-services/e-f-hutton-co-promotes-geoffrey-d-liddy-to-chief-operating-officer/)).
  - **Who to reach:** Joseph T. Rallo, CEO, at **212-970-3707**, his own contact line on the FY2025 X-17A-5. His email `jrallo@efhutton.com` is on the same cover page.
  - **Opening:** a new COO with a compliance build-out mandate, five months in, is choosing tooling now. Lead with FINRA books-and-records-safe automation.
  - **Ask:** request Liddy second.
- **Nothing else qualifies.** Watermill and ACS are dial-and-qualify names, not meetings.

## Patterns I noticed
- **A RAM-floor refusal can now silently remove a lane's best slice.**
  - The enforcement worker was the slice last week's brief said to lead with. It is the one that didn't run, twice.
  - Next Friday should launch W1 **alone first**, then the others.
  - Or the FINRA monthly PDFs should be parsed deterministically before any worker launches. The Aug/Sep/Oct 2026 files exist at `finra.org/sites/default/files/2026-MM/disciplinary-actions-<month>-2026.pdf`, and all three downloaded fine tonight.
  - The blocker was tooling: this Python has no `pypdf`, so a Class C pre-parse step needs either `pypdf` installed or `pdftotext`. That step would hand the worker a pre-filtered NJ/NY firm list instead of a search job.
- **The NJ half of the footprint is real but cold.**
  - EDGAR X-17A-5 full-text search by NJ city is the right roster. It found about 22 NJ-main-office BDs, where BrokerCheck name search finds almost none by city.
  - What survives is small agency/execution shops with no press at all. Of NJ's 2 shipped this week and 0 last week, none had a dated signal.
  - NJ in this lane will mostly yield dial-and-qualify names.
- **The X-17A-5 cover page now pays out email too, not just phone.** The 2021+ Part III form has a contact-email field, which gave E.F. Hutton's only verified email in four passes of this lane.
  - The catch: the contact is often the CFO or FINOP (ANOS, Watermill), not a title-family DM.
  - The oath signer's title is the faster screen. Read the signer first, and the contact second.
- **Lane exhaustion is showing.** This is the 4th pass in 7 weeks, with 54 BDs or adjacent firms already in the corpus. Open-web news for NY independent BDs in Aug–Oct turned up about 1 usable item (W3: 6 sourced, 1 shipped).
- **Recommendation:** move this lane to every other Friday. Run it enforcement-first off the parsed FINRA/exchange monthlies, which refresh monthly.

## Where I'm uncertain
- **E.F. Hutton:**
  - The signal date (2026-06-01) comes from a repost, because GlobeNewswire's original 403'd.
  - I did not re-open the X-17A-5 PDF in-thread. The phone and email are as W3 read them off the cover page.
  - BrokerCheck confirms the firm main line (212) 970-3700 separately.
- **ACS Execution:**
  - The DM is single-source.
  - DeRolf's Chicago 312 number and Chicago auditor suggest an outsourced CCO, or a Chicago operating base. I put the Red Bank main line in `phone` for that reason and his 312 line in notes.
  - The disclosure flag is Y and wasn't reviewed. It could hold an AWC that would upgrade the signal.
- **Watermill:** Dempsey's COO title is current only as of FY2025 (signed 2026-02-27). The cover lists the Jersey City address with a "NY" state typo, but BrokerCheck's main office is Jersey City, NJ.
- **Reachability:** 0 of 3 have a LinkedIn `/in/`, and 2 of 3 have no email. Under les-00003 and les-00007, dyno will block Watermill and ACS as unreachable until bosch fills a channel.

## Sources

Accessed 2026-10-30. Tiers: **primary** (regulator/SEC filing, BrokerCheck), **trade** (press), **scraped** (aggregator).

### Primary directories and registries
1. FINRA BrokerCheck API (firm search + active-rep count, via `runtime/bmw-nightly/bc_check.py`), CRDs 322687, 150892 and 17972. Primary.
2. SEC EDGAR X-17A-5, E.F. Hutton FY2025: https://www.sec.gov/Archives/edgar/data/1938360/000193836026000005/efhaudit25.pdf. Primary.
3. SEC EDGAR X-17A-5, Watermill FY2025: https://www.sec.gov/Archives/edgar/data/1467398/000146739826000001/primary_doc.xml. Primary.
4. SEC EDGAR X-17A-5, ACS Execution FY2025: https://www.sec.gov/Archives/edgar/data/792945/000079294526000003/primary_doc.xml. Primary.
5. SEC EDGAR X-17A-5, ANOS Capital FY2025 (cut evidence, CFO signer): https://www.sec.gov/Archives/edgar/data/1679990/000167999026000007/primary_doc.xml. Primary.
6. FINRA Rule 606 report, Watermill Q2 2026: cdn.finra.org/606/2026/150892_606_NMS_2026_Q2_V1.pdf. Primary.
7. FINRA Disciplinary and Other Actions, Aug/Sep/Oct 2026 (downloaded, not parsed): https://www.finra.org/sites/default/files/2026-09/disciplinary-actions-september-2026.pdf (and 2026-08, 2026-10). Primary.

### Trade press / industry confirmations
1. E.F. Hutton COO promotion: https://globalfintechseries.com/investment-services/e-f-hutton-co-promotes-geoffrey-d-liddy-to-chief-operating-officer/ (trade repost of GlobeNewswire), and https://briefglance.com/companies/e-f-hutton-co-llc-ef-hutton/pulses/36221 (scraped).
2. Reid & Rudiger expulsion (cut): https://www.investmentnews.com/regulation-legal-compliance/finra-boots-small-new-york-b-d-from-industry-over-churning/267061. Trade.

### Scraped
1. Watermill DM second source: https://advisor.guide/firms/watermill-institutional-trading.
2. Broad Street Capital Markets officer conflict (cut): FINTRX via W2, and https://advisor.investedbetter.com/individual/gregory-edward-averyt-4925247.

### Notes on data hygiene
- The GlobeNewswire search page 403'd. The ramirezco-style firm sites were not needed tonight.
- On EDGAR full-text search, "Broad Street Capital Markets" returned no X-17A-5 hit, even though W2 cited a 2026-09-28 filing. That claim is unconfirmed, which is part of why the lead was cut.
- The worker was refused twice by `bin/agents/ram-floor.py`, and I did not retry in a loop.
