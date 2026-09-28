---
agent: ford
query: Bayesian reasoning as a decision discipline — priors, updating, and where practitioners misapply it
date: 2026-09-28
mode: litreview
top_finding: "The main error is not 'people ignore base rates'. People under-use both halves of Bayes' rule. Meta-analytic weight on priors is d ≈ 0.60 (0.43 when incentivized) and on evidence is c ≈ 0.70 at a single signal, where Bayes is 1.0 for both. Which error dominates depends on the problem. The fixes that work are cheap and mechanical: natural frequencies (16% → 46% correct), outside-view base rates, and small frequent updates (about 30% lower Brier). The expensive errors are one level up: treating a large world as a small one, holding priors at 0 or 1, and sizing positions off a point estimate instead of the posterior."
connects_to: [prospect-theory, markov-decision-processes, margin-of-safety, finance-career, sales-and-trading, psychology, philosophy-domain, philosophy, bayesian-rag-evaluation, eval-safety-gap, llm-knowledge-boundary, expert-mental-model]
---

# Bayesian reasoning as a decision discipline: priors, updating, and where practitioners misapply it

## Mode
**litreview.** This is a landscape question with three camps: the heuristics-and-biases school (Kahneman–Tversky), the ecological-rationality school (Gigerenzer, Koehler), and the decision-theory foundations school (Savage, Binmore, Gelman). They disagree about what the errors are and whether Bayes is even the right yardstick, so the job is mapping who says what, not settling one fact.

## Answer
Bayes' rule is the right discipline only inside what Savage called a **small world**: one where every hypothesis and possible surprise can be listed before the data arrives. Savage himself called applying it everywhere "ridiculous" and "preposterous" [9]. Inside that boundary, the evidence says people are not biased in one direction. They **under-weight both the prior and the evidence**. A 16-paper meta-analysis estimates prior weight d = 0.60 (0.43 in incentivized experiments) and evidence weight c = 0.70 at a single signal, against a Bayesian 1.0 for each [1]. Updating is too small in most setups and too large in three identifiable ones [1].

The practitioner failures that recur fall into three groups:
- **Arithmetic and representation.** Confusing P(D|H) with P(H|D), and neglecting base rates. Only 23% of physicians get a 1.96% answer right [3]. The Sally Clark "1 in 73 million" figure is the same error [12]. Switching to natural frequencies roughly triples correct Bayesian answers, from 16% to 46% [2].
- **Update calibration.** Rare, large jumps lose to frequent, small ones. Incremental updaters score about 30% better on Brier [6].
- **Model level.** This is the costliest group: priors fixed at 0 or 1 [11], choosing the reference class as if nature supplied it [4], sizing bets on a point estimate of edge [15], and assuming Bayesian updating can detect that the model itself is wrong. It cannot. That needs a separate model check [10].

## Why we believe it

**1. The normative core, and its boundary.**
- Savage built Bayesian decision theory for small worlds, where you can "look before you leap". Large worlds have "bridges you cannot cross before you come to them". He rejected treating every world as small as "ridiculous" and "preposterous" [9, full text read]. The second half of *Foundations of Statistics*, his attempt at large worlds, "is usually said to be a failure" [9].
- Binmore's distinction is the useful one for a practitioner. A **Bayesian** uses the theory where it holds. A **"Bayesianite"** acts as if every world were small. Bayesian statisticians "are almost never working in a small world", and there are "no grounds for [them] to claim that [they are] learning optimally" [9].
- Gelman and Shalizi say the same from inside statistics. Bayesian practice that works looks like "sophisticated hypothetico-deductivism": fit a model, check it against data, reject it, revise. It does not look like induction by endless updating [10]. Updating within a model tells you nothing about whether the model is wrong.
- Cromwell's rule (Lindley, 1971) is the formal edge case. A prior of 0 or 1 cannot be moved by any evidence, so reserve those values for logical truths [11]. Most real overconfidence is a softer version of this: a prior at 0.99 that should be 0.9.

**2. What people actually do: the Benjamin meta-analysis [1] (full text read; page numbers from NBER WP 25200).**
- **Model.** Posterior odds = (likelihood ratio)^c × (prior odds)^d. Bayes' rule is c = d = 1 (p. 54).
- **Stylized Fact 1.** "Underinference is by far the dominant direction of bias." Edwards' conservatism result survives.
- **Stylized Fact 2.** Underinference gets worse as sample size grows. People treat a large sample as barely more informative than a small one, the non-belief in the law of large numbers.
- At N = 1, mean ĉ = 0.70 (SE 0.057), and 0.86 (SE 0.078) in incentivized experiments (pp. 62–63).
- **Stylized Fact 7: base-rate neglect.** Prior weight d̂ = 0.60 (SE 0.066), and 0.43 (SE 0.086) when incentivized (p. 76). Incentives made prior neglect worse, not better.
- **Synthesis, pp. 158–159.** "Whether people update too much or too little is the wrong question. A better question is when." People over-update in three cases:
  - (a) the two hypotheses predict similar data;
  - (b) the signal agrees with the prior (prior-biased updating, i.e. confirmation);
  - (c) the prior is extreme and the signal points against it (base-rate neglect).

  Cases (b) and (c) push in opposite directions, and Benjamin says no one has tested how they interact.
- **The historical reversal.** When Tversky first described Edwards' conservatism work in 1968, Kahneman thought "the idea that people were conservative Bayesians did not seem to fit with the everyday observation of people commonly jumping to conclusions" [1, p. 158, quoting Kahneman 2002]. The field then abandoned the conservatism literature. Benjamin's meta-analysis brings it back: both effects are real.

**3. Base-rate neglect: the famous error, and how much weight it deserves.**
- **Casscells et al. (1978), replicated by Manrai et al. (2014).** The problem: a disease with 1/1,000 prevalence and a test with a 5% false-positive rate. The answer is about 1.96%. Only 14 of 61 physicians and trainees (23%) got it right, and the most common answer was 95% [3].
- **Eddy (1982).** 95 of 100 physicians put P(cancer | positive mammogram) at 70–80%. The Bayesian answer is 7.8%: 8 true positives out of 103 positives [2, quoting Eddy].
- **The fix is representation, not training.** Gigerenzer and Hoffrage recast the same problems as counts ("10 of every 1,000 women… 8 of 10… 95 of 990"). Bayesian answers rose from **16% to 46%** on the standard menu and from 28% to 50% on the short menu, across 15 problems. The format effect was about three times the size of the menu effect [2, full text read]. Their Result 3: in natural sampling, "neglect of base rates is perfectly rational", because raw counts already contain the base rate [2].
- **Koehler (1996) counter-literature.** "We have been oversold on the base rate fallacy." Base rates "are almost always used". How much they are used depends on task structure, frequency representation, and how reliable and diagnostic they are. On normative grounds, "few tasks map unambiguously into the narrow framework" held up as the standard [4, abstract].
- **Same error, higher stakes.** In the Sally Clark case, 1/8,543 was squared to reach "1 in 73 million". That assumed independence the RSS called "statistically invalid", and the figure was then read as the probability of innocence, which is the prosecutor's fallacy [12].
- **Same error in research.** Ioannidis's PPV formula is Bayes' rule applied to a field [13]. With prior odds R = 0.1, power 0.8 and α = 0.05, PPV = 0.08 / 0.13 ≈ **62%**. So about 38% of "significant" findings are false before any bias is counted (my arithmetic on his formula). A p-value is P(D|H₀), not P(H₀|D) [2, the "Fisherian" misreading].

