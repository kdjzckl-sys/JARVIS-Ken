---
agent: bmw
query: Second pass on the thin verticals - IB, hedge funds, PE, VC, S&T, startups - with the size band widened on Kenneth's instruction
date: 2026-08-27
industry: Investment Banking / Sales & Trading / Hedge Funds / Private Equity / Venture Capital
sub_segment: Independent broker-dealers, boutique IB, credit hedge funds, middle-market PE sponsors, platform-heavy seed VC
geo: NJ / NY only
size_band: 10-500 headcount (floor dropped from 25 per Kenneth 2026-08-27)
pitch: AI infrastructure for deal-execution, portfolio-reporting and surveillance workflow
leads_delivered: 6 (all 6 dialable after the same-night Form ADV enrichment; 4 at ship time)
top_signal: Primary Venture Partners closed a $625M Fund V on 2026-02-11 and signed a 26,000 sq ft lease the same month - a build year at the most ops-heavy VC in the footprint
csv: 2026-08-27-njny-ib-pe-hedgefund-vc.csv
---

# NJ/NY IB / S&T / hedge fund / PE / VC: the thin verticals, band widened

## Scope

This is the second pass of 2026-08-27. The first run (`2026-08-27-njny-financial-services-ops`) shipped 10 leads but returned **zero** qualifying inventory in private equity, venture capital, hedge funds and startups, because those segments fall under the standing 25-headcount floor or fail the no-in-house-AI-team test. Kenneth reviewed that finding and instructed that all eight verticals ship anyway.

**What changed:** the size band only. Floor dropped 25 → 10; ceiling held at 500 (600 for the professional-services lanes). `bmw.md` makes the target shape yield to an explicit request, so this is an override, not a gate violation.

**What did not change, and will not:** NJ/NY-only HQ, a real named decision-maker, a real phone, no fabricated contacts or signals. Two rows shipped with a real DM and a real dated signal but no obtainable phone, explicitly flagged rather than padded with a guessed number. **Both were resolved later the same night from SEC Form ADV** — see the enrichment section. No number in this batch was ever inferred.

## Verification funnel

- **Candidates sourced:** 14 → **cleared with a dialable number:** 4 → **cleared but flagged no-phone:** 2 → **shipped:** 6. After the enrichment pass: **6 of 6 dialable.**
- **Cut and why:**
  - **No phone obtainable, and not shipped even flagged (0)** — both no-phone candidates were judged worth flagging rather than cutting, since each carries a real DM and a real signal. That call paid off: Form ADV resolved both within the hour.
  - **Startups — zero shipped.** Two search passes (NJ Series A/B 2026; NJ healthcare-services / logistics / consumer-brand rounds) returned no NJ/NY company that both raised in 2026 and lacks in-house engineering. Oishii (Jersey City, $150M Series C, 2026-08-04) remains the only large NJ round found and it builds robotics in-house. **This lane is genuinely empty tonight, not unsearched** — Saturday's nightly run gets a fresh search budget for it.
  - **Out of shape at the top (2):** the bulge-bracket and F500 S&T desks. Structural, restated from the first pass.
  - **Absorbed / wrong footprint (3):** Anchin (Baker Tilly), American Community Bank (Alma), Edison Partners (Princeton NJ heritage but its own team page renders a Nashville TN HQ — unresolved, so cut rather than shipped on an unverifiable footprint).

## Leads (ranked)

1. **Maxim Group LLC** (New York, NY) — Clifford A. Teller, Chairman & CEO — **(212) 895-3500** — $126.9M revenue, the cleanest size fit in the IB lane, and it runs real in-house sales & trading — fit 4 / signal 1 / reach 4
2. **Academy Securities Inc.** (New York, NY) — Chance Mims, CEO — **(646) 341-6869** — ~135 employees; the trading desks publish their own direct lines — fit 4 / signal 1 / reach 4
3. **Chatham Asset Management LLC** (Chatham, NJ) — Anthony Melchiorre, Founder & Managing Member — **(973) 701-2431** — one of very few NJ-HQ hedge funds that clears even the widened band — fit 4 / signal 2 / reach 4
4. **Palladium Equity Partners LLC** (New York, NY) — Adam Shebitz, Partner — **(212) 218-5150** — 51-200 employees, unusually large for a GP, which is why it clears — fit 4 / signal 3 / reach 3
5. **Primary Venture Partners** (New York, NY) — Brad Svrluga, Managing Partner & Co-CIO — **(425) 922-8539** *(resolved via Form ADV — read the caveat)* — best-shaped VC lead found; ~50 people including 20+ full-time platform operators — fit 4 / signal 4 / reach 3
6. **Newark Venture Partners** (Newark, NJ) — Dan Borok, Managing Partner — **(973) 888-9027** *(resolved via Form ADV)* — work it as a portfolio door, not an account — fit 3 / signal 2 / reach 3

