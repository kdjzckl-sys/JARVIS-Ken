---
agent: kenny
output_type: other
data_freshness: 2026-10-20
session: close
---

# Markets read — 2026-10-20 close

_As of 16:18 ET._

## Tape

Risk tilted split today: Dow +1.02% (+530 pts) led by the 3M industrial blowout while Nasdaq finished flat (−0.02%), capping a volatile session. The master variable was Iran — IRGC mines set two tankers ablaze in Hormuz and Rezaei explicitly threatened undersea fiberoptic cables, data centers, and AI facilities. WTI spiked >$100 intraday then pulled back to ~$98–99 on deal-talk, leaving rates compressed but commodities still elevated. The 10Y rallied ~6bps on that deal-talk reading, landing near 5.08%. Market's verdict: earnings season (3M today, META/TSLA tomorrow) is doing enough work to hold the tape even as the geopolitical/oil tail stays lit. Gold −0.5% despite IRGC tanker attacks is the cleanest tell that this isn't broad risk-off — dollar and real-rate regime are dominant.

## Moves that matter

- **Dow** ~52,496 (+1.02%, CNBC ~16:18 ET): 3M +5%+ blowout (beat + full-year guidance raise) is carrying the index; industrial earnings signal outweighing oil and tech drag in the 30-name basket.
- **Nasdaq** ~26,425 (−0.02%, CNBC ~16:18 ET): flat as tech front-runs META/TSLA AH tomorrow; no catalyst to break semis lower or rip them higher, just positioning.
- **10Y UST** ~5.08% (~−6bps from 5.14% intraday high, FXStreet / state.md preclose 15:18 ET): Iran deal-talk pulled the long end. 2Y ~4.78% (Benzinga/FXStreet, Oct 20 pre-mkt). **2s10s = 5.08 − 4.78 = +30bps** (derived). Bull-steepener day vs the structural bear-steepener regime from the CPI/PPI stress stack — rate compression is Iran-deal-talk driven, not a fundamental shift.
- **WTI** ~$98–99 (+1.4%, Mitrade Oct 20; spiked intraday >$100): Iran IRGC mines + cable/AI-facility threat (Euronews, Benzinga, Oct 20) re-loaded the Nov CPI energy fuse. Two tankers already ablaze — partial pullback on deal-talk, not resolution. Brent ~$108.4 (Mitrade Oct 20).
- **GEV** $892.72, −1.7% (StockAnalysis, 15:27 ET): AI-power name under oil/rate pressure; down from $1,000+ August range. Iran's explicit threat to AI data centers and energy facilities is ambiguous for GEV — geopolitical risk to clients vs. demand signal for grid resilience.
- **Gold** ~$4,120, −0.5% (Mitrade Oct 20): not bid despite IRGC tanker attacks. DXY ~102 (Amillex Oct 20) and real-yield compression are overriding the safe-haven flow — says the market reads Iran escalation as oil-specific, not systemic.

## AI-infra basket

Soft-to-mixed at the close. NVDA ~$217 −0.6% (Google Finance/Finviz, Oct 20 intraday), MSFT ~$496 +1.80%, META ~$589 +0.04% flat ahead of tomorrow's print, AVGO ~$424 +1.33%. GEV −1.7% the notable watchlist drag. Iran's explicit naming of data centers and AI facilities as targets is a new geopolitical vector for the basket — no immediate pricing but creates headline risk. The real tell is tomorrow: META's capex guide (~$130–145B consensus) either buries the AI-financing-stress narrative or compounds it.

## Deals & IPOs

Nothing material confirmed today. FOMC blackout period is live (Oct 28 meeting 8 days away). Q3 S&P earnings running 84% beat rate / ~29% YoY growth (FactSet), no new large M&A crossing today's tape.

## The sensitivity

META Q3 capex guide tomorrow AH (4:30 ET call): consensus ~$130–145B full-year capex. Beat + guide ≥$140B re-prices AI-financing stress as overblown → basket +4–6% and CRWV CDS compresses. Guide cut or muted forward spend confirms the crack → basket −4–5%, NVDA sub-$210, and last week's Nasdaq −4.5% extends. Oil secondary: if Iran deal-talk collapses overnight and WTI re-takes $103+, 10Y pushes back through 5.15% and today's bull-steepener reversal puts the +0.28% S&P close entirely on loan into Wednesday.

---

_FOMC odds (engine cli.py, live, 2026-10-20):_
- **Oct 28 FOMC:** hike 14.0% / hold 86.0% / cut 0%; cumulative vs 375–400bps: higher 14.0% (ZQX26 @ 96.085, EFFR 3.88% → implied 3.915%, engine quote\_date 2026-10-20, stale: false)
- **Dec 9 FOMC:** hike ~87.4% cumulative (engine preclose read 15:18 ET same session; ZQZ26 @ 95.93 per engine JSON fragment; full Dec 9 row truncated in this session's engine output)
- SOFR options\_check: unavailable (engine JSON truncated before options\_check block)
