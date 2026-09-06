---
agent: vision
query: Engineering and academic canon behind realistic limit-order-book market simulators, and the design of trading training tools
date: 2026-09-05
mode: litreview
domain: system-design
top_finding: The engine's three load-bearing realism gaps are all one-line-diagnosable — rival MMs quote off the *true* fair value (so the mid is a sufficient statistic for truth and adverse selection is fake), background limit orders never cancel (so queue position is mis-taught), and the per-trade sqrt impact rule is superadditive under order splitting (so the sim actively teaches the wrong execution habit) — and the new stylized.ts impact check cannot fail because the sqrt law was hardcoded into value.ts.
applies_to: [trading-floor, general, jarvis]
connects_to: [finance-career, sales-and-trading, expert-mental-model, gamified-self-development, agentic-evaluation, code-based-world-models, llm-serving-simulation, intelligence-to-profit-conversion]
---

# Market Simulator Design: the Engineering and Academic Canon

## Mode

**litreview** — a landscape survey across four separate literatures (agent-based simulators, market-microstructure theory, point-process order-flow models, and training/feedback psychology), ~30 sources, mapping where consensus sits and where practitioners disagree. A `pulse` would have missed the disagreements, which are where the design decisions live.

`VERIFY:` three claims here are load-bearing and worth an adversarial pass before rewriting code on them: (1) the per-trade `applyOrderFlow` sqrt rule is superadditive under splitting; (2) the `impactExponent` realism check is tautological given `applyOrderFlow`; (3) SPY's `spreadFloorTicks: 2` is a calibration error. (1) and (2) are arithmetic/code-reading and defensible; (3) needs a real quote sample.

## Answer

The `trading-floor` engine is, structurally, a hand-rolled **ABIDES RMSC** — hidden fundamental, noise/value/momentum/market-maker agent mix, Poisson arrivals — which is the right family, not a naive one. Byrd, Hybinette & Balch built the same taxonomy and it is the reference configuration in the standard research simulator [1][2]. It is naive in three specific places, all cheap to fix:

1. **Rival market makers quote around the true fair value**, which pins the observable mid to the hidden truth and makes both price discovery and adverse selection cosmetic.
2. **Background limit orders are never cancelled**, when real order-book message streams are dominated by cancellations and the queue-reactive literature makes cancellation intensity a first-class state-dependent process [12].
3. **Order-flow impact is applied per trade with a sqrt, permanently, with no decay** — which is superadditive under order splitting and therefore penalises exactly the child-order execution behaviour the square-root law says should be free [16][17].

The fourth gap is epistemic. `stylized.ts` is a real advance and most hand-rolled sims never get one — but its impact check tests a regularity that was hardcoded into `value.ts`, and its thresholds are asserted from memory rather than measured against a real tape. Daily Yahoo bars can calibrate **σ** and **ADV** and *nothing else*: every claim the engine makes about spread, depth, arrival intensity, queue dynamics, or cancellation is invented. That is the honest starting position, and it is fixable with one day of free LOBSTER sample data.

On pedagogy the literature is unambiguous and mostly ignored by trading sims: skilled intuition requires a **high-validity environment plus rapid, unequivocal feedback** [26]; over a third of feedback interventions in the meta-analytic record *reduce* performance, specifically those directing attention to the self rather than the task [28]; and the strongest asset already in the codebase — a seeded, replayable RNG — is unused for the one thing that actually defeats outcome bias, which is counterfactual replay of the same tape.

---

## 1. Agent-based market simulators that exist

### ABIDES (2019–20) — the reference implementation

**Byrd, Hybinette & Balch, "ABIDES: Towards High-Fidelity Market Simulation for AI Research," arXiv:1904.12066, SIGSIM-PADS '20** [1]. Open source; the JPMorgan fork `abides-jpmc-public` is maintained.

- **Discrete-event kernel**, not a fixed timestep. Agents send messages; the kernel orders them by timestamp. This is the single biggest architectural difference from a fixed-dt engine.
- **Message protocol modelled on Nasdaq ITCH/OUCH.** Agents place, cancel, modify; the exchange acknowledges. Realistic message semantics, not a shared mutable book.
- **Configurable pairwise agent↔exchange latency plus per-agent computation delay.** This is what makes queue races, latency arbitrage, and stale-quote picking-off real rather than notional. In a fixed-dt loop where everyone acts on the same tick, "being fast" is not a modellable skill.
- **Scale**: tens of thousands of agents.

The RMSC (reference market simulation configuration) mixes noise agents, **value agents**, momentum agents, market makers, and a POV execution agent [2]. The value-agent design is the important part:

> The fundamental price is a discrete-time **mean-reverting Ornstein–Uhlenbeck process**. Value agents arrive on a Poisson process and trade depending on whether the stock is cheap or expensive relative to **their own noisy observation** of the fundamental, with a Bayesian update over that observation. [3]

Two differences from `trading-floor`, one benign and one a defect:

1. Our fundamental is a **jump-diffusion random walk with a stochastic vol regime**, not mean-reverting. Arguably better for a training session where a directional day should be possible. Not a defect.
2. Our informed traders and rival MMs see `value.value` **exactly**. ABIDES agents see `fundamental + N(0, σ_n²)` and Bayesian-update. **This is the defect.** See §2.

What ABIDES gets right that hand-rolled sims miss: (a) event queue over fixed dt, (b) latency as a first-class parameter, (c) message-level cancel/replace semantics, (d) it ships a *realism metrics* companion paper rather than asserting realism [4].

### ABIDES-Gym (2021)

**Amrouni et al., arXiv:2110.14771, ICAIF '21** [2]. Wraps the discrete-event simulator in a Gym interface; the technique is to freeze the kernel between agent decision points so a synchronous loop can drive an asynchronous DES. The freeze/resume trick is also the clean way to let a human UI drive a DES engine.

### JAX-LOB (2023) — the throughput answer

**Frey et al., arXiv:2308.13289, ICAIF '23** [5]. First GPU-native LOB matching engine: the book is fixed-size arrays so matching is `jit`-compilable and vmapped across thousands of parallel books. The transferable lesson: **a fixed-capacity array book with branchless updates is dramatically faster than a Map-of-linked-lists**, paid for with a hard cap on price levels and resting orders. Not needed for one book and one human — note it if we ever want 10,000 seeded replays to build the counterfactual distribution in §5.

### Others worth knowing

