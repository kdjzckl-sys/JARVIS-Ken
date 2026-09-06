# I built the place to get picked off

*Long-form companion to LinkedIn post 3 of 3. On a two-sided paper trading simulator, and what happened when I measured it against a real order book instead of my intuition.*

You cannot learn adverse selection by reading about adverse selection. The definition takes thirty seconds — you get filled precisely when you shouldn't, because whoever hit your quote knew something you didn't. Understanding it costs nothing. Feeling it costs money, and the whole point is that it feels like nothing at all while it's happening to you.

I want a sales and trading seat. Those desks interview on microstructure. So I built the place to get picked off.

## Two seats, one book

Trading Floor is a paper trading simulator with a limit order book at the middle of it, and two seats that share the same book.

On the sell side you're making markets. Post a two-sided quote, compete for queue position, and manage inventory you never chose to hold. Scoring splits into spread capture, adverse selection, and inventory carry, and those three reconcile exactly to the total — which matters, because the number people quote is gross capture and the number that pays you is capture net of adverse selection. Everything else is the market moving without you.

On the buy side you're working a parent order. Take it now, slice it as a TWAP, or rest it and hope. You're scored on implementation shortfall in basis points against the arrival mid.

The seats share one book on purpose. Orders the execution seat sends arrive as flow the market-making seat has to price. That's the relationship the two jobs actually have, and simulating either one in isolation loses it.

## The design decision I'd defend hardest

The tickers and the calibration are real. A script pulls a year of daily bars per name and derives annualized volatility, Parkinson high-low volatility, median volume, and a tick-scaled spread floor into a data file that records its own fetch date and bar count. Nothing in it is hand-set. Six names: SPY, AAPL, NVDA, JPM, TSLA, XOM.

The book, the flow, and the headlines are synthetic. No real event is ever claimed to have happened.

I could have wired a live feed, and it would have demoed better. Free feeds give you top of book only — no depth, no queue position. A market-making seat built on top of that quietly degenerates into a fill-probability guess, which is the exact thing the seat exists to teach. Real calibration keeps the synthetic book from feeling like a toy without pretending to a fidelity it doesn't have.

## Then I measured it

"Does it feel real" is not a question. I turned it into one by writing a validation suite that checks the simulated tape against the stylized facts of real order books: fat-tailed returns, volatility clustering, the U-shaped intraday session, concave price impact, order-flow autocorrelation, cancel-to-trade ratios.

First run: 18 of 28 checks passing across four names.

Two findings from that pass are worth more than the score. The first is that a check which cannot fail is not a check. My initial impact test measured a square-root impact rule that had been hardcoded into the model — it passed, and it told me exactly nothing. Those checks are now annotated as confirming wiring rather than corroborating anything.

The second was worse. Per-trade square-root impact is superadditive under splitting. Work a parent order as a hundred clips and it costs roughly ten times a single block, which is the precise inverse of the square-root law it was supposed to implement. My execution seat was training people to prefer blocks. Impact is now computed once on decayed net signed flow, so it's split-invariant by construction and concave for free, with a test pinning it.

## Then I found a real tape

LOBSTER publishes free sample order book data. Their React app doesn't route the legacy paths any more, so it looks gone; the old host still serves the zip files, which I found with a browser rather than curl.

One message-and-orderbook pair for AAPL, 2012-06-21. 400,391 events. A parser turned it into a benchmark file, and the suite started printing simulated against real, side by side.

The real tape falsified five parameters and exposed one missing mechanism.

The missing mechanism was order-flow long memory. Real trade sign autocorrelation decays slowly — 0.71, 0.36, 0.20, 0.11, 0.07 across the first five lags — because institutions split parent orders and those children arrive in the same direction for hours. My model ran one parent at a time, so the correlation collapsed after a single lag. Fixed with a pool of up to nine overlapping metaorders.

Arrivals were about ten times too fast, because I'd calibrated from consolidated volume across every venue while simulating a single lit book. Kurtosis ran roughly six times too fat, my news jumps being too violent. Cancels per trade came in at 1.9 against a real 5.0. The intraday U-shape was too flat.

The suite now sits at 59 of 60 checks across six names, up from 18 of 28. It still differs from the reference day on three: returns too fat-tailed, immediate sign persistence too weak, session too U-shaped. Those are recorded rather than tuned away. The interactions are strongly non-linear, and fitting one day of one name is overfitting with extra steps.

The transferable lesson: calibrate the output, not the knob. My session-shape amplitudes looked right at the input and measured three times the real tape at the output, because self-excitation amplifies them non-linearly. The parameter you set and the property you care about are different objects.

## Things I got wrong

I annualized an intraday Sharpe ratio from second-sampled data. Roughly 5.9 million periods a year means multiplying by the square root of about 2,400, so every path that wasn't dead flat pinned to the ceiling and looked brilliant. Replaced with the session t-statistic, mean over standard deviation times root n, which lands in a readable range. The numbers immediately got unflattering and useful.

Self-trade prevention turned out to be mandatory rather than a nicety. Without it my auto-quote traded against its own resting offer and invented P&L out of nothing. The check compares owner, so the two player seats can still trade with each other, which is the feature.

A liquidity obligation has to be the last thing in the simulation step. A risk-mandated liquidation is the event most likely to exhaust one side of the book, and if it runs before the backstop refreshes, the step can end one-sided with nothing left to repair it.

## The feature I'm proudest of

Everything is seeded. Same seed, same tape, every time.

That existed from the first commit and nothing used it for weeks, which made it the biggest unused asset in the repo. The debrief now replays the identical tape under six different quoting widths, then runs the winner across eight neighboring tapes. Six replays tell you which width won on this tape. The eight tell you whether that was a width or a coincidence.

Outcome bias is the thing that makes traders unteachable, and a seeded simulator is the only place you can actually separate a good decision from a good result. Reading about it doesn't do that either.

## What I won't claim

It has run zero external sessions. Nobody has used this but me, there is no user number, and there isn't going to be one in a post.

It carries a kill condition with a date on it: if I haven't run ten sessions by 2026-12-05, it gets shelved. A training tool nobody trains on is a finished toy, not a project.

---

**Sources.** Architecture, the honest-data split, the validation-suite scores, the LOBSTER calibration and what it falsified, the seeded counterfactual replay, and the kill condition: `projects/trading-floor.md`. Repo lives outside the JARVIS tree at `Downloads/trading-floor`, dev port 3043. Raw LOBSTER data is gitignored — roughly 110MB, and not mine to redistribute.
