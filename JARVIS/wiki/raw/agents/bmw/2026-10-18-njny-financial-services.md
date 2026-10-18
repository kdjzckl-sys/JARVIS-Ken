---
agent: bmw
query: NJ/NY financial services (RIA / community banks + credit unions / insurance brokers / fund admin + TPA). Sunday nightly vertical rotation, four weeks after the 2026-09-20 pass (10-04 did not run).
date: 2026-10-18
industry: Financial Services
sub_segment: community banks and credit unions; RIAs / wealth managers (acquirers only); insurance brokers and agencies; fund administrators and TPAs
geo: New Jersey / New York only (hard gate)
size_band: $5M-$250M revenue, 25-600 headcount (Kenneth override, 2026-08-27)
pitch: GLBA-safe operational AI (on-prem or retrieval-bounded, never "send us your client list") for a firm absorbing a deal, a conversion, or a new operator's mandate.
leads_delivered: 7
top_signal: URSB Bancorp (Carteret NJ, 33 staff) converted to stock 2026-03-26, then picked COCC as its new core (2026-06-29). Kenneth R. Totten, Chairman/President/CEO, 732-802-7416 direct line from the bank's own team page.
csv: 2026-10-18-njny-financial-services.csv
prompt_template: bmw-nightly-verticals.md
---

# Financial Services lead list: GLBA-safe ops AI for firms mid-integration

## Scope

- **Industry:** Financial Services. **Sub-segments:** banks/CUs, RIAs, insurance brokers, fund admin/TPA. **Geo:** NJ/NY HQ only. **Band:** 25-600 staff, $5M-$250M revenue.
- **Requested:** up to 15. **Delivered:** 7 (NJ 3 / NY 4). **Run date:** 2026-10-18.
- **Method:** three parallel workers (banks + CUs, RIAs + fund admin/TPA, insurance). Each was handed the lane spec, the settled-cut lists from 08-27 and 09-20, and a corpus dedupe script (exact name + normalized stem across all 62 BMW CSVs plus deals.json). I applied the gate again when merging.
- **Footprint note:** `bmw.md` now says "whole US, Tri-State primary" (2026-10-16 pivot). Tonight's lane spec and run instructions still say NJ/NY only. I held the stricter rule. If Kenneth wants the nightly lanes to follow the pivot, `nightly-vertical.py` is the file to change.

## Verification funnel

