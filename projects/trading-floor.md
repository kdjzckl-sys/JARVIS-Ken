# Trading Floor — two-sided paper trading simulator

- Status: active (v1 shipped)
- Started: 2026-09-05
- Owner area: `areas/career` (S&T recruiting) — secondary: personal learning
- Repo: `C:\Users\lionelke\Downloads\trading-floor` (OUTSIDE the JARVIS tree), dev port **3043**
- Deadline / target: none set

## Why this exists

The compass names S&T at a bank or in asset management as the career target, and the recruiting pipeline is full of desks that interview on microstructure. Reading about adverse selection does not teach it. Getting picked off does.

This is the practice surface: both sides of a Wall Street desk, real time, paper money, in one shared limit order book.

## What it is

Two seats, one book.

- **Sell side (market making)** — post a two-sided quote, compete for queue position, manage inventory you did not choose. Scored on spread capture, adverse selection, and inventory carry, which reconcile exactly to the total. Capture *net of* adverse selection is the job; everything else is the market moving.
- **Buy side (execution)** — work a parent order three ways (take now / TWAP / rest). Scored on implementation shortfall in basis points against the arrival mid.

They share one book on purpose: the orders the execution desk sends arrive as flow the market-making desk has to price.

## The honest-data split (this is the load-bearing design decision)

- **Real:** tickers, and the calibration. `npm run bars` pulls a year of daily bars per name from Yahoo's public chart endpoint and derives annualized vol, Parkinson high–low vol, median volume, and a tick-scaled spread floor into `data/instruments.json`, which records fetch date and bar count. Nothing in that file is hand-set. Six names: SPY, AAPL, NVDA, JPM, TSLA, XOM.
- **Synthetic:** the order book, the flow, and the headlines. No real event is ever claimed to have happened.

**Why not a live quote feed:** free feeds give top-of-book only — no depth, no queue position. A market-making seat built on one degrades into a fill-probability guess, which is exactly the thing the seat is supposed to teach. Real calibration keeps the synthetic book from feeling like a toy. This was chosen deliberately over "live real market data" and should not be quietly revisited without re-reading that trade-off.

## Definition of done (v1) — shipped 2026-09-05

- [x] Price–time priority book with FIFO queue position; cancel/replace costs priority
- [x] Mixed flow: noise, informed (sees fair value early), momentum, three rival makers, an AI institution working parent orders
- [x] Both player seats live, trading the same book
- [x] P&L attribution that reconciles; implementation shortfall; session t-stat and max drawdown
- [x] Risk limits enforced without negotiation — position breach flattens the excess, drawdown breach pulls the line
- [x] Seeded and reproducible: same seed replays the identical tape
- [x] Close-of-session debrief with a verdict sentence, and fair value revealed only after the close
- [x] 66 tests; typecheck and production build green

## Learning layer (2026-09-05)

Three research lanes ran in parallel and landed as Obsidian-visible briefs:

- `JARVIS/wiki/raw/agents/vision/2026-09-05-market-simulator-design-canon.md` — ABIDES/JAX-LOB, Glosten-Milgrom / Kyle / Ho-Stoll / Avellaneda-Stoikov, Hawkes and queue-reactive flow, the square-root impact law, a validation checklist, and the pedagogy literature.
- `JARVIS/wiki/raw/agents/ford/2026-09-05-cash-equities-desk-anatomy-and-screens.md` — the four sell-side seats, the verified Bloomberg mnemonic set, OMS vs EMS, ladder/blotter anatomy from CQG/TT/DAS documentation, hotkey workflow, and the NYSE/Nasdaq auction timetables.
- `JARVIS/wiki/raw/agents/kenny/2026-09-05-us-cash-equities-microstructure-for-simulation.md` — Reg NMS, venue landscape and flow internalisation, order types, tick/lot regime, auctions, LULD, and real per-share fee schedules.

**Evidence layer built alongside:** `npm run realism` measures the simulated tape against the stylised facts of real order books and writes `docs/realism-report.md`. Baseline 18/28 checks across four names; now **41/42 across six**. This is what turned "does it feel real" into a question with an answer.

### What the research changed

