---
agent: kenny
query: Markets Intelligence pre-market read, 2026-11-16
date: 2026-11-16
subject: US equities / rates / AI-infra
output_type: other
top_number: "10Y 5.154% (Fri Nov 13 close); NVDA $162.85; Dec 9 hike 100%"
sensitivity_driver: NVDA Q3 FY27 earnings Tuesday Nov 17 AH — succession clarity vs. guide-miss
data_freshness: 2026-11-16
---

# Markets read — 2026-11-16 pre-market

_As of 09:05 ET._

**Fed-meeting odds** (ZQ futures + Atlanta Fed SOFR options via engine; quote_date 2026-11-13 / options report_date 2026-11-12; current range 375-400):
- **Dec 9, 2026:** hike 100% / hold 0% / cut 0%; cumulative vs 375-400: higher 100% (SOFR options 98.38% — gap 1.6pp); ZQ futures ZQZ26 + Atlanta Fed SOFR via engine, quote 2026-11-13
- **Jan 27, 2027:** hike 74.1% / hold 25.9% / cut 0%; cumulative vs 375-400: higher 100% (SOFR options 92.69% — gap 7.3pp); same sources
- **Mar 17, 2027:** hike 70.9% / hold 29.1% / cut 0%; cumulative vs 375-400: higher 100% (SOFR options window not available for Mar 17); same sources
- **Apr 28, 2027:** hike 35.1% / hold 64.9% / cut 0%; cumulative vs 375-400: higher 100% (SOFR options window not available; note: by Jun 9 2027 futures-options gap reaches 11.6pp; by Jul 28, 16.5pp — material divergence at far meetings); same sources

---

## Tape

Bifurcated risk-on into Monday. Dow futures are leading (+0.35%) on Trump's weekend comments that the Iran war will end "fairly soon," while Nasdaq 100 futures are slipping — the same value-over-tech split that defined last week. The S&P snapped a four-week losing streak (+2.51% WoW) but the finish was ugly: S&P closed 7,561.67 on Friday, Nasdaq 25,136.27, with NVDA down its sixth consecutive week (−12.75% WoW) on the Jensen Huang succession vacuum. Today is data-light — no 8:30 ET print — but tomorrow is a double binary: **Oct Retail Sales at 8:30 ET + NVDA Q3 FY27 earnings after close**. Everything in the pre-market is positioning for that. The 10Y closed Friday at 5.154%, a fresh cycle high, with Dec 9 hike locked at 100% (engine). The single variable driving the tape is NVDA: the succession narrative either clarifies or deepens Tuesday, and the basket moves with it.

## Moves that matter

- **NVDA** $162.85 (−12.75% WoW as of Fri Nov 13 close; Yahoo Finance / Weekly review 2026-11-16): Interim CEO Colette Kress (CFO-to-interim), no permanent successor named. Six consecutive weekly declines — longest streak since October 2012. Earnings Tuesday AH: bar elevated post-$96.2B August quarter; succession narrative is as important as the guide. Pre-market direction: flat-to-weak, event vol loading.
- **10Y UST** 5.154% (Glass Desk weekly review, accessed 2026-11-16; rose from 4.859% over the week): 2Y est. ~4.85% → 2s10s est. +30bps (derived: 5.154 − 4.854; 2Y unconfirmed this run). Oct CPI +0.4%/+0.3% core + PPI +0.3% MoM/+6.5% YoY printed last week; Dec hike 100% priced. Bear steepener compresses multiples on rate-sensitive tech.
- **WTI crude** est. ~$87 area (undated live tracker; Iran risk premium intact, no ceasefire confirmed): Trump's "fairly soon" comments compress the geopolitical bid slightly. No confirmed live WTI print this run. Sub-$85 at the open gives rate-sensitive names room; above $90 re-lights the Aug CPI echo fuse.
- **Dow/value** futures +0.35% (Benzinga Nov 16 2026 / Scanx.trade, accessed 2026-11-16): Energy, industrials, pharma are the beneficiaries of the high-rates/Iran-peace setup. MRK and LLY the watchlist outperformers.
- **GEV** ~$774 area (last confirmed Nov 9 state.md; unconfirmed this run): Power/grid names partially decoupled from silicon on contracted revenue. Watch today's open.

## AI-infra basket

NVDA's succession vacuum is the structural weight on the entire basket. Interim CEO Kress is a CFO transition — not a product visionary — multiple stays compressed until a named successor arrives. The Sanders/AOC AI Data Center Moratorium Act is a tail risk (not law but a valuation-repricing catalyst). CEG, GEV, nuclear-power names have partially decoupled: power demand contracted and real independent of AI chip leadership. NVDA earnings Tuesday AH is the read-through for the full basket — guide-up with succession commentary could rip AI-infra 8–12%; guide-miss or no CEO update could extend the drawdown.

## Deals & IPOs

Nothing material found in pre-market scan for November 16. No IPO pricings confirmed this run.

## The sensitivity

**NVDA Tuesday AH (Nov 17):** guide-up + succession clarity → basket +8–12%, 10Y may ease slightly on risk-on; guide-miss or no CEO update → NVDA $140–145 (−10%) + AI-infra basket −8–10% further. Secondary flip: **Oct Retail Sales 8:30 ET tomorrow** — strong print (+0.5%+ MoM) pushes 10Y above 5.20% and raises Dec 50bp hike odds (currently 9.9% per engine vs 90.1% for 25bp).

---

## Sources

Accessed 2026-11-16.

1. **Benzinga Nov 16 2026.** benzinga.com/markets/equities/26/11/63080302 — Dow +0.35%, Nasdaq 100 futures fall, Trump Iran "fairly soon." Tier: trade/secondary.
2. **Yahoo Finance markets live, Nov 13 2026.** finance.yahoo.com/markets/live/stock-market-today-friday-november-13 — SPX 7,561.67, Nasdaq 25,136.27, Dow 52,347.55, NVDA $162.85. Tier: primary.
3. **Glass Desk / Weekly Market Review Nov 13 2026.** theglassdesk.substack.com — 10Y 5.154% end-of-week (rose from 4.859%). Tier: secondary (corroborates CappNotes).
4. **NVIDIA 8-K, SEC EDGAR, Nov 12 2026.** sec.gov/Archives/edgar/data/0001045810/000104581026000082/ — Jensen Huang resignation, Colette Kress interim CEO, Harvey Jones Board Chair. Tier: primary.
5. **CappNotes / Yahoo Finance Nov 13 2026.** cappnotes.substack.com — PPI Oct +0.3% MoM, +6.5% YoY; Dec hike fully priced after PPI. Tier: secondary.
6. **FOMC Engine.** cli.py watch --json, run 2026-11-16 09:05 ET; ZQ contracts ZQZ26–ZQK27, quote_date 2026-11-13; Atlanta Fed SOFR options tracker, report_date 2026-11-12. Tier: primary (engine).
7. **fedratecalc.com economic calendar Nov 2026.** — Retail Sales Oct: Tue Nov 17 8:30 ET. Tier: secondary (calendar).
8. **state.md Nov 12 entry (this repo).** — Oct CPI +0.4%/+0.3% core, 10Y 5.00% at midday Nov 12, NVDA −11% Jensen resignation. Tier: internal/confirmed.
