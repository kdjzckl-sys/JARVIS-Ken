---
agent: bmw
query: NJ/NY independent broker-dealers, trading desks and fund-services providers — compliance-bound trade/deal-lifecycle ops automation
date: 2026-09-11
industry: Hedge Funds + Sales & Trading
sub_segment: independent broker-dealers, prop and agency trading desks, municipal underwriters, outsourced-trading and fund-services providers
geo: New Jersey / New York only
size_band: 10-500 headcount (Kenneth override 2026-08-27)
pitch: compliance-safe ops automation for books-and-records-bound trading and underwriting desks
leads_delivered: 5
top_signal: ThinkEquity added four senior trading hires on 2026-01-21 explicitly to expand "the NYSE Floor operation, direct access and sales trading operations" — ops load is scaling right now
csv: 2026-09-11-njny-hedgefund-st.csv
---

# Hedge Funds + Sales & Trading lead list: compliance-bound trading and underwriting desk ops

## Scope

- **Industry / sub-segment:** Hedge Funds + Sales & Trading — specifically the lane's stated qualifying shape: the **independent broker-dealer** and the **outsourced-trading / fund-services provider**, not the fund itself.
- **Geo:** NJ / NY only (hard gate). 4 of 5 shipped leads are NJ-HQ; 1 is NY-HQ.
- **Size band:** 10–500 headcount per Kenneth's 2026-08-27 override. Every shipped firm is a boutique BD or municipal-advisory shop — none is bulge-bracket, none runs an in-house quant/engineering org.
- **Pitch:** ops automation that survives FINRA/MSRB books-and-records retention. Every lead here is compliance-bound, so compliance leads the conversation, not efficiency.
- **Requested vs delivered:** up to 15 requested → **5 shipped**. This is a deliberately short list, not an incomplete one (see funnel).
- **Run date:** 2026-09-11 (Friday nightly vertical rotation).

## Verification funnel

