---
agent: mercedes
mode: consultant
query: "MEASURE pass on the 11-03 lender brief: one week of Form D (NY/NJ/CT, deduped, named exec + phone, pooled-fund share); NY + NJ UCC-1 bulk access, price and real monthly counts; CT-registered sales-based-financing providers and brokers as a primary lender #2/#3 list. Does the measured count move the Tri-State ceiling vs ~15-18k/mo?"
date: 2026-11-09
client: Auctus Systems & Ops (Kenneth), re deals.json row unnamed-commercial-capital-lender ('Conroy', unsigned, no written spec)
industry: Business-capital lead data (Tri-State NJ/NY/CT)
sub_segment: SEC Form D issuers, UCC-1 filings (NY / NJ / CT), CT-registered sales-based-financing providers and brokers
queue_tag: "[rolls 2026-11-08]"
partial: false
---

VERIFY: (1) **The CT government-lien split.** I classified secured parties by name pattern (tax collector, town/city of, IRS, Dept of Labor, treasurer): 17,948 of 52,107 CT UCC-1 originals. Read 50 random rows to confirm it within ±3 points. (2) **The NY and NJ UCC legs are still estimates.** Each is the PA per-capita proxy times the CT-measured 0.67 lead-usable factor. Whether that factor carries over to NY and NJ is the one assumption behind the downward revision. (3) **The NY $300/mo image subscription is vendor-reported** (Quintel). I didn't read it on dos.ny.gov.

> **Use restriction (internal-only, carried from 11-03):** the client, the $35-50k/mo quote, the per-lead price and every registrant named below stay out of every prospect-facing sentence. Nothing here was sent to anyone, and nothing here is a contact list.

# Business-capital lead data, Tri-State: the measured ceiling is ~12-15k/mo, down from ~15-18k, and Form D is 0.24% of 50k

## Executive summary

**Answer: yes, the measured counts move the Tri-State ceiling down by ~3k/mo, from ~15-18k to ~12-15k deliverable (−17 to −20%).** Two measured legs did it.

**Form D** is thinner than 11-03 assumed. NY/NJ/CT is **17.4%** of US Form D filers, not ≤35%. That's **596 new filings a month**, and **78% are pooled funds**. Only **~122/mo are operating companies with a named executive and a phone**, which is **0.24% of 50,000**.

**CT UCC-1**, the only UCC count I could pull free, came to **4,342 originals/mo**, 1.9x the PA proxy. But **34.4% of those are town tax-collector, IRS and CT Dept of Labor liens**, which are distress filings, not financing. After stripping those, keeping business debtors and deduping names, **~1,551/mo are lead-usable: 0.67x the proxy, not 1.9x.**

**NY and NJ publish no monthly UCC-1 count.** NJ sells bulk records at **$0.0235 a record**. NY has no structured bulk feed I could find, only a per-entity search and a vendor-reported **$300/mo image subscription**.

**On lenders #2 and #3:** the CT Department of Banking roster (as of 2026-11-02) lists **185 registrations, 76 of them headquartered in NY/NJ/CT**. **None of the eight aggregator-named NYC funders from 11-03 appears under its name.**

**Recommendation:** the 11-03 verdict holds and gets stronger. Tri-State can't reach 50k, at best ~35% of it. Option C (Tri-State only) reprices to **~$8.4-15k/mo**. "SEC filings" should leave the spec language entirely.

## Governing question

Does a measured count, not the PA per-capita proxy, move the Tri-State deliverable ceiling (~15-18k/mo) behind the 11-03 recommendation on the unsigned lender deal? And which lenders #2 and #3 does a primary regulator source support?

## Issue tree (MECE)

1. **Form D, one week, Tri-State:** how many deduped issuers, how many with a named exec and a phone, what share pooled? **Measured: 145 / 112 (29 operating) / 77%.**
2. **UCC-1 access and counts:**
   - **NY:** bulk available? **No structured feed found.** Monthly count? **Null.**
   - **NJ:** bulk available? **Yes, $0.0235/record.** Monthly count? **Null (not published).**
   - **CT (added; free):** **measured 4,342 all → 1,551 lead-usable/mo.**
3. **Lenders #2/#3 from a primary list:** **76 Tri-State-HQ registrants (59 providers, 17 brokers).**
4. **Does the ceiling move?** **Yes: down ~3k/mo.** Swing assumption: NY/NJ UCC composition.

