<!-- Original brief of agent a380a090517aee112 (Trading Floor: derivatives desks), launched by session 1c3b253d on 2026-10-12, died 23:09 ET when that session ended. Extracted verbatim. -->

Context: Kenneth's Trading Floor sim is at C:\Users\lionelke\Downloads\trading-floor (Next.js, port 3043). It's a two-sided paper-trading simulator with Live/Replay/Simulated price modes, a modelled order book, and a realism harness at 59/60.
Before changing anything, read: its projects/trading-floor.md or README, the engine, the tests, and C:\Users\lionelke\.claude\projects\C--Users-lionelke-Downloads-JARVIS\memory\project_trading_floor_sim.md (traps already paid for: the React nested-update guard, a mutable snapshot, self-trade prevention, the intraday Sharpe).
Kenneth is away until about 21:30 ET tonight, 2026-10-12. Ship complete, no TODOs.
Rules:
- Never `cd`; use absolute paths.
- Don't use claude-in-chrome tools; use the playwright MCP for screenshots.
- Do NOT touch strategies/. Another agent is writing strategies/uber-nba/ in this repo right now.
- DISK: C: has ~3 GB free, shared with other jobs. Avoid npm install unless a dependency is truly missing. Before `next build`, check free space (PowerShell Get-PSDrive C). If it's under 1.5 GB, skip the build, run tests only, and report it. Never delete anything outside this repo's own regenerable build output.

BUILD: a "Derivatives Desks" mode with four desks and institution role-play.

Instruments:
- RATES: SOFR futures, Treasury futures (simple CTD), vanilla IRS (pay/receive fixed, PV from a bootstrapped SOFR curve), basis swap, caps/floors (Black-76), European swaptions (Black-76).
- CONVERTIBLES: convertible bond (bond floor, parity, premium; CRR binomial with Tsiveriotis–Fernandes credit split), plus convert arb (long CB, short delta shares).
- EXOTICS: knock-in/out barriers (Reiner–Rubinstein), cash-or-nothing digitals, arithmetic Asians (MC with a geometric control variate), a simple autocallable (MC).
- XVA: on any client OTC trade, CVA = (1−R)·Σ EE(t_i)·ΔPD_i, with EE by simulation and PD from a CDS-spread hazard rate. Add a simple FVA. Show the XVA charge widening the dealer quote. Inputs: counterparty spread, CSA yes/no, threshold.
- Plus vanilla equity options (Black-Scholes) and index futures.

Roles:
- The player picks an institution.
- SELL SIDE dealers: JPMorgan, Goldman Sachs, Morgan Stanley, Citi, BofA. They quote RFQs, hedge, and run a risk book.
- BUY SIDE clients: BlackRock, Blackstone, PIMCO, Citadel, Bridgewater, plus a generic corporate treasurer. They send RFQs to hedge or express views.
- Kenneth described these the other way round. Label them correctly in the UI.
- Profiles are flavour only: no claims about any real firm's positions or strategies. Footer: "Simulation. Not affiliated with any institution named."

Flow:
- client RFQ → dealer quote (model mid ± spread + XVA) → accept/reject → dealer hedge → live P&L and a risk panel (DV01, delta, gamma, vega, CS01, CVA).
- AI counterparties fill the seat the player doesn't take.
- Each instrument gets a short product card: how it works in ~5 lines, plus a payoff sketch.
- If C:\Users\lionelke\Downloads\JARVIS\os\career\desks\product-spec.json appears (a research agent is writing it), reconcile your instrument list and inputs against it.

Market data:
- In Live mode, fetch real rates from a free public source (NY Fed SOFR, FRED Treasury yields) through a server route.
- Otherwise use a dated static snapshot, labelled with its date in the UI.
- Never present static data as live.

TESTS (in the existing runner):
- Hull reference values where you can cite them
- put-call parity
- cap − floor = swap
- knock-in + knock-out = vanilla
- digital ≈ the call-spread limit
- CB ≥ max(bond floor, parity)
- IRS at the par rate has PV ≈ 0
- MC Asian within 3 standard errors of the control
- CVA = 0 when PD = 0, and CVA increasing in spread
Existing tests and `npm run realism` must still pass.

VERIFY:
- Run the dev server.
- Screenshot the new mode at 1440px and 390px with playwright.
- Click through one full RFQ cycle per desk.
- Commit on a branch named derivatives-desks. Fast-forward main only if every test and the build are green.
- Put the launch command in the README.

FINAL MESSAGE (≤15 lines):
- what shipped
- test counts
- screenshot paths
- how to launch
- known limits