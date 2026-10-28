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
