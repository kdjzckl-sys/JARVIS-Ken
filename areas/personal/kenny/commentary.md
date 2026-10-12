# Markets read — 2026-10-11 pre-close

_As of 15:17 ET. NYSE dark (Sunday). Weekend read — covers Friday Oct 9 close; setup for Monday Oct 12 (Columbus Day, equities open, SIFMA-recommended bond market closed) and the two-session window before Wednesday Oct 14 CPI._

**Fed-meeting odds** — FOMC engine live this run (`python cli.py watch --json`, exit 255 partial output with valid JSON; CME ZQ strip; ZQ quote_date 2026-10-09 on confirmed rows; EFFR 10-day median 3.88%; current target range 3.75–4.00%):

- **Oct 28 FOMC:** hike **18.0%** / hold **82.0%** / cut 0.0% at this meeting. ZQX26 **96.075** (CME Group, quote_date 2026-10-09, stale: false). Implied EFFR 3.925%. Cumulative vs 3.75–4.00%: higher 18.0% / unchanged 82.0%. No Oct 28-window in Atlanta Fed SOFR-options tracker. Note: ordered-logit reaction-function embeds macro data at **77.5% hike** vs ZQ **18.0%** — gap 59.5pp; flagged in consecutive runs since Oct 4; ZQ futures are source of record per template.
- **Dec 9 FOMC:** hike **81.7%** / hold **18.3%** / cut 0.0% at this meeting. ZQZ26 **95.93** (CME Group, quote_date 2026-10-09, stale: false). Implied EFFR 4.069%. Cumulative vs 3.75–4.00%: higher **85.0%** ZQ futures / **91.4%** SOFR options (Atlanta Fed SOFR-options tracker, report_date 2026-10-08). Gap 6.4pp — within 10pp threshold, no instrument disagreement.
- **Jan 27 FOMC:** hike **40.3%** / hold **59.7%** / cut 0.0% (ZQ futures, fallback snapshot fomc-dashboard-sigma.vercel.app/fed generated_at 2026-10-11 18:47 ET — engine output truncated before this row). Cumulative: higher **91.1%** ZQ futures / **87.8%** SOFR options (Atlanta Fed, report_date 2026-10-08). Gap 3.3pp.
- **Mar 17 FOMC:** hike **70.9%** / hold **29.1%** / cut 0.0% (ZQ futures, fallback generated_at 2026-10-11 18:47 ET). Cumulative: no SOFR-options window mapped.

## Tape

Risk-on week closed intact. S&P 500 settled Friday at **7,811.54** (+0.59% / +45.83 pts day; +1.15% WoW — CNBC "Live Updates Oct 9, 2026" closing recap; TheStreet "Stock Market Today Oct 9, 2026"; Yahoo Finance SPY 4:00 PM EDT — three independent sources agree on this exact close). Dow Jones: **51,654.95** (+0.83% / +423.31 pts; CNBC/Washington Post Oct 9 closing recap). Nasdaq Composite: **27,366.17** (+0.64%; CNBC Oct 9). Russell 2000: **2,806.98** (+0.46% / +12.85 pts; Yahoo Finance ^RUT, timestamped 4:30 PM EDT Oct 9). VIX: **14.82** (−3.7% from prior close 15.41; state.md real-time tracking Oct 9 16:15 ET; Yahoo Finance ^VIX shows 14.84 — 2-tick difference, immaterial; FRED VIXCLS Oct 9 confirms ~15.41 prior close).

US Treasury par curve at Friday's close (Federal Reserve H.15 selected interest rates, accessed via Forbes "Treasury Rates Oct 9, 2026" and Seeking Alpha "Treasury Yields Snapshot October 9, 2026," both sourcing Treasury par-curve closing marks): **2Y 4.80%** (+5 bps day), **5Y 5.02%** (+3 bps; Yahoo Finance ^FVX Oct 9; StockMarketWatch Oct 9), **10Y 5.24%** (+2 bps), **30Y 5.60%** (flat). Derived: **2s10s = 5.24% − 4.80% = +44 bps** (arithmetic: 524 bps − 480 bps = 44 bps; bear-steepener, fourth-consecutive-week above +40 bps). The 10Y printed **5.36% intraday on Oct 8** (Investing.com "US 10-Year Treasury Yield Historical Data," Oct 8 daily range: open 5.219% / high 5.360% / low 5.219% / close 5.295%) before a clean **$22B 30Y auction at 1:00 PM ET Oct 8** absorbed supply and pulled yields 12 bps to the 5.24% Friday close. The 10Y has now closed above 5.00% for five consecutive sessions.