## Signals worth a same-day touch

- **Primary Venture Partners** — $625M Fund V announced 2026-02-11 (largest to date) plus a 26,000 sq ft lease at 386 Park Avenue South the same month. Fresh capital and a new office is a build year. **Phone since resolved** — (425) 922-8539 from Form ADV Item 1-F(3). Note the 425 (Washington State) area code against a New York principal office: almost certainly an outsourced compliance line, not the NY front desk. `founders@primary.vc` remains the softer opening.
- **Palladium Equity Partners** — acquired DME Express 2026-03-20. An add-on-heavy strategy means repeated post-close integration and LP reporting. Reach the firm at (212) 218-5150, but the real buyer is the portfolio-operations seat, not the deal team.

## Patterns I noticed

- **The buyer inside a fund is never the fund.** Across PE, VC and hedge funds the GP itself is 10-50 people with almost no addressable ops load. What is addressable sits in three specific seats: the **platform/operating partner** (VC), the **head of portfolio operations** (PE), and the **CCO/surveillance function** (hedge funds). Every one of those is a title-family search, not a company search. That is how the Saturday and Friday lanes should be run.
- **Enforcement history is a buying signal in this vertical, and a durable one.** Chatham paid $19.3M over trade-execution conduct. A firm that has been through that carries a permanent, funded books-and-records mandate. Ordinary firm press does not produce anything comparable in this segment — SEC/FINRA actions do. Worth adding SEC litigation releases and FINRA disciplinary actions to the Friday lane's source list.
- **Phone density collapses as you move from operating companies to funds.** Accounting firms, banks and RIAs published a main line every time (10 of 10 in the first pass). Investment funds published one in 4 of 6 attempts here, and both VC firms published none anywhere — not on the site, not in the footer, not in any directory; the aggregators hold only masked partials. **The funds lane is structurally email- and intro-first, not phone-first.** Plan the channel around that instead of fighting it.
- **Form ADV is the unlock this run did not have time to use.** For any SEC-registered adviser it lists the principal-office state and an employee count in one filing — which clears the NJ/NY gate and the size gate together. It is now the first-listed source on the Friday and Sunday nightly lanes.

## Enrichment pass, same night (2026-08-27)

After the batch shipped, a follow-up pass closed the two hard blockers using **SEC Form ADV** — the source this brief itself named as "the unlock this run did not have time to use":

- **Both VC phones resolved.** Item 1-F(3) carries a firm-declared telephone for the principal office. Primary Ventures (CRD 161884, amendment filed 2026-03-26) files **(425) 922-8539**, identical across all 19 amendments in the report, so it is stable rather than a stale artifact; the Washington-State area code against a New York office reads as an outsourced compliance line, not reception. Newark Venture Partners (CRD 283302) files **973.888.9027** against 1 Washington Park, and there the area code matches the office.
- **Method note:** this box has no `pypdf`/`pdfminer` and WebFetch cannot read a PDF, so the ADV was pulled as raw bytes and decoded with a small zlib + text-operator scraper (session scratchpad, `adv_extract.py`). If the Friday and Saturday lanes lean on ADV weekly, promote it into `bin/`. **Form ADV is now the highest-value single source for the funds lanes** — it settles the NJ/NY footprint gate, the size gate and the phone from one filing, for every SEC-registered or exempt-reporting adviser.

## Where I'm uncertain