**4. The update step: what forecasting tournaments show.**
- **Good Judgment Project (IARPA ACE).** Probability training had forecasters "consider reference classes", "average multiple estimates", and avoid "overconfidence, the confirmation bias, and base-rate neglect". Training improved Brier scores in Year 1 (F(2,1586) = 14.29, p < .001) and Year 2 (F(1,882) = 19.12) [5, full text read]. Best forecasters opened a question near the base rate. On the China Sea question they started at about 20%, "the base rate of such events in 4-month periods", then moved down over time [5].
- **Calibration failures come from not updating.** Forecasts of 100% made in the first 20% of a question's life were right about 70% of the time. The same forecasts made in the last 20% were right about 90% of the time [5].
- **Atanasov et al. (2020): over 400,000 forecasts on about 500 questions.** Update *magnitude* predicted out-of-sample accuracy best. Small-increment updaters had about 30% lower Brier scores than large-increment updaters. Training made updates about 12% smaller, which accounts for 29% of training's causal effect on accuracy [6].
- **Contradiction on record.** Hauenstein et al. (2024, *Psychological Science*) reanalyzed the GJP data with item response theory. Uncontrolled method variance "substantially eliminated, reduced, and, in some cases, even reversed" the teaming and training effects [7, abstract via APS]. The small-steps correlation is not directly attacked, but the training-causes-accuracy claim is now disputed.

**5. The prior step: reference classes and the outside view.**
- Kahneman and Lovallo (1993): decision makers "are excessively prone to treat problems as unique, neglecting both the statistics of the past and the multiple opportunities in the future". The **inside view** gives "bold forecasts". Failing to aggregate across bets gives "timid choices" [8]. The outside view is choosing a prior deliberately. Koehler's objection sits at the same point: nature does not hand you the reference class [4]. That choice is where the judgment actually lives.

**6. The finance translation.**
- **Barberis, Shleifer and Vishny (1998)** build investor sentiment from the two biases in [1]. Conservatism (slow updating) produces **underreaction** to earnings news. Representativeness (over-reading a run of news) produces **overreaction** to streaks [14]. Benjamin calls this the start of "quasi-Bayesian" modeling: the agent is fully Bayesian with respect to the wrong model [1, p. 160]. That is the precise sense in which a market can be "Bayesian" and still wrong.
- **Kelly sizing.** Kelly's edge is extremely sensitive to parameter estimates, especially the mean. It is "dangerous to those whose estimates are in error and leads them to poor betting and possible bankruptcy". Fractional Kelly is the standard hedge [15].
  - The textbook continuous case is growth g(f) = fμ − f²σ²/2, with Kelly fraction f* = μ/σ².
  - Betting 2f* (because you think your edge is twice what it is) gives **zero** growth.
  - Half-Kelly keeps 75% of the maximum growth rate with a quarter of the variance.
  - (inference) Fractional Kelly is what a Bayesian gets by averaging over a posterior on μ instead of plugging in its mean. It is the sizing form of Cromwell's rule.

## How this connects to the wiki
- **Strengthens: `[[prospect-theory]]`.** Prospect theory is the *preference* half of Kahneman–Tversky: how people value outcomes once they have probabilities. This brief is the *belief* half: how they form those probabilities. The page cites only the 1979 paper. The 1973–74 judgment papers (representativeness, base rates) belong beside it, since a full decision is a biased belief fed into a biased value function. The 2026-06-14 prospect-theory Ford brief already flagged `[[daniel-kahneman]]` for a page; this adds a second reason.
- **Strengthens: `[[margin-of-safety]]`.** Margin of safety is the large-world response to Savage's small-world restriction [9]. You buy room to be wrong because you cannot list every surprise in advance. It sits with fractional Kelly as the same instinct, applied to valuation instead of sizing.
- **Strengthens: `[[finance-career]]` / `[[sales-and-trading]]`.** BSV's under- and overreaction [14] is the standard behavioral account of post-earnings drift and momentum reversal, and it maps one-to-one onto Benjamin's c < 1 and case (c). Useful desk vocabulary: a flow trader who fades headline overreaction is betting on case (c); one who rides drift is betting on c < 1.
- **Strengthens: `[[markov-decision-processes]]`.** (inference) A Bayesian decision-maker in an MDP with hidden state is running a POMDP, where the belief state is the posterior. The page's catastrophic-absorber result then implies that belief errors near an absorbing state are asymmetrically costly. No source in this brief makes that argument; flag it for a synthesis.
- **Strengthens: `[[bayesian-rag-evaluation]]` / `[[eval-safety-gap]]`.** RAT treats LLM-as-judge scores as "calibrated noisy observations", which is a likelihood with c < 1 set on purpose. Its annotation-allocation finding is value-of-information reasoning. The Gelman–Shalizi point [10] carries over: a Bayesian eval model still needs posterior predictive checks, or it will confidently score a pipeline it has misspecified.
- **Strengthens: `[[llm-knowledge-boundary]]`.** Knowing where your knowledge ends is calibration. GJP's result that 100% calls were right only about 70% of the time early in a question [5] is the human baseline to compare model abstention against.
- **Extends: `[[psychology]]` / `[[philosophy-domain]]` / `[[philosophy]]`.** Bayesianism vs. Popperian falsification is a core epistemology debate. Gelman–Shalizi [10] place successful Bayesian practice on Popper's side. That links to the Popper/fallibilism thread in `2026-07-28-soros-reflexivity-epistemology-markets` (raw brief).
- **Extends (raw briefs, no pages yet):**
  - `2026-09-14-map-is-not-the-territory-model-failure-modes`: Savage's small world is the map and the large world is the territory. Benjamin's "quasi-Bayesian" agent, Bayesian relative to the wrong model, is the formal version of mistaking one for the other.
  - `2026-08-02-ergodicity-vs-expected-value`: Kelly's link to the posterior is the missing bridge. That brief flagged `[[kelly-criterion]]` for a page; this is the **third** Ford brief to flag it.
  - `2026-08-09-taleb-antifragility-convexity-barbell`: thin-tailed priors in a fat-tailed world are Cromwell's rule broken softly.