## Findings

### 1. Form D: one week of NY/NJ/CT issuers, deduped

**Method.** The EDGAR daily index (form.idx) carries form type, company and CIK, but not issuer state or phone. So I used SEC DERA's **Form D data set for 2026 Q3** [1]: the same filings, parsed from the XML, with ISSUERS (state, phone), RELATEDPERSONS (executive officers) and OFFERING (industry group). The primary week is the last full week in the set, **2026-09-21 to 09-27**. It counts new Form D only (amendments shown separately), primary issuer in NY/NJ/CT, deduped by CIK. A named executive is a related person tagged "Executive Officer." A phone is a 10-digit issuer phone.

| Window | Unique issuers (NY / CT / NJ) | Pooled funds | Operating (non-fund) | Exec + phone, all | Exec + phone, operating |
|---|---|---|---|---|---|
| **Wk 09-21..27 (primary)** | **145** (114 / 18 / 13) | **111 (77%)** | 34 | 112 (77%) | **29** (29 distinct phones) |
| Wk 09-21..27 incl. D/A amendments | 276 (206 / 48 / 22) | 234 (85%) | 42 | 238 (86%) | 37 |
| Wk 09-14..20 (check) | 145 (102 / 34 / 9) | 117 (81%) | 28 | 137 (94%) | 26 |
| Wk 08-10..16 (check) | 136 (108 / 20 / 8) | 112 (82%) | 24 | 116 (85%) | 22 |
| **Q3 2026 (Jul-Sep)** | **1,745** (1,788 filings; NY 1,396 / CT 262 / NJ 130) | **1,355 (78%)** | 390 | 1,561 (89%) | **365** (333 distinct phones) → **~122/mo** |

- **National Q3 2026:** 10,291 new Form Ds, or **3,430/mo**. Tri-State share **17.4%**. NY (1,396) is the single largest filer state, ahead of CA (1,330) and DE (1,185); NJ files only 130 [1]. This replaces 11-03's "≤35% Tri-State" inference.
- **Operating issuers don't disclose size.** 298 of 390 (76%) answer revenue range "Decline to Disclose," and 57 more "No Revenues" [1]. Form D can't qualify a business-capital lead on revenue.
- **The phone is the issuer's listed number, not an owner-direct line.** The 29 operating records clear Rolls's "named executive + any phone" bar. They don't clear bmw's owner-direct bar.

**So what:** Form D gives the Tri-State product ~596 gross and **~122 usable records a month**. That's **0.24% of 50,000**, against 11-03's "≤~1.9%" ceiling. Nationally, gross Form D is 6.9% of 50k at 100% capture (3,430/mo; 11-03 said 5.4% from the 2024 offering statistic [2]; that counted offerings, this counts new filings). Roughly 78% of that is pooled funds, if the Tri-State mix holds nationally (inference). **"SEC filings" should not be a named source in any spec Auctus signs.**

### 2. UCC-1: access, price and the real monthly count

| State | Bulk / feed | Price | Monthly UCC-1 count | Source |
|---|---|---|---|---|
| **NY** | **No structured bulk data product found.** DOS offers a free per-entity public inquiry of the full index; a secondary guide says "no public API or bulk export." | Certified UCC-11 search **$25**; TIFF **image** subscription **$300/mo**, images 5 business days after filing (unverified: vendor-reported) | **Null: not published** | [7][8][9] |
| **NJ** | **Yes:** date-range bulk records, FTP or email delivery; new filings generally next business day. Bulk = ≥500 records/request under N.J.A.C. 17:34 (readopted 2023-06-27). | **$0.0185 statutory + $0.005 portal fee per record = $0.0235/record** | **Null: not published** | [5][6][8] |
| **CT** (added: free) | **Yes, free, nightly:** data.ct.gov `xfev-8smz`, 850,420 rows, latest acceptance date 2026-11-08 | **$0**; images $1,000/yr (snippet) | **Measured below** | [3][11] |

**CT, measured (Nov 2025 to Oct 2026, original financing statements) [3]:**

