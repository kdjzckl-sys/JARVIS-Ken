# R3: the shortest test that holds accuracy, birth-first (2026-10-28)

Seat R3. Sims only, no app code changed. Engine = live tip `1b65457` (worktree altego-wt/cappin), run in a Node vm because the box sat at 870-1,470 MB free all session. The vm path matches stored Chromium runs exactly (see Method).

## Answer first

1. **Collect birth data first and show the chart, but keep the chart OUT of archetype scoring.** At the launch setting (weight 0.25) the chart costs **-6.4 pt top-1 on the held-out bank** (36.7% -> 30.3%) and **-3.7 pt on bank 1**. Changing ONLY the birth date changes the archetype for **42% / 27%** of people. That is "the stars decide", not "a tie-breaker". Never restore the launch scoring.
2. **Why: a scaling bug, not the weight.** In `rerankArchetypes`, the dilemma nudge is `0.8 x scale` and `scale = max(base)`, where `base` includes the chart term. When the written answers hit no keywords, which is normal for real language, the chart sets its own scale and outvotes 20 dilemmas whatever the weight. Lowering the weight alone barely helps: at 0.05, bank 2 is still -7.2 pt.
3. **If Kenneth wants the chart to count, there is a cheap way.** Size `scale` from the written signal only (floor = one keyword hit) and use weight 0.05. Cost: **-0.57 pt on both banks**, with the birth date flipping **9% / 6%** of results. This passes the <=1 pt rule. With the chart counting, early stop can NOT get more aggressive: 4/8/12/16 @0.4 then costs -1.18 pt on bank 2, which fails the rule. So Kenneth trades the chart's say in the archetype for about a minute of quick picks.
4. **Written prompts: keep all 8.** The extractor ignores which prompt an answer came from, so the sim can say how many prompts we need but never which ones. Six prompts cost -1.9 pt on bank 1 [-3.2, -0.6] (live stop rule) and save about 33 s. Not worth it.
5. **Quick picks are where the time goes** (R1: median 451 s for 20 of them). Adding an early-stop checkpoint at 4 (4/8/12/16, θ 0.4) cuts the average from 13.3 to 10.5 quick picks on the held-out bank (11.3 to 7.8 on bank 1) for -0.43 / -0.85 pt. That is about 62-79 s faster.
6. **Shadow stays at 8 items.** With the best-coverage 4 items, recall for consistent users falls from 57.8% to 25.5%. With 6 items it is 51.6%. Shadow items are about 13 s each, so cutting 4 saves under a minute and halves the shadow read.
7. **Prompt order is a completion lever, not an accuracy one.** It costs nothing in accuracy. Keep the easiest prompt first (p8, already live since R8), and put the short-capped prompts early. This is a judgment call: completion by order is UNMEASURED (n=1 starter since the reorder shipped).

Net effect on time (unit times from R1, median finishers, n=5, directional): birth-first adds a median **113 s**, and the extra checkpoint gives back **~60-80 s**. The recommended test runs about **9-10 min**, against about 8-9 min for live's prompt-1-to-reveal **plus** nothing in front of it. The first ~2 screens stay where R1 says people actually leave. Length was never the leak; the cold open is.

## The config (drop-in for E2)

```js
// R3 2026-10-28. Evidence: os/altego/rebuild-2026-10-28/R3-TEST-DESIGN.md
const TEST_CONFIG = {
  birth:   { position: 'before-test', required: ['date'], optional: ['time', 'place'] },   // Kenneth's call (CONTRACT target 1)
  chart:   { show: true, inScoring: false, priorWeight: 0 },  // see "Chart in scoring" before changing
  prompts: { ids: ['p8', 'p6', 'p3', 'p4', 'p5', 'p7', 'p2', 'p1'] },  // all 8; easiest first, then by maxWords ascending (judgment, UNMEASURED)
  dilemmas:{ max: 20, order: 'items.json', earlyStop: { checkpoints: [4, 8, 12, 16], theta: 0.4 } },
  shadow:  { count: 8 }
};
```

**Its cost against the live test.** Paired on the same synthetic users. Live = no chart, 8 prompts, stop 8/12/16 @0.4.

| | Held-out bank 2 (the rule) | Bank 1 |
|---|---|---|
| top-1, live | 36.74% | 53.69% |
| top-1, config | 36.32% | 52.84% |
| difference [95% CI] | **-0.43 [-1.01, +0.15]** | -0.85 [-1.44, -0.27] |
| same result as live | 97.2% | 96.9% |
| avg quick picks | 10.5 (live 13.3) | 7.8 (live 11.3) |
| birth-date flip | 0% | 0% |

It passes the rule: <=1 pt on bank 2, and the point estimate is under 1 pt on bank 1 too. Prompt order has zero accuracy cost here, by construction.

