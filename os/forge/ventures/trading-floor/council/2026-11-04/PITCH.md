# Trading Floor: pitch (Pitch Council, 2026-11-04)

Venture id `trading-floor`. Stage `prototype`, owner forge. Part of Kenneth's all-ideas run: **judged as a pre-revenue idea.** Revenue to date is $0 and there are no outside users on record. The build counts as a prototype, not traction (os/forge/2026-11-04-all-ideas-council.md).

**Problem.** Trading desks interview on market microstructure, and "reading about adverse selection does not teach it. Getting picked off does." (projects/trading-floor.md)

**Who has it.** Candidates for S&T and markets seats who are learning how a desk works. Kenneth is one of them (compass: S&T target). Who outside Kenneth would use it: UNKNOWN.

**What they do today.** UNKNOWN

**The product.** A paper-trading sim for both sides of a desk, on one shared limit order book. The market-making seat posts two-sided quotes, competes for queue position and carries inventory it didn't choose. It is scored on spread capture net of adverse selection. The execution seat works a parent order (take now, TWAP or rest) and is scored on implementation shortfall against arrival mid. The book, the flow and the headlines are synthetic. The calibration (vol, volume, spread floor) comes from a year of real daily bars, and the tape is seeded and replayable. Since then: rates, exotics, convertibles and XVA desks; a campaign of scenarios with pass bars stated up front; a pre-open briefing; a debrief with P&L and its t-stat. 345 tests pass. (registry status 2026-10-18; projects/trading-floor.md)

**Why now.** UNKNOWN

**How it makes money.** UNKNOWN. No price or payer has been named.

**Why him.** He built it for his own S&T prep. How often he uses it: UNKNOWN (no session log checked). Realism scored 59/60 against real tape (registry). Whether that transfers to a market is UNKNOWN.

**The ask.** Should Kenneth spend time beyond his own prep turning Trading Floor into a product other people use and pay for? Hours per week: UNKNOWN.

**Prototype.** Live in production since 2026-10-20, on Kenneth's "ship it": https://trading-floor-sim.vercel.app (os/forge/routed/2026-10-20-trading-floor-live.md). It has no analytics and keeps sessions only in the browser, so outside use can't be measured. No outside user is on record (FACTS.md). The source is in `C:/Users/lionelke/Downloads/trading-floor`. Seats read the code and docs; nobody runs a server.

*Chair's correction, 2026-11-04, before round 1:* an earlier draft said "It isn't deployed", copied from a stale registry line. The test count above (345) is the 10-18 figure; the clerk reports 383 on the deployed branch (FACTS.md).