- **MbtGym** (Jerome, Sánchez-Betancourt, Savani, Herdegen, ICAIF '23) — RL environments for *model-based* LOB trading (Avellaneda–Stoikov / Cartea–Jaimungal family). The reference implementation of the optimal market-making problem.
- **Generative simulators.** Coletta et al., arXiv:2210.09897 [6] — replace the agent population with one conditional generative model trained on real message data. The current research frontier, and the reason **LOB-Bench** exists [7].
- **Deep Learning Meets Queue-Reactive** (arXiv:2501.08822) — keep the queue-reactive state machine, learn the intensities.
- **Zero-intelligence baselines.** Smith, Farmer, Gillemot & Krishnamurthy, *Quantitative Finance* 3(6), 2003 [8]. The load-bearing finding: a book populated by agents with *no* strategy — just Poisson limit/market/cancel flow — reproduces a surprising amount of real spread and price-diffusion structure. **Implication: some of our "realism" may come from the matching engine, not from agent cleverness.** Useful ablation — turn off informed and momentum, keep noise, see which stylized-fact checks still pass.

### What hand-rolled simulators typically get wrong

1. **No cancellation process.** Real message streams are overwhelmingly placements and cancellations; trades are a small minority of events. A sim where resting liquidity only leaves by execution accretes stale depth and has a queue that only shortens by trading. `agents.ts` has exactly one `book.cancel` call and it belongs to the rival MM.
2. **Memoryless arrivals.** Poisson gives no clustering, no bursts, no trade-sign long memory.
3. **The fundamental is visible to the agents that quote.** Turns price discovery into a fixed point around truth.
4. **No latency and no event ordering.** Everyone acts simultaneously; queue races do not exist.

---

## 2. The market-making models

### Glosten–Milgrom (1985) — spread as the price of adverse selection

**Glosten & Milgrom, *Journal of Financial Economics* 14(1), 1985, 71–100.**

A competitive, risk-neutral, **zero-inventory** market maker faces a stream of traders, a fraction of whom know the terminal value. Zero expected profit forces:

- **ask = E[V | the next order is a buy]**
- **bid = E[V | the next order is a sell]**

The spread is *entirely* adverse selection — it exists with no inventory risk, no cost, no risk aversion. Every trade is a Bayesian signal, so quotes walk toward true value as informed traders trade; prices are a martingale with respect to the MM's information set. **The spread widens with the probability of informed trading and with the informed trader's advantage.** If informed traders are common enough the market shuts down — no quote is safe.

**What it changes in the engine.** This is the fix for the biggest defect. Currently:

```ts
// agents.ts, RivalMarketMaker.requote
const fairTicks = value.value / tick;   // <- the TRUE hidden value
const bid = Math.floor(fairTicks + skewTicks - half);
const ask = Math.ceil(fairTicks + skewTicks + half);
```

Rival MMs quote symmetrically around the truth. Three consequences:

- **The mid is a sufficient statistic for the hidden fair value.** The player's "read the flow to infer value" skill is unlearnable because it is unnecessary — the rivals already published the answer. This is precisely the skill a market-making seat is supposed to build.
- **Adverse selection is muted.** Informed traders only fire when `|fair − touch| > threshold`, and rivals continuously re-pin the touch to fair. The informed edge is bounded by the rivals' half-spread and their requote latency, not by an information advantage. The `adverseSelection` P&L term measures something much smaller than the real thing.
- **Price discovery is fake.** The mid tracks the fundamental because it was placed there, not because flow revealed it.

The incremental fix: give each rival a **belief** `v̂_i` rather than the truth. Initialise `v̂_i = value.value + N(0, σ_obs²)`, σ_obs in units of the name's per-second σ. On each requote, update with a noisy re-observation (slow, small weight) **plus** a flow-driven term — if the last N trades were net buys, shift `v̂_i` up. Quote around `v̂_i`. Now the mid is a *consensus estimate with error*, informed traders have persistent edge, and the player's fills carry real information. A genuine PIN-style quantity also becomes measurable: what fraction of fills were against agents who turned out to be right.

### Kyle (1985) — λ, price impact, and depth as the reciprocal of information

**Kyle, *Econometrica* 53(6), 1985, 1315–1335.**

One risk-neutral **informed** trader who knows `v ~ N(p₀, Σ₀)`; **noise** traders with aggregate order `u ~ N(0, σ_u²)`; competitive risk-neutral MMs who see only aggregate flow `x + u` and price at the conditional expectation.

- Price is **linear in total order flow**: `p = p₀ + λ(x + u)`.
- The informed trader trades linearly in his information: `x = β(v − p₀)`.
- Single auction: `β = (σ_u²/Σ₀)^{1/2}`, **λ = ½(Σ₀/σ_u²)^{1/2}**. Continuous auction: the ½ drops, **λ = (Σ₀/σ_u²)^{1/2}**, constant over time [9]. *(The continuous form is corroborated; the ½ in the single-period version is from memory of Theorem 1 — check before writing it into a formula comment.)*
- **Market depth is 1/λ**: the order flow required to move price one dollar.
- **The informed trader trades slowly on purpose.** He hides in the noise; trading fast reveals him and moves price against himself. This is the origin of the entire optimal-execution literature.

Punchline: **depth is inversely proportional to the private information in the market.** Liquidity is not a property of the venue; it is a function of how scared liquidity providers are.

**What it changes in the engine.**

1. **Our informed traders trade fast and big** (`aggression = min(4, buyEdge/threshold)`, sized up when mispricing is large) — a trader shouting his information. Kyle says the opposite: size proportional to edge but *rate-limited*, spread over time, hiding in noise flow. Fixing this makes informed flow harder to spot, which is the actual skill.
2. **λ gives a principled impact coefficient.** `IMPACT_COEF` is currently a free parameter. Kyle says it scales as `σ_v/σ_u` — volatility over noise-trader volume — both already in `instruments.json`. That turns a magic number into a calibrated one.
3. **It is the right way to make depth respond to regime.** When `volRegime` is high, λ should rise and rivals should quote thinner *size*, not just wider spread. Currently size keys only off inventory.

### Ho–Stoll (1981) and Amihud–Mendelson (1980) — inventory

**Ho & Stoll, *JFE* 9(1), 1981, 47–73.** **Amihud & Mendelson, *JFE* 8(1), 1980, 31–53.**

The complement to Glosten–Milgrom: even with **no informed traders at all**, a dealer needs a spread, because holding inventory is risky and he is risk-averse. Amihud–Mendelson: bid and ask are **monotone decreasing functions of inventory** — the whole quote schedule shifts down as you get longer — with a preferred position toward which quoting pushes you. Ho–Stoll: the dynamic-programming version; the spread decomposes into a risk-neutral component plus an inventory-risk premium, and the *position* of the spread (not its width) does the inventory work.

The clean separation:

- **Spread width** ← adverse selection + inventory risk + order-processing cost.
- **Spread position / skew** ← inventory.

Our rival MMs already do the right *shape* (`skewTicks = −(inventory / (quoteSize·4)) · baseHalfSpreadTicks`, plus size reduction under load) — Amihud–Mendelson in spirit. What is missing is that skew is **not tied to time horizon or volatility**, and Avellaneda–Stoikov says both matter.

### Avellaneda–Stoikov (2008) — the one that matters most

**Avellaneda & Stoikov, *Quantitative Finance* 8(3), 2008, 217–224.** Equations below extracted verbatim from the working-paper PDF, not recalled.

**Model.** Mid is arithmetic Brownian: `dS = σ dW` (arithmetic, deliberately, so exponential utility stays bounded). The dealer maximises **exponential utility** of terminal wealth `−exp(−γ(X_T + q_T S_T))` over horizon `T`. Limit orders at distances `δ^b = S − p^b` and `δ^a = p^a − S` are hit at Poisson intensities decreasing in distance.

**Result 1 — the reservation (indifference) price:**

> `r(s, q, t) = s − q γ σ² (T − t)`

Your personal fair value is the mid, **shifted against your inventory**, scaling with inventory `q`, risk aversion `γ`, **variance** σ², and **time remaining** `T − t`. Long ⇒ reservation price below the mid ⇒ quote lower on both sides ⇒ sell more than you buy. As `t → T` the skew vanishes: inventory you can liquidate at the close carries no risk.

**Result 2 — the intensity form:**

> `λ(δ) = A exp(−k δ)`, where `A = Λ/α` and `k = α K`

with Λ the market-order frequency, α the tail exponent of the market-order size distribution (they cite α ≈ 1.53 for US stocks from Gopikrishnan et al.), and K the coefficient of the logarithmic impact function `Δp ≈ K ln Q`. **`k` is not a free knob** — it is the size-distribution tail index times the impact coefficient. Fix the order-size distribution (§3) and you have derived your own `k`.

**Result 3 — the optimal spread:**

> `δ^a + δ^b = 2 θ₂(s,t) + (2/γ) ln(1 + γ/k)`

around the reservation price, with `2θ₂ = γσ²(T−t)`, i.e.

> **`δ^a + δ^b = γ σ² (T − t) + (2/γ) ln(1 + γ/k)`**

Two components, and the split is the lesson:

- **`γσ²(T−t)`** — the *inventory-risk* term. Widen when vol is high and when the day is long.
- **`(2/γ) ln(1 + γ/k)`** — the *market-microstructure* term, depending only on `k` and risk aversion. It is **independent of inventory**, a direct consequence of the exponential intensity assumption.

**The critical asymmetry:** the *spread is symmetric*, but quoted around a *skewed centre*. Inventory moves where you quote, not how wide. That is the most transferable idea in the paper, and it is the Ho–Stoll separation with formulas attached.

**What A–S changes, concretely.** Current rule:

```ts
const volWiden  = Math.max(1, value.volRegime);
const skewTicks = -(this.inventory / (this.quoteSize * 4)) * this.baseHalfSpreadTicks;
const half      = Math.max(1, this.baseHalfSpreadTicks * volWiden + rng.uniform(-0.4, 0.6));
```

Three mismatches:

1. **Widening is linear in `volRegime`; A–S says the risk term is linear in σ², i.e. quadratic in vol.** A 2× vol regime should widen the inventory term 4×, not 2×. This is exactly the reflex we want the player to internalise.
2. **No time-decay.** `(T − t)` is absent. A real desk flattens skew into the close because the risk horizon shrinks. We have `sessionSeconds`, so `T − t` is free. Adding it makes end-of-day inventory management a learnable skill rather than a rule someone recited.
3. **Skew is scaled by `baseHalfSpreadTicks`, not by `γσ²`.** So a tight rival skews less than a wide rival for the same inventory — backwards. Skew should depend on risk appetite and vol, not on how tight you happen to quote.

Drop-in replacement (tick units, `T−t` in seconds, `σ` = `value.sigmaPerSec` × intraday vol multiplier):

```
reservationTicks = midTicks − q * gamma * sigmaTicks^2 * (T - t)
halfSpreadTicks  = 0.5 * ( gamma * sigmaTicks^2 * (T - t) + (2/gamma) * ln(1 + gamma/k) )
bid = reservationTicks − halfSpreadTicks
ask = reservationTicks + halfSpreadTicks
```

with `k` estimated by fitting `ln(fill rate at distance δ) ≈ ln A − kδ` over a warm-up run — the same regression a real desk runs.

Give each rival a different `γ`: a low-γ rival quotes tight and carries risk; a high-γ rival is jumpy and pulls. The player learns to read *which* rival is on the bid.

**Two caveats.** (a) A–S has **no inventory constraint** — under the closed-form quotes inventory is unbounded, and the paper's infinite-horizon section introduces a bound to keep prices finite. Real desks have hard limits (we have `RiskLimits`). (b) The expansion is asymptotic; **Guéant, Lehalle & Fernandez-Tapia, arXiv:1105.3115** [10] reduce the HJB system to **linear ODEs** with closed-form approximations and **explicit inventory bounds**. That is the paper to implement for a *correct* optimal MM rather than an approximate one.

---

## 3. Realistic order flow generation

### Where Poisson fails

Poisson is memoryless. Real order flow is the opposite in four measurable ways.

1. **Clustering / self-excitation.** Trades beget trades. A market order triggers cancellations, which trigger requotes, which trigger more market orders. Inter-arrival times are **overdispersed** relative to exponential — the Get Real catalogue lists them as exponential, lognormal, *or* Weibull depending on venue [4]; the Hawkes literature attributes the overdispersion to self-excitation.
2. **Trade-sign long memory.** Trade-sign autocorrelation is positive and decays as a **power law over hours**. Lillo & Farmer [11] — the cause is **order splitting**: institutions work a parent in children over a long horizon, so child signs are correlated by construction.
3. **Volatility clustering.** ACF of |returns| positive over days, power-law decay with exponent β ∈ [0.2, 0.4] [4][15].
4. **Endogeneity.** A large, contested fraction of activity is reaction to other activity rather than to news.

### Hawkes processes

**Hawkes (1971), *Biometrika* 58(1); for finance, Bacry, Mastromatteo & Muzy, arXiv:1502.04592** [13].

Intensity is a baseline plus a decaying kick from every past event:

```
λ(t) = μ + Σ_{t_i < t} φ(t − t_i)
```

With an exponential kernel `φ(t) = α e^{−β t}` the intensity satisfies an ODE and simulates with **a single accumulator per stream** — cheap enough for a fixed-dt loop, no rewrite required:

```
excite *= Math.exp(-beta * DT_SEC);          // decay
lambda  = mu + excite;                        // current intensity
n       = rng.poisson(lambda * DT_SEC);       // draw
excite += n * alpha;                          // each event kicks the intensity
```

~5 lines, and it buys bursty flow, overdispersed inter-arrivals, volatility clustering **as an emergent property** rather than a hardcoded OU regime, and fat-tailed aggregated returns without a jump term. **Stability: `α/β < 1`**, else the intensity explodes. Real branching-ratio estimates run 0.6–0.9, which is why real markets are so bursty.

**Multivariate** is the destination: buy-market-orders excite buy-market-orders (splitting → sign long memory), excite sell-side cancellations (liquidity withdrawal), and cross-excite the opposite side (mean reversion). Start 2-d (buy/sell aggressive flow) with mutual excitation; sign long memory arrives free and the ad-hoc `momentum` agent — currently doing that job by hand — can likely be retired.

### The queue-reactive model

**Huang, Lehalle & Rosenbaum, *JASA* 110(509), 2015, 107–122; arXiv:1312.0563** [12].

Split time into periods where the reference price is constant. Within a period, treat the book as a **Markov queueing system** where limit-arrival, cancellation, and market-order intensities at each level **depend only on the current book state** (queue sizes). Model reference-price changes separately, triggered by queue depletion at the touch.

Two things it has that we do not:

- **Cancellation is a state-dependent process.** `λ_cancel(level, queue size)` — big queues shed orders faster in absolute terms. Our background agents have no cancellation at all.
- **Fill probability conditional on queue position** becomes correct, because the queue ahead shrinks by *cancellation* as well as execution. In our engine the queue ahead only shrinks by execution, so the `queueAheadBid`/`queueAheadAsk` readout **systematically understates the value of queue position**. We are teaching the player to be more pessimistic about passive fills than reality warrants.

"Queue-reactive lite" inside the current loop: attach a lifetime to every background limit order, drawn from an exponential whose rate depends on distance from the touch (far orders die faster in relative terms; touch orders are stickier), plus a bump in cancellation rate when the same-side queue is very large or the mid moves away. ~40 lines.

### Cont–Stoikov–Talreja

**Cont, Stoikov & Talreja, *Operations Research* 58(3), 2010, 549–563; arXiv:0812.0187** [14].

A continuous-time Markov chain for the whole book: limit orders arrive at rate `λ(i)` (i = distance from opposite best), market orders at `μ`, cancellations at `θ · (queue size)`. Because it is a Markov chain you can compute analytically — the probability the mid moves up before down given the current book, the probability a limit order at the touch executes before the mid moves, the time-to-fill distribution.

Even unimplemented, this paper names **the right conditional quantities to show the player**. "Given current book imbalance, P(mid ticks up before down) = 0.71" is computable, honest, and teachable — and it is the actual content of "reading the book." Surfacing it post-hoc in the debrief (*you quoted here; the book said 0.71 up*) is a far better teaching signal than P&L.

Note the CST cancellation form: **rate proportional to queue size**, i.e. constant hazard per resting order. The simplest correct thing, and the first to implement.

### Order size and price placement distributions

Both are power laws; both are cheap fixes.

- **Market order sizes**: `P(x) ~ x^{−(1+μ)}`, `1+μ ≈ 2.3–2.7` [4].
- **Limit order sizes**: `1+μ ≈ 2` [4].
- **Limit order price placement relative to best**: `P(Δ) ~ Δ^{−(1+μ)}`, `1+μ ≈ 1.6` [4]. Our noise traders place at `mid ± max(1, int(0,3))` ticks — uniform over four ticks. Real placement has a heavy tail out to hundreds of ticks. This is why our book has no deep structure.
- **Time-to-cancel / time-to-fill**: power law, `1+μ ∈ [1.3, 1.6]` [4].
- **Book volumes per level**: gamma-distributed [4].

Our `rng.lotSize` — a 3-piece uniform mixture — has *a* tail but bounded at 12× typical. A Pareto tail is unbounded. The difference matters exactly at the moment that matters: the print that runs you over.

### Market impact — the square-root law

The most important empirical regularity in this section, and the one currently modelled backwards.

**Tóth et al., *Physical Review X* 1, 021006 (2011); arXiv:1105.1694** [16]. **Almgren, Thum, Hauptmann & Li, *Risk*, 2005** [17].

The permanent impact of a **metaorder** (a parent of total size Q worked over time) scales as

```
ΔP ≈ Y · σ · (Q / V)^δ
```

with V daily volume, σ daily volatility, and **δ ≈ 0.5** (Tóth) or **δ = 3/5** (Almgren, who explicitly rejects the square root on Citigroup desk data). Consensus: "concave, exponent 0.4–0.7." Tóth's mechanism: the *latent* order book is V-shaped and vanishes at the current price, so liquidity is critically scarce exactly where you trade.

**Crucial scope condition: the law is about metaorders, not individual trades.** A 1%-of-ADV parent moves price by roughly `σ·√0.01 = 0.1σ` *regardless of how you chop it up*. Splitting does not save you on permanent impact; it saves you on temporary/spread cost.

**Our engine applies it per trade, and that is a defect.** From `value.ts`:

```ts
applyOrderFlow(side, qty, typicalLot) {
  const units = Math.sqrt(Math.max(1, qty) / Math.max(1, typicalLot));
  this.pendingJump += direction * IMPACT_COEF * this.sigmaPerSec * units;
}
```

Take a parent of Q shares. As **one** trade: impact `∝ √Q`. As **N children** of `Q/N`: `N · √(Q/N) = √N · √Q`.

**Splitting a parent into 100 clips produces 10× the permanent impact of trading it as one block.** That is the exact inverse of the empirical law, and it is not subtle: the PM seat is being trained to prefer blocks over working an order, which is the opposite of what every buy-side desk does, and `computeShortfall` will faithfully report that the block was cheaper.

The fix is a **propagator (transient-impact) model** — Bouchaud, Gefen, Potters & Wyart, *Quantitative Finance* 4(2), 2004 [18]:

```
price_t = Σ_{s<t}  G(t − s) · sign_s · f(q_s)   +  noise
```

with `f(q) = q^{0.25…0.5}` and `G(τ)` a **decaying** kernel, `G(τ) ~ τ^{−β}`. The decay makes a sequence of correlated same-sign child orders sum to a *concave* total impact instead of a superadditive one — the mathematical counterpart of "the book refills." Bouchaud et al.'s point is that propagator decay and trade-sign long memory are tuned against each other to keep prices diffusive rather than trending.

Practical version: keep an impact accumulator that **decays exponentially** each step (same shape as the Hawkes excitation), add `sign · f(q)` per trade, and add the *accumulator* into the mid. Split a parent 100 ways and the decay eats most of it. ~15 lines, replaces `applyOrderFlow`.

---

## 4. Calibration and validation

### How the field calibrates

1. **Moment matching / SMD.** Compute stylized-fact statistics on real data, simulate, minimise a distance between moment vectors. Cheap, brittle to the choice of moments.
2. **Bayesian optimisation over the moment distance.** arXiv:2112.03874 — treats the simulator as an expensive black box, which it is.
3. **Simulation-based inference with neural density estimators.** arXiv:2311.11913 — learn the posterior over simulator parameters given an observed tape. State of the art; overkill for us.

**The honest statement about our data.** `data/instruments.json` is Yahoo daily bars. From daily bars you can calibrate **σ** and **ADV**, and that is the complete list. `arrivalsPerSecond: 15.526` for SPY encodes *an assumption about average trade size*, not a measurement, and everything downstream (spread, depth, queue length, cancellation rate, fill probability, time-to-fill) is invented. `spreadFloorTicks: 2` for SPY is very likely wrong — SPY quotes a penny wide with large size essentially continuously; a 2-cent floor makes the most liquid instrument on the board artificially profitable to make markets in. *(Verify with one real quote sample before changing.)*

**The unblocking fix:** one day of real message data. **LOBSTER** publishes free sample days (message + orderbook CSVs) in the format the research tooling expects; **LOB-Bench** consumes LOBSTER format directly [7]. One day of one ticker gives real spread distribution, depth, inter-arrival times, cancellation rates, order sizes, and a real benchmark for every check below. Until then every threshold in `stylized.ts` is a remembered number.

### The validation checklist

Reference catalogue: **Vyetrenko et al., "Get Real: Realism Metrics for Robust Limit Order Book Market Simulations," arXiv:1912.04941** [4]. Its own conclusion is worth internalising: *"there are still significant discrepancies between simulated markets and real ones."* Nobody has solved this. A failed check is information, not a bug.

The companion is **LOB-Bench (Nagy et al., ICML 2025; arXiv:2502.09172)** [7], whose *methodology* is the right one even though it targets generative models: compare **distributions**, not point statistics; measure **unconditional and conditional** distributions; use L1/total-variation (Freedman–Diaconis binning) and Wasserstein-1; add a **discriminator score** (ROC-AUC of a classifier trained to separate real from simulated windows). Their scoring is comparative — **no pass/fail thresholds** — which is the honest posture and the one to adopt.

**A. Returns** (sample the mid at 1s and 60s)

| # | Statistic | Expectation | Accept | Failure means |
|---|---|---|---|---|
| A1 | Excess kurtosis of log returns | Strongly positive, growing at finer sampling; **aggregational Gaussianity** — should fall toward 0 as you aggregate to daily [15] | 1s excess kurtosis > 3, monotone decreasing 1s → 60s → session | Fat tails come only from the news jump, not from vol dynamics |
| A2 | ACF of raw returns, lags 1–20 | ≈ 0 beyond ~20 min [4][15]; **but negative at lag 1 at trade scale** — bid-ask bounce | abs(ρ(k)) < 0.05 for k ≥ 5 at 60s; ρ(1) < 0 at trade scale | Positive return ACF is free directional money; momentum agents may be creating it |
| A3 | **Roll effective spread** vs quoted | Roll (1984): `c = √(−cov(Δp_t, Δp_{t−1}))`, effective spread = 2c [19] | Within ±30% of median quoted spread | Roll ≫ quoted ⇒ mid moves for reasons other than the spread, impact too big. Roll ≈ 0 ⇒ no bounce, trades are not alternating |
| A4 | ACF of abs(returns), lags 1…100 | Positive, **power-law decay, β ∈ [0.2, 0.4]** [4][15] | Fit `log ACF ~ −β log lag`; β ∈ [0.1, 0.6], R² > 0.7 | Vol clustering is a hand-tuned OU regime, not emergent |
| A5 | Volume–volatility correlation | Positive [4] | r > 0.3 across 1-min bins | |
| A6 | Return–volatility (leverage) | Negative for equities [4] | r < 0 | Currently impossible — symmetric jumps. Low priority for a trainer |

**B. Order flow**

| # | Statistic | Expectation | Accept | Failure means |
|---|---|---|---|---|
| B1 | **Fano factor** of event counts per 1s bin | Poisson ⇒ **exactly 1**. Real ⇒ ≫ 1 | Fano > 3 | *The sharpest test of whether Hawkes is needed.* Our engine scores ≈ 1.0 today by construction |
| B2 | Inter-arrival distribution | Not exponential — Weibull/lognormal [4] | KS rejects fitted exponential; CV > 1 | Same finding, different lens |
| B3 | Trade-sign ACF, lags 1…1000 | Positive, **power-law `C(τ) ~ τ^{−γ}`, γ ≈ 0.5** [11] | Fit γ ∈ [0.2, 0.9], R² > 0.7 | A lag-1 > 0.05 check passes on any momentum agent; the *decay* is the real test and requires order splitting |
| B4 | Market order size tail (**Hill estimator**, top 5%) | Power law, `1+μ ≈ 2.3–2.7` [4] | Hill α ∈ [1.5, 3.0] | `rng.lotSize`'s bounded 12× cap fails — bounded support has no tail index |
| B5 | Limit placement distance from best | Power law, `1+μ ≈ 1.6` [4] | Hill α ∈ [1.0, 2.5]; 95th pct ≫ 3 ticks | Our uniform 1–3 tick placement fails hard. 5-line fix |
| B6 | Time-to-cancel | Power law, `1+μ ∈ [1.3, 1.6]` [4] | Exists at all | No background cancellations exist — not even measurable |
| B7 | Message mix | Cancels ≫ trades | cancels/trades > 5 | Same |
| B8 | Depth per level | Gamma-distributed [4] | Visual/KS | |

**C. Book and impact**

| # | Statistic | Expectation | Accept | Failure means |
|---|---|---|---|---|
| C1 | **OFI → Δmid regression** | Cont, Kukanov & Stoikov, *J. Financial Econometrics* 12(1), 2014 [20]: short-horizon price changes approximately **linear in order flow imbalance**, high R² | Regress Δmid (1s bins) on OFI; slope > 0, R² > 0.2 | If the book does not predict the next tick, showing a ladder teaches nothing. **This check validates the entire UI** |
| C2 | **Metaorder impact exponent** | Concave, δ ∈ [0.4, 0.7] [16][17] | Fit `ΔP/σ ~ (Q/V)^δ` **on parent orders only** | See warning below |
| C3 | Impact **decay** after the metaorder ends | Substantial reversion toward a permanent level below peak | Peak-to-permanent ratio > 1 | Our model has *zero* decay — permanent = peak by construction |
| C4 | Spread distribution | Median and IQR vs the real ticker | Within ±1 tick of LOBSTER benchmark | Where `spreadFloorTicks` gets falsified |
| C5 | Book imbalance distribution | Roughly symmetric, fat at extremes | vs benchmark | |

> **Warning on C2 — the load-bearing methodological point.** Our `impactExponent` check fits `log|impact| ~ a + b·log(size)` on **individual trades**, while `applyOrderFlow` **hardcodes** `impact ∝ √(qty/typicalLot)` into fair value. The check reports `b ≈ 0.5`, passes, and tells us nothing: the answer was built into the mechanism and then measured for. **A validation metric that cannot fail is not a validation metric.** Same class of defect as regression tests that cannot fail. Two fixes, do both: (i) measure impact on *metaorders*, an emergent aggregate nobody hardcoded; (ii) make the mechanism a propagator with decay, so concavity is *produced* by the kernel interacting with trade-sign correlation rather than asserted.

**D. Intraday**

| # | Statistic | Expectation | Accept |
|---|---|---|---|
| D1 | Volume by session decile | U-shaped; heaviest at open and close [4][21] | `uShapeScore` > 1.2 — keep it, it is correct |
| D2 | Spread by session decile | Wide at open, tightening (more L-shaped than U in modern US equities) | Decile-1 spread > median |
| D3 | Volume–spread correlation intraday | Negative [4] | r < −0.2 |

Theory for D1/D3: **Admati & Pfleiderer, *Review of Financial Studies* 1(1), 1988, 3–40** — discretionary liquidity traders cluster to trade with each other, informed traders follow the liquidity, and the concentration is endogenous. Our `sessionShape` imposes it exogenously, which is fine for a trainer but means D1 is another check that cannot fail. Say so in the code comment.

**E. The two aggregate tests**

- **E1 — Discriminator AUC** [7]. Feature vector per 1-minute window (spread mean/sd, return kurtosis, trade count, signed volume, imbalance mean/sd, cancel rate). Train logistic regression to separate real from simulated windows. **Accept: ROC-AUC < 0.7.** At 0.99 the tape is trivially identifiable; at 0.5 it is indistinguishable on those features. One function, and it subsumes half the table.
- **E2 — Strategy transfer.** Tune a simple strategy (a fixed-width auto-quoter) to optimality in config A, run it unchanged in config B (different agent mix, different vol regime). If P&L collapses, the sim's "optimal" behaviour is config-specific and will not transfer to a human's real intuitions either. The closest thing to a transfer test available without live money.

**Reporting discipline.** Every check: value, benchmark, and a **bootstrap CI over seeds**. A single-seed session is one draw. LOB-Bench reports bootstrapped 99% CIs and IQ-means [7]; do the same — 50 seeds, median and spread. A check that passes on seed 12345 and fails on 12346 has told you the check is noise-dominated, which is itself a finding.

---

## 5. Pedagogy: what makes a trading sim teach

### The governing result

**Kahneman & Klein, "Conditions for Intuitive Expertise: A Failure to Disagree," *American Psychologist* 64(6), 2009, 515–526** [26]. Two adversaries agreed on the boundary conditions for trustworthy expert intuition:

1. **A high-validity environment** — stable, learnable regularities linking cues to outcomes.
2. **Adequate opportunity to learn them** — prolonged practice with **rapid and unequivocal** feedback.

Applied honestly to our two seats, this yields a sharp design conclusion:

- **The market-making seat is a high-validity environment.** The regularity (quote wider when vol is high, skew against inventory, avoid getting picked off) is real and stable, and feedback arrives **per fill** — hundreds to thousands of trials per session, each with an unambiguous 30-second adverse-selection mark. Genuinely teachable in a sim.
- **The directional/PM seat is a low-validity environment at session scale.** A session yields a handful of independent directional bets, each dominated by noise. The Kahneman–Klein condition is not met. **A sim that scores this seat on P&L is not teaching trading; it is running a slot machine and calling the payout a grade.**

**This should shape the product.** The MM seat gets deep scoring, drills, repetition. The PM seat should be scored on **execution quality against a benchmark** (shortfall vs arrival, vs VWAP, vs a TWAP counterfactual) — which *is* high-validity and high-trial-count — and explicitly **not** on whether the direction was right. `computeShortfall` is the right instrument. Do not put a P&L leaderboard next to it.

### The known failure modes

**1. Rewarding luck.** The direct attack is **counterfactual replay against the same seed**, and the mechanism already exists — `Rng` is a seeded mulberry32 and every session is reproducible. This is the most valuable unexploited asset in the codebase. In the debrief:

> *"At 10:47 you widened to 4 ticks. On this same tape with a 2-tick quote you'd have made $1,240 more and carried 1,800 more shares into the 11:03 print. Across 200 seeds from this family: median +$310, 5th pct −$2,900."*

That is a **decision** score computed over a distribution, not an outcome score. It directly attacks **outcome bias** — Baron & Hershey, *JPSP* 54(4), 1988 [22].

Second mechanism, already half-built: `intradaySharpe` is deliberately not annualised and lands in a readable 0–5 range. **Use it as a gate on the language of the debrief.** If |t| < 2, the headline must say *"this session is not distinguishable from luck"* — not "solid day." Never show P&L without the t-stat beside it. This single rule does more for the training goal than any additional realism.

**2. Feedback that arrives too late or too noisily.** **Kluger & DeNisi, *Psychological Bulletin* 119(2), 1996, 254–284** [28] — 607 effect sizes, 23,663 observations. Mean effect d = 0.41, **but over one third of feedback interventions *decreased* performance.** Feedback Intervention Theory attributes the damage to feedback directing attention to the **self** (score, rank, ego) rather than the **task**.

- **Bad (self-directed):** a big P&L number, a rank, a streak, a grade, a leaderboard.
- **Good (task-directed):** *"You left your bid at the touch for 8 seconds after the vol regime doubled. Three of your last five fills were against informed flow. Your average adverse mark on those was −2.3 ticks."*

`computeDeskStats` already yields `passiveRate`, `avgEdgeTicks`, `avgAdverseTicks`. Surface those as the primary readout; demote P&L.

**3. Habits that do not transfer.** **Salas, Bowers & Rhodenizer, *International Journal of Aviation Psychology* 8(3), 1998, 197–208** [27]: the community **over-relies on physical fidelity** and under-invests in instructional features — scenario design, performance measurement, guided feedback, debrief. A more realistic simulator is not automatically a better trainer.

Sharper: **Hogarth, Lejarraga & Soyer, *Current Directions in Psychological Science* 24(5), 2015, 379–385** [24]. Inference has two settings — where you *learn* and where you *apply*. A **kind** environment matches them; a **wicked** one mismatches, and the mismatch is invisible from inside. **A simulator with a defect is a wicked learning environment by construction, and worse than no simulator, because it builds confident wrong intuitions.** The per-trade impact rule is a live example: it teaches "blocks are cheaper than working an order," which is confidently, precisely wrong.

**4. Gamification that trains gambling.**

- **Barber, Huang, Odean & Schwarz, "Attention-Induced Trading and Returns: Evidence from Robinhood Users," *Journal of Finance* 77(6), 2022, 3141–3190** [23]. Robinhood users herd more than other retail investors, driven partly by inexperience and partly by **app features themselves** (isolated using platform outages). Extreme herding episodes are followed by negative average returns. *(Abstract not retrievable — 403 on Wiley and SSRN — so direction only, no figure.)*
- **Barber & Odean, "Trading Is Hazardous to Your Wealth," *JF* 55(2), 2000** — high-turnover retail accounts substantially underperform after costs.

Prohibitions that follow:

- **Never reward trade count, action, or streaks.** A variable-ratio reward over random P&L is the textbook gambling reinforcement schedule.
- **Never celebrate a win without the t-stat.**
- If you want a streak mechanic, make it about **process** — "12 consecutive sessions flattened before the close," "20 sessions with adverse mark under 1 tick." The transferable half of the Finch/Duolingo shape is *streaks on behaviour*; in a trading context, streaks on outcomes are actively harmful.

**5. The debrief is where the learning happens.** **Tannenbaum & Cerasoli, *Human Factors* 55(1), 2013, 231–245** [25] — 46 studies; debriefing groups outperform controls by roughly **25%**, and the effect is bolstered by **structure and facilitation**. An unstructured "here's your P&L" screen is not a debrief.

Fixed template for `Debrief.tsx`, every session, in this order:

1. **What the tape actually did** (fair value vs mid, revealed after the fact — the one place showing hidden state is legitimate, and a powerful teaching moment).
2. **Your three highest-leverage decision points**, auto-selected as the moments of largest |Δ(P&L path)| or largest inventory swing — *not* the biggest wins.
3. **Counterfactual for each**, over a seed family.
4. **Process metrics**: passive rate, avg edge, avg adverse, time-at-touch, max inventory as % of limit.
5. **One named habit to change next session.** Exactly one.
6. **P&L, last, with the t-stat.**

**6. Deliberate practice needs drills, not sessions.** **Ericsson, Krampe & Tesch-Römer, *Psychological Review* 100(3), 1993, 363–406** [29]: deliberate practice is *not* performance. It is task-specific, at the edge of current ability, with immediate informative feedback, repeated with refinement.

Build **drills** as first-class alongside sessions:

- *Adverse-selection drill*: fixed 60-second bursts, informed-trader density randomised, one question after each — "was that flow informed?" Immediate ground truth. Hundreds of trials per hour. Exactly the high-validity, rapid-feedback structure Kahneman & Klein require, and where the intuition actually forms.
- *Inventory drill*: start at −8,000 shares with 4 minutes left. Get flat. Scored against the A–S optimal trajectory.
- *Vol-regime drill*: regime shifts silently; scored on time-to-widen.

Sessions are the exam. Drills are the practice. Most trading sims ship only the exam and then wonder why nobody improves.

---

## How this connects to the wiki

- **Strengthens** [[finance-career]] and [[sales-and-trading]] — the first microstructure-theory brief in the vault; the S&T track had macro and behavioural inputs but no market-mechanics layer.
- **Strengthens** [[expert-mental-model]] — Kahneman–Klein's validity conditions are the *empirical* precondition for the claim that expert decision logic can be elicited and encoded. Market making is a domain where the EMM exists and is learnable; discretionary directional trading at session scale largely is not.
- **Contradicts, in scope,** [[gamified-self-development]] — the Finch/Duolingo streak-and-reward shape is right for Alt. Ego's self-development loop and **wrong** for a trading trainer, where variable-ratio outcome rewards train gambling. That page should carry a domain caveat.
- **Strengthens** [[agentic-evaluation]] and [[intelligence-to-profit-conversion]] — "measure the decision, not the outcome" and "a metric that cannot fail is not a metric" are the same arguments in a non-LLM domain. Adds an instance to the [[eval-safety-gap]] proxy-target-divergence cluster.
- **Parallels** [[code-based-world-models]] and [[llm-serving-simulation]] — same epistemic problem (an executable simulator as a world model validated by deterministic checks), different substrate. The LOB-Bench discriminator-AUC methodology is directly portable.
- **New pages worth writing:** [[market-microstructure-canon]] (the Glosten-Milgrom / Kyle / Ho-Stoll / Avellaneda-Stoikov spine with formulas); [[simulator-validation-stylized-facts]] (the §4 checklist as a reusable artifact, generalising past LOBs to any simulator JARVIS builds); [[feedback-design-for-skill]] (Kluger–DeNisi, Kahneman–Klein, Hogarth, Ericsson, Tannenbaum — applies to the trading sim, to Alt. Ego's Higher-Self pathway, and to the JARVIS lessons ledger itself).

---

## Where we're uncertain

- **The `trading-floor` repo moved mid-read.** `stylized.ts`, `applyOrderFlow`, `sessionShape`, and `ctx.activity` appeared between the first and second passes. Findings are against the state at ~15:10 ET, 2026-09-05, commit `e46cd9d`. Re-verify the impact and rival-MM claims against HEAD.
- **Kyle's single-period λ = σ_v/(2σ_u)** is from memory of Theorem 1; the continuous-auction form is corroborated. Check the ½ before writing a formula comment.
- **Roll's effective-spread estimator**: confident in `c = √(−cov(Δp_t, Δp_{t−1}))`, but the factor-of-2 convention differs across textbook restatements.
- **The Barber et al. abnormal-return magnitude** after herding events — 403 on Wiley and SSRN. Direction confirmed, number not retrieved. Do not quote a figure.
- **Impact exponent disagreement is real, not resolvable.** Tóth says 1/2; Almgren explicitly rejects 1/2 for 3/5. Any acceptance band is a judgment call; state it as one.
- **A–S formulas verified verbatim** from the working-paper PDF (Oct 2006, Cornell hosting). The published version should be identical, but the preprint is what was read.
- **`spreadFloorTicks: 2` for SPY** — the claim that SPY quotes a penny wide is well-established practitioner knowledge but was not measured. Verify with one quote sample.
- **Unverified**: whether `arrivalsPerSecond` assumes a fixed average trade size. Inferred from the ADV magnitude; check `scripts/fetch-bars.mjs`.

## If Kenneth wants to push further

1. **Get one day of LOBSTER sample data and run the §4 checklist against it.** Everything here is a hypothesis until there is a real tape to score against. A two-hour job that converts the entire validation layer from asserted to measured.
2. **Second pass on optimal execution** — Almgren–Chriss (2000), Cartea–Jaimungal, Obizhaeva–Wang. The PM seat has a scoreboard (`computeShortfall`) but no *normative benchmark*. "You paid 12bp" is meaningless without "the optimal schedule on this tape cost 7bp." That is the buy-side equivalent of what A–S gives on the sell side, and the missing half of the product.

---

## Sources

Accessed 2026-09-05. Tiers: **primary** (paper / spec / source), **trade** (established practitioner writing), **scraped** (blog / summary / vendor).

1. **Byrd, Hybinette & Balch, "ABIDES: Towards High-Fidelity Market Simulation for AI Research."** arXiv:1904.12066 (SIGSIM-PADS '20, DOI 10.1145/3384441.3395986). Primary.
2. **Amrouni, Moulin, Vann, Vyetrenko, Balch & Veloso, "ABIDES-Gym."** arXiv:2110.14771 (ICAIF '21). Source of the RMSC agent taxonomy. Primary.
3. **ABIDES value-agent mechanism** — mean-reverting OU fundamental, Poisson arrivals, noisy observation + Bayesian update. Corroborated across ABIDES-derived papers; not read from source. Scraped. **Verify in `abides-jpmc-public/.../value_agent.py` before relying on parameter details.**
4. **Vyetrenko, Byrd, Petosa, Mahfouz, Dervovic, Veloso & Balch, "Get Real: Realism Metrics for Robust Limit Order Book Market Simulations."** arXiv:1912.04941. §§2.2–2.6 supply nearly every expectation in the §4 table. Primary.
5. **Frey, Li, Nagy, Sapora, Lu, Zohren, Foerster & Calinescu, "JAX-LOB."** arXiv:2308.13289 (ICAIF '23). Primary.
6. **Coletta et al., "Learning to simulate realistic limit order book markets from data as a World Agent."** arXiv:2210.09897. Primary.
7. **Nagy, Frey, Li, Sarkar, Vyetrenko, Zohren, Calinescu & Foerster, "LOB-Bench."** arXiv:2502.09172 (ICML 2025, PMLR 267:45437–45460). Metric list, L1/Wasserstein-1, discriminator ROC-AUC, bootstrapped CIs, no pass/fail thresholds. Primary.
8. **Smith, Farmer, Gillemot & Krishnamurthy, "Statistical theory of the continuous double auction," *Quantitative Finance* 3(6), 2003, 481–514.** Zero-intelligence baseline. Primary.
9. **Kyle, "Continuous Auctions and Insider Trading," *Econometrica* 53(6), 1985, 1315–1335.** Primary (formulas cross-checked against secondary summaries, not read line-by-line).
10. **Guéant, Lehalle & Fernandez-Tapia, "Dealing with the Inventory Risk."** arXiv:1105.3115 (*Mathematics and Financial Economics* 7(4), 2013). HJB → linear ODEs, closed-form quotes with explicit inventory bounds. Primary.
11. **Lillo & Farmer, "The Long Memory of the Efficient Market," *Studies in Nonlinear Dynamics & Econometrics* 8(3), 2004.** Primary (γ ≈ 0.5 is the widely-reported value — worth a direct check).
12. **Huang, Lehalle & Rosenbaum, "The Queue-Reactive Model," *JASA* 110(509), 2015, 107–122.** arXiv:1312.0563. Primary.
13. **Bacry, Mastromatteo & Muzy, "Hawkes processes in finance," *Market Microstructure and Liquidity* 1(1), 2015.** arXiv:1502.04592. Primary.
14. **Cont, Stoikov & Talreja, "A Stochastic Model for Order Book Dynamics," *Operations Research* 58(3), 2010, 549–563.** arXiv:0812.0187. Primary.
15. **Cont, "Empirical properties of asset returns: stylized facts and statistical issues," *Quantitative Finance* 1(2), 2001, 223–236.** Primary.
16. **Tóth, Lempérière, Deremble, de Lataillade, Kockelkoren & Bouchaud, "Anomalous price impact and the critical nature of liquidity," *Physical Review X* 1, 021006 (2011).** arXiv:1105.1694. Primary.
17. **Almgren, Thum, Hauptmann & Li, "Direct Estimation of Equity Market Impact," *Risk*, 2005.** Rejects the square root in favour of a 3/5 power. Primary.
18. **Bouchaud, Gefen, Potters & Wyart, "Fluctuations and response in financial markets," *Quantitative Finance* 4(2), 2004, 176–190.** The propagator / transient-impact model. Primary (cited from knowledge).
19. **Roll, "A Simple Implicit Measure of the Effective Bid-Ask Spread," *Journal of Finance* 39(4), 1984, 1127–1139.** Primary (**check the factor-of-2 convention**).
20. **Cont, Kukanov & Stoikov, "The Price Impact of Order Book Events," *Journal of Financial Econometrics* 12(1), 2014, 47–88.** Primary (cited from knowledge).
21. **Admati & Pfleiderer, "A Theory of Intraday Patterns," *Review of Financial Studies* 1(1), 1988, 3–40.** Primary (cited from knowledge).
22. **Baron & Hershey, "Outcome bias in decision evaluation," *JPSP* 54(4), 1988, 569–579.** Primary (cited from knowledge).
23. **Barber, Huang, Odean & Schwarz, "Attention-Induced Trading and Returns," *Journal of Finance* 77(6), 2022, 3141–3190.** DOI 10.1111/jofi.13183. Citation verified; **abstract not retrievable (403)**.
24. **Hogarth, Lejarraga & Soyer, "The Two Settings of Kind and Wicked Learning Environments," *Current Directions in Psychological Science* 24(5), 2015, 379–385.** Verified. Primary.
25. **Tannenbaum & Cerasoli, "Do Team and Individual Debriefs Enhance Performance? A Meta-Analysis," *Human Factors* 55(1), 2013, 231–245.** ~25% advantage; structure and facilitation bolster it. Verified. Primary.
26. **Kahneman & Klein, "Conditions for Intuitive Expertise: A Failure to Disagree," *American Psychologist* 64(6), 2009, 515–526.** PMID 19739881. Verified. Primary.
27. **Salas, Bowers & Rhodenizer, "It Is Not How Much You Have but How You Use It," *International Journal of Aviation Psychology* 8(3), 1998, 197–208.** DOI 10.1207/s15327108ijap0803_2. Verified. Primary.
28. **Kluger & DeNisi, "The effects of feedback interventions on performance," *Psychological Bulletin* 119(2), 1996, 254–284.** 607 effect sizes; mean d = 0.41; **over one third decreased performance**. Verified. Primary.
29. **Ericsson, Krampe & Tesch-Römer, "The Role of Deliberate Practice," *Psychological Review* 100(3), 1993, 363–406.** Primary (cited from knowledge).
30. **Avellaneda & Stoikov, "High-frequency trading in a limit order book," *Quantitative Finance* 8(3), 2008, 217–224.** Working paper: https://people.orie.cornell.edu/sfs33/LimitOrderBook.pdf — **equations extracted verbatim**. Primary.
31. **Glosten & Milgrom, *JFE* 14(1), 1985, 71–100**; **Ho & Stoll, *JFE* 9(1), 1981, 47–73**; **Amihud & Mendelson, *JFE* 8(1), 1980, 31–53**; **Barber & Odean, *JF* 55(2), 2000, 773–806**; **Gould et al., "Limit order books," *Quantitative Finance* 13(11), 2013 (arXiv:1012.0349)**. Primary (standard citations; verify page numbers before republishing).
32. **Local source read:** `trading-floor/lib/engine/{agents,value,engine,metrics,rng,stylized}.ts`, commit `e46cd9d`, read 2026-09-05 ~15:10 ET. Primary.

### Triangulation notes

- **Square-root impact law**: [16] (δ ≈ 0.5, latent-book mechanism), [17] (δ = 3/5, desk data, explicitly rejects 0.5), [4] (catalogues without pinning β). **They disagree on the exponent and agree on concavity.** An acceptance band should be [0.4, 0.7], not a point.
- **Poisson inadequacy**: [4] (inter-arrivals empirically Weibull/lognormal), [13] (self-excitation as mechanism), [12] (state-dependence as alternative mechanism). **Converge on the finding, diverge on the fix** — Hawkes says history-dependence in time; queue-reactive says state-dependence in the book. Not mutually exclusive; the Single Queue Reactive Hawkes Model (2020) combines them.
- **Feedback design**: [28], [26], [24] — **full convergence.** Outcome-focused, delayed, or noisy feedback is not weak training, it is negative training.

---

## Changes to my engine, ranked

Ranked by **realism (or teaching) gained per unit of build effort**. Large rewrites flagged explicitly.

| # | Change | Effort | What it buys | Rewrite? |
|---|--------|--------|--------------|----------|
| **1** | **Give rival MMs (and informed traders) a noisy belief instead of `value.value`.** Each rival holds `v̂_i`, initialised with observation noise, updated per requote by a slow re-observation plus a flow-driven Bayesian nudge. Quote around `v̂_i`. | **~30 lines**, `agents.ts` | The highest-leverage change in the file. Makes price discovery emergent, stops the mid being a sufficient statistic for truth, makes adverse selection graded rather than cosmetic, and makes "read the flow" learnable. [31] | No |
| **2** | **Replace per-trade permanent √ impact with a decaying propagator.** Accumulator decaying exponentially each step; each trade adds `sign · qty^0.5`; the *accumulator* enters the mid. | **~15 lines**, `value.ts` + one line in `engine.ts` | Fixes an outright pedagogical inversion — today splitting a parent into 100 clips costs **10×** the permanent impact of one block, which mis-trains the PM seat. Also un-rigs the `impactExponent` check. [16][17][18] | No |
| **3** | **Add cancellation flow for background limit orders.** Constant hazard per resting order (CST form: rate ∝ queue size), modulated by distance from touch and mid drift. | **~40 lines**, `agents.ts` | Stops the book accreting stale depth; makes the message mix realistic; **corrects the queue-position lesson** — today `queueAhead` shrinks only by execution, so passive fills are systematically undersold. [12][14] | No |
| **4** | **Power-law order sizes and limit placement.** Pareto tail (index ~1.5–2.5) for sizes; power-law distance (exponent ~1.6) for noise placement. | **~15 lines**, `rng.ts` + `agents.ts` | Hits two Get Real metrics directly [4]; gives the book real depth structure; makes the block print that runs you over unbounded rather than capped. | No |
| **5** | **Rewrite the rival quote rule as Avellaneda–Stoikov with heterogeneous γ.** `r = mid − qγσ²(T−t)`; `half = ½[γσ²(T−t) + (2/γ)ln(1+γ/k)]`. Estimate `k` from a warm-up fill-rate regression. | **~40 lines**, `agents.ts` | Vol widening becomes **quadratic** in σ (currently linear — wrong); end-of-day skew decay appears; heterogeneous γ gives rivals readable personalities. Becomes the principled auto-quote baseline. [30] | No |
| **6** | **Hawkes self-excitation on arrival intensities.** Exponential kernel, one accumulator per stream, decay-draw-kick inside the existing dt loop. Univariate first, then 2-d. | **~25 lines** univariate, ~60 for 2-d | Fano factor moves off 1; bursty flow; vol clustering and fat tails become **emergent** rather than hardcoded; trade-sign long memory arrives free and may retire the momentum agent. **Watch `α/β < 1`.** [13] | No (but re-baseline every check after) |
| **7** | **Harness upgrades: Fano factor, Hill tail index, trade-sign ACF *decay* fit, Roll vs quoted spread, OFI→Δmid regression, metaorder-only impact fit, discriminator ROC-AUC, bootstrap CIs over 50 seeds.** | **~150 lines** | Highest *epistemic* value. Converts realism claims from asserted to measured. **Also annotate the checks that cannot currently fail** (impact exponent, U-shape) — both hardcoded mechanisms measured for their own signature. | No |
| **8** | **Get one day of LOBSTER sample data; set every threshold from it.** `data/benchmark.json` with real spread/depth/inter-arrival/size distributions. Fix `spreadFloorTicks` for SPY. | **~2 hours** | Without this, item 7 is a well-built instrument with no calibration standard. Makes the whole validation layer honest. | No |
| **9** | **Pedagogy pass.** (a) Counterfactual replay over a seed family. (b) Gate the debrief headline on `|t| < 2` → "not distinguishable from luck." (c) Reorder `Debrief.tsx` to the 6-step template, P&L last. (d) Drill mode. | **(b) ~10 lines; (c) ~half a day; (a), (d) ~2 days each** | (b) is the highest teaching-value-per-line change in the codebase — ten lines that structurally prevent rewarding luck. (a) is the only real defence against outcome bias and the mechanism already exists. (d) is where intuition forms. [22][25][26][28][29] | No |
| **10** | **Informed traders trade slowly and hide.** Rate-limit informed size, spread edge over time, cap participation as a fraction of concurrent noise volume. | **~20 lines**, `agents.ts` | Kyle [9]: an informed trader who dumps his edge in one clip models a tell, not information. Makes spotting informed flow a genuine skill rather than "look for the big print." | No |
| **11** | **Per-agent latency + an exchange message queue.** | **LARGE — rewrites the step loop** | Makes queue races, stale-quote picking-off, and speed itself modellable — ABIDES's core differentiator [1]. But items 1–10 get most of the realism without it, and this invalidates every test. | **YES** |
| **12** | **Replace the fixed-dt loop with a discrete-event queue.** | **LARGE — full engine rewrite** | Precondition for exact latency, exact Hawkes simulation, queue-reactive event ordering. Not worth it yet; the binned approximations in items 3 and 6 are accurate enough at current dt. | **YES** |
| **13** | **Buy-side normative benchmark: implement Almgren–Chriss and score shortfall against it.** | Medium (~1 day) | The PM seat has a scoreboard but no benchmark. "You paid 12bp" teaches nothing without "optimal on this tape was 7bp." The only way that seat becomes a high-validity learning environment. | No (needs a second research pass) |

**If you only do three things:** #1 (noisy rival beliefs), #2 (propagator impact), #9b (the ten-line luck gate). Roughly 60 lines, and they fix the biggest realism defect, the biggest *pedagogical inversion*, and the biggest scoring defect, in that order.

**Do not** start with #11 or #12. A discrete-event rewrite is the classic way to spend three weeks and end up with a simulator that is architecturally correct and still quotes around the truth.