**Time** (R1 unit times: prompt 16.5 s, quick pick 22.5 s, shadow ~13.5 s which also absorbs transitions, birth 113 s; n=5 finishers, era A):

| | birth | 8 prompts | quick picks | 8 shadow | total |
|---|---|---|---|---|---|
| live today | 0 | 132 s | 254-299 s | 108 s | ~8.2-9.0 min |
| config | 113 s | 132 s | 176-236 s | 108 s | **~8.8-9.8 min** |
| era A as measured (20 picks, birth first) | 113 s | 132 s | 451 s | n/a | 691 s from prompt 1 to reveal |

## Chart in scoring: the trade Kenneth decides

| Setting | Bank 2 vs live | Bank 1 vs live | Birth-date flip (b2 / b1) | Quick picks |
|---|---|---|---|---|
| **Launch: weight 0.25, no fix** | **-6.4 [-8.1, -4.7]** | -3.7 [-5.1, -2.3] | 42% / 27% | 13.5 / 11.5 |
| weight 0.1, no fix | -6.8 | -2.1 | 25% / 13% | |
| weight 0.05, no fix | -7.2 | -1.9 | 22% / 9% | |
| scale fix, weight 0.25 | -5.6 | -3.7 | 44% / 29% | |
| scale fix, weight 0.1 | -1.1 [-2.2, 0.0] | -0.5 | 18% / 12% | |
| **scale fix, weight 0.05, stop 8/12/16 @0.4** | **-0.57 [-1.41, +0.27]** | -0.57 [-1.17, +0.03] | **9% / 6%** | 12.9 / 11.2 |
| scale fix, weight 0.05, stop 4/8/12/16 @0.4 | -1.18 [-2.16, -0.21] FAILS | -1.14 | 10% / 6% | 9.9 / 7.7 |
| chart out of scoring (the config) | -0.43 with 4/8/12/16 | -0.85 | 0% | 10.5 / 7.8 |

**Read this before quoting any chart number.** The benchmark draws birth dates independently of the true archetype, which is the null assumption. Under it, the chart can only add noise, so these runs can never show the chart helping. Whether a birth chart predicts someone's archetype is unknowable from synthetic users. The only test is real fit-check labels: chart-on vs chart-off agreement with "Did we get you right?". So the default is chart out of scoring. It turns on at scale fix + weight 0.05 only when Kenneth wants it on for product reasons (people expect their chart to mean something), knowing the price is ~0.6 pt plus "the date changes my result" for 1 person in 11-17. Or it turns on later, if labels show the chart agrees with people.

**The scale fix (engine, one line, for E1 if the chart ever counts):**
```js
// before: const scale = Math.max(...Object.keys(ARCHETYPES).map(base), 1e-9);
const scale = Math.max(...Object.keys(ARCHETYPES).map(k => (ex.archetypeUpdates[k] || 0) * 1.4), 1.12);
```
Keyword bases are either 0 or >= 1.12, so **chart-off picks are identical under it** (verified: same top-1 on both banks). It does change margins for people with no keyword hits. Today their margin is ~1e-9, so **the live early-stop offer effectively never appears for them**. Under the fix it does: the live rule averages 13.06 picks instead of 13.28 on bank 2, with the same top-1. That is a side benefit; re-run `earlystop.mjs` if it ships. It also feeds `mScale` for the model read: re-run `modelread-eval.mjs` before the read is turned on.

## Q-by-Q

**Q1. Chart on vs off at the live tip** (2,160 users per bank, 2 per cell, paired). Off = 36.74% / 53.69%; on (0.25) = 30.35% / 49.95% with the live stop rule. Birth time known vs unknown, chart on, bank 2: 32.2% vs 28.5%. Under the scale fix at 0.05: 38.6% known vs 33.7% unknown. Treat that split cautiously: there is no birth-time effect in the generator, so the gap is how often the chart's ascendant term moves the pick.

**Q2. Ranking the 8 prompts.** This can't be done by simulation: `extractAllAnswers` treats every answer the same and never reads `promptId`. The earlier "every prompt costs 0.9-1.6 pt" (10-22) was random placement of on-type answers, not prompt content. Prompt count, chart off / chart on (0.25, no fix):

| prompts | bank 2 off | bank 1 off | bank 2 on | bank 1 on |
|---|---|---|---|---|
| 8 | 36.7 | 53.7 | 30.4 | 50.0 |
| 6 | 36.8 (+0.05) | 51.9 (-1.9) | 28.1 | 46.2 |
| 4 | 37.2 (+0.4) | 49.4 (-4.3) | 23.8 | 41.2 |
| 2 | 39.0 (+2.2) | 45.5 (-8.2) | 19.5 | 31.5 |