Commodities: Gold (GC December 2026 front-month futures) **$4,216.30** (+$59.30 / +1.43%; Investing.com "Gold Futures Historical Data" OHLC Oct 9: open $4,156.10 / high $4,233.70 / low $4,156.10 / close $4,216.30). WTI crude **$90.35** (state.md real-time tracking log 16:33 ET Oct 9 — Trump Iran pledge mid-session pulled ~$2 from $92.50 midday; Rio Times Oct 9 independently reports ~$90.40; note: Macrotrends records $91.85 for Oct 9, likely a different settlement-window reference). Brent crude **$104.72** (+$0.44 / +0.42%; Yahoo Finance BZ=F history 4:59 PM EDT Oct 9; Investing.com "Brent Oil Historical Data" Oct 9 — both agree). DXY **102.21** (+0.07%; Investing.com "US Dollar Index Historical Data," Oct 9 OHLC: open 102.13 / high 102.33 / low 101.92 / close 102.21). No weekend catalysts surfaced — tape parked at Friday's close ahead of Wednesday Oct 14 CPI.

## Moves that matter

- **SpaceX/Grain Management ~$8B 800 MHz spectrum deal (AH Oct 9):** TMUS **$148.58** (−13.27%), T **$22.17** (−9.81%), VZ **$41.65** (−8.75%); combined telecom market-cap loss **~$36 billion** (Fierce Network Oct 9; Yahoo Finance telecom-stocks-sink Oct 9; Schaeffer's Research Oct 9 — all cite ~$36B). Deal: SpaceX acquiring up to **14 MHz paired 800 MHz low-band** nationwide from Grain Management (bought from T-Mobile Aug 2026); price **~$8B per WSJ anonymous sources** — no official company confirmation, pending FCC filing. Scotiabank same-day PT cuts on all three (Yahoo Finance Oct 9). AT&T CEO Stankey questioned carrier-displacement (Motley Fool Oct 9). FCC review required; no closing timeline.

- **10Y 5.24% off 5.36% intraday-Oct-8 high:** 12 bp pull-back on $22B 30Y auction (Investing.com Oct 8 range H: 5.36% → close 5.295% → Forbes H.15 Oct 9 close 5.24%). Bear-steepener (+44 bps) intact. Five consecutive 5.00%+ closes — this is auction-absorption, not a structural turn.

- **Nuclear-power basket — confirmed closes (Yahoo Finance/Bloomberg Oct 9):**
  - **VST $161.48** (+3.41% from $156.14; Yahoo Finance/Morningstar): DOE LPO conditional **$4.2B nuclear loan** announced Oct 5, 2026 (DOE LPO official press release; Motley Fool Oct 6: Beaver Valley/Davis-Besse/Perry — 433 MW new + ~4 GW preserved)
  - **CEG $298.07** (+4.56% from $285.07; Yahoo Finance/Bloomberg): DOE LPO **$1B finalized loan** for Crane Clean Energy Center/TMI Unit 1 restart; Microsoft 20-year PPA
  - **TLN $378.57** (+5.39% from $359.22; Yahoo Finance/HeyGoTrade): riding nuclear theme, but FERC 5-month hold on PJM reliability backstop (FERC order Sept 29, 2026) is unresolved structural drag

- **GEV $1,004.73** (+0.54% from $999.35; Yahoo Finance GEV intraday range $978.64–$1,010.00 Oct 9): JP Morgan maintained Overweight, cut PT from **$1,330 → $1,150** (Yahoo Finance GEV analyst ratings Oct 9). Next earnings: **Oct 28** per Yahoo Finance calendar.

- **NVDA $229.28** (−0.52%; Yahoo Finance NVDA Oct 9): recovered from −2.9% premarket OpenAI-revenue-miss overhang. **TSM $453.31** (−1.02%; Yahoo Finance TSM Oct 9). TSM Q3 earnings **Thursday Oct 15** before open (TipRanks/WallStreetHorizon confirm Oct 15); EPS consensus **$4.43–$4.45/ADR** (TipRanks 6-analyst range $4.26–$4.65; Ticker League median $4.43); company revenue guidance $44.6B–$45.8B.

- **Gold $4,216.30** (+1.43%; +6.8% two-week run): DXY stable at 102.21 — not a dollar-weakness trade. Fiscal/inflation hedge at 30Y 5.60% with the bear-steepener confirming long-end duration risk.

## AI-infra basket

Nuclear-power/grid (CEG/TLN/VST) is structurally separating from rate-constrained silicon/networking. VST's $4.2B DOE loan (Oct 5) and CEG's finalized DOE facility create valuation floors independent of the DCF sensitivity that compresses NVDA ($229.28, ~55x forward P/E) and TSM ($453.31). Mechanical: at 10Y 5.24% with 60–80x forward P/E on AI silicon, +20 bps of yield costs ~5–8% multiple (constant-growth DCF; state.md Oct 6 close-2 derivation). TLN is the highest-beta nuclear name to any CPI-led rate spike — FERC backstop hold means no DOE floor; CEG with finalized DOE loan and Microsoft PPA is the most defensible. TSM Oct 15 (consensus EPS $4.43; TipRanks) is the week's first silicon binary.

## Deals & IPOs

- **SpaceX/Grain $8B 800 MHz deal** (AH Oct 9): TMUS/T/VZ combined −$36B (Fierce Network). FCC review pending; no timeline.
- **Nscale (NSCL):** S-1 filed Sept 2026; $44.6B Anthropic-anchored AI-infra IPO pending pricing. No weekend update.
- No M&A headlines Oct 10–11 weekend.

## The sensitivity

**Sep CPI Wednesday, October 14, 2026, 8:30 AM ET** (BLS USDL-26-1496 embargoed release schedule; Nowflation "CPI Release Dates"; FinanceCalendar "US CPI Report September 2026" — all three confirm Wednesday) is the single binary.

Consensus as of Oct 9–10: headline **+3.7% YoY / +0.6% MoM** (Admiral Markets "Sep 2026 CPI Preview" Oct 8; Cleveland Fed CPI Nowcast accessed Oct 11: **+3.57% YoY / +0.53% MoM**; Kalshi: 3.63% YoY). Core: **+2.4% YoY / +0.20% MoM** (Cleveland Fed CPI Nowcast accessed Oct 11: **+2.39% YoY / +0.20% MoM**; Seeking Alpha "September CPI Report Preview" Oct 10: "core MoM +0.2%–+0.3%"; Mitrade "Sep 2026 CPI Preview" Oct 10). Headline elevated by energy (Sep avg gasoline ~$4.33/gal AAA per Seeking Alpha Oct 10); WTI $90.35 pre-loads the component further. **Core MoM is the actionable number.**

**Core ≥ 0.4% MoM → 10Y to 5.40%–5.50%:** basis: 5.24% (Federal Reserve H.15 / Forbes Oct 9) + 16–26 bps repricing. Empirical: Sep NFP miss Oct 2 (+29K vs Bloomberg median 90K) yielded only +4 bps net yield change (state.md Oct 2 midday-to-close delta) — regime rejects relief but fully prices hot prints. 5.40%–5.50% → AI-infra basket (silicon/networking) −8–10% (duration compression); data-center REITs DLR/EQIX −9–10% (5.0% implied cap rate + 50 bp stress; state.md Oct 9 DCF derivation).

**Core ≤ 0.2% MoM → bull-steepener, 10Y toward 5.00%–5.10%; silicon rips; nuclear/power partially fades (DOE floors limit CEG/VST downside).**

Bond market closed Monday Oct 12 (Columbus Day; SIFMA-recommended close) — rate hedges bond-futures-only Monday. **ONE equity-only session (Mon Oct 12) + ONE full session (Tue Oct 13)** before the 8:30 ET Wednesday print. Tight repositioning window.