- **Contradicts: nothing in the wiki directly.** The live contradiction is inside the literature: [1]/[3] versus [2]/[4] on how real base-rate neglect is, and [5] versus [7] on whether training works.
- **New pages worth writing:**
  - `[[bayesian-updating]]` (concept, the hub): odds form, the c/d parameterization, Benjamin's "when, not whether" synthesis, Cromwell's rule, the small-world boundary.
  - `[[base-rate-neglect]]` (concept): Casscells/Manrai, Eddy, Gigerenzer–Hoffrage frequency formats, Koehler's rebuttal, the prosecutor's fallacy. Present both sides with their numbers.
  - `[[reference-class-forecasting]]` (concept): Kahneman–Lovallo inside vs. outside view, and the reference-class problem as the real judgment.
  - `[[superforecasting]]` + `[[philip-tetlock]]`: GJP, small-step updating, and the Hauenstein 2024 challenge. Tetlock has no page yet despite being an obvious neighbor.
  - `[[kelly-criterion]]`: third flag. Now carries its Bayesian reading (fractional Kelly as integrating over parameter uncertainty) alongside the Samuelson objection from the ergodicity brief.
  - `[[small-worlds-vs-large-worlds]]` (concept): Savage and Binmore. The one idea that keeps the other pages from over-claiming.
  - `[[proper-scoring-rules]]` (concept): Brier, log, spherical, and the calibration/resolution decomposition [5]. Needed before any forecasting page is well-founded.
  - `[[expected-utility-theory]]`: flagged by three prior briefs and still missing. Savage's subjective EU is its Bayesian foundation, so this brief adds a fourth reason.

## Where we're uncertain
- **Lab vs. field.** Benjamin's c and d come mostly from bookbag-and-poker-chip experiments with two states and binomial signals [1]. Whether the same c ≈ 0.7 holds for traders reading earnings or recruiters reading résumés is not established. BSV assumes it roughly does but does not measure it [14].
- **How cases (b) and (c) interact** is untested by Benjamin's own account [1, p. 160]. So the rule "over-update near 50/50 priors, under-update near extreme ones" is his conjecture, not a finding.
- **The training effect is contested.** Hauenstein et al. [7] reanalyze the GJP data behind [5]. I read only the abstract summary, not the full IRT reanalysis, so I cannot say whether the small-update effect in [6] survives their controls. Next-pass verification item.
- **Atanasov numbers** (about 30% Brier gap, 12% smaller updates, 29% mediation) come from the abstract and search summaries. The full OBHDP text was not parsed.
- **Manrai 23%** is from the JAMA abstract and secondary citations. **Kahneman–Lovallo, Koehler, Gelman–Shalizi, BSV, and MacLean–Thorp–Ziemba** are from abstracts. **Cromwell's rule** is via Wikipedia's citation of Lindley (1971). The book was not read.
- **Full text read:** Benjamin [1], Gigerenzer–Hoffrage [2], Mellers et al. [5], Binmore [9]. Treat claims from those four as tier-1 and the rest as abstract-level.
- **The Kelly half-Kelly arithmetic** is standard textbook math I derived, not quoted from [15]. The link between fractional Kelly and posterior averaging is marked as inference.