The chart does not offset the loss; it makes it worse, because fewer keyword hits hand more of the scale to the chart. On held-out language, fewer prompts score **better**: the keyword lists misfire on real phrasing, so every extra answer adds noise. That is the 10-22 finding again ("the extractor mostly recognizes its own word lists"). It is an argument for the model read, not for cutting prompts: the same people get a different result (same-as-live 86% at 6, 72% at 4).

**Q3. Prompt order.** Accuracy cost is zero by construction. Completion is the lever: R1 era A lost 5 of 11 at prompt 1 when the 80-word "Picture the version of you..." opened. p8 ("I feel most like myself when I'm ___", 50-word cap) has been first since R8, with 1 starter since, so it is unmeasured. The proposed order puts the 50-60-word caps right after it (p6 "When you fail...", p3 "What do people keep coming to you for..."), so the person's second screen is also short. **E3's per-step telemetry is what turns this from judgment into data.**

**Q4. More aggressive early stop with the chart on? No.** With the chart counting (scale fix, 0.05): 8/12/16 @0.4 = -0.57; 4/8/12/16 @0.4 = -1.18 (fails); @0.5-0.6 = -0.90 for about 1 pick saved. Without the chart: 4/8/12/16 @0.4 = -0.43 (b2) / -0.85 (b1), saving about 3 picks. θ 0.3 fails bank 1 (-1.37). 4/8/12 is identical to 4/8/12/16 (the 16 checkpoint almost never decides). Fixed short tests are worse than adaptive: K=8 fixed = -2.6 pt on bank 2.
**Shadow 8 -> 4? No** (node sim of the app's real shadow functions, 48,000 users; best-coverage subset `sh_wrong, sh_loss, sh_stretched, sh_rule`, min_items 4): independent-primary recall at consistency 0.75 drops 57.8% -> 25.5%, and at 1.0 from 87.9% -> 34.0%. 6 items (`sh_wrong, sh_loss, sh_rule, sh_hide, sh_good, sh_won`, min 5): 51.6% / 73.3%. Saves ~27 s for a 6-pt drop. Keep 8.

**Q5.** The config above.

## What is NOT known
- Every number is synthetic. These users are built from two sentence banks; bank 2 was written blind to the keyword lists and is the stand-in for real language. Real-user accuracy is unmeasured (0 fit-check labels).
- Unit times come from 5 era-A finishers (friends + maybe Kenneth), before early stop and before shadow items for one of them.
- Prompt order effects on completion are unmeasured.
- The early-stop "same result" promise for the new rule is 97% vs live (live itself is 99-99.5% vs its own full test), so "finishing rarely changes the result" stays true at about 1 in 30.

## Method + rerun
- `os/altego/benchmark/r3vm.mjs`: the app's `ENGINE` IIFE + `ARCHETYPES`/`SHADOWS` sliced out of `alt-ego-app.html`, vendored luxon + astronomy-engine, localStorage/fetch shims. Env: `R3_CHART_W=<w>`, `R3_PATCH=scalefix` (sim-only string patches; the app file is untouched).
- Parity, both EXACT: `node r3parity.mjs 1 1` (chart-off K sweep vs runs-earlystop @295e907, 528 users x 6); `ALTEGO_ROOT=<git archive of 322b282> node r3parity-chart.mjs runs/2026-10-05T02-51-53-591Z-322b282.json 60` (chart-on top-1/flip/retest per cell, 60 cells x 20).
- `BANK=1|2 TAG=R3 node os/altego/benchmark/r3sim.mjs 2` (full grid: off/on/flip x N 8/6/4/2 x K 0..20, ~11 min per bank on the vm); `R3_LITE=1` (N=8 only) for the weight sweeps. A fresh-reset spot check runs every 50th user: 0 mismatches in 88, every run.
- Shadow: `SHADOW_ITEMS=<ids> SHADOW_MIN=<n> node shadow.mjs sim 200`; subsets: `node r3-shadow-subsets.mjs 4`.
- Runs: `os/altego/benchmark/runs-r3/` (full: `*-bank{1,2}-R3.json`; sweeps `*-w0.1`, `*-w0.05`, `*-scalefix-w*`). Bank 3 untouched.

---

## Chart as prior (Kenneth 10-28)

Kenneth: *"for the actual test its the birth data that basically say what type of person you are than the other questions reweight the original say depending on how you answer"*. So the chart is the **starting read** (prior) and the answers are evidence that moves it (posterior). This supersedes "chart out of scoring" above. The early-stop and time numbers above were for the old model; the ones in this section replace them.

### Answer first
1. **It works, and the evidence model matters more than the chart.** Scoring every answer as evidence on one scale (keyword hits; quick picks centred on what *random* picks produce) beats live on both banks. All 20 picks, chart at the recommended strength: **76.2% vs 52.3% on bank 1, 68.0% vs 36.8% on held-out language**. Almost none of that gain comes from the chart; it comes from no longer letting random-looking picks and stray keywords like "know" default people to Sage. Treat the size as an upper bound: synthetic "consistent" users pick exactly what the engine's affinity map rewards.
2. **For the answers to be able to override the chart, the chart can be worth about one answer.** At **P = 0.25 keyword hits**, people whose answers point away from their chart (moderate signal or more) end at their answers' type within 0.2 pt (bank 1) and 0.7 pt (held-out) of answers-only, and the birth date alone changes the result for **3% / 5%**. At P = 0.5 the held-out override cost is already -1.7 pt. At P = 2 ("the chart is basically your type") it is **-6.7 / -12.6 pt**, and the birth date alone flips **27% / 37%** of people.
3. **The zero-signal target can't be met alongside the override target.** A person with no clear signal still answers the quick picks, and random picks look like weak evidence. To beat that, the chart needs P of about 2 or more, which breaks point 2. At P = 0.25, zero-signal users get their chart's type only ~10% of the time, against 8.3% chance. **But they are no longer funnelled into Sage**: today **41-50% of them get Sage** and 4 types take 97%. Under prior mode the most common type takes 15-18%. Kenneth still gets his model: the chart is literally the starting read on screen, and the reveal says how the answers moved it.
4. **Coverage fixed.** The raw chart prior can never produce Creator, Innocent or Jester (0% of 5,000 births). Today's centring still gives Sovereign 16.4% and Creator 2.7%. **Per-archetype z-scoring** (mean AND spread) puts all 12 between 3.8% (Hero) and 10.7% (Caregiver).
5. **Early stop: confirmers don't stop much sooner at P = 0.25.** The prior adds at most a quarter hit to the margin. To keep "finishing rarely changes the result" true (>= 98% same), the stop needs **8/12/16 at θ = 1.0 hit**. That is 13.6 / 16.0 quick picks, against live's 10.9 / 12.9: about **+60-70 s**. It still scores **+22.9 / +30.5 pt over live**.

### The model (all terms in keyword-hit units)
```
score_k = P * start_k  +  (hits_k - KW0_k)  +  D * (K/20) * (phil_k - PH0[K]_k) / C0
start_k = per-person min-max of z_k,  z_k = (chartPrior_k - MU_k) / SD_k          (top chart type = P, bottom = 0)
hits_k  = archetypeUpdates_k / 0.8     (one matched keyword = 1)
phil_k  = philProfile.archetypePrior after K quick picks;  PH0[K] = the same for random picks
P = 0.25, D = 4 (20 perfectly consistent picks = ~4 hits), early stop 8/12/16 at margin >= 1.0
```
Constants: `os/altego/rebuild-2026-10-28/prior-constants.json` (generator `os/altego/benchmark/r3prior-constants.mjs`; MU/SD over 5,000 births, PH0 for every K 1..20, KW0, C0 = 0.166).
**P in other units:** 0.25 hits is about **1 consistent quick pick**, about **0.9 on-type written answers** in the engine's own vocabulary (0.28 true-type hits per on-type answer), and about **2.2** in held-out language (0.11).
**D** was chosen on bank 1 (D 1/2/3/4/6 = 64.1/72.2/75.3/76.1/75.9%) and pinned before bank 2 was scored.
**KW0** is non-zero only for Sage 0.46, Creator 0.44, Caregiver 0.43 and Innocent 0.47: the stray hits neutral text gives them, which is today's Sage default. It was fit on bank 1's neutral sentences, so it is out of sample for bank 2. **Refit it on real answers.**
This replaces the scale logic in `rerankArchetypes`, so the one-line scale fix above is moot under prior mode. The model read needs its own unit (0-1 score x R hits): **re-run `modelread-eval.mjs` before it is turned on.**

### Prior strength sweep (C = evidence centred on its nulls, D = 4, all 20 picks; 2,112 signal users + 648 zero-signal users per bank)
| P (hits) | top-1 b1 / b2 | vs answers-only b1 / b2 | override cost, moderate+ signal b1 / b2 [95% CI] | birth-date flip b1 / b2 | zero-signal -> chart type b1 / b2 | zero-signal most common type |
|---|---|---|---|---|---|---|
| 0 (answers only) | 76.1 / 68.4 | 0 / 0 | 0 / 0 | 0 / 0 | 6.6 / 7.9 | 15.3 / 18.7% |
| **0.25** | **76.2 / 68.0** | +0.05 / -0.43 | **-0.23 [-0.77, 0.30] / -0.70 [-1.35, -0.05]** | **3.3 / 5.3%** | 9.1 / 10.5% | 15.3 / 18.2% |
| 0.5 | 76.2 / 67.5 | +0.09 / -0.95 | -0.70 / -1.69 [-2.64, -0.75] | 7.3 / 10.9% | 12.8 / 13.6% | 15.0 / 16.5% |
| 0.75 | 75.7 / 66.7 | -0.47 / -1.75 | -1.34 / -2.74 | 11.0 / 15.8% | 15.1 / 17.1% | |
| 1 | 75.1 / 65.4 | -1.04 / -3.03 | -2.16 / -4.38 | 14.1 / 20.5% | 19.0 / 21.6% | |
| 2 | 70.9 / 58.5 | -5.21 / -9.90 | -6.66 / -12.61 | 27.1 / 37.4% | 34.1 / 37.7% | 13.9 / 14.5% |
| 3 | 63.2 / 49.8 | -12.9 / -18.7 | -15.8 / -22.8 | 40.2 / 52.0% | 46.0 / 50.8% | |
| live today (chart off) | 52.3 / 36.8 | | | 0 | n/a | **Sage 41.2 / 50.2%** |

"Moderate+" means the user's chart starting read is not their true type and they have >= 3 on-type written answers or quick-pick consistency >= 0.5. "Zero-signal" means 0 on-type answers and random quick picks.

**Override curve at P = 0.25** (users whose chart says B while their answers point to A: % ending at A, prior mode / answers-only, all 20 picks):
- By on-type written answers 0..8, all pick levels pooled:
  - bank 1: 52.6/53.1, 64.3/65.6, 73.4/72.4, 74.9/75.3, 78.9/78.9, 78.8/79.7, 80.9/80.5, 84.7/84.7, 85.4/85.4
  - held-out: 59.1/60.0, 60.3/61.2, 68.2/68.2, 68.8/69.3, 67.4/69.7, 69.8/71.2, 68.2/69.1, 64.9/64.9, 71.6/71.6
- By quick-pick consistency 0/.25/.5/.75/1 with 0 written signal:
  - bank 1: 2.4/2.4, 20.9/23.3, 61.9/61.9, 83.7/83.7, 92.9/92.9
  - held-out: 9.3/9.3, 28.9/31.1, 68.9/71.1, 90.9/90.9, 97.7/97.7

The chart costs a point or two only at the weakest signal (1 written answer, consistency 0.25). That is where a tie-breaker is supposed to act.

**Tried and rejected: counting only above-chance quick-pick evidence (MODE=S).** It raised zero-signal -> chart type to 21% / 32% at P = 0.5. But top-1 fell to 70.7 / 56.8, the held-out override cost rose to -2.3 pt, and the most common zero-signal type went to 23-30% (held-out neutral text hits keywords that KW0, fit on bank 1, doesn't cover). Not worth it.

### Early stop under the prior (P = 0.25; margin in hits, includes the prior)
| rule | quick picks b1 / b2 (live 10.9 / 12.9) | top-1 b1 / b2 | same result as finishing, b1 / b2 |
|---|---|---|---|
| **8/12/16, θ 1.0** | **13.6 / 16.0** | **75.2 / 67.3** | **98.3 / 98.5%** |
| 8/12/16, θ 0.75 | 12.5 / 14.5 | 74.9 / 66.2 | 96.6 / 96.3% |
| 4/8/12/16, θ 1.5 | 14.1 / 17.4 | 75.3 / 67.3 | 98.7 / 99.1% |
| 4/8/12/16, θ 0.5 (fast) | **7.9 / 10.3** | 69.8 / 59.8 | 87.1 / 84.9% |
| 0/4/8/12/16 (stop before any pick) | 4.7-7.5 at θ 0.5 | 64.5 / 53.7 | 80.0 / 75.3% |

Quick picks accrue as K/20 of their full weight, so a margin at 8 picks is honestly small. Recommended: 8/12/16 at θ 1.0, which keeps the live promise.
The fast row is still +17.5 / +23 pt over live with fewer picks than live. But 1 person in 7 would get a different result by finishing, so it needs different copy ("Good enough to show you. Keep going to sharpen it.").
Zero-signal users answer ~18-19 picks before any stop fires (nothing settles), which is the right behaviour.

### Coverage of the starting read (5,000 births, half with a known time)
| normalisation | sove | sage | warr | crea | magi | love | expl | rebe | care | hero | inno | jest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw prior | 31.6 | 17.8 | 8.3 | **0** | 7.8 | 19.3 | 4.7 | 5.0 | 3.9 | 1.6 | **0** | **0** |
| today (minus CHART_PRIOR_MEAN) | 16.4 | 7.5 | 10.1 | 2.7 | 10.7 | 7.9 | 11.7 | 6.6 | 10.8 | 4.2 | 5.2 | 6.1 |
| **z-score (proposed)** | 10.5 | 6.0 | 8.7 | 9.9 | 8.5 | 6.2 | 10.1 | 6.9 | 10.7 | **3.8** | 9.4 | 9.3 |

Hero stays lowest: it is the sign rules, not the normalisation. If 3.8% is too thin, map per-archetype percentiles instead (exactly uniform), or review Hero's SIGN_RULES. **MU/SD depend on the share of people who know their birth time.** Unknown time drops the ascendant and multiplies the prior by 0.85, which is why this MU runs 0.15-0.3 under the app's CHART_PRIOR_MEAN. Refit with `r3prior-constants.mjs <knownShare>` once E3's `birth_submit {has_time}` gives the real share. `tune.mjs` computes means only; this generator replaces it for prior mode.

### UI copy (honest at P = 0.25)
- After the birth step: **"Your chart's starting read: The Sage. Your answers decide."**
- Reveal, same type: **"Your answers confirmed your chart's starting read."**
- Reveal, moved: **"Your chart started you at The Sage. Your answers moved you to The Warrior."**
- Do NOT say "your birth chart says you are X" or "your chart decides". At this strength the chart is worth about one answer, and the copy should not promise more.

### What the sim can and can't show
- **Can:** cost (how much the chart moves results away from what the answers say), override (whether answers can beat it), coverage (which types the chart can start people at), flip (how much the birth date alone moves results), and stop behaviour.
- **Can't:** whether the chart is right about anyone. Synthetic birth dates are drawn independently of the true type, so the chart is noise by construction and can only cost. Real fit-check labels ("Did we get you right?") split by whether the reveal matched the starting read are the only test. Gate any increase in P on them.
- **Can't:** how consistent real people are on quick picks. D = 4 is fit to synthetic users who pick exactly what the affinity map rewards. If real people are noisier, the evidence gain shrinks and P matters more. Refit D and KW0 on the first ~100 real completions.
- Unchanged from above: unit times are n = 5, and prompt order is unmeasured.

### Updated config for E1/E2 (supersedes the earlier chart/earlyStop lines)
```js
const TEST_CONFIG = {
  birth:   { position: 'before-test', required: ['date'], optional: ['time', 'place'] },
  chart:   { show: true, role: 'prior', P: 0.25, normalise: 'zscore' },          // starting read shown before prompt 1
  scoring: { mode: 'prior', D: 4, constants: 'prior-constants.json' },          // replaces rerankArchetypes' base/scale/nudge
  prompts: { ids: ['p8', 'p6', 'p3', 'p4', 'p5', 'p7', 'p2', 'p1'] },
  dilemmas:{ max: 20, order: 'items.json', earlyStop: { checkpoints: [8, 12, 16], theta: 1.0 } },   // theta in hit units
  shadow:  { count: 8 }                                                          // shadow items still pick the shadow, not the type
};
```

### Rerun
`BANK=1|2 MODE=C R3_D=4 R3_PSTOP=0.25,0.5 node os/altego/benchmark/r3prior.mjs 2` (~4 min per bank; vm engine).
The arithmetic is checked every run against the engine's own live pick (0 mismatches in 5,520 per bank).
Runs: `runs-r3/*-prior-C-D4.json`, `*-prior-S*.json`, `*-prior.json` (raw-evidence smoke, MODE=U). Constants: `node os/altego/benchmark/r3prior-constants.mjs 0.5`.

---

## P = 1 final (Kenneth 10-28)

Kenneth set the chart prior at **P = 1 hit** and early stop must keep the promise: **>= 98% same result as finishing, on both banks**. Setup: D = 4, z-score normalisation, vm engine, 2,112 signal + 648 zero-signal users per bank. Runs: `runs-r3/2026-10-28T18-45-09-180Z-1b65457-bank1-prior-C-D4.json`, `...T18-44-58-492Z-...-bank2-prior-C-D4.json`.

**Shortest rule that keeps the promise on both banks: checkpoints 8/12/16, θ = 1.0 hit.**

| | bank 1 | held-out bank 2 |
|---|---|---|
| same result as finishing | **98.25%** | **98.67%** |
| quick picks (live 10.9 / 12.9) | **13.8** | **16.1** |
| top-1 with the stop / all 20 | 74.1 / 75.1% | 64.5 / 65.4% |
| vs live (52.3 / 36.8%) | +21.8 pt | +27.7 pt |
| override cost, moderate+ signal [95% CI] | **-2.16 [-3.39, -0.94]** | **-4.38 [-5.72, -3.04]** |
| override cost, weak signal | -3.72 | -6.36 |
| birth date alone changes the result | **14.1%** | **20.5%** |
| zero-signal users get their chart's type | 19.0% | 21.6% |
| zero-signal most common type | 14.5% | 17.7% |

**The next-shortest rules fail the promise:**
- 4/8/12/16 at θ 1.25: 97.77% on bank 1.
- 0/4/8/12/16 at θ 1.5: 97.73% on bank 1.
- 4/8/12/16 at θ 1.5 passes (98.86 / 99.29%) but needs more picks (14.2 / 17.4).

**P = 1 does not let people whose answers confirm their chart stop sooner overall.** It costs about the same picks as P = 0.25 (13.6 / 16.0). A confirming chart widens the margin, but a disagreeing one narrows it by the same amount, and births are random against type, so the two cancel. Against live this is about 3 more quick picks (~65-70 s at 22.5 s each), on top of the birth step's ~113 s.

**What P = 1 means in answers:** the chart is worth about **5 perfectly consistent quick picks** (D = 4 spreads 4 hits over 20), about **3.5 on-type written answers** in the engine's own vocabulary, and about **9** in held-out language. It is a real vote, not a tie-breaker: 1 person in 5-7 would get a different type with a different birth date.

**Honest UI copy at P = 1.** "Your answers decide" overclaims: moderate answers that disagree with the chart lose 2-4 pt to it.
- After the birth step: **"Your chart's starting read: The Sage. Your answers can move it."**
- Under it, one line on how it works: **"Your chart sets where you start. Clear, consistent answers can change it; mixed answers mostly won't."**
- Reveal, same type: **"Your answers backed your chart's starting read."**
- Reveal, moved: **"Your chart started you at The Sage. Your answers moved you to The Warrior."**
- Never: "Your chart says you are X", "Your answers decide", "Finishing won't change it" (it changes for ~1.5%).

**Unchanged caveats.** Synthetic births are independent of type, so these runs measure what the chart costs and can never show it being right. The 14-20% birth-date sensitivity is the number to watch against real fit-check labels: if people whose reveal matched their starting read say "Fits" no more often than people whose reveal moved, the chart is adding noise at P = 1.

### FINAL TEST_CONFIG (supersedes every config above)
```js
// R3 FINAL 2026-10-28 (Kenneth: chart = starting read, P = 1; early stop keeps >= 98% same-as-finishing)
const TEST_CONFIG = {
  birth:   { position: 'before-test', required: ['date'], optional: ['time', 'place'] },
  chart:   { show: true, role: 'prior', P: 1, normalise: 'zscore' },            // starting read shown before prompt 1
  scoring: { mode: 'prior', D: 4, constants: 'prior-constants.json' },          // score_k = P*start_k + (hits_k - KW0_k) + D*(K/20)*(phil_k - PH0[K]_k)/C0
  prompts: { ids: ['p8', 'p6', 'p3', 'p4', 'p5', 'p7', 'p2', 'p1'] },           // all 8, easiest/shortest first (order UNMEASURED for completion)
  dilemmas:{ max: 20, order: 'items.json', earlyStop: { checkpoints: [8, 12, 16], theta: 1.0 } },   // theta in keyword-hit units; margin includes the prior
  shadow:  { count: 8 }                                                          // shadow items pick the shadow only
};
```
`prior-constants.json` now carries `"P": 1`; MU/SD, PH0, KW0 and C0 are unchanged. The model read stays off until `modelread-eval.mjs` is re-run under prior mode.

---

## Combination variety (Kenneth 10-28)

Kenneth wants the many different results he saw after the beta launch (primary + secondary + shadow combinations, not one archetype with its default pairing), and the rebuild must keep that.

**Setup.** Real engines in the vm:
- LIVE = `altego-wt/cappin` @ 1b65457 (`rerank-v4-philmax-shadowitems`, no birth in scoring, stop 8/12/16 @0.4).
- INTEG = `altego-wt/rebuild` @ 179b1b1 (`prior-v1-p1-d4-zscore`, birth first, stop 8/12/16 @1.0 hit).

**Users.** The same synthetic users went through both tips, on both banks: 1,056 signal and 624 zero-signal per bank (1 per cell; free RAM was 470-960 MB, so one process at a time). Each user also carries a planted shadow (uniform over the 12, independent of type) and a shadow-item consistency of 0, 0.5 or 1. The flow is the app's own: 8 prompts, quick picks with the tip's own early-stop probe, 8 shadow items, then scoring.

**Files.** Harness `os/altego/benchmark/r3combos.mjs`; per-user results `runs-r3/combos-{live,integ}-bank{1,2}.json`; summary `runs-r3/combos-report.json`.

### Answer first: no collapse. The rebuild is MORE varied than live on every measure, both banks, signal and zero-signal.

**1. Variety** (realistic early stop; H = Shannon entropy in bits; 12 equal types = 3.585):

| | combos | top-10 share | H combo | H primary | H secondary | H shadow | largest primary | largest secondary | largest shadow |
|---|---|---|---|---|---|---|---|---|---|
| live b1, signal | 433 | 19.9% | 8.05 | 3.16 | 3.00 | 3.49 | Sage 23.6% | Sage 25.2% | Cynic 15.5% |
| **integ b1, signal** | **487** | **15.4%** | **8.36** | **3.55** | **3.50** | **3.56** | Creator 11.6% | Sovereign 13.5% | Naive 11.8% |
| live b2, signal | 430 | 19.3% | 8.03 | 2.96 | 3.27 | 3.47 | **Sage 32.8%** | Sage 22.9% | Cynic 17.3% |
| **integ b2, signal** | **475** | **18.6%** | **8.22** | **3.56** | **3.51** | **3.57** | Creator 11.4% | Sovereign 13.1% | Tyrant 10.6% |
| live b1, zero-signal | 189 | **41.5%** | 6.46 | 2.16 | 2.75 | 3.22 | **Sage 39.9%** | Sage 26.4% | Cynic 23.6% |
| **integ b1, zero-signal** | **320** | **19.2%** | **7.76** | **3.46** | **3.58** | **3.56** | Innocent 12.7% | Explorer 10.1% | Martyr 10.6% |
| live b2, zero-signal | 180 | **43.6%** | 6.27 | 1.90 | 2.76 | 3.17 | **Sage 51.8%** | Sovereign 30.0% | Cynic 29.0% |
| **integ b2, zero-signal** | **312** | **17.5%** | **7.77** | **3.39** | **3.46** | **3.53** | Warrior 17.6% | Sovereign 14.1% | Destroyer 12.8% |

**Live is the concentrated one.** Sage takes 24-52% of primaries, and zero-signal users land on 180-189 combos, with the top 10 taking 42-44%. The rebuild spreads primaries almost evenly (H 3.55 of a possible 3.585).

**2. Per primary** (primaries with n >= 10):
- **Different secondaries per primary, at least:** live 4 (b1) / 6 (b2); integ 7 / 8.
- **Different shadows per primary, at least:** live 9 / 8; integ 12 / 11.
- **Shadow = the primary's default pairing:** live 44.3 / 43.8%; integ 45.0 / 45.9% (signal users). Zero-signal: live 59.8 / 57.4%; integ 62.2 / 59.0%.
- **Planted shadow recovered:** live 44.8 / 42.6%; integ 44.3 / 43.8%.

The shadow layer is unchanged code (items at margin 0.5, then markers, then the default pairing), and the items still override the default exactly as often as before.

**3. The secondary rule is still a no-op on both tips.** `cand !== ARCHETYPES[primary].shadow_pair` compares an archetype id (e.g. `sage`) to a shadow id (e.g. `cynic`), so it can never be true. Measured: the secondary differed from the plain runner-up **0 times** in 1,680 users x every variant, on both tips and both banks.

Prior mode computes the secondary the same way: `ranked[1]`, now over the prior-mode scores. The rule is harmless as written, but it does nothing. Either delete it, or write down what docs §7.4 step 6 meant before "fixing" it; any real exclusion would cut variety.

**4. Early stop and the chart do not shrink variety.**
- **Early stop slightly increases it.** Integ final vs all 20 picks: 487 vs 456 combos (b1), 475 vs 452 (b2). People who stop at 8 picks still get a well-spread secondary (H 3.46 / 3.41), against live's stoppers at 2.93 / 3.20.
- **The chart adds variety.** Integ with birth vs the same users with no birth: 487 vs 473 combos (b1), 475 vs 442 (b2).

**Birth-date flip** (the same answers with a different birth date; integ, signal users, b1 / b2):

| slot | changes |
|---|---|
| primary | 14.1 / 22.9% |
| **secondary** | **50.2 / 52.2%** (43.3 / 42.0% even when the primary stays the same) |
| shadow | 7.5 / 11.1% |
| whole combo | 51.3 / 55.3% |

### Flag, not a blocker: the birth date picks the secondary for about half of people
- The secondary flip is roughly flat by on-type written answers: 43-55% at 0, 2, 4, 6 and 8.
- It falls with quick-pick consistency, but is still 36% at perfect consistency.
- **Why:** these synthetic users carry no secondary signal, so whatever separates the also-rans wins. In prior mode the chart gives all 12 types a 0-1 starting value, so it usually decides second place.
- **Same users with no birth:** the secondary is the same as with birth only 58% of the time. The variety is real either way (no-birth secondary entropy 3.48 / 3.49).
- **This is Kenneth's model working as designed** (the chart is the starting read for every position, not just first). But it means the secondary is mostly astrology unless a person's answers carry a real second signal.
- **Kenneth's call between:**
  - (a) Keep it, and say so in the copy: "Your second archetype leans on your chart more than your answers."
  - (b) Rank the secondary on the answers-only score. That keeps the variety (no-birth secondary entropy matches) and cuts the birth-date sensitivity, at the cost of the chart having no say in the secondary.
- The sim can't say which is closer to the truth. Fit-check labels on the secondary ("Sort of" vs "Fits") can.

### Limits
- 1 user per cell (n = 1,056 signal per bank). Entropy here is bounded by n, so compare tips with each other, not with the 1,584-combo maximum.
- Synthetic users are single-type with a planted shadow. Real people's secondary signal is unknown.
- The secondary result is the one most sensitive to that.