1. **The impact rule was teaching the opposite of the truth.** Per-trade `√size` impact is superadditive under splitting — a parent worked as 100 clips cost ~10× a single block, the inverse of the square-root law. The execution seat was being trained to prefer blocks. Impact is now computed once on decayed *net* signed flow: split-invariant by construction, concave for free, guarded by a test.
2. **Rivals quoted around the hidden truth**, making the mid a sufficient statistic for fair value — price discovery cosmetic, adverse selection bounded by requote latency. They now quote around a *noisy* estimate with OU error, Avellaneda-Stoikov-shaped skew, and skew that decays into the close.
3. **Flow toxicity.** Wholesalers internalise most marketable retail flow, so a lit book sees the adversely-selected residual, not the market's distribution.
4. **Fees are a quarter to ~40% of a lit maker's gross revenue** on penny names. Now in the attribution.
5. **The blotter and keyboard entry** were the two missing desk surfaces. Order state follows FIX (OrdStatus vs ExecType as separate fields).
6. **The luck gate**: below |t| = 2 the debrief says so and points at process metrics.

### Applied after the first pass (same day)

7. **Order cancellation** — background liquidity now ages out on a per-order hazard, so the queue ahead of you shrinks by cancellation as well as by trading. Without it the sim was systematically pessimistic about passive fills.
8. **Self-exciting (Hawkes) arrivals** — Fano factor was 1.0 by construction; now 8.8. Baseline discounted by the branching ratio so average volume stays calibrated.
9. **Quote traffic decoupled from trade traffic**, with power-law placement distance. Posting and taking were one draw split by a coin flip, which structurally capped the cancel-to-trade ratio.
10. **The closing auction** — Nasdaq NOII timings (15:50 feed / 15:55 MOC / 15:58 LOC / 16:00 cross), MOC and LOC entry, pro-rata rationing of the heavy side.
11. **Execution benchmarks** — Almgren-Chriss plus take-now and TWAP, costed on the realized tape, so the buy-side seat finally has a reference. "You paid 12bp" is unreadable without "optimal was 7bp".

Harness now **51/54 across six names** (54 checks, up from 28). Two of the checks — Fano and cancels-per-trade — are set by nothing in the model and can genuinely fail. 108 tests.

12. **Counterfactual seed replay** — the debrief replays the identical tape under six quoting widths, then runs the winner across eight neighbouring tapes to separate "a width" from "a coincidence". The seeded RNG existed from commit one and nothing used it; this was the highest-value unexploited asset in the repo, and it is the only real defence against outcome bias.

13. **Calibrated against a REAL tape (2026-09-05).** LOBSTER's free samples *are* still reachable — the React app does not route the legacy paths, but the old `php.lobsterdata.com` host still serves the zips. Found with the browser, not curl. `scripts/calibrate-benchmark.mjs` parses a message/orderbook pair (AAPL 2012-06-21, 400,391 events) and writes `data/benchmark.json`; the harness now prints sim vs real side by side. **The raw data is gitignored — ~110MB and not ours to redistribute.**

The real tape falsified five parameters and exposed one missing mechanism:
- **Order-flow long memory was absent** — real sign ACF decays 0.71/0.36/0.20/0.11/0.07 across lags because institutions split parents; the model ran ONE parent at a time so it collapsed after a lag. Fixed with a pool of up to nine overlapping metaorders.
- **Arrivals ~10x too fast** — calibrated from CONSOLIDATED volume while simulating ONE lit book.
- **Kurtosis ~6x too fat** (news jumps too violent), **cancels/trade 1.9 vs 5.0**, **U-shape too flat**.

Now 59/60 checks. Still differs from the reference day on three: returns too fat-tailed (68 vs 25), immediate sign persistence too weak (0.23 vs 0.71), session too U-shaped (7.0 vs 3.05). Recorded, not tuned away — the interactions are strongly non-linear and fitting one day of one name is overfitting.

14. **Three names, not one (2026-09-05).** AAPL / INTC / GOOG on the same day — 20x price range, INTC tick-constrained at a penny while GOOG quotes 28 ticks. This is what separates a **universal** stylised fact from an **instrument parameter**, and one tape cannot do it:
    - **Universal** (agree within ~2x): cancels/trade 4.98/8.83/5.56 · U-shape 3.05/2.70/3.07 · sign ACF lag1 0.71/0.87/0.74 · size Hill 1.96/1.73/1.60 · top-1% share 0.10/0.15/0.07
    - **Name-specific** (28x range): touch spread 15/1/28 ticks · placement distance 13.5/1/23 ticks

    This **corrected an earlier call**: three deviations had been written off as "fitting one day of one name would be overfitting", but two were universal, so matching them was calibration. Cancels/trade now 4.67 vs 4.98 real; U-shape 4.18 vs ~3.0.