## If Kenneth wants to push further
1. **Dossier on the Good Judgment Project controversy.** Read Mellers 2014, Atanasov 2020, and Hauenstein 2024 in full and decide whether "small frequent updates" is a skill, a training artifact, or a selection effect. It is the one prescriptive habit in this brief worth adopting personally, so it should rest on solid evidence.
2. **Concept pass: Bayes on a trading desk.** Take BSV's regime-switching investor, Benjamin's c/d, and one real post-earnings-drift dataset, and ask whether sell-side flow commentary systematically under-weights earnings surprises (c < 1). This turns the brief into a testable S&T interview talking point.

## Sources

Accessed 2026-09-28. Tiers: **primary** (original work, paper, filing, founder direct), **trade** (established journalism, secondary scholarship), **scraped** (aggregator / blog / vendor / Wikipedia). Verification: **[FT]** = full text read this pass; **[AB]** = abstract or search summary only.

1. **Benjamin, D. J. (2019). "Errors in Probabilistic Reasoning and Judgment Biases." *Handbook of Behavioral Economics* Vol. 2, pp. 69–186 (NBER WP 25200).** https://www.nber.org/system/files/working_papers/w25200/w25200.pdf — meta-analysis of c/d updating weights, Stylized Facts 1–11, "when, not whether" synthesis. Tier: primary. [FT]
2. **Gigerenzer, G. & Hoffrage, U. (1995). "How to improve Bayesian reasoning without instruction: Frequency formats." *Psychological Review* 102, 684–704.** https://pages.ucsd.edu/~scoulson/203/GG_How_1995.pdf — 16% → 46% Bayesian answers with natural frequencies; mammography problem; Eddy 70–80%. Tier: primary. [FT]
3. **Manrai, A. K. et al. (2014). "Medicine's Uncomfortable Relationship With Math: Calculating Positive Predictive Value." *JAMA Internal Medicine* 174(6).** https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/1861033 — replication of Casscells et al. (1978); 14/61 = 23% correct, modal answer 95%. Tier: primary. [AB]
4. **Koehler, J. J. (1996). "The base rate fallacy reconsidered." *Behavioral and Brain Sciences* 19(1), 1–17.** http://www.fitelson.org/koehler_brf.pdf — "oversold" critique; base-rate use depends on task structure; reference-class ambiguity. Tier: primary. [AB]
5. **Mellers, B. et al. (2014). "Psychological Strategies for Winning a Geopolitical Forecasting Tournament." *Psychological Science* 25(5).** https://journals.sagepub.com/doi/10.1177/0956797614524255 — training content (reference classes, base-rate neglect), Brier results, calibration decay on early 100% forecasts. Tier: primary. [FT]
6. **Atanasov, P., Witkowski, J., Ungar, L., Mellers, B., Tetlock, P. (2020). "Small steps to accuracy: Incremental belief updaters are better forecasters." *OBHDP*.** https://www.sciencedirect.com/science/article/abs/pii/S0749597819300949 — 400k+ forecasts; update magnitude is the best predictor; about 30% Brier gap. Tier: primary. [AB]
7. **Hauenstein, C. E., Thomas, R. P., Illingworth, D. A., Dougherty, M. R. (2024). "Rethinking the Role of Teams and Training in Geopolitical Forecasting." *Psychological Science*.** https://www.psychologicalscience.org/journals/psychological-science/09567976241266481/ — IRT reanalysis; training and teaming effects reduced or reversed. Tier: primary. [AB]
8. **Kahneman, D. & Lovallo, D. (1993). "Timid Choices and Bold Forecasts." *Management Science* 39(1), 17–31.** https://pubsonline.informs.org/doi/10.1287/mnsc.39.1.17 — inside vs. outside view. Tier: primary. [AB]
9. **Binmore, K. "Making Decisions in Large Worlds" (UCL working paper; cf. *Rational Decisions*, Princeton UP 2009) on Savage (1954), *Foundations of Statistics*.** https://discovery.ucl.ac.uk/14433/1/14433.pdf — small vs. large worlds; Savage's "ridiculous"/"preposterous"; Bayesian vs. "Bayesianite". Tier: primary. [FT]
10. **Gelman, A. & Shalizi, C. R. (2013). "Philosophy and the practice of Bayesian statistics." *BJMSP* 66, 8–38.** https://bpspsychub.onlinelibrary.wiley.com/doi/abs/10.1111/j.2044-8317.2011.02037.x — Bayesian practice as hypothetico-deductive; model checking outside the posterior. Tier: primary. [AB]
11. **"Cromwell's rule" (Lindley, *Making Decisions*, 1971).** https://en.wikipedia.org/wiki/Cromwell%27s_rule — priors of 0/1 are immovable by evidence. Tier: scraped. [AB; book not read]
12. **Royal Statistical Society (2001). Statement on *R v. Sally Clark*.** https://rss.org.uk/RSS/media/File-library/Membership/Sections/2020/Sally-Clark-RSS-statement-2001.pdf — "1 in 73 million has no statistical basis"; independence and prosecutor's fallacy. Tier: primary. [AB]
13. **Ioannidis, J. P. A. (2005). "Why Most Published Research Findings Are False." *PLoS Medicine* 2(8): e124.** https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.0020124 — PPV as Bayes' rule over a research field. Tier: primary. [AB]
14. **Barberis, N., Shleifer, A., Vishny, R. (1998). "A model of investor sentiment." *Journal of Financial Economics* 49, 307–343.** https://nicholasbarberis.github.io/bsv_jnl.pdf — conservatism → underreaction; representativeness → overreaction. Tier: primary. [AB]
15. **MacLean, L. C., Thorp, E. O., Ziemba, W. T. (2010). "Long-term capital growth: the good and bad properties of the Kelly and fractional Kelly capital growth criteria." *Quantitative Finance* 10(7), 681–687.** https://www.researchgate.net/publication/227623956 — sensitivity to mean estimates; fractional Kelly as the hedge. Tier: primary. [AB]

