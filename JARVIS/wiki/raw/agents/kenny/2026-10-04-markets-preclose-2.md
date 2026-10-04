---
agent: kenny
output_type: other
data_freshness: 2026-10-04
session: preclose
generated_at: 2026-10-04T15:30:00-04:00
---

# Markets read — 2026-10-04 pre-close

_As of 15:30 ET. NYSE dark (Sunday). Weekend read — what carries into the Monday Oct 5 open._

## Tape

One clear contradiction goes into Monday. NFP Oct 3 came in at +29K vs Bloomberg median 90K — one of the weakest prints in years. The initial reaction was clean: 2Y dropped intraday to 4.72% (−15bps), Oct 28 hike odds compressed from ~37% to 20% (ZQX26, engine, quote 2026-10-02), equities ripped (SPX +0.71%, NDX +1.13%). By close, the 2Y had fully reversed and settled near 4.83%; the 10Y closed +4bps net at 5.28% — not down, up. The Oct 28 hold repriced on futures. The yield curve didn't care. That's the tension: futures say hold in October, the long bond says it doesn't matter because December is happening anyway. OPEC+ confirmed Saturday (Oct 4) a neutral rollover — no November production increase — which removes the immediate crude-spike inflation tail. Brent holds ~$100–102. The oil floor is not going anywhere, but it's not re-escalating either. Going into Monday the single variable is whether the 10Y gives back any of the 5.28% level on a Sunday open or if it holds, confirming the yield curve's message over the futures market.

## Moves that matter

- **10Y UST** 5.28% (Oct 2 close; TradingEconomics/Treasury.gov, accessed 2026-10-04): +4bps net on a day with a 61K NFP miss. When yields go up on a bad jobs number, the market is telling you it doesn't believe the miss is the trend. Monday open at 5.28%+ is confirmation that Dec hike is already priced regardless of Oct.
- **2Y UST** ~4.83% (Oct 2 close; same source): Dropped intraday to 4.72% on the NFP release — a real 15bps move that briefly priced near-zero Oct hike — then reversed entirely to close 4.83%. The reversal is the signal, not the print. If you only looked at the midday read you'd think the rates market validated the hold; it didn't.
- **2s10s** +45bps (5.28% − 4.83%): Bear steepener intact. A bear steepener at this slope with 10Y above 5% is not a soft-landing signal — it's the curve pricing sequential hikes with a pause in October and a hike in December.
- **NFP +29K** (Oct 3, BLS; 90K Bloomberg median, 162K prior revised): Oct 28 moved −17pp from ~37% hike to 20% (engine, ZQX26, quote 2026-10-02). That IS a rate-expectations change on the near-term meeting. But the yield curve didn't confirm it — 10Y was +4bps, 30Y ~5.63% (24-yr closing high territory). The futures repricing says "October hold"; the long bond says "December hike, which is all that matters."
- **OPEC+ rollover** (Oct 4, Reuters; no November production change): Takes crude off the table as an active inflation catalyst this week. Brent ~$100–102 (Investing.com, accessed 2026-10-04). Not disinflationary — $100 Brent keeps the August-September CPI energy contribution alive in the Oct 14 print — but it's not adding new pressure.
- **GEV** ~$988.70 (Oct 2 close; MarketBeat, accessed 2026-10-04): Below $1K. NRC permit progress is the bid floor. VRT $252.18 (+2.54% Oct 2) leads the physical-layer basket. The market is paying up for contracted-revenue names and discounting open-capex multiples.
- **Gold** ~$4,140 (Oct 2 close; TradingEconomics, accessed 2026-10-04): Selling under the weight of real yields. Gold at 5.28% 10Y is not a safe-haven buy — it's a rate-compression trade in reverse. Until 10Y peaks, gold stays offered.

## AI-infra basket

VRT +2.54%, NVDA near $235 (record-close approach on Friday), GEV holding $988. The market is running a "contracted revenue decouples from rates" trade: GEV's $200B+ backlog and VRT's datacenter delivery commitments are contractually fixed cash flows, which means the discount rate at 5.28% hits their NPV less severely than a pure duration play. DLR (Digital Realty) and EQIX (Equinix) are cap-rate-expansion plays — mechanical compression when the 10Y rises. GEV and VRT are not, at this yield level. The separation holds until 10Y crosses ~5.50%. Above that threshold, the discount on 5–10 year project cash flows (what GEV turbine contracts and VRT datacenter builds represent) produces visibly negative NPV adjustments — at 5.5%+ risk-free, hyperscaler capex plans worth $300B+ per year start carrying real financing-cost drag, not just paper multiple compression. We're 22bps from that threshold. MSFT (Oct 22), GOOGL (Oct 23), META (Oct 27) capex guides are the next data point on whether hyperscalers are actually slowing down or just telling analysts they're not.

## Deals & IPOs

Nothing material this weekend. AMD/World Labs ($8.2B, Fei-Fei Li, merger agreement signed Sept 26) is the standing AI consolidation signal — inference silicon at the application layer. No new IPO pricing this week. Watch for hyperscaler Q3 earnings starting Oct 22 as the deal-appetite tell.

## The sensitivity

**Oct 14 CPI core MoM is the hard binary.** Core ≥0.3% MoM restores the case for an Oct 28 hike — would push the 10Y toward 5.40%+ and compress AI-infra multiples −3–5% (DLR/EQIX first, then GEV/VRT). Core ≤0.2% gives the Oct hold trade legs — 2Y could drop 10–15bps and the basket could rip 5–8% on multiple expansion. At core 0.2–0.3% (the in-line range), the yield curve stays where it is and the market stays in this "equities fine, bonds skeptical" split.

Fed odds (ZQ futures via engine, quote 2026-10-02, non-stale; engine exit 255 but JSON complete and valid — all four meetings reported):
- **Oct 28 FOMC:** hike **20%** / hold **80%** / cut 0% (ZQX26 at 96.07); cumulative vs current range 375–400: higher 20%. Most likely outcome: hold at 375–400. This is the source-of-record number — it replaces the "76.6%" figure from the prior read, which was a fallback dashboard calculation that did not match ZQ futures.
- **Dec 9 FOMC (SEP):** hike **81.7%** / hold **18.3%** / cut 0% (ZQZ26); cumulative vs 375–400: higher **85.4%** (SOFR options **87.3%**, Atlanta Fed, report 2026-10-01; gap −1.97pp — aligned). Dec is the live hike.
- **Jan 27, 2027:** hike **38.3%** / hold **61.7%**; cumulative higher **91.0%** (SOFR options **83.9%**; gap +7.0pp — within 10pp threshold).
- **Mar 17, 2027 (SEP):** hike **75.3%** / hold **24.7%**; cumulative higher **97.8%** (no options row; nearest available window is Jun 16, 2027 for the Jun 9 meeting — 82.7% options vs 99.3% futures, **16.5pp gap, flagged as instrument disagreement at the far end**).

Fed speaker any day before Oct 14 CPI is the Monday-through-Friday catalyst. Absent a speaker: 10Y holding 5.28%+ with no pullback = the yield curve is right and the Oct hold trade fades. Any Fed voice that signals a genuine October pause (not conditional language) is worth 10–15bps on the 2Y and 5–8% on the AI basket.
