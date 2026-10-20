# Trading Floor: more stocks, more products, data-source line (build brief for stark)

- **Asked by:** Kenneth, 2026-10-20 (his words):
  1. "add more stock options and add the different products to trade too"
  2. "do it for me", replying to ANVIL's offer to add ultron's P2-4 mitigation (a visible "unofficial source, practice only" line).
- **Repo:** C:/Users/lionelke/Downloads/trading-floor, branch `deploy/vercel-public`, head f39bef2. That's what's live at https://trading-floor-sim.vercel.app.
- **Read first:** data/instruments.json, scripts/fetch-bars.mjs (TICKERS + calibration), lib/engine/market-request.ts (ALLOWED_SYMBOLS), app/api/market/route.ts (MAX_CACHED_SYMBOLS = 24, failure backoff), lib/engine/agents.ts and auction.ts (equity venue rules: DMM, auctions), lib/desks/products.ts (the /desks derivatives products already shipped), and app/page.tsx (the instrument picker and the "Real tickers are used solely to calibrate" copy, around line 1296).

## Interpretation (ANVIL's default; Kenneth can change it)
"Stock options" = more stock tickers on the main floor. "Different products" = other asset classes on the main floor, each traded on the same order-book sim with ITS OWN market conventions. Listed options and rates/credit/exotics already live on /desks; leave /desks alone, but make the lobby point to it clearly ("Options & derivatives → Desks").

### Target board (calibrate every one from real Yahoo daily bars via fetch-bars.mjs; drop any that won't calibrate and say so)
- **Stocks (6 → ~20), spread across sectors and vol regimes:** keep SPY AAPL NVDA JPM TSLA XOM, add MSFT AMZN GOOGL META GS BAC KO JNJ WMT UNH CAT BA AMD NFLX.
- **ETFs:** QQQ, IWM, TLT, GLD, XLF, HYG. HYG is a credit proxy.
- **Futures (Yahoo continuous front month):** ES=F, NQ=F, CL=F, GC=F, ZN=F. Use real exchange tick sizes (ES 0.25, NQ 0.25, CL 0.01, GC 0.10, ZN 1/64) and contract multipliers, so P&L is in dollars per contract. No DMM and no NYSE auction rules. If the session model is equity-only, run futures on the same intraday window and label it.
- **FX:** EURUSD=X, USDJPY=X, GBPUSD=X. Use pip conventions (0.00001 for EURUSD and GBPUSD, 0.001 for USDJPY), no exchange auction, and notional in base-currency units.
- If one product class can't be made honest on the current engine in this pass (wrong tick math, no sensible volume), ship the classes that are honest and leave the rest out, with the reason written down. Never fake a volume or a spread: calibrate the output, not the knob (engine.ts:75).

### UI
- Group the picker by product class (Stocks / ETFs / Futures / FX), plus a pointer to Desks for options and derivatives. It has to stay usable at phone width with ~35 instruments.
- **Data-source line (P2-4 mitigation):** wherever Live or Replay prices show, plus the lobby, show a short, visible, non-dismissable line: "Prices from an unofficial public source. Delayed or unavailable at times. Practice only, not investment advice." Keep the existing Simulated wording accurate.

## Security surface (ultron re-gates; do not self-certify)
- ALLOWED_SYMBOLS grows to the calibrated set and stays derived from instruments.json. Keep exact canonical matching. Symbols with `=` and `^` need correct URL encoding upstream and an exact match in the request gate (`=` in a query string has to round-trip; add tests for `ES=F` and `EURUSD=X`, and for their lowercase and encoded variants being 400).
- MAX_CACHED_SYMBOLS has to be raised to at least the allowlist size. The `failed` map stays bounded by the allowlist. Update the doc comments that say "6".
- Edge-cache headers stay exactly as they are. No new endpoints, and no new dependencies.

## Constraints
- **The box is at ~240 MB free RAM.** No `next build`, no dev server. Before each tsc or vitest run, check free RAM, and if it's under 400 MB wait up to 5 min for it to recover. Time-box each run at 240 s. Delete a stale tsconfig.tsbuildinfo before trusting tsc exit 0.
- The calibration fetch hits Yahoo from this box: about 35 symbols, sequential, with a polite delay. That's fine. Record the fetch date and bar counts, as the file already does.
- **Write the report incrementally** to os/forge/ventures/trading-floor/2026-10-20-stark-instruments-report.md, appending after each part.
- Commit locally on deploy/vercel-public. Don't push, deploy, or touch Vercel.

## Done means
All tests pass (baseline 383) plus new tests: the gate for the new symbol shapes, tick and multiplier math per product class, and the picker grouping if it's testable. tsc is clean. The report lists the commits, the final board by class, anything dropped and why, and the copy changes.