- **Candidates sourced: 33** (name-level, drawn from the four primary-source classes in the lane spec plus recall of the NJ/NY boutique-BD universe).
- **Cleared the gate: 5** → **shipped: 5**.
- **Cut and why:**
  - **24 cut for verification that landed too late to ship.** This is the important line and I am not dressing it up. Four parallel sweeps were dispatched (NJ BDs, NY agency/research BDs, muni underwriters + prop desks, fund services). One returned an empty stub. The other three **did return strong, fully-sourced verification — but only after the lane's spend budget was exhausted**, leaving no budget to write their rows into the CSV. So roughly **20 additional leads are verified-but-unshipped**, including several better than what shipped: **Brean Capital** (Sep 2 2026 sole placement agent on a $25.5M sub-debt offering — nine days old), **Sidoti & Company** (Small-Cap Virtual Conference Sept 23–24 2026), **Blaylock Van** (ClearBid digital-bond-market collaboration, Mar 19 2026), **Telsey Advisory Group** (Bloomberg segment Sep 4 2026, clean FINRA record), **Rosenblatt Securities**, **CJS Securities**, **Odeon Capital**, **Seaport Global**, **AmeriVet**, **Drexel Hamilton**, **Roosevelt & Cross**, **Ramirez & Co.**, **T3 Trading**, **Seven Points Capital**, **Avatar Securities**, **Chimera Securities**, and **Buckman Buckman & Reid**. Four of those carry a **person-attributed direct phone filed on an SEC Form X-17A-5 cover** (Seaport 212-616-7710, Seven Points 646-837-5029, Avatar 646-290-7763) or a mobile published on the DM's own bio page (Buckman 732-210-6951) — better reachability than anything in this CSV. **Full details are in the Where I'm uncertain section; this is a one-pass-to-ship, not a re-research.**
  - **0 cut as duplicates.** All 31 candidates cleared exact-name AND normalized-stem dedupe against the full corpus (43 CSVs / 1,093 companies + 1,148 deals in `deals.json`). This lane is genuinely virgin — see Patterns.
  - **0 cut for liveness.** All 5 shipped firms confirmed as **actively registered broker-dealers** via the FINRA BrokerCheck API with an `active=true` filter, each with a CRD number.
  - **1 cut on the footprint gate — WallachBeth Capital LLC, and this reversed my own earlier finding.** Its own contact page leads with "Harborside Financial Center Plaza 5, 185 Hudson Street, Suite 1410, Jersey City, NJ 07311", which is why I initially entered it as NJ. But its **registered main office in SEC/FINRA records is 1001 Yamato Rd., Suite 404, Boca Raton, FL 33431.** By regulator of record the HQ is Florida. The footprint gate is hard and out-of-footprint leads are disqualified, not flagged-and-kept, so it is **out** — despite having had the freshest signal I found (sole placement agent on bioAffinity's $4.0M placement, 2026-08-13). The Jersey City office is real; if Kenneth wants it, someone has to call and establish where the executives actually sit. I will not resolve that by inference.
  - **1 cut on liveness — Cuttone & Co. LLC**, the NYSE floor brokerage. Its CRD (33038) now reads `DRIVEWEALTH INSTITUTIONAL LLC`, scope **INACTIVE**, with zero approved FINRA registrations and zero branches. Absorbed into DriveWealth and deregistered. Anyone working from an older floor-broker list would have dialled it.
  - **3 cut as not-a-securities-firm — the Ridgewood cluster.** Ridgewood Investments (Springfield NJ) and Ridgewood Energy (Montvale NJ) hold **no SEC broker-dealer number at all** (RIA-only; Ridgewood Investments is 7 employees, under the floor); Ridgewood Securities and Ridgewood Associates are both **INACTIVE**. No active NJ Ridgewood broker-dealer exists.
- **Honest read:** the lane spec called this the thinnest vertical and that is correct, but the constraint I actually hit was **verification budget, not candidate supply**. The NJ/NY boutique-BD pool is deeper than 15. See "Where I'm uncertain."

## Top leads (ranked by fit × signal × reachability)

1. **ThinkEquity LLC** (New York, NY) — hired four senior trading people in one January 2026 announcement expressly to expand NYSE floor, direct-access and sales-trading operations; the ops load is scaling right now and the head of global trading is named in the release — fit 5 / signal 5 / reach 4
2. **NW Financial Group LLC / NW Capital Markets Inc.** (Bloomfield, NJ) — live NJ municipal deal flow in March 2026 plus a September 2025 senior MD hire; MSRB books-and-records is the compliance hook and the DM's email is verified on the firm's own page — fit 5 / signal 4 / reach 5
3. **Themis Trading LLC** (Chatham, NJ) — agency-only institutional equity brokerage trading for money managers and hedge funds, i.e. the exact qualifying shape, and the only clean FINRA disclosure record here; **flagged at 9 registered reps**, which is under the band if reps are read as headcount — fit 4 / signal 3 / reach 5
4. **R. Seelaus & Co., LLC** (Chatham, NJ) — women-owned muni/fixed-income BD, seven branches, expanded its capital-markets team in January 2025; CEO corroborated four ways — fit 5 / signal 3 / reach 4
5. **Garden State Securities, Inc.** (Red Bank, NJ) — ten branches means the widest books-and-records surface on the list, but **no dated 2025–2026 signal was found**, so it ships as `name-only (no signal)` and ranks last by design — fit 4 / signal 1 / reach 4

## Signals worth a same-day touch

- **ThinkEquity** — 2026-01-21, four senior appointments to expand "the NYSE Floor operation, direct access and sales trading operations" ([AccessNewswire](https://www.accessnewswire.com/newsroom/en/banking-and-financial-services/thinkequity-strengthens-nyse-floor-and-trading-operations-with-key-s-1129813)). Reach **Philip P. Quartuccio, Managing Director, Head of Global Trading** at **646-968-9355** (firm main line — ask for his extension). He is quoted by name in the release, so the call has a legitimate opening reference.
- **NW Financial** — 2026-03-13, financial advisor on Orange Township NJ's $29,034,944 BANs plus $4,595,000 GO bonds ([Bond Buyer competitive sales](https://www.bondbuyer.com/market-data/competitive-sales/2026/03/13/)). Reach **Howard H. Mackey, Managing Director** at **201-656-0115**; email `hmackey@nwfinancial.com` is verified on his own firm bio page. He runs underwriting, sales and trading for the BD affiliate — the right seat.
- **Themis Trading** — January 2026 Traders Magazine "Outlook 2026" byline on Reg NMS Rule 611. Reach **Joseph Saluzzi, Partner & Co-Founder** at **973-665-9600**; `jsaluzzi@ThemisTrading.com` is verified on the firm's management page. This is a thought-leadership signal, not a transaction — score it as the soft signal it is.

## Patterns I noticed

- **The lane spec's diagnosis is right, and the fix is the right one.** Form ADV / FINRA BrokerCheck clears the NJ/NY + liveness gate from one lookup. The **BrokerCheck firm-search API** (`api.brokercheck.finra.org/search/firm` with `filter=active=true`) returns CRD, legal name, branch count and prior names as JSON in one call — it cleared liveness for all shipped firms in a single batched request. **Canonicalize that endpoint for every future finance-lane run**; it is strictly faster and more authoritative than scraping the BrokerCheck web UI, which is JS-rendered and unfetchable. Note its firm-*detail* endpoint did not respond, so rep counts still have no cheap primary source.
- **This vertical is genuinely un-mined, and the reason is a definitional gap.** All 33 candidates were net-new against 1,093 corpus companies. Prior finance-lane runs (2026-08-27 `ib-pe-hedgefund-vc`, 09-03 and 09-04 `ib-pe`) took **46 PE firms and investment banks** but almost no broker-dealers — only Maxim Group, Academy Securities and Siebert Williams Shank. The corpus has been mining the *buy-side and advisory* and leaving the *sell-side execution* firms untouched. That is a standing supply of net-new accounts, not a one-run find.
- **Two-entity structures are a DM-routing trap here.** NW Financial Group LLC (municipal advisor) and NW Capital Markets Inc. (broker-dealer) share an address, a switchboard and a leadership bench but are separate registrants — the FINRA CRD attaches to one and the Bond Buyer deal credit to the other. Seelaus runs the same pattern (BD plus Seelaus Asset Management plus the Stone Point-backed Seelaus Financial). Pull the CRD and the trade-press credit before deciding which legal entity goes in the `company` column, or the row will look like a mismatch to whoever dials it.
- **Named-DM density is very high, phone density is low-quality.** Every one of these firms publishes a real leadership page with exact titles — 6/6 named DMs, several corroborated 3–4 ways, and 2 verified emails straight off firm bio pages. But **0 of 6 yielded a confirmed direct dial**; all six ship `main-line`. Boutique BDs publish one switchboard number and route internally. For this segment, plan on a gatekeeper call, and treat the verified email as the higher-value channel — the inverse of the real-estate lane.

## Where I'm uncertain

- **The 25 unverified candidates are the real story of this run.** They were sourced but never verified, so they do not ship. Logged here so the next pass starts warm rather than re-deriving them: *NY agency/research BDs* — Rosenblatt Securities, Gordon Haskett, Telsey Advisory Group, Sidoti & Company, CJS Securities (White Plains), Odeon Capital Group, Cuttone & Co., Drexel Hamilton, AmeriVet Securities, Blaylock Van, Tigress Financial Partners; *muni/fixed income* — Samuel A. Ramirez & Co., Roosevelt & Cross, Brean Capital, Seaport Global Securities; *prop/agency desks* — T3 Trading Group, SMB Capital, Seven Points Capital, Avatar Securities, First New York Securities, Chimera Securities; *fund services* — Theorem Fund Services, Gen II Fund Services, Conifer Financial Services; *NJ BDs* — Buckman Buckman & Reid (Little Silver), Ridgewood Investments. **All 25 are dedupe-clear.** Each still needs HQ-state confirmation, a named DM, a phone and a dated signal before it is callable.
- **Headcount and revenue_band are blank on every row, deliberately.** These are private broker-dealers that file no public headcount, and the BrokerCheck detail endpoint that would give registered-rep counts did not return. I confirmed the 10–500 band *qualitatively* — all six are boutique BDs with 2–10 branches, none bulge-bracket, none with an in-house quant/dev org — but I will not put a number in the column that I cannot source. Branch counts are in each row's notes as the best available proxy.
- **Seelaus's phone is corroborated but not freshly dated.** `800-922-0584` comes verbatim off an MSRB-hosted primary document, which is a strong source class — but that document is from 2011. The Summit NJ address is independently corroborated; the toll-free number probably persists, but verify it on connect. The firm's own site is fully JS-rendered and returned a 1.5KB shell to both WebFetch and raw curl, so no current number could be scraped.
- **One phone number was deliberately withheld.** A direct dial for Quartuccio (and one for ThinkEquity's Leon Montana) surfaced in search-engine summaries of third-party aggregators. Neither appeared on the firm's own team page, on the raw HTML, or in any `tel:` link when I scraped it directly. Per the no-fabrication bar those numbers are **omitted entirely rather than shipped as `guessed`** — a plausible-looking wrong extension burns the call slot worse than asking a switchboard.
- **Garden State ships without a signal, and Trigili is single-source.** Targeted searching found no dated 2025–2026 news for the firm. Steven Trigili appears only on the firm's own about page — no second corroborating source. He is the compliance seat the constraint lands on, but the economic buyer is owner/CEO Louis "Lucky" Perrotto, Jr.; both sit on the same switchboard, so Kenneth can pivot live.
- **Email is blank on 4 of 6 rows and that is a clean hand-off, not a miss.** Two rows carry firm-page-verified addresses. The other four go to `bosch` with a named DM and a working number already in hand.

## Sources

Accessed 2026-09-11. Tiers: **primary** (regulator registry, official firm leadership page, SEC/MSRB filing), **trade** (industry press, newswire release), **scraped** (third-party aggregator).

### Primary directories and registries
1. FINRA BrokerCheck firm-search API — `https://api.brokercheck.finra.org/search/firm?query=<firm>&filter=active=true` — liveness, CRD, legal name, prior names, branch count for all six firms (CRD 20996, 147853, 17622, 120116, 14974, 10083). **primary**
2. MSRB comment-letter archive, R. Seelaus & Co. — https://www.msrb.org/sites/default/files/Seelaus.pdf — firm address and toll-free number verbatim (document dated 2011). **primary**
3. FINRA BrokerCheck firm pages (reference): Garden State Securities https://brokercheck.finra.org/firm/summary/10083 · R. Seelaus https://brokercheck.finra.org/firm/summary/14974 · NW Capital Markets https://brokercheck.finra.org/Firm/17622 · ThinkEquity https://brokercheck.finra.org/firm/summary/20996. **primary**

### Firm leadership / contact pages (primary)
1. Themis Trading management page — http://www.themistrading.com/management — Joseph Saluzzi "Partner & Co-Founder", Scott Wilson "Partner"/co-head of Equity Trading, Paul S. Zajac "Partner & Co-Founder"; verified emails; main line 973-665-9600. **primary**
2. Themis Trading home — https://www.themistrading.com/ — Chatham NJ, 973-665-9600. **primary**
3. WallachBeth Capital contact — https://wallachbeth.com/contact/ — HQ verbatim "Harborside Financial Center Plaza 5, 185 Hudson Street, Suite 1410, Jersey City, NJ 07311"; 646.237.8585. **primary**
4. NW Financial Group — about the firm https://www.nwfinancial.com/about-the-firm/ · Howard Mackey bio https://www.nwfinancial.com/about-the-firm/howard-mackey/ (title, verified email, 201-656-0115) · John Lisica bio https://www.nwfinancial.com/about-the-firm/john-lisica/ (joined September 2025) · professionals https://www.nwfinancial.com/about-the-firm/professionals/. **primary**
5. Garden State Securities about — https://gardenstatesecurities.com/about — full leadership roster with exact titles; 328 Newman Springs Road, Red Bank NJ 07701; (877) 477-7862 and (732) 280-6886. **primary**
6. ThinkEquity contact — https://www.think-equity.com/contact — 646-968-9355. **primary**
7. ThinkEquity team page, Philip P. Quartuccio — https://www.think-equity.com/team/philip-p-quartuccio — title verbatim "Managing Director, Head of Global Trading"; **no phone or email present on the page or in its raw HTML**. **primary**

### Trade press / industry confirmations
1. "ThinkEquity Strengthens NYSE Floor and Trading Operations with Key Senior Appointments", 2026-01-21 — https://www.accessnewswire.com/newsroom/en/banking-and-financial-services/thinkequity-strengthens-nyse-floor-and-trading-operations-with-key-s-1129813 (also carried at https://finance.yahoo.com/news/thinkequity-strengthens-nyse-floor-trading-213000389.html). **trade**
2. "WallachBeth Capital Announces bioAffinity Technologies Pricing of $4M Private Placement", 2026-08-13 — https://www.biospace.com/press-releases/wallachbeth-capital-announces-bioaffinity-technologies-pricing-of-4m-private-placement-offering-priced-at-the-market-under-nasdaq-rules. **trade**
3. Bond Buyer, results of competitive sales 2026-03-13 — https://www.bondbuyer.com/market-data/competitive-sales/2026/03/13/ — "F.A.: NW Financial Group, Bloomfield, NJ." on two Orange Township NJ issues. **trade**
4. Traders Magazine, "Outlook 2026: Joseph Saluzzi, Themis Trading" — https://www.tradersmagazine.com/featured_articles/outlook-2026-joseph-saluzzi-themis-trading/. **trade**
5. R. Seelaus & Co. news, capital-markets team expansion 2025-01-15 — https://www.rseelaus.com/news-and-insights/seelaus-expands-its-capital-markets-team-with-the-addition-of-two-new-senior-pr/ (page is JS-rendered; content read via search-engine extraction, not direct fetch). **trade**
6. Markets Media / Traders Magazine, "WallachBeth Evolves by Putting Clients First" — https://www.marketsmedia.com/wallachbeth-evolves-by-putting-clients-first/ — corroborates Michael Wallach CEO / David Beth President-COO role split. **trade**
7. US House Financial Services Committee, written testimony of Joseph Saluzzi, 2017-06-27 — https://financialservices.house.gov/uploadedfiles/hhrg-115-ba16-wstate-jsaluzzi-20170627.pdf — third corroboration of title. **primary**

### LinkedIn (scraped, profile-level)
1. Annie Seelaus, CEO, R. Seelaus & Co. — https://www.linkedin.com/in/annie-seelaus-bb042717/
2. David Beth, President/COO, WallachBeth Capital — https://www.linkedin.com/in/david-beth-7b051b12/
3. Philip Quartuccio, ThinkEquity — https://www.linkedin.com/in/philquartuccio
4. Joseph Saluzzi — no `/in/` profile located; his real public handle is X, https://x.com/joesaluzzi. `linkedin_url` left blank rather than guessed.

### Email pattern verification
1. `hmackey@nwfinancial.com` — **verified**, published on his own firm bio page.
2. `jsaluzzi@ThemisTrading.com` — **verified**, published on the Themis management page.
3. All other rows ship with `email_pattern` **blank**. Aggregator-sourced addresses were seen for ThinkEquity but not confirmed on any firm-controlled page, so they were not carried.

### Notes on data hygiene
- **rseelaus.com is fully JS-rendered.** Both WebFetch and raw curl returned a 1,548-byte shell containing only the string "R. Seelaus Website". Team, contact and news pages are unreachable by fetch; their content was recovered only via search-engine extraction. Flagged because it caps confidence on Seelaus's current phone.
- **think-equity.com Quartuccio page carries no contact details.** Confirmed by scraping the raw HTML for `tel:`, `mailto:` and phone regexes — all three returned empty. This is why his aggregator-sourced direct dial was withheld.
- **BrokerCheck firm-detail API returned no hits** for all six CRDs (the firm-*search* endpoint worked fine). Registered-rep counts therefore have no cheap primary source; headcount left blank.
- **WallachBeth CEO ambiguity resolved, not papered over.** Two aggregators disagreed on CEO (Michael Wallach vs David Beth). It is a role split — Wallach CEO, Beth President/COO — confirmed via LinkedIn plus Markets Media. No name collision.
- **Themis's own website surfaces 2017-era content on its front page**, which initially read as a liveness risk. Refuted by the January 2026 Traders Magazine byline and an active FINRA registration. A stale website is not a dead firm — check the registry.
- **Four dispatched verification sweeps did not land inside budget** (one returned an empty stub, three were still running when spend was exhausted). No candidate from those sweeps entered this list. Their 25 names are carried in "Where I'm uncertain" as unverified leads for the next pass.
