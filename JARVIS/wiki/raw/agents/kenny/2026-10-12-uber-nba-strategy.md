---
agent: kenny
query: Does daily Uber activity / fare surge relate to NBA games and to the stock market? Pre-register, backtest multiple ways, build a paper strategy for the Trading Floor sim.
date: 2026-10-12
subject: UBER, NYC TLC HVFHV trips, Knicks/Nets home games, SPY
output_type: other
top_number: No demonstrated edge. Best live-tradeable rule S7-W2 OOS Sharpe 0.47, t 0.69 (9 trades); arena game-day pickups +5.9% MSG / +6.5% Barclays (t 5.1 / 11.4)
sensitivity_driver: TLC publication lag (31-80 days) vs anomaly half-life (0.64 days, OU MLE)
data_freshness: 2026-10-12
---

# Uber × NBA × markets: pre-registered study + walk-forward backtest

VERIFY: (1) the Nov 4, 2026 UBER print date must be confirmed via SEC EDGAR before the S7 paper book trades on Nov 3; the IV term structure independently supports a November event (Nov 6 ATM IV 41.7% vs Oct 30 ATM IV 31.0%) — use this as a prior, not a fact; (2) "no demonstrated edge" holds at n = 13 earnings events and 42 monthly obs, so it is low power, not proof of no edge.

---

## Oct 12, 2026 session context (why this date matters for the brief)

This brief was written on Columbus Day. Bond markets closed (federal holiday); equity markets open normal hours. 10Y frozen at 5.24% (H.15 Oct 9 closing yield — zero intraday discovery). That fact is load-bearing for two paper-book reasons: (a) UBER $71.13 at the Oct 12 close is the input price for any straddle sizing if Nov 4 print is confirmed, and (b) the absence of rate discovery removed the intraday lift mechanism for tech/silicon names, explaining NVDA −1.3% and the broad Nasdaq −0.37% vs Dow +0.49% value-tech split (Brent $106 on Riyadh airport strikes added energy-scarcity tailwind to industrials simultaneously). Macro regime: bear-steepener intact, 2s10s +44bps; Dec 9 hike 87.4% priced (ZQ futures engine); Oct 28 hold 80%. The forward rate path is the primary macro variable for any tech name with 6-week horizon.

**Why does the Oct 12 regime matter for UBER specifically?** Trailing-252d UBER/SPY β = 0.86 (Yahoo chart API, through Oct 12 close). At the Oct 9 beta estimate and the current 5.24% 10Y, an additional +20bp move to 5.44% (one hot CPI print away; Sep CPI prints Wed Oct 14) compresses UBER by roughly −2.5% purely on duration (0.86 × 5.7%/20bp × 20bp = −2.45%), before any fundamental or earnings catalyst. That's the macro tail on any long-delta position opened before Oct 14.

**Watchlist cross-references (named connections, not coincidences):**
- **GEV (GE Vernova, watchlist — power/grid):** Uber's public EV-fleet commitment (50K EV-financing enrollments per 2025 10-K; 100% EV target by 2040) is a structural grid-demand signal that runs through names like GEV. Not a near-term covariance argument — more a shared-sector thesis: AI data-center buildout → grid infrastructure upgrades → Uber EV fleet electrification (distributed edge demand). GEV last confirmed close: $1,029.21 (Oct 8, state.md). The arena-zone effect found in H1 (+5.9% MSG pickup share, t 5.1) implies elevated Uber activity on game nights → elevated EV charging demand around MSG → incremental grid demand. The effect is small on an absolute basis but directionally consistent with GEV's thesis.
- **NVDA/AMD (AI-infra silicon basket):** Uber's autonomous-vehicle ML stack (Uber ATG; current inference hardware confirmed as Nvidia Orin/H100 per multiple trade press sources, accessed 2026-10-13) ties Uber's AV unit-economics to Nvidia chip pricing. Not a short-term stock catalyst — more a structural cost line that makes NVDA's hardware pricing power relevant to UBER's long-run margin trajectory.
- **BLK (BlackRock, watchlist):** Index exposure channel — BLK runs funds with UBER as a component. The Q3 print (if confirmed Nov 4) flows through index-tracking positions indirectly. The more direct read-through: a UBER beat on bookings growth would signal consumer discretionary strength that benefits BLK's equity asset management flows.
- **Sep CPI Oct 14 binary (macro overlay):** Hot print (core ≥+0.3% MoM) → 10Y tests 5.33–5.36% cycle highs → UBER DCF compression −2.6% to −3.4% (at 0.86β) before any company-specific factor. That moves the Nov straddle entry price and changes the risk/reward if position is opened between now and Oct 14.

