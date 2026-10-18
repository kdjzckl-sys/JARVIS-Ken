# Alt. Ego measurement framework (v1, 2026-10-18)

This is the Founder's Playbook MVP exercise 5, written before the next cohort: *"set your retention benchmarks, your activation criteria, and your Day 7 and Day 30 targets before releasing… Define what a false positive looks like."* PRISM wrote it, bugatti sourced the benchmarks, and Kenneth ratifies it. **Targets are set now so the numbers can't be reinterpreted later.**

## 1. Definitions

| Term | Definition | Event / source |
|---|---|---|
| **Visitor** | A distinct browser that lands | `landing_view` (distinct `anon_id`) |
| **Start** | Began the intake | `intake_start` |
| **Finisher (the cohort anchor)** | Reached the reveal and completed the intake | `intake_complete`. Every cohort is dated by the day this fires (ET). |
| **Finish rate** | Finishers ÷ starts, same window | funnel API |
| **Sharer** | A finisher who shared the Origin Card | `share_card_shared` (or the share button event) |
| **Returned, week 2** | A finisher with any app event on days 7-13 after finishing | **Working metric while n < 50.** Not queryable yet (gap G-1). |
| **D7 / D30 (strict)** | Any app event on exactly day 7 / day 30 after finishing | For benchmark comparison only, once n ≥ 50 |
| **Non-friend** | A start credited to a tag other than 1:1 texts to close friends: `kenneth-ep110` second ring and beyond, `kenneth-ep120/130/140/150`, `kenneth-ep2NN` (creators), `altdotego-epN` | `?via=` attribution, first touch |

**Exclude:** Kenneth's own sessions and any `test-ep*` tag. Counts from the funnel API include them, so subtract them by hand until the instrument can.

**The denominator warning (bugatti):** every published mobile benchmark is anchored on **install**. Ours is anchored on **finisher**, someone already activated through a ~25-minute intake. Beating an install-based median with a finisher cohort proves little. That's why the bars below sit above the category medians.

## 2. Benchmarks (sourced, 2026-10-18)

| What | Number | Source | Quality |
|---|---|---|---|
| Health & Fitness D30 (install-anchored) | 3.9% iOS / 3.4% Android | [Braze, citing AppsFlyer via Business of Apps, 2026](https://www.braze.com/resources/articles/mobile-app-retention) | Secondhand |
| Education D30 | 2.7% iOS / 2.2% Android | same | Secondhand |
| Health & Fitness D1 / D7 / D30 composite | ~20% / ~8% / ~3-4% | [Phiture, updated Mar 2026](https://phiture.com/mobilegrowthstack/managing-retention-rate-benchmarks-and-expectations/) | Secondhand composite |
| All categories D1 / D7 / D30 composite | ~25% / ~11-13% / ~5-7% | same | Secondhand composite |
| D7 top quartile, any product (user-anchored) | **7%** | [Amplitude 2025 Product Benchmark Report](https://www.amplitude.com/blog/7-percent-retention-rule) | Primary |
| Consumer social, 6-month retention | good ~25%, great ~45% | [Lenny's Newsletter, 2020](https://www.lennysnewsletter.com/p/what-is-good-retention-issue-29) | Primary, old |
| PMF survey | over 40% "very disappointed" | Founder's Playbook, MVP stage (citing the Sean Ellis test) | Primary |

**Dropped as unsourced:** "D1 >40 / D7 >20 / D30 >10" and a "60/30/15" rule attributed to Andrew Chen. Neither has a primary source behind it.

## 3. Targets (set 2026-10-18, before cohort 2)

| Metric | Kill / false positive | Floor (not a signal) | Target | North |
|---|---|---|---|---|
| Finish rate | below 30% two weeks running (the intake is the leak) | 36% (today: 5 of 14, founder run excluded) | **50%+** | 70% |
| Finishers from non-friend tags | **0 by Nov 1** (the effort test fails: every finish still takes Kenneth's 1:1 text) | 10 | **25 by Nov 1** | 100 by Dec 1 |
| Sean Ellis "very disappointed" (finishers) | below 20% | 25% | **40%+** | 50% |
| Card share rate (sharers ÷ finishers) | below 15% (GOLDEN-GTM kill) | 15% | **25%+** (GOLDEN-GTM Ring 3 gate) | 40% |
| Returned, week 2 (finishers) | below 8% (under the H&F install D7 on a stronger denominator) | 8% | **20%+** | 35% |
| D30 strict (once n ≥ 50) | below 4% | 4% | **10%+**, with the curve flattening from D14 to D30 | 25% at 6 months (Lenny "good") |

**Report counts until n ≥ 50 finishers per cohort**, as in "3 of 11", never "27%". At n = 6, one person moves a rate by 16.7 points. Reading D7 near 10% to within about ±8 points needs about 50 finishers.

## 4. False positives: what doesn't count as progress

1. **Starts without finishes.** Traffic that dies in the intake is a leak, not growth.
2. **Finishes that all come from Kenneth's 1:1 texts.** The playbook's effort test: growth that only moves when the founder pushes isn't pull.
3. **Shares without opens.** A card posted that no one clicks is vanity. The GOLDEN-GTM kill is link opens per share below 1.0.
4. **Friends' enthusiasm.** The playbook calls this "ephemeral". No PMF claim rests on a friends-only cohort.
5. **Views without starts.** Reel reach that doesn't produce tagged starts isn't the north star working.

## 5. Instrument gaps (owners in LEDGER)

| Gap | Why it matters | Owner |
|---|---|---|
| G-1 | No retention query: the funnel API returns windows, not cohorts. Week-2 return and D7/D30 can't be read. | stark (ANVIL): an admin-only `/api/events/cohorts` endpoint (finishers by day × returned day 7-13 / 30), aggregate only. ultron gates it. |
| G-2 | Kenneth's own and test sessions are inside every count | stark: honor an `exclude=test` flag on `test-ep*` tags + a founder anon_id allowlist |
| G-3 | The share-event name needs confirming against the live code before the share rate is read | PRISM (read-only check) |
| G-4 | The Sean Ellis question isn't in the product | Kenneth asks it in Monday's calls; later, a one-tap in-app prompt on day 7 |

## 6. Read cadence

- **Daily, 23:00 ET:** maybach's scoreboard read (coo-plan.md): finish rate, starts by tag, finishers by tag.
- **Wednesday 10-21:** the Bear's test (15 non-close-friend texts). Fewer than 4 starts or fewer than 2 finishes = product problem.
- **Thursday 10-29:** the creator-pilot budget decision, against non-friend finish rates.
- **Nov 1:** every target above, read as counts. Kill conditions are applied, not debated.