| Cut | 12 months | Per month | vs PA proxy for CT (~2.3k/mo) |
|---|---|---|---|
| All originals | 52,107 | 4,342 | 1.9x |
| minus government/tax secured parties (17,948 = **34.4%**) | 34,159 | 2,847 | 1.24x |
| financing, business debtor | 21,334 | 1,778 | 0.77x |
| **financing, business debtor, deduped** (Oct: 1,636 filings → **1,427 distinct debtors, 87%**; 1,323 CT-addressed) | ~18.6k | **~1,551** | **0.67x** |

- **What the government liens are.** October's top secured parties include NEW HAVEN TAX COLLECTOR 336, IRS Hartford 296, Town of Waterford 264, City of Torrington Tax Collector 197 and Town of Montville 189 [3]. These are tax and labor liens, not a business that just borrowed. The pattern also missed "Department of Revenue Services" (30 in Oct, still in the financing count), so the government share is **≥34.4%**.
- **Filing agents hide the lender on ~13% of business financing filings.** CT Corporation System, CSC and First Corporate Solutions, each "as representative," made 220 of October's 1,636 [3].
- **Seasonality is ~2.3x.** All originals ran 2,840-2,873 in Jan-Feb 2026 and 6,502 in Apr 2026, the same shape as 2025 (2,613 Feb, 6,517 Apr) [3]. A per-month SLA built on an average will miss in Q1. I didn't attribute the April spike to a filer type this run.
- **The PA proxy base is current.** PA's 2026 report says the Division receives **95,000-100,000 UCC-1 filings a year**, with ~560,000 effective statements as of 2026-10-01 [10].

**So what:** the per-capita proxy was wrong in two directions at once. Raw volume runs higher (1.9x in CT), and lead-usable volume runs lower (0.67x). A product priced on raw UCC-1 rows would be a third tax liens. **NJ is the cheapest state left to measure for real:** one month of date-range bulk records is ~5.9-11.2k records (PA proxy up to the CT all-originals rate) × $0.0235 ≈ **$140-265** (estimated). Spend is Kenneth's call; not bought. **NY stays a proxy.** The only paid NY path found is images (OCR needed), or a vendor sample.

**Nulls, each with one fallback (les-00005):**
- NY monthly count: not published, no bulk data found. Fallback: a vendor NY sample, or the $300/mo image subscription. Spend is Kenneth's either way.
- NJ monthly count: not published. Fallback: one NJ bulk month at ~$140-265 (estimated), the primary-source replacement for the PA proxy in the biggest unmeasured state after NY.

### 3. Lenders #2 and #3: the CT-registered list (primary)

**Source.** I pulled the CT Department of Banking's downloadable list, "Commercial Financing Broker and Provider Licensees as of November 2, 2026" (xlsx) [4]. It's the regulator's own roster of NMLS registrations under P.A. 23-201. NMLS Consumer Access is a per-entity lookup, so this download is the stronger primary list. The 11-03 download link that returned 404 now works.

- **185 registrations, 184 distinct names: 134 Provider, 51 Broker.** HQ: FL 52 · **NY 48** · CA 21 · **CT 15** · **NJ 13** · others 36.
- **Tri-State-HQ: 76.** NY 32 providers / 16 brokers · NJ 11 / 2 · CT 12 / 3.
- **Cross-check against 11-03.** None of the eight aggregator-sourced NYC funders (Everest, Revenued, Wall Street Funding, Simply Funding, Merchant Cash and Capital, Altbanq/SOS, FundFi, Swish) appears under those names. The one near match is "Spartan Business Solutions, LLC" (NJ), and its tie to "Spartan Capital" is unverified. **Don't read absence as non-compliance.** CT registration binds only sales-based financing ≤$250k to CT recipients and exempts providers with ≤5 CT deals a year. A firm can also register under another legal entity.
- **Cross-signal, measured.** The LCF Group, Inc. (CT-registered provider, NY HQ) was a top-10 secured party on CT business financing UCC-1s in October 2026 (29 filings) [3][4]. A registered funder's own lien activity shows up in the same free feed.
- **Exclude by type (inference).** Shopify Capital Inc. is an embedded lender, 11-03's "not a buyer" class. GlossGenius, Inc. is salon software registered as a broker. Liberis US Inc. runs an embedded-partner model.

**Tri-State-HQ registrants: names + license type only (internal-only):**