### Triangulation notes
- **People under-weight priors (base-rate neglect)**: [1] (meta-analytic d = 0.60), [3] (23% correct), [2] (16% correct in probability format), and the case record [12] all converge. [4] disagrees on size and generality, and [2] disagrees on cause (format, not mind). Resolution: the neglect is real in single-event probability formats and shrinks sharply with frequency formats and learned base rates. [1], [2] and [4] are all compatible with that reading.
- **People under-weight evidence (conservatism)**: [1] alone gives the strong meta-analytic statement. [14] builds a finance model on it, and [5] (early 100% calls right only 70% of the time) is consistent with it from the other side. Two independent supports plus the meta-analysis. Field validation is still thin.
- **Small, frequent updates beat large, rare ones**: [6] directly, [5] indirectly (training works and involves updating), contested by [7]. Only two supporting sources, and they share the GJP dataset, so they are not independent. **Not triangulated. Hold as provisional.**
- **Bayes is valid only in small worlds; practice needs model checking**: [9] (Savage via Binmore), [10] (Gelman–Shalizi), and [11] (Cromwell as the degenerate case) converge from decision theory, statistics, and the philosophy of priors. Strong.
- **Point-estimate sizing is the expensive practitioner error**: [15] directly. The g(f) arithmetic is standard. The posterior-averaging reading is my inference, consistent with [9]'s small-world warning. One primary plus derivation. Needs a second primary (e.g., Thorp's own writing) on the next pass.
