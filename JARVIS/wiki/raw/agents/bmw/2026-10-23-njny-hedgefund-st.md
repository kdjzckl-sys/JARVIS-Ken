---
agent: bmw
query: NJ/NY independent broker-dealers, prop/agency desks, fund services and hedge-fund managers. Nightly vertical rotation (Friday)
date: 2026-10-23
industry: Hedge Funds + Sales & Trading
sub_segment: independent agency/research BDs, muni/fixed-income dealers, prop trading BDs (fund services + HF advisers returned zero)
geo: NJ/NY only (hard gate)
size_band: 10-500 headcount (Kenneth's 2026-08-27 override)
pitch: compliance-bound ops automation (surveillance, supervisory review, regulatory reporting, books-and-records) for independent broker-dealers
leads_delivered: 14
top_signal: Avatar Securities (NY prop BD) fined $100k by Nasdaq Phlx for supervisory systems that couldn't detect spoofing/layering, reported 2026-09-07. Omar Kathwari, Managing Member, 646-290-7763 (his own line on the X-17A-5)
prompt_template: bmw-nightly-verticals.md
csv: 2026-10-23-njny-hedgefund-st.csv
---

# Hedge Funds + S&T lead list: compliance-bound ops automation for NJ/NY independent broker-dealers

## Scope
- **Industry:** Hedge Funds + Sales & Trading. **Sub-segments:** independent broker-dealers, prop and agency desks, fund services, hedge-fund managers.
- **Geo and size:** NJ/NY only. 10–500 headcount, under the 2026-08-27 override; every other gate check stands.
- **Pitch:** the work FINRA/MSRB books-and-records forces these firms to do by hand: trade surveillance, supervisory review, Rule 606/regulatory reporting.
- **Count:** up to 15 requested, 14 delivered.
- **Date and run:** 2026-10-23, nightly rotation. 5 Sonnet workers (4 parallel slices plus 1 follow-up). The gate was applied in-thread.

## Verification funnel
- **Candidates:** 29 sourced → 14 cleared → 14 shipped.
- **Re-check of every shipped row in-thread:**
  - BrokerCheck API confirmed active status, main office (NY), business phone and active registered-rep count for all 14. The rep counts run 13–206, all inside the band.
  - The corpus dedupe used exact name plus normalized stem against 1,342 companies. All 14 are net-new.
- **Cut, 15:**
  - **Out of footprint, 3:** Theorem Fund Services (Boca Raton/Chicago, now Securitize Fund Services), Conifer Financial Services (San Francisco, SS&C-owned), Tourmaline Partners (Stamford CT).
  - **Footprint call left to Kenneth, 1:** Outset Global Trading. It is a NY-registered BD (CRD 281065), but the group is London-led and its US CFO signs from Chicago. It had a 2026-02-12 NY hiring signal.
  - **Out of size, 1:** Gen II Fund Services (750–1,700 staff).
  - **Out of segment, 1:** Buckman Buckman & Reid (wealth adviser, about 13 staff).
  - **No current DM, 3:**
    - Drexel Hamilton: sources conflict on the CEO, and the X-17A-5 signer is the CFO.
    - AmeriVet Securities: the co-CEOs date from 2021, and the X-17A-5 signer is the CFO.
    - Odeon Capital: the CEO is named in 2016–2023 sources with no current confirmation, and no firm phone was found.
  - **Not a registered BD under that name, 2:** SMB Capital and First New York Securities.
  - **Out of shape, 3:** Qube RT, Balyasny and Graham Capital. These were COO hires from trade press, but each firm is over 500 staff or runs in-house quant/dev.
  - **Duplicates:** none among this run's candidates. Academy, Siebert Williams Shank, Maxim, Network 1 and Brean were pre-screened out before the sweep.
- **Slice yield:**
  - Agency/research BDs: 5 of 10 seeds.
  - Muni/fixed income: 3 of 3 seeds, plus Blaylock Van.
  - Prop desks: 4 of 8.
  - Fund services and hedge-fund advisers: **0 of 7**.
  - Follow-up pass: 2 of 4.
- **The honest read:** 8 of 14 are `name-only (no signal)` or carry signals over 10 months old. This is a dialable list, not a hot one. Only the top 5 have a reason to pick up today.

## Top leads (ranked by fit × signal × reachability)
1. **Avatar Securities, LLC** (New York, NY). Exchange fine on 2026-09-07 for supervisory systems that missed spoofing and layering, which is the exact surveillance gap. fit 4 / signal 5 / reach 4
2. **T3 Trading Group, LLC** (New York, NY). FINRA $175k for five years of unpublished Rule 606 reports plus deficient supervision (Aug 2025), and a second Phlx AWC in Feb 2025. fit 4 / signal 4 / reach 3
3. **Samuel A. Ramirez & Company, Inc.** (New York, NY). Book-running lead on a $2.11B NYC TFA sale on 2026-05-28, and co-senior on an NYC GO sale on 2026-08-05. That is muni deal flow at scale on a 128-rep platform. fit 4 / signal 3 / reach 3
4. **Rosenblatt Securities Inc.** (New York, NY). The COO talked publicly about human traders versus automation in Traders Magazine on 2026-03-17. fit 4 / signal 3 / reach 3
5. **Seaport Global Securities LLC** (New York, NY). Two senior research hires (Aug 2025). Largest firm on the list at 206 reps. fit 3 / signal 3 / reach 3
6. **Roosevelt & Cross, Incorporated** (New York, NY). The CEO converted from interim to permanent (Nov 2024), so he is about a year into the seat. fit 3 / signal 2 / reach 3
7. **Blaylock Van, LLC** (New York, NY). MBE-led joint-bookrunner milestone (2025, month unknown). fit 3 / signal 2 / reach 3
8. **Seven Points Capital, LLC** (New York, NY). Name-only, but the Managing Partner's own line is on the X-17A-5. fit 3 / signal 1 / reach 4
9. **Telsey Advisory Group LLC** (New York, NY). Name-only. fit 4 / signal 1 / reach 3
10. **Sidoti & Company, LLC** (New York, NY). Name-only. fit 3 / signal 1 / reach 3
11. **CJS Securities, Inc.** (White Plains, NY). Name-only, and the smallest firm on the list at 13 reps. fit 3 / signal 1 / reach 3
12. **Gordon, Haskett Capital Corporation** (New York, NY). Name-only. fit 3 / signal 1 / reach 3
13. **Tigress Financial Partners, LLC** (New York, NY). Name-only, and the CEO's tenure is contested by one aggregator. fit 2 / signal 1 / reach 3
14. **Chimera Securities, LLC** (New York, NY). Name-only, and the DM is single-source. fit 3 / signal 1 / reach 2

## Signals worth a same-day touch
- **Avatar Securities.** Nasdaq Phlx fined Avatar $100k and censured it for failing to supervise a trader, finding its supervisory systems were not reasonably designed to detect spoofing and layering ([FX News Group, 2026-09-07](https://fxnewsgroup.com/forex-news/exchanges/nasdaq-phlx-imposes-100k-fine-on-prop-trading-firm-avatar-securities/)). An exchange has just told them their surveillance is inadequate. Reach Omar Kathwari, Managing Member, at **646-290-7763**, his own contact line on the FY2025 X-17A-5. The firm main line is 212-217-2800.
- **T3 Trading Group.** FINRA AWC: $175k for failing to publish Rule 606 order-routing reports from April 2020 to April 2025, plus deficient supervision ([FX News Group, Aug 2025](https://fxnewsgroup.com/forex-news/retail-forex/t3-trading-group-agrees-to-pay-175k-fine-to-settle-with-finra/)). A separate Phlx AWC was dated 2025-02-18 ([Nasdaq](https://nasdaq.com/docs/2025/02/19/DisciplinaryActions_PHLX_T3-Trading-Group_02.18.25.pdf)). Missing a recurring regulatory report for five years is a reporting-automation problem with a dollar figure attached. Reach Garret Marquis, CEO, at 646-346-1700 (main line).
- **Samuel A. Ramirez & Co.** Book-running lead on the NYC TFA $2.11B FTS subordinate sale on 2026-05-28 ([nyc.gov TFA release](https://www.nyc.gov/assets/transitionalfinance/pdf/pr/tfa-pr-05-28-26.pdf); the role comes from the search summary because the PDF 404'd on fetch). Reach **Samuel A. Ramirez Sr.**, President & CEO, at 212-248-0500. Ask for Sr. by name, because Jr. is a Senior Managing Director at the same firm.

## Patterns I noticed
- **Regulatory enforcement is the only hot signal in this lane, and prop BDs carry most of it.** Both leads above signal 3 came from exchange or FINRA disciplinary actions against prop shops. Agency/research BDs and muni dealers produce conference listings and deal tombstones, which are names rather than meetings. Next Friday should **lead with FINRA's monthly disciplinary actions and the Nasdaq/Phlx/NYSE AWC indexes**, filter them to NJ/NY BDs with 10–500 reps, and derive the list from that, instead of starting from a seed list. The 2026-08-27 run said the same thing, and this run confirms it.
- **The SEC X-17A-5 cover page is the direct-dial source for this lane.** All 3 of this run's person-attributed numbers came from the FY2025 annual-audit cover, where the "contact person" is sometimes the principal (Avatar, Seven Points). Covers that list the CFO instead still name the signatory officer, which gives a dated second DM source. Pull it for every BD candidate, by CIK, with `curl -A "$SEC_USER_AGENT"`.
- **The BrokerCheck individual-search count replaces the headcount guess.** `api.brokercheck.finra.org/search/individual?firm=<CRD>` returns the active registered-rep total in one call, so the 10–500 gate clears for a whole batch in seconds (the script is `runtime/bmw-nightly/bc_check.py`). It is a floor on headcount, not payroll, and prop firms inflate it with remote traders (Chimera has 164 reps on 2 branches).
- **The fund-services and hedge-fund-manager slice is dead in footprint at this band.** The independent fund admins and outsourced-trading providers are in FL, CA, CT or London, or have been acquired (Theorem → Securitize, Conifer → SS&C). The NJ/NY funds that make trade-press COO-hire news are all over 500 staff or quant shops. The lane note's claim held: the qualifying shape is the independent BD, not the fund. Unless a Form ADV bulk pull (NJ/NY, Item 5.A 25–500, hedge-fund private funds) produces something, stop spending worker budget on this slice.

## Where I'm uncertain
- **No row has a verified email or a LinkedIn `/in/` URL.** None was seen on a page, so every row hands off to bosch for email and social. Expect dyno to mark most of these unreachable until bosch fills them (lessons les-00003 and les-00007).
- **Single-source decision-makers:** Roosevelt & Cross, Sidoti, CJS, Gordon Haskett and Chimera. Rosenblatt's two sources are both firm-owned pages.
- **Ramirez:**
  - The Sr. identification rests on a 2024 Business Wire release and a 2026 Equilar profile. The firm's own leadership page 403'd, and Crunchbase calls Jr. CEO of the parent.
  - The TFA signal was read from a search summary, not the fetched PDF.
- **Tigress:** one ZoomInfo profile ends Cynthia DiBartolo's tenure in 2025. The 12-31-2025 X-17A-5 still has her signing as CEO, so confirm on the call.
- **Avatar:** the settlement date is unknown. The 2026-09-07 date is the article date.
- **Blaylock Van:** the "strategic partner" tie to Seaport may be ownership. Confirm before pitching both firms.
- **Gordon Haskett:** the firm site shows 212-883-0600, while BrokerCheck shows 914-329-0370. Both are firm lines.
- **Event signals don't count as buying signals:** Telsey (a Barron's appearance), Sidoti (its events affiliate's conference) and CJS (its recurring conferences) appear in notes only and are scored as name-only.

## Sources

Accessed 2026-10-23. Tiers: **primary** (regulator registry or filing, firm's own site), **trade** (industry press), **scraped** (third-party aggregator).

### Primary directories and registries
1. FINRA BrokerCheck firm and individual search API: `api.brokercheck.finra.org/search/firm` and `/search/individual?firm=<CRD>`. Re-checked in-thread for all 14 CRDs: 18377, 148234, 102860, 44823, 7976, 6963, 6964, 116270, 144211, 147763, 154431, 147566, 145317, 154717.
2. SEC EDGAR X-17A-5 FY2025 annual-audit covers:
   - Avatar: https://www.sec.gov/Archives/edgar/data/1438956/000143895626000002/primary_doc.xml
   - Seven Points: https://www.sec.gov/Archives/edgar/data/1399880/000139988026000002/primary_doc.xml
   - T3: https://www.sec.gov/Archives/edgar/data/1495485/000149548526000002/primary_doc.xml
   - Chimera: https://www.sec.gov/Archives/edgar/data/1437487/000143748726000003/primary_doc.xml
   - Blaylock Van: https://www.sec.gov/Archives/edgar/data/1413391/000141339126000003/primary_doc.xml
   - Tigress: https://www.sec.gov/Archives/edgar/data/1497950/000149795026000001/primary_doc.xml
   - Ramirez: https://www.sec.gov/Archives/edgar/data/81909/000008190925000009/primary_doc.xml
3. Nasdaq PHLX disciplinary action against T3 Trading, 2025-02-18: https://nasdaq.com/docs/2025/02/19/DisciplinaryActions_PHLX_T3-Trading-Group_02.18.25.pdf
4. NYC TFA release, 2026-05-28: https://www.nyc.gov/assets/transitionalfinance/pdf/pr/tfa-pr-05-28-26.pdf

### Practice / org leadership pages (primary)
1. Rosenblatt: rblt.com/about, plus rblt.com/news/rosenblatts-edge-human-traders-meet-advanced-algorithms
2. Telsey: telseygroup.com/contact
3. Sidoti: sidoti.com/about
4. CJS: cjssecurities.com
5. Gordon Haskett: gordonhaskett.com/team/
6. Roosevelt & Cross: https://www.roosevelt-cross.com/roosevelt-cross-gets-new-leadership-team/
7. Seaport Global: https://seaportglobal.com/our-team, plus the research-hire release (2025-08-05) and the Blaylock Van impact-report release
8. Blaylock Van: blaylockvan.com/about-us/ (search snippet)
9. Tigress: tigressfp.com team page (search snippet)
10. T3 Trading: t3trading.com
11. Ramirez Asset Management: https://www.ramirezam.com/OurFirm (identifies Jr.'s seat)

### Trade press / industry confirmations
1. FX News Group, Avatar Phlx fine: https://fxnewsgroup.com/forex-news/exchanges/nasdaq-phlx-imposes-100k-fine-on-prop-trading-firm-avatar-securities/
2. FX News Group, T3 FINRA settlement: https://fxnewsgroup.com/forex-news/retail-forex/t3-trading-group-agrees-to-pay-175k-fine-to-settle-with-finra/
3. Business Wire, Ramirez TFA (2024-07-30): https://www.businesswire.com/news/home/20240730528900/en/
4. Business Wire, Ramirez 2026-03-31: https://www.businesswire.com/news/home/20260331550777/en
5. Chat With Traders, episode 184 (Mangieri): https://chatwithtraders.com/episode/184-mike-mangieri-behind-the-scenes-of-an-equities-day-trading-firm
6. Scenic Hudson board bio (Kathwari): https://scenichudson.org/about-us/board-of-directors/omar-kathwari/

### Job-board signal sources (scraped)
1. BuiltIn NYC (T3 ~296), Levels.fyi (Seven Points ~60), ZoomInfo (T3 CEO, and Tigress tenure), Equilar (Ramirez Sr., 2026-02-03). These are headcount and DM corroboration only, never the primary source.

### Email pattern verification (scraped)
1. None. No email was seen for any DM, and none was pattern-guessed.

### LinkedIn (scraped, profile-level)
1. None. No DM `/in/` URL was seen on a real page, and none was constructed.

### Notes on data hygiene
- ramirezco.com returned a CloudFront 403. The BrokerCheck firm detail endpoint 403s. The Sidoti BusinessWire page 403'd, and the TFA PDF 404'd on direct fetch.
- With the query param `query=*`, BrokerCheck's individual search returns 0. Pass only `firm=<CRD>`.
- Phone conflicts are resolved in the CSV notes: Gordon Haskett (site vs BrokerCheck), Chimera (BrokerCheck main line vs X-17A-5 contact), Blaylock Van (BrokerCheck main line vs X-17A-5 contact).
- Name collisions are flagged in notes: Ramirez Sr./Jr., Seven Points Mangieri/Katz, and T3 Marquis/Hendelman (the SEC filing wins).