15. **Drill mode (2026-09-05).** Sessions are the exam; drills are the practice. Two drills, both scored on the DECISION not the outcome: **Read the flow** (45s of tape → call how toxic it was; answer MEASURED from realised informed share, never read back off the generating setting) and **Get flat** (start holding size against a clock; scored vs the Almgren-Chriss optimal on the same tape; finishing still holding is the failure). Practice record persists in localStorage, reports pass rate + whether the last 10 beat the previous 10 — process, never an outcome streak.

16. **Real tape (2026-09-05, after Kenneth's feedback "the simulation isn't a simulation; it should be trading when the markets are live").** Three price sources, chosen on the setup screen: **Live** (market open — fair value tracks the real last print via a server-side proxy at `/api/market`), **Replay** (market shut — play back a real session's actual 1-minute path, compressed), **Simulated** (the old behaviour). Verified: Friday 2026-09-04 AAPL 328.02 → 319.97 (-2.45%); a replay opened at 328.02 and finished 320.69 (-2.24%).

    **The price is real; the book stays modelled — and that is not a shortcut.** No free feed carries full depth, and NO feed can give queue position because your order isn't really resting at a venue. A market-making seat is worthless without a queue. This is the honest split and it should not be re-litigated.

    Three honesty details: **no invented headlines on a real tape** (fabricating a reason beside a real move is the one genuinely dishonest thing this could do); **Brownian bridge between real prints**, not linear interpolation (a straight line invents sub-minute structure and lets the informed edge be read off the screen); **instrument re-scaled to the replayed day's realised vol** (the long-run calibration can't know if you picked a violent day).

17. **The retrade, and the practice record (2026-09-05).** The seed mechanic finally pays off on the axis it was built for. Sessions are written to a local record at the close — outcome *and* conduct — and any replayed or simulated tape can be rerun on the identical seed with a side-by-side comparison in the next debrief. Four load-bearing choices:
    - **Process is printed above money**, and a metric with an ambiguous direction carries NO verdict. Wider is correct into toxic flow and lazy into benign flow; uptime that never drops means a maker who never saw a headline coming. Scoring those would make the trader optimise the label instead of the job. Only edge/share, adverse move, passive rate and inventory discipline are scored.
    - The headline names the dangerous case out loud: **more money, worse trading, same tape = a luckier run, not a better one.** That is the session a trader files as a success and repeats.
    - **The width sweep is the yardstick.** The run-to-run delta is reported as a share of the range the six mechanical widths produce on that tape; below a fifth of it the panel says the difference is unreadable. Before the sweep is run it says *unmeasured* rather than asserting a threshold it cannot support.
    - **A live session can never be retraded** and the record marks it so. The seed reproduces the model's draws, not the NYSE — two live runs on one seed are two different days, and comparing them credits the trader with the market's mood. The same rule separates two replays of different dates.

    Also fixed en route: the ask side of a quote replacement **cancelled in the book but never in the blotter**, so every replaced offer left a stale `working` row on the desk surface the project deliberately built. 165 tests; typecheck and production build green.

18. **"Am I getting better?" (2026-09-05).** The record now answers the question it exists for — and the design work was in what it *refuses* to do. There is **no P&L trend line**, and the refusal is printed on the screen: across different tapes, names and lengths, session P&L is dominated by the draw, so a rising line means a good month of tapes. Instead it compares the older half of the record against the newer half on conduct and **per-share** economics (spread net of adverse per share traded, adverse/share, edge/share, passive rate, time over half the limit). Dividing by shares is load-bearing — raw dollars would reward turning the size dial.
    Three guards: **the debrief's luck gate one level up** (Welch's t must clear 2, else the number greys out and it says not separable — a panel that always finds a trend is reading noise back as feedback); **five sessions a side minimum**; and a **confound flag when the instrument mix shifts**, because adverse selection in ticks on a 38%-vol name is not the same quantity as on a 10%-vol one. Direction is per metric, never by sign: adverse falling is good, edge falling is not.

    Also fixed: yesterday's conduct metrics summed BOTH desks for peak position and time-near-limit, but `enforceRisk` cuts `mm.position` alone and never looks at the buy-side book — a trader working a large parent read as near the limit while the desk risk governs was flat. 183 tests.

### Lessons worth keeping (do not re-derive)