- **NY, Provider (32):** BIZFUND LLC · Bright Funding Inc. · CFG Merchant Solutions, LLC · Capital Express Holdings LLC · Core Funding Source, LLC · Creditline Capital Group Inc. · DMKA LLC · Direct Capital Source Inc · East Hudson Capital LLC · Fenix Capital Funding, LLC · Fora Financial East LLC · Fratello Capital LLC · GreenBridge Funding LLC · LAG Holdings LLC · LEN LUXE LLC · Liberis US Inc. · LoanQo, LLC · Merchant First, LLC · Novo Funding LLC · Path 2 Capital LLC · Real Broker Lending, LLC · SellersFunding Corp. · Shine Capital Group LLC · Shopify Capital Inc. · Surge Capital Group LLC · The LCF Group, Inc. · UFS WEST LLC · United First, LLC · Velocity Capital Group LLC · Vernon Capital Group LLC · Vox Funding, LLC · X CAPITAL GROUP CORP
- **NY, Broker (16):** AMRK Enterprises Inc. · Approvd LLC · Ascendancy Corp. · BIZ ADVANCE NOW INC. · Big Think Capital Inc. · Fundwell, Inc. · GlossGenius, Inc. · GreenBridge Capital LLC · MMP CAPITAL, LLC · Mission Capital LLC · National Biz LLC · Premium Merchant Funding 18, LLC. · SIMPLIFY HOLDINGS INC. · STREAMLINE FUNDING, LLC · Shore Funding Solutions, Inc. · United Capital Source Inc.
- **NJ, Provider (11):** CAPFLOW FUNDING GROUP MANAGERS LLC · CapitalDomain LLC · FOREST CAPITAL GROUP LLC · MERCURY FUNDING GROUP INC · Madison Advance LLC · Pure Financial Funding LLC · RDM Capital Funding LLC · Spartan Business Solutions, LLC · True Advance Funding Inc. · UNITED CAPITAL WEST LLC · X Fund LLC
- **NJ, Broker (2):** First Path Capital Ventures LLC · JayDee Ventures, LLC
- **CT, Provider (12):** Celtic Advance LLC · Crusader Group LLC · Cucumber Capital LLC · Lend Bug LLC · Lendero LLC · Libertas Funding, LLC · Lion Holdings LLC · MrBizCap INC · Parkview Advance LLC · STELLAR CAPITAL LLC · Sound Advance LLC · Unify Capital, LLC
- **CT, Broker (3):** BitXFunding, L.L.C. · GM Funding, LLC · Sharpe Capital, LLC

**So what:** the per-record buyer pool for this product is now a primary-sourced list of 76 Tri-State-HQ firms, not eight aggregator listings. Its 17 brokers (ISOs) are the per-lead buyers by count (11-03, inference). **Nothing here is cleared for outreach.** The deal's exclusivity and the client's name are still unknown, and the 11-17 kill check governs.

## Market & economics: the ceiling, rebuilt

| Leg (Tri-State, per month) | 11-03 brief | 11-09 | Basis |
|---|---|---|---|
| Form D | ≤~950 gross | **596 gross; 130 operating; 122 operating w/ exec + phone** | measured [1] |
| UCC-1, CT | ~2.3k (inside the ~20k) | **4,342 all → ~1,551 lead-usable** | measured [3] |
| UCC-1, NY + NJ | ~18.3k (inside the ~20k) | **~12.3k lead-usable** (estimated: PA proxy 12.4k NY + 5.9k NJ × CT-measured 0.67) | proxy × measured factor |
| SBA 7(a) | ~600 | ~600 | unchanged, not re-measured |
| High-propensity new entities | ~14k | ~14k | unchanged; BFS is an aggregate, not a list |
| **Pre-match pool** | **~35.5k** | **~28.5k** | |
| **Deliverable** (42-51% owner + phone match on non-Form-D legs; Form D measured) | **~15-18k** | **~12-15k** (122 + 0.42-0.51 × 28.4k) | |