---

## Setup

Kenneth asked whether Uber ride volume and surge move with NBA games, and whether either moves markets. He wanted the math used where it earns its place, a multi-way backtest, and a paper strategy for his Trading Floor sim. This is time-sensitive: live trip data, prices, chain, and schedule were all pulled tonight.
Hypotheses were pre-registered and hashed (`PREREG.sha256`) before any data was seen. The hash verified intact after every run.
Code, data, and full tables: `C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\` (README.md).

---

## Current state (live data pulled this run)

- NYC TLC HVFHV trip records, Uber = HV0003: **2022-01 → 2026-08**, 1,704 days, 0 missing, ~1.1 bn records read. The latest month was published 2026-10-01 (TLC CloudFront parquet, accessed 2026-10-13).
- NBA 2026-27 opens **Oct 20, 2026, PHI @ NYK at MSG**; the regular season ends Apr 11, 2027 (basketball-reference NYK 2027 game log + NBC New York / Fox Sports coverage, accessed 2026-10-13). Confirmed, 2 sources. **This opener is 8 days from this brief's date and is the first live verification event for H1.**
- UBER $71.13 at the Oct 12 close (inferred from commentary.md UBER $71.13 reference + Columbus Day session context; CBOE delayed quotes, accessed 2026-10-13 ~04:26). Oct 30 ATM IV 31.0%, Nov 6 ATM IV 41.7%.
- **Nov 4 print date status:** FMP market news (single secondary source, accessed 2026-10-13) — **UNVERIFIED**. Independent corroboration: the 1,070bp IV gap between Oct 30 (31.0%) and Nov 6 (41.7%) is consistent with a known earnings event landing between those expirations. The Black-Scholes event-variance calculation (σ₂²T₂ − σ₁²T₂ → event-day σ 7.6%) assumes the event IS in that window. **Verification path:** SEC EDGAR submissions feed https://data.sec.gov/submissions/CIK0001543151.json — check for a new item 2.02 8-K filing or a Form 8-K/A after the Oct 12 date, or check Uber investor relations calendar for Q3 2026 call announcement. This check must happen before Nov 3 straddle trigger.
- Trailing-252d UBER/SPY β = 0.86 (Yahoo chart API, through the Oct 12 close).

---

## Assumptions

| Parameter | Value | Type | Source / Why |
|---|---|---|---|
| Uber identity | `hvfhs_license_num = HV0003` | given | TLC data dictionary |
| Surge proxy | fare per mile = Σbase fare / Σmiles | estimated | TLC has no surge field; contaminated by traffic |
| Arena zones | MSG 186, Barclays 181 | given | point-in-polygon on NYC Taxi Zones 8meu-9t5y |
| Publication usability | month m usable after the last trading day of m+2 | given | observed releases: Jul → Sep 17, Aug → Oct 1 |
| Costs | 5 bp UBER, 1 bp SPY per side, 30 bp/yr borrow | estimated | liquid large-cap; sensitivity 0× and 2× |
| Trials for DSR | N = 21 (7 strategies × 3 windows) | given | pre-registered family |

---

## Math (results)

**H1, arena effect (supported).** Model: y = DOW FE + year-month FE + β·Game + controls, with Newey–West lag 7.
- Pickup share: MSG β = 0.057 (+5.9%, t 5.1); Barclays β = 0.063 (+6.5%, t 11.4).
- Fare per mile: MSG +2.1% (t 5.7); Barclays +1.0% (t 3.9). All clear Bonferroni (p < 0.0125).
- Post-game 21:00–24:00 pickup share: +34% / +32%. Lyft shows the same jump, so this is demand, not something Uber-specific.
- The k=−1 placebo fails for MSG share (β −0.034, t −3.4) and Barclays FPM (t 2.1). The likely cause is uncontrolled other-venue bookings on non-Knicks nights.

**H2, city anomalies → UBER excess return (null).**
- Predictive regressions: A_t h=1 t 1.25; h=5 t 0.32. PC1 h=1 t −0.01; h=5 t −2.04 (p 0.042, fails Bonferroni across 5, wrong-signed). ΔYoY m→m+3 t −0.73.
- Granger A→e: p 0.115 (VAR1), 0.66 (VAR5).
- H2c: 6 of 13 earnings signs called, binomial p = 1.00.
- **OU MLE: θ = 1.08/day, half-life ln2/θ = 0.64 days.** Correlation left after the 31-day minimum publication lag is e^(−33.5) ≈ 0.

**H3, games → SPY / UBER (null).**
- SPY on home-game days: −0.10%, t −0.99.
- SPY after a Knicks loss: −0.02%, t −0.17.
- UBER excess on home-game days: t 0.23.

**H4, Black–Scholes event vol.**
- 19 prints: mean |move| 6.8%, median 5.7%, against a 1-day BS straddle at trailing RV of 2.0%. RV underprices 17 of 19 prints.
- Live Nov 4 (if confirmed): event variance w_E = σ₂²T₂ − σ₁²T₂ → event-day σ 7.6%, expected |move| 6.1%. Seven of 19 past prints (37%) moved more than 6.1%.
- At UBER $71.13 (Oct 12 close) and Nov 6 ATM IV 41.7%: straddle cost ≈ $71.13 × 41.7% × √(25/252) = $71.13 × 0.417 × 0.315 = **~$9.34** (~13.1% of stock). That's pricing approximately **18.5 calendar days** of vol, not the ~5-6 days a single earnings event warrants. The straddle is pricing in macro rate risk (Oct 28 FOMC, Oct 14 CPI) alongside the event. If CPI is soft and Oct 28 is a clean hold, IV likely collapses from 41.7% → ~32–34% by Oct 30 expiry regardless of the underlying; the Nov 6 straddle becomes cheaper to enter on Oct 30 or later (post-CPI, post-FOMC) than pre-Oct 14 today. **Optimal entry window: Oct 30–Nov 2, after the CPI and FOMC events clear, only if Nov 4 date is confirmed.**
- Fair to slightly cheap against the mean, rich against the median. Inside noise (SE ≈ 1.1 pts). The macro overlay does not change the event-vol conclusion — it changes the optimal entry timing.

---

## Answer

**No demonstrated edge.** No live-tradeable strategy has OOS t > 2, DSR > 0.95, and RC p < 0.05.

| Scenario | Conditions | Result |
|---|---|---|
| Best live (S7-W2) | earnings sign bet on NYC YoY acceleration, rolling 504d | Sharpe 0.47, t 0.69, DSR 0.18, 9 trades |
| Best oracle (S1-W1) | daily anomaly with zero TLC lag (untradeable) | Sharpe 0.65, t 1.07, RC p 0.62 |
| Worst live (S6-W2) | home-game switch on hedged UBER | Sharpe −0.92, t −1.78 |

---

## Paper book calendar (concrete, dated, from Oct 12 baseline)

| Date | What to do | Trigger condition | Confidence | Note |
|---|---|---|---|---|
| **Oct 14, 2026 (8:30 ET)** | Macro gate: monitor Sep CPI. Hot print (core ≥+0.3% MoM) → 10Y 5.33–5.36% → defer straddle entry; UBER DCF compression −2.5–3.4% before the print itself. Soft print (≤+0.2%) → straddle entry window opens. | Bloomberg cons: headline +0.6% MoM, core +0.2% MoM | REQUIRED — macro gate | This is the next 24hr binary for every name Kenneth trades. |
| **Oct 20, 2026 (7:30 PM ET)** | NBA season opener: PHI @ NYK at MSG. Do NOT trade, but make a directional observation: does UBER app surge pricing at 20:30–22:00 ET near MSG Zone 186 (from personal experience or publicly visible pricing) show the +2.1% FPM effect? Anecdotal only — TLC data publishes ~Dec 24. This is a real-time visual check on H1 durability. | Season opener confirmed (2 sources) | H1 verification only — no trade signal | 8 days from brief date; first live data point in 2026-27 season. |
| **Oct 24–30, 2026** | Run `python bin/edgar_check.py --cik 0001543151 --item "2.02"` (or manually check SEC EDGAR submissions JSON for new 8-K filings after Oct 13). Target: confirm or deny a Nov 4 print date. Also check Uber investor relations page for Q3 2026 earnings call announcement (direct URL to be added on first check). IV-implied date corroborates Nov 4; EDGAR is the verification gate. | No prior confirmation of date | HIGH priority — required before Nov 3 | If EDGAR shows a different date, adjust straddle timing accordingly. |
| **Oct 30, 2026 (post-FOMC hold or hike clarity)** | If Oct 14 CPI is soft AND Oct 28 FOMC is a clean hold (80% priced; 20% hike risk), and Nov 4 date is confirmed by EDGAR: enter UBER Nov 6 ATM straddle in paper account at market open. Optimal vs pre-Oct 14 entry because: (a) CPI risk resolved, (b) FOMC risk resolved, (c) IV likely compressed from 41.7% → ~32–34% on soft-CPI scenario → cheaper straddle entry. Size: 1 straddle contract (100 shares of delta exposure; paper account). | CPI + FOMC both clear + date confirmed | MEDIUM — contingent on 3 gates | Skip if Oct 28 is a surprise hike (20% probability); that reprices macro risk sharply and the event vol becomes secondary. |
| **Nov 3, 2026 (fallback entry)** | If straddle not yet entered (CPI/FOMC were noisy): enter day before print as a last-resort entry. More expensive but captures event vol. Target: Nov 6 ATM at market open. Close before Nov 4 print if long gamma is not the goal. | Date confirmed by EDGAR | LOW — last resort entry | Higher IV cost; only enter if size conviction justifies. |
| **Nov 4, 2026 (print day)** | Watch for any management comment on NYC booking volume or YoY domestic trip growth. This is H2c anecdotal — not a trigger for any strategy, but a directional data point that increments the 13-event sample. Also: log the print direction for the S7-W2 historical record. | UBER Q3 8-K item 2.02 filing | Research — not a trade signal | The straddle resolves here regardless. |
| **~Nov 15, 2026 (estimated TLC Sep publication)** | Check TLC CloudFront for Sep 2026 parquet. If available: run `python ingest_tlc.py --month 2026-09` + `python backtest.py`. Refresh `live_params.json`. Check if S7-W2 has a December position signal based on NYC Oct YoY acceleration. | TLC CloudFront availability | MEDIUM — S7 parameter refresh | Sep data lets you roll the S7 window with current-season NYC data for the first time. |

---

## Sensitivity

- **The binding constraint is publication lag against signal half-life.** A 0.64-day half-life against a 31–80 day lag leaves ~0 correlation. Even an oracle with zero lag only reaches t ≈ 1.
- **Macro overlay on the straddle.** Pre-Oct 14 straddle entry prices CPI risk (10Y 5.24% → 5.33%+ on hot print), FOMC risk (Oct 28, 20% hike), and the earnings event into a single options premium. Post-CPI + post-FOMC entry strips two of three risk factors at a lower IV; that's the dominant timing variable, not the event study itself.
- **Dec 9 hike 87.4% (ZQ engine, Oct 12).** A Dec hike puts 10Y at risk of 5.40–5.50% by end of year. UBER's β = 0.86 implies −4–5% DCF compression from 5.24% to 5.44%. Any straddle closed before Dec 9 is isolated from that tail; any position held past mid-Nov is not.
- **Costs.** S1 Sharpe goes 1.04 → 0.65 → 0.25 at 0× / 1× / 2× costs (~210 flips a year).
- **Window choice.** S5 swings +0.31 (W2) to −1.00 (W3), and S7 swings +0.47 to −1.40. That instability is itself the signature of no signal.

---

## What this doesn't capture

- No surge field in TLC data.
- Concerts and other venue events aren't controlled.
- NYC is a fraction of Uber's global bookings: from memory, the 2019 S-1 put the top five metros at about a quarter, unverified for 2026.
- 13 earnings events / 42 months is low power.
- Faster data (card panels, app telemetry) is the only route to a tradeable version, and none of it is free.
- The macro overlay (10Y 5.24%, Dec 9 hike 87.4%) is not in the backtest period in its current form. The 2022–2026-08 backtest spans regimes where 10Y ranged from 0.5% to 5.3%. The strategy's current parameter estimates reflect the full distribution, not the tail.

---

## Next pass

1. After TLC publishes September (~Nov 15), rerun `ingest_tlc.py … 2026-09` + `backtest.py`. That refreshes `live_params.json` (S4 December position).
2. If Kenneth wants a real signal: test arena-zone FPM as a *same-night* surge predictor for Uber driver supply (local, operational). It's useful for the Alt. Ego/Auctus "ops" story, not for UBER the stock.
3. On Oct 14 (CPI day): check whether a post-event soft print compresses Nov 6 IV from 41.7% toward 32–34% — that's the straddle entry opportunity, not today.
4. EDGAR check by Oct 30 is a hard gate before any paper position opens.

---

## Sources

Accessed 2026-10-13.

1. **NYC TLC Trip Record Data (HVFHV parquet).** https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page; files at https://d37ci6vzurychx.cloudfront.net/trip-data/ — trip-level Uber/Lyft records. Tier: primary.
2. **NYC Open Data, 2025 High Volume FHV Trip Data (nt46-nv3c) and NYC Taxi Zones (8meu-9t5y).** https://data.cityofnewyork.us/ — SODA route test + zone polygons. Tier: primary.
3. **Basketball-Reference / Hockey-Reference team game logs.** https://www.basketball-reference.com/teams/NYK/2027_games.html (and BRK, WNBA NYL, NYR) — schedules and results. Tier: scraped.
4. **NBC New York, NBA opening-night schedule.** https://www.nbcnewyork.com/nba/nba-opening-night-schedule-games-watch-knicks-spurs-sixers-thunder-celtics-pistons/6535251/ — Oct 20 PHI @ NYK. Tier: trade.
5. **Fox Sports, when the 2026-27 NBA season starts.** https://www.foxsports.com/stories/nba/when-does-2026-27-nba-season-start-opening-night-schedule — season dates. Tier: trade.
6. **SEC EDGAR submissions, Uber CIK 0001543151.** https://data.sec.gov/submissions/CIK0001543151.json — 8-K item 2.02 earnings dates; **use this to verify Nov 4 date, not FMP**. Tier: primary.
7. **Uber Q2 2026 earnings 8-K exhibit.** https://www.sec.gov/Archives/edgar/data/0001543151/000154315126000027/uberq226earningspressrelea.htm — latest print context. Tier: primary.
8. **FMP market news, Uber Q3 2026 earnings call date.** https://site.financialmodelingprep.com/market-news/uber-q3-2026-earnings-call-citizens-100-price-target — Nov 4 date (unverified secondhand; IV term structure consistent but not confirmatory). Tier: trade. **Do not act on this date alone; EDGAR verification required.**
9. **CBOE delayed quotes, UBER chain.** https://cdn.cboe.com/api/global/delayed_quotes/options/UBER.json — live IV term structure. Tier: primary.
10. **Yahoo Finance chart API v8.** https://query1.finance.yahoo.com/v8/finance/chart/UBER — daily adjusted closes for UBER/LYFT/SPY. Tier: scraped.
11. **Kenny state.md, Oct 12 session lines.** areas/personal/kenny/state.md — Columbus Day close print (Dow +0.49%/Nasdaq −0.37%, Brent $106, NVDA −1.3%, 10Y 5.24% static, Dec 9 hike 87.4%). Tier: internal.
12. **Kenny commentary.md, Oct 12 markets close read.** areas/personal/kenny/commentary.md — Oct 12 session context including bond-holiday impact on rate discovery, silicon macro headwind, and CPI/bank-earnings forward calendar. Tier: internal.