- ~~Two rows have no phone~~ **RESOLVED the same night** — see the enrichment section above. Both VC rows now carry a filed, authoritative number from SEC Form ADV. Primary's carries an area-code caveat worth reading before dialing.
- **Palladium's DM is single-source.** Adam Shebitz is confirmed as a Partner via directory listings, not off a firm leadership page. Re-verify before dialing, and prefer the portfolio-ops seat once identified.
- **Maxim Group's 2026 signal could not be dated.** A citybiz article on 2026 leadership promotions exists but returned HTTP 403. Re-fetching it would upgrade that row from name-only.
- **Chatham's SEC matter should be confirmed closed** before any call. Opening on a live enforcement action would be a serious misread of the room. Its last public AUM figure is from 2019 and is deliberately not carried forward as a current number.
- **Maxim and Academy both sit under parent or program structures** (Freedom Holding; veteran-owned certification). Check for an existing parent IT function before investing a cycle.
- **No emails or LinkedIn `/in/` URLs in this batch either**, same as the first pass. cruise and apex cannot route any of these six.

## Sources

Accessed 2026-08-27. Tiers: **primary** (firm page, SEC filing), **trade** (industry press, wire), **scraped** (aggregator).

### Primary
1. SEC — *SEC Charges Chatham Asset Management and Founder Anthony Melchiorre for Improper Fixed Income Securities Trading*, release 2023-72 — https://www.sec.gov/newsroom/press-releases/2023-72
2. SEC EDGAR — Academy Securities, Inc. annual filing listing 622 Third Avenue — https://www.sec.gov/Archives/edgar/data/784028/000078402825000002/public24.pdf
3. Maxim Group — firm overview and locations — https://www.maximgrp.com/the-firm/
4. Palladium Equity Partners — firm site — https://www.palladiumequity.com/
5. NJEDA — board approves investment of up to $6M into Newark Venture Partners — https://www.njeda.gov/njeda-board-approves-investment-of-up-to-6m-into-newark-venture-partners/

### Trade
1. Pulse 2.0 — Primary Venture Partners launches $625M Fund V (2026-02-11) — https://pulse2.com/primary-venture-partners-launches-625-million-fund-v/
2. Commercial Observer — Primary Ventures and Sigma Computing each sign 26K-SF leases at 386 Park Avenue South (Feb 2026) — https://commercialobserver.com/2026/02/primary-ventures-sigma-computing-leases-386-park-avenue-south/
3. Businesswire — Freedom Holding Corp. agreement to acquire Maxim Group (2023) — https://www.businesswire.com/news/home/20230216005424/en/
4. Reuters via Yahoo Finance — New Jersey hedge fund and founder settle SEC charges — https://finance.yahoo.com/news/jersey-hedge-fund-founder-settle-191018156.html
5. AlleyWatch — Startup Daily Funding Report 2026-08-04 (Oishii; the startups-lane cut) — https://www.alleywatch.com/2026/08/the-alleywatch-startup-daily-funding-report-8-4-2026/

### Scraped (contact + size corroboration)
1. Maxim Group — 405 Lexington Ave, (212) 895-3500 — headquarterscontacts.com, Manta, BBB
2. Academy Securities — (646) 341-6869; Equity Trading 646-213-3765; Muni Trading 646-205-0240 — D&B and archived firm office pages
3. Chatham Asset Management — 26 Main St Suite 204, (973) 701-2431 — Wikipedia firm entry corroborated by Bloomberg person profile
4. Palladium Equity Partners — 1270 Ave of the Americas 31st Fl, (212) 218-5150, 51-200 employees — WiserAdvisor, Yelp business listing, LinkedIn company page
5. Primary Venture Partners — 386 Park Ave S 14th Fl; ~50 people, 20+ platform operators — PitchBook, Built In NYC, Tracxn
6. Newark Venture Partners — 1 Washington Park Fl 7; ~$5M revenue, 24 portfolio companies — Tracxn, ZoomInfo

### Notes on data hygiene
- `citybiz.co` returned HTTP 403 on the Maxim leadership-promotions article; `palladiumequity.com/contact` and `primary.vc/contact` both returned HTTP 404 (the live path is `/contact-us` for Palladium). Contact data for those firms came from directory corroboration instead, and each row says so.
- RocketReach and ZoomInfo return **masked partial** phone numbers for both VC firms (`+1 646-370-XXXX`, `+1 212-878-XXXX`). A masked partial is not a phone number and was not completed by inference. Those two rows ship blank.
- Chatham's AUM is last publicly reported at $4.3B **as of 2019**. It is recorded in the notes with that date attached and deliberately not carried into `revenue_band` as if current.