- **Calibrate the OUTPUT, not the knob.** Session-shape amplitudes that looked right measured out at 3x the real tape, because self-excitation amplifies them non-linearly.
- **Bursty beats frequent for order-flow persistence.** Firing all nine metaorders often *interleaves* opposite-signed clips from different parents, which DESTROYS the lag-1 sign correlation it was meant to build. Fewer, larger clips that walk several levels print runs of same-signed executions — that is the real mechanism.
- **A knob with a negative feedback loop in it is worse than no knob.** Varying flow toxicity by raising informed ARRIVAL RATE drove realised informed share to ZERO: informed traders fire on a mispricing threshold, so more of them keeps price closer to fair value and the threshold is met less often. Toxicity has to move their EDGE (lower the threshold), not their count.
- **A progress panel that always finds a trend is reading noise back to the trader as feedback.** The default answer on a small, noisy record has to be "not separable yet", and it has to be a first-class answer rather than an empty state. Same reasoning as the session luck gate — the meta-analytic record on feedback is that over a third of interventions REDUCE performance, and the ones that do point attention at outcomes.
- **Measure a conduct metric against the line that is actually enforced.** Not the one that sounds right. `maxPosition` governs the market-making desk only, so summing both desks reported risk where none existed. Check the enforcement code, not the field name.
- **Pair state that must be read together into ONE piece of React state.** The engine is rebuilt in an effect, so on the commit that swaps the config in, every other effect still holds the PREVIOUS engine's snapshot. Guarding "write the session once" on the config object let a retrade pair the new config with the old closed snapshot and log the finished session a second time — silently inflating the count and calling the next run "run 3". The generation counter now travels inside the snapshot state, so the incoherent pair cannot be formed. **Caught by driving the browser, not by 165 passing tests** — the tests exercise the engine, and this lived entirely in React's commit ordering.
- **`next build` clobbers a running `next dev`.** Both write `.next`; the dev server then 404s its own chunks. Same class as the jarvis-ui dev-guard finding, and this repo has no `.next-dev` split — kill the dev server before building, or expect to restart it.
- **Anything expressed in absolute seconds must scale with `sessionSeconds`.** Metaorder horizons were absolute; a 30-min horizon inside a 5-min session never completes, filling the pool with slow parents that grind out flat flow and wash out the intraday shape. The sim was quietly less realistic at short session lengths. A seed-AVERAGED test caught it; single-seed tests on this statistic are noise-dominated.

**Still open:** per-agent latency — a large rewrite the briefs explicitly said to do last, if ever. (Drill mode shipped as item 15; this line was stale.)

## Non-obvious things learned building it (do not re-derive)

- **Never annualize an intraday Sharpe from second-sampled data.** ~5.9m periods a year means sqrt(~2,400x), and every non-flat path pins to the ceiling. Replaced with the session t-statistic (mean/sd × √n), which lands in a readable 0–5 range.
- **A React effect that re-quotes every tick trips React's nested-update guard.** Scheduling a state update from the commit phase on every frame means the counter never resets and throws at 50. The quoting rule belongs in the engine loop, not in a `useEffect` — which is also where it belongs conceptually.
- **A mutable array handed out by `snapshot()` freezes any `useMemo` keyed on it.** The chart never drew until the snapshot returned a fresh slice.
- **Self-trade prevention is required, not optional.** Without it the auto-quote traded against its own resting offer and invented P&L. STP compares *owner*, so the two player desks can still trade with each other — that is the feature.
- **Marketable orders need a price collar** or one clip sweeps the whole book and puts phantom spikes in the tape.
- **A check that cannot fail is not a check.** The first impact test measured a `√size` rule that had been hardcoded into the model — it passed and told us nothing. The imposed checks (U-shape, impact) are now annotated as confirming wiring, not corroborating the model.
- **A liquidity obligation has to be the LAST thing in the step.** A risk-mandated liquidation is the event most likely to exhaust a side of the book, and it runs after the flow — refresh the backstop before it and the step can end one-sided with nothing left to repair it.
- **Thin names are noise-dominated.** JPM prints under 2,000 trades in a 20-minute session; a check that flips between seeds is telling you the estimator is noisy, not that the model changed.

## Open questions

- Does this become an Alt. Ego surface, an Auctus demo artifact, or stay a personal training tool? Currently the third.
- ~~Worth adding a "retrade this seed" flow that shows your two runs side by side?~~ Shipped 2026-09-05 (item 17).
- Options / spread trading as a second instrument class is a large build and is not scoped.

## Kill condition

**Kill check: 2026-12-05.** Kill or shelve if Kenneth has not run at least 10 sessions by then — a training tool nobody trains on is a finished toy, not a project.

As of 2026-09-05 the app counts this itself: the setup screen shows sessions traded, sessions in the last 30 days, and tapes retraded. Before item 17 there was no way to check this condition at all — the kill date would have arrived with nothing to measure. Item 18 adds the second half: at ten sessions the record starts reporting whether conduct is actually moving, so the December check has a quality answer and not only a count.