- **Candidates sourced:** ~178. That is ~126 banks/CUs (FDIC Q2 2026 financials, in band), 17 RIAs and ~35 insurance agencies. 0 fund-admin/TPA candidates came up.
- **Deep-checked:** 35. **Cleared the gate:** 7. **Shipped:** 7.
- **Cut and why:**
  - **Acquiree / absorbed (~45).**
    - Insurance:
      - World bought ML Ruberton, Clarke, Pellechio, TE Freuler, Baldon and Fillmore.
      - King Risk bought Norton and Siegel, Intermarket, PRL and Cameron Group.
      - Couch Braunsdorf went to ALKEME (12/2025), Haylor Freyer & Coon to Alera, and Conner Strong & Buckelew to BroadStreet (2021; its own homepage doesn't say so).
      - Herbert L. Jamison is in AssuredPartners. Frank Crystal went to Alliant, Hagedorn to Gallagher, Morstan to Brown & Brown, and Skene Valley to Arrow Bank's Upstate Agency.
    - RIAs: every NJ/NY row in Fidelity's Aug 2026 M&A report was a seller (~20). Among them are Central Family Advisors, Streamline, Longview, Heller, Regency, XO Capital, Grand Capital, WealthPlans, Ridgeback, Gilbert & Cook and Moldenhauer. Elite Retirement (Procyon), Foran (Carson), FCG (Mariner), LWS (MAI), Fountainhead (Lido), Personal Financial Solutions (Mercer), Seven Bridges and Summit Trail are in the same position.
  - **Out of shape (enterprise or PE-controlled) (~20).**
    - Arax Advisory Partners. Its signal is strong: the CFO was named to a new COO role on 2026-10-06. But it is a RedBird-backed $43-45B roll-up.
    - Aspen Standard (an Alpine-controlled holdco), World Insurance (~$3.4B), United Risk (~600 staff, global MGA) and Upstate Agency (bank-owned).
    - Big banks: Columbia, Provident, Kearny, Northfield, Flagstar, Dime, Flushing, OceanFirst, ConnectOne, Metropolitan, TrustCo, Arrow, NBT and Financial Institutions.
    - Under the 25-staff floor: Port Washington FCU and Premier Path.
  - **No dated 2026 signal (12).** Pathfinder, Pioneer, Spencer Savings, Haven Savings, Amboy, Manasquan, Self Reliance FCU, Liberty Savings FCU, Pentegra, Fusion Family Wealth, Hardenbergh (its domain is also parked "for sale", so no first-party phone), and Brownyard Group.
    - Brownyard was held, not shipped. It has a named DM and a first-party phone, but no headcount source and no signal.
  - **Likely in-house tech/AI build (1).** Savvy Wealth: a VC-backed fintech RIA that raised a $100M Series C in Sept 2026. This is inferred, not verified.
  - **Settled cut not re-opened (1).** Parke Bancorp. The only new item is a 2026-09-22 director appointment, which is not a signal.
  - **Duplicates (9).** BCB, Bogota, Unity, Esquire, Hanover, Ponce, Greene County, Carver and Municipal CU, all already in the corpus. The dedupe script's partial-stem hits on Garden Savings, The Wealth Alliance, Brownstone and Bridge Insurance were checked by hand and are false positives.
- **Not reached within budget:** the insurance specialty programs list (Program Brokerage Corp, XS Brokers, Rampart, Distinguished Programs, Bollinger, Turner Surety, Jacobson Goldfarb & Scott, Kaye) and the AdvisorHub 2026 RIA list. That list includes CFS Investment Advisory (Totowa NJ), Altfest (NYC), Joel Isaacson (NYC), Condor Capital (Martinsville NJ), Fiduciary Pension Partners (Westfield NJ), ShoreHaven (Red Bank NJ) and The Wealth Alliance (Melville NY). These are the next pass's queue.

## Top leads (ranked by fit × signal × reachability)

1. **URSB Bancorp / United Roosevelt Savings Bank** (Carteret, NJ). Converted to stock 2026-03-26, then announced a core switch to COCC on 2026-06-29. A new public company running a core conversion with 33 people. fit 4 / signal 5 / reach 5
2. **Rhinebeck Bancorp** (Poughkeepsie, NY). Second-step conversion closed 2026-07-21 with $88.8M of fresh capital. The CEO is an ex-COO, seated Oct 2025. An 8-K on 2026-10-06 announced a "broader change in corporate philosophy" on executive agreements. fit 4 / signal 5 / reach 3
3. **Coastline Wealth Management** (Port Jefferson, NY). Took an up-to-$100M Brightwood credit facility (2026-08-21) after 12 practice acquisitions; AUM is past $6B. This is the rare NY RIA on the *buying* side, with fresh money to keep buying. fit 4 / signal 4 / reach 3
4. **Garden Savings FCU** (Parsippany, NJ). An acquirer: GAF Linden Employees FCU is merging in (member vote 2026-08-10). It also hired a new CSO, the ex-COO of a CU it absorbed in 2025. fit 4 / signal 4 / reach 3
5. **Simon Quick Advisors** (Morristown, NJ). A 97-person independent RIA ($9.0B RAUM) that launched its first PE fund: $60M first close, $100M target by year-end. That puts LP reporting, capital calls and K-1s on an RIA back office. fit 4 / signal 3 / reach 3
6. **First New York FCU** (Albany, NY). New CEO seated 2026-02-09, profiled 2026-08-11 on his growth agenda. First-year-CEO timing, not a deal. fit 4 / signal 3 / reach 3
7. **Seneca Bancorp** (Baldwinsville, NY). CFO succession on 2026-06-30. The weakest signal on the list; it ranks last. fit 3 / signal 2 / reach 3

## Signals worth a same-day touch

- **URSB Bancorp.** Core conversion to COCC announced 2026-06-29 ([ursb.bank/banking-technology](https://ursb.bank/banking-technology/)), four months after the IPO. Reach **Kenneth R. Totten, Chairman, President & CEO** at **732-802-7416**, a direct line published on the bank's own team page. A small bank mid-conversion is exactly when document intake and back-office workflows get rebuilt anyway.
- **Rhinebeck Bancorp.** $88.8M second-step raise closed in July ([AccessNewswire](https://www.accessnewswire.com/newsroom/en/banking-and-financial-services/rhinebeck-bancorp-inc.-reports-results-for-the-quarter-ended-june-30-1195450)). The 8-K from 2026-10-06 is twelve days old ([SEC](https://www.sec.gov/Archives/edgar/data/1751783/000094337426000442/rbkb-20261001.htm)). Reach **Matthew J. Smith, President & CEO** at **845-454-8555** (main line).
- **Coastline Wealth Management.** Up-to-$100M credit facility to fund more acquisitions ([Pulse 2.0, 2026-08-21](https://pulse2.com/coastline-wealth-management-secures-up-to-100-million-from-brightwood-and-completes-12-acquisitions-surpassing-6-billion/)). Each tuck-in is another book to onboard. Reach **Garrett Taylor, CEO** at **631-473-1188** (main line).

## Patterns I noticed

- **The acquirer side of NJ/NY wealth and insurance is now almost entirely PE or consolidator-owned.** The 09-20 rule ("source acquirers, never acquirees") still holds, but the independent acquirers it points to are nearly gone. In insurance, every 2026 NJ/NY deal found had World, King Risk, ALKEME or Alera as the buyer, and the insurance worker shipped zero. In RIAs, the only independent buyers that surfaced did so through *non-M&A* signals: a PE fund launch (Simon Quick) and a credit facility (Coastline). **Next RIA pass: search fund launches, credit facilities, and new COO/CFO rows in ADV Schedule A, not "acquires."**
- **Thrift conversions are the best bank signal in NJ/NY right now.** A mutual that just converted has fresh capital, a new public-company compliance load and often a core switch soon after. EDGAR full-text search on S-1/424B3 for "plan of conversion" surfaced the only two in-band names quickly. Most 8-K Item 5.02 hits were director churn. For credit unions, the NCUA proposed-merger comments page names the *acquiring* CU with a dated member vote. The acquirer sits in the band; the merging CU is too small.
- **Banks and credit unions carry this lane on reachability, again.** 5 of 7 shipped rows are depositories (8 of 15 on 09-20). The FDIC `/banks/financials` endpoint (not `/institutions`, which drops NUMEMP) settles headcount in one call. The IAPD API plus the ADV Part 1 PDF settles RIA headcount (Item 5A), main-office phone (Item 1F) and owners/CCO (Schedule A) in one fetch.
- **Fund admin / TPA has returned zero two passes running.** No NJ/NY independent administrator with a named 2026 executive event surfaced. The sub-segment should be dropped from the Sunday spec or sourced a different way (ERISA Form 5500 service-provider codes), not swept again the same way.

## Where I'm uncertain

- **Zero emails and zero personal LinkedIn on all 7 rows.** This is a handoff, not a miss: `bosch` owns cold-channel completion. No address or profile was invented.
- **Headcount is estimated, not sourced, on both credit unions** (Garden Savings ~100-150, First New York ~120-170), from asset size. The NCUA 5300 call report FTE field was not pulled. Both sit well inside 25-600 even at wide error, so they ship flagged.
- **Coastline's independence is unconfirmed.** It took Z2-led first-lien debt plus preferred equity (Hamilton Lane SBIC fund, Everside) in Jan 2025, with control terms undisclosed. It also has no Form ADV of its own (it advises through Kestra), so "90+ staff" is self-reported. Probe ownership on the call.
- **Phone provenance:** Seneca's number comes from the SEC 10-Q cover page, not the bank's site. Garden Savings' 973-576-2000 is the NCUA main-office line; the website shows 888-554-9328. Rhinebeck's line is the customer contact line (option 3).
- **URSB is very small (33 staff, $381M assets).** It has the best timing and the best reachability on the list, and possibly the thinnest budget.
- **"No AI team" was not positively verified for any row.** It is the absence of evidence. Garden Savings runs a "Garden Information Assistant" chat tool, likely a vendor bot. Ask what it runs on.
- **Signal age:** First New York's CEO seat is 8 months old. Seneca's CFO change is ~4 months old and weak.

## Sources

Accessed 2026-10-18. Tiers: **primary** (regulator database, official company page, SEC filing), **trade** (industry press), **scraped** (third-party aggregator).

### Primary directories and registries
1. FDIC BankFind financials API, REPDTE 20260630 (assets + NUMEMP for NJ/NY charters): https://api.fdic.gov/banks/financials
2. NCUA credit-union locator API (`mapping.ncua.gov/api/Search/GetSearchLocations`, `/api/CreditUnionDetails/GetCreditUnionDetails/{charter}`)
3. NCUA proposed credit-union mergers (Garden Savings / GAF Linden, NCUA-2026-1257): https://ncua.gov/support-services/credit-union-merger-acquisition/comments-proposed-credit-union-mergers
4. SEC EDGAR full-text search (8-K Item 5.02; S-1/424B3 "plan of conversion"): https://efts.sec.gov/LATEST/search-index
5. Rhinebeck Bancorp 8-K 2026-10-06: https://www.sec.gov/Archives/edgar/data/1751783/000094337426000442/rbkb-20261001.htm
6. Seneca Bancorp 8-K 2026-05-29: https://www.sec.gov/Archives/edgar/data/0002072421/000094337426000221/form8k_052926.htm and 10-Q: https://www.sec.gov/Archives/edgar/data/0002072421/000110465926094892/snnf-20260630x10q.htm
7. SEC IAPD firm search API + Simon Quick Form ADV (CRD 132330): https://reports.adviserinfo.sec.gov/reports/ADV/132330/PDF/132330.pdf

### Org leadership and contact pages (primary)
1. https://ursb.bank/meet-the-team/ · https://ursb.bank/key-leadership-additions/ · https://ursb.bank/banking-technology/
2. https://www.rhinebeckbank.com/contact-us
3. https://www.gardensavingsfcu.org/
4. https://firstnewyork.org/first-new-yorks-vik-muktavaram/ · https://firstnewyork.org/tag/ceo/
5. https://www.coastlinewealth.com/
6. https://brownyard.com/about/management-team/ (held lead)

### Trade press / industry confirmations
1. AccessNewswire, Rhinebeck Q2 results / conversion: https://www.accessnewswire.com/newsroom/en/banking-and-financial-services/rhinebeck-bancorp-inc.-reports-results-for-the-quarter-ended-june-30-1195450
2. Pulse 2.0, Simon Quick PE fund: https://pulse2.com/simon-quick-advisors-launches-private-equity-fund-targeting-100-million/
3. Pulse 2.0, Coastline credit facility: https://pulse2.com/coastline-wealth-management-secures-up-to-100-million-from-brightwood-and-completes-12-acquisitions-surpassing-6-billion/
4. Dakota, Z2 / Hamilton Lane / Everside stake in Coastline: https://www.dakota.com/fundraising-news/z2-hamilton-lane-everside-capital-stake-long-islands-coastline-wealth
5. Dakota RIA M&A roundups, Aug and Sept 2026: https://www.dakota.com/resources/blog/ria-ma-and-investments-roundup-august-2026 · https://www.dakota.com/resources/blog/ria-ma-and-investments-roundup-september-2026
6. Fidelity Wealth Management M&A Transaction Report, Aug 2026: https://clearingcustody.fidelity.com/app/proxy/content?literatureURL=%2F9887538.PDF
7. InvestmentNews, Arax COO (cut): https://www.investmentnews.com/ria-news/arax-cfo-diego-galan-gets-expanded-mandate-as-coo/268484
8. AdvisorHub, Advisors to Watch: RIAs 2026 (next-pass seed list): https://www.advisorhub.com/advisors-to-watch-ria-2026/
9. Insurance Journal (East) M&A and people coverage, 2026: ML Ruberton https://www.insurancejournal.com/news/east/2026/06/17/874170.htm · Clarke https://www.insurancejournal.com/news/east/2026/07/01/875841.htm · Pellechio https://www.insurancejournal.com/news/east/2026/09/03/884016.htm · Conover Beyer https://www.insurancejournal.com/news/east/2026/09/04/884020.htm · Baldon https://www.insurancejournal.com/news/east/2026/04/22/866922.htm · Arrow/Skene Valley https://www.insurancejournal.com/news/east/2026/09/11/884730.htm · Business Moves 10-05 https://www.insurancejournal.com/magazines/mag-business-moves/2026/10/05/887584.htm
10. Insurance Business, United Risk CEO (cut): https://www.insurancebusinessmag.com/us/news/breaking-news/united-risk-strengthens-global-leadership-names-new-ceo-557555.aspx

### Job-board signal sources (scraped)
None used this pass.

### Email pattern verification (scraped)
None. No email was claimed on any row.

### LinkedIn (scraped, profile-level)
None. No personal `/in/` profile was confirmed on any row.

### Notes on data hygiene
- Two PrivSource NJ/NY deal-list fetches dropped the connection. connerstrong.com/news returned 404, and its BroadStreet ownership was confirmed from the corporate-news blog instead. hardenbergh.com is a parked "for sale" domain.
- The FDIC `/institutions` endpoint does not return NUMEMP; `/financials` does.
- URSB's team page also publishes a cell number for the CEO. It is deliberately left out of the CSV: there is no SMS consent, and the direct line is enough.
- First New York's signal_date is the CEO's seat date (2026-02-09), not the later profile date, so the row doesn't read fresher than it is.
- Spend: ~$8.9, at the $8 bmw sub-budget, with three workers at ~40-50 tool calls each. The sweep stopped there; the unreached queue above is listed rather than worked.