- **Capital-need signal only, without new-entity padding:** 122 + 50% × (13.8k UCC + 0.6k SBA) ≈ **~7.3k/mo**. The other ~7k of the deliverable is new EINs, which is volume without fit (11-03).
- **Tri-State contract value at $0.70-1.00/record:** **~$8.4-15k/mo**, down from ~$10.5-18k.
- **Share of 50k:** 24-29% central; ~35% best case (below).
- **Sensitivity, the one assumption that matters.** If NY and NJ UCC-1 rolls carry less government lien than CT's ≥34% (e.g., federal tax liens there are filed outside the state UCC office; unverified), the 0.67 haircut shrinks. At no haircut the NY+NJ leg is ~18.3k, and the deliverable climbs back to **~17k**. Even then it's ~35% of 50k. **No measured or plausible input gets Tri-State to 50k.**

## Strategic options

| Option | Case for | Case against | What must be true | Cost / risk |
|---|---|---|---|---|
| **A. Hold 11-03 Option B** (national, UCC-led, per-record, freshness SLA) | Stronger now: Tri-State measured lower; national UCC volume covers 50k | Needs bulk access state by state; NY has no structured feed | Client accepts national scope | Data licensing; seasonality (2.3x) breaks a flat monthly SLA |
| **B. Option C repriced:** Tri-State only, ~12-15k/mo, ~$8.4-15k/mo | Honest scope on measured data | Under a third of the quoted revenue | Client values geography over count | Low |
| **C. Measure NJ for real** (one bulk month, ~$140-265 est.) | Replaces the second-largest proxy with a primary count; settles whether CT's 34% government share transfers | Spend; NY still unmeasured | Kenneth approves the spend | ~$140-265; next-business-day availability |
| **D. Keep "SEC filings" in the spec** | Client heard it | 0.24% of 50k usable in Tri-State; 76% of operating issuers hide revenue | — | Month-one expectation miss |

## Recommendation

**Keep A as the counter, with B as the fallback at the new price, and strike D.** First three moves, none outward-facing:

1. **Restate the fallback number before any call:** Tri-State is **~12-15k/mo deliverable at ~$8.4-15k/mo**, not ~15-18k at ~$10.5-18k. Any spec should name **UCC-1 + state registries** as sources. Form D appears as a minor garnish or not at all.
2. **Write the government-lien exclusion and dedupe into the spec.** "UCC-1 originals" without them ships one row in three as a tax lien. The buyer finds that in week one.
3. **If Kenneth wants the NJ leg measured, buy one NJ date-range bulk month** (~$140-265 estimated, $0.0235/record [5]). It's the cheapest primary falsifier left. **Falsifier:** if NJ's business-debtor financing UCC-1s, deduped, run **≥5.9k/mo** (1.0x the PA proxy, against the ~4.0k that the 0.67x factor implies), the CT haircut doesn't transfer and the ceiling sits back near ~17k.

**Kill condition and check carried unchanged from 11-03:** no named client and no written spec (geography, lead definition, exclusivity) → stop building toward 50k/mo and record row 1 as "quoted, unspecified."
**Kill check:** 2026-11-17

## Risks & what would change our mind

- **The CT composition doesn't transfer.** NY and NJ may file tax liens elsewhere, or carry fewer individual debtors. The NJ bulk month settles NJ. NY stays a proxy.
- **My classifier over- or under-counts government liens.** It matches on name patterns, and DRS slipped through at 30/mo, so 34.4% is a floor. A 50-row read settles it.
- **Form D issuer phones are main lines.** If the buyer requires owner-direct, the 122/mo Form D leg drops further. Immaterial to the ceiling either way.
- **The NY $300/mo figure is vendor-reported.** Confirm with NY DOS before costing a NY image pipeline.

## Next diligence

1. A 50-row hand read of CT October UCC-1 originals to confirm the government/financing split (free, ~20 min).
2. The NJ bulk month (Kenneth's spend call), which replaces the NJ proxy.
3. Counsel item 1 from 11-03 (broker vs vendor status) is still open. This pass didn't touch compliance.

## Sources

Accessed 2026-11-09. Tiers: **primary** (gov, regulator, SEC, statute), **trade**, **vendor** (use with caution).

1. **SEC DERA, Form D Data Sets**: https://www.sec.gov/data-research/sec-markets-data/form-d-data-sets. 2026 Q3 zip https://www.sec.gov/files/datastandardsinnovation/data/form-d-data-sets/2026q3_d.zip (tables dated 2026-10-02: FORMDSUBMISSION 15,952 rows, ISSUERS, OFFERING, RELATEDPERSONS). Every Form D count above. Tier: primary.
2. **SEC, Regulation D Offerings statistics**: https://www.sec.gov/data-research/statistics-data-visualizations/regulation-d-offerings. 2024 offering count used in 11-03. Tier: primary.
3. **CT Secretary of the State, UCC Lien Filings (open data)**: https://data.ct.gov/resource/xfev-8smz.json (catalog: https://catalog.data.gov/dataset/uniform-commercial-code-ucc-lien-filings). Queried 2026-11-09 via SoQL; latest dt_accept 2026-11-08; every CT UCC count above. Tier: primary.
4. **CT Department of Banking, Commercial Financing Providers and Brokers Registered in CT**: https://portal.ct.gov/dob/consumer-credit-licenses/consumer-credit-licenses/commercial-financing-providers-and-brokers-registered-in-ct. xlsx "as of November 2, 2026" (185 rows). Tier: primary.
5. **NJ DORES UCC portal help**: https://www.njportal.com/UCC/Help.aspx. Bulk Record $0.0185 statutory + $0.005 portal fee per record; date-range bulk search ("$0.0185" confirmed in the fetched page). Tier: primary.
6. **N.J.A.C. 17:34, Commercial Recording: Publication of Bulk Access Fee Schedules**: https://www.law.cornell.edu/regulations/new-jersey/title-17/chapter-34. Bulk = ≥500 records per request; DOR/BSSB process; readopted 2023-06-27. Tier: primary (via LII).
7. **NY Department of State, UCC**: https://dos.ny.gov/uniform-commercial-code · https://dos.ny.gov/ucc-forms. Public inquiry of the complete index; no bulk/subscription/download language found in the 11-09 fetch. Tier: primary.
8. **Quintel, "UCC Filing Search by State: The 2026 Bulk Data Guide for Equipment Finance"** (published 2026-08-14): https://quintel.ai/blog/ucc-filing-search-by-state. NY UCC-11 $25, TIFF image subscription $300/mo, images 5 business days after filing; NJ bulk price and FTP/email delivery; CT free nightly index. Tier: vendor.
9. **Zephira.ai, NY DOS database guide**: https://zephira.ai/new-york-business-entity-search-a-complete-guide-to-the-dos-database/. "No public API or bulk export" (search snippet; page not opened). Tier: vendor.
10. **Pennsylvania DOS, 2026 Uniform Commercial Code report**: https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/business/reports/2026%20dos%20uniform%20commercial%20code%20report.pdf. 95,000-100,000 UCC-1 and 63,000-68,000 UCC-3 a year; ~560,000 effective statements as of 2026-10-01. Tier: primary.
11. **CT SOTS, Bulk Data & Images**: https://portal.ct.gov/SOTS/Business-Services/Bulk-Data-and-Images. UCC data free and updated nightly; UCC images $1,000/yr (search snippet; the business.ct.gov KB mirror returned 404 on 11-09). Tier: primary (snippet).
12. **Mercedes 2026-11-03, commercial lenders Tri-State**: wiki/raw/agents/mercedes/2026-11-03-commercial-lenders-tristate.md. The baseline being re-measured.

### Triangulation notes
- **NJ bulk price:** the NJ portal page [5] (primary; figure present in fetch) and Quintel [8] (vendor) agree on $0.0185 + $0.005. Confirmed.
- **NY bulk availability:** the DOS pages [7] show no bulk product. Zephira [9] says no API or bulk export. Quintel [8] lists only an image subscription. All three converge on "no structured bulk data." The $300/mo price is single-source, so unverified.
- **Form D Tri-State share:** measured at 17.4% on 10,291 Q3 filings [1]. It replaces 11-03's ≤35% inference. The national 3,430/mo (new filings, 2026 Q3) and 2,713/mo (offerings, 2024 [2]) are different measures in different years. Both are reported; I didn't average them.
- **UCC proxy:** PA's 2026 report [10] reconfirms the 11-03 base. CT's measured feed [3] shows the per-capita proxy misses composition (34% government liens, 38% non-business debtors in the financing remainder, 13% repeat debtors), so the factor itself is the finding. It's single-state (CT), which is why the NY/NJ legs stay marked estimated.
- **Registrant list vs aggregators:** the CT DOB roster [4] (primary) and 11-03's aggregator names [12] share at most one entity (Spartan, unverified). Reported as a divergence, not resolved.
