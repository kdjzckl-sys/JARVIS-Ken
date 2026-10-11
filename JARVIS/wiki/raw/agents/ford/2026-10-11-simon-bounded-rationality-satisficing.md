---
agent: ford
query: Herbert Simon's bounded rationality and satisficing — the ancestor of behavioral finance
date: 2026-10-11
mode: litreview
top_finding: "Simon is behavioral finance's ancestor by name more than by method. Kahneman credits him and calls his own program 'maps of bounded rationality,' but heuristics-and-biases (and the anomaly finance built on it) still measures distance from the rational optimum, the yardstick Simon wanted to drop. Simon's actual claim, that procedure is adapted to environment (the 'scissors'), runs through Gigerenzer's ecological rationality and Lo's adaptive markets instead. The mechanism holds up in the lab: a reservation-stopping rule fits ~77% of search decisions (76 subjects), people miss the best option 44% of the time (11.4% to 80.9% as sets grow 10→40 and complexity rises), and aspiration levels fall as problems get harder. Maximizers land 20% higher starting salaries (n=548) and are less satisfied, but on a cleaner scale the life-satisfaction penalty disappears and the regret link drops from r=.45 to r=.27."
connects_to: [prospect-theory, markov-decision-processes, margin-of-safety, finance-career, sales-and-trading, expert-mental-model, 2026-08-06-tree-of-thoughts-as-a-classical-heuristic-search-problem-for, 2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity, 2026-10-04-knight-risk-vs-uncertainty, 2026-09-28-bayesian-reasoning-decision-discipline, 2026-09-14-map-is-not-the-territory-model-failure-modes]
---

# Herbert Simon's bounded rationality and satisficing: the ancestor of behavioral finance?

## Mode
**litreview.** Three camps claim Simon, and they disagree on what he meant: heuristics-and-biases, constrained optimization, and ecological rationality. The question is partly genealogical and partly empirical, so it needs a map of who says what plus the measured evidence each camp stands on.

## Answer
Simon's 1955–56 claim was **procedural**. Real agents search options one at a time and stop at the first one that clears an **aspiration level**. Whether that is rational depends on the fit between the procedure and the task environment, not on distance from an optimum [1][2][6]. Kahneman explicitly credits Simon and calls the heuristics-and-biases program "maps of bounded rationality." But that program keeps the rational-agent model as its null hypothesis and catalogs deviations from it [4]. Simon wanted to drop that reference point, and behavioral finance mostly adopted the Kahneman–Tversky method. So Simon is the ancestor of the *question*, and Kahneman–Tversky are the ancestors of the *method* finance used. His actual line runs through Gigerenzer [6] and Lo's adaptive markets hypothesis [7].

The core mechanism is real and measurable. In Caplin–Dean–Martin's search experiment, a reservation-stopping rule fits **~77%** of individual search decisions. Subjects miss the best option **44%** of the time, from **11.4%** with 10 simple options up to **80.9%** with 40 complex ones. Estimated aspiration levels **fall as complexity rises** [3].

### Resolution I'd defend (by axis)
- **Descriptive. Do people satisfice? Simon wins.** 72 of 76 subjects search sequentially, and ~77% of stop/continue decisions follow an estimated reservation level [3]. The field data point the same way: maximizers apply to more jobs and lean harder on external comparison [9].
- **Normative. Is satisficing a bias? Neither camp wins outright, but Simon wins more.** Conlisk's deliberation-cost argument means you can't call satisficing suboptimal without an optimization that itself has an unpriced cost. Price that cost and you get a regress, P → F(P) → F²(P)… [5]. Simple rules match or beat fitted models out of sample: Take The Best vs. multiple regression [6], and 1/N vs. 14 optimizers (in [[2026-10-04-knight-risk-vs-uncertainty]]). **But satisficing has a measurable price when stakes scale with complexity.** The average shortfall was **>$8** per choice in the 40-option, high-complexity treatment [3]. In the lab, complexity didn't make people search harder. It made them settle for less.
- **Genealogical. Is Simon the ancestor of behavioral finance? Only partly.** Kahneman [4] and Iyengar et al. [9] cite him as the root, but the analytic template finance adopted, "anomaly = deviation from the optimum," is the one Simon argued against. Lo [7] is the finance writer who actually builds on Simon's environment-fit claim.
- **Welfare. Should you satisfice in your own life? Mostly yes, with one exception.** Maximizers earn **20% more** in starting salary and are **less satisfied** [9]. On a theory-faithful scale, maximizing has no life-satisfaction penalty, and its correlation with regret falls from **.45 to .27** [10]. High standards aren't the cost. Exhaustive alternative search and decision difficulty are.

## Why we believe it

**What Simon actually said**
- **1955, *QJE* 69(1):99–118.** Sequential search over alternatives, an aspiration level dividing satisfactory from unsatisfactory, and a stop at the first acceptable option. Aspiration levels can move as search reveals what's available [1]. The paper says "limited rationality." The phrase "bounded rationality" arrives in *Models of Man* (1957) [1].
- **1956, *Psychological Review* 63(2):129–138.** Organisms adapt well enough to "satisfice"; they do not, in general, "optimize" [2]. Simon revived an archaic Northumbrian/Scots word rather than coining a fresh portmanteau. Most secondary sources get this wrong [2][15].
- **Two blades, not one.** Gigerenzer & Goldstein stress that Simon's bounded rationality "has two sides, one cognitive and one ecological": cognitive limits in *Administrative Behavior* (1945/47), environment fit in the 1956 paper. They quote Simon: "Human rational behavior is shaped by a scissors whose two blades are the structure of task environments and the computational capabilities of the actor" (Simon 1990, p. 7, quoted in [6], p. 651). The analogy appears earlier in Newell & Simon (1972, p. 55) [14].
- **1978 Nobel** "for his pioneering research into the decision-making process within economic organisations" [12].

**Satisficing measured: Caplin, Dean & Martin (2011, *AER* 101(7):2899–2922), via Caplin & Dean's companion paper [3], pp. 11–12**
- Design: 76 subjects, 2 practice + 40 paid rounds, and six treatments (10/20/40 options × 3 or 7 arithmetic operations per option). Subjects could switch picks during deliberation, and a random moment's pick was paid, which makes the search path visible.
- 44% failure to pick the best option on average, ranging from 11.4% (10 options, simple) to 80.9% (40 options, complex). The average shortfall was more than $8 in the hardest cell.
- 72 of 76 subjects are consistent with sequential search that moves from worse to better options. Estimated reservation levels match ~77% of individual stop/continue decisions.
- Reservation levels **fall with complexity** and **rise with set size**, but not enough to offset the extra options. That is Simon's adaptive aspiration level, observed directly.

**Why satisficing isn't "just a bias": Conlisk (1996, *JEL* 34(2):669–700) [5]**
- Four reasons to model bounded rationality (p. 669):
  - the evidence;
  - the track record of bounded models;
  - the "as if" defenses of unbounded rationality "cut both ways";
  - "deliberation about an economic decision is a costly activity, and good economics requires that we entertain all costs."
- Psychology already prices this: "a tradeoff exists between cognitive effort and judgmental accuracy" (Pitz & Sachs, quoted p. 671). Conlisk: "It is ironic that this economic tradeoff should be better recognized in psychology than in economics" (p. 671).
- **The regress (pp. 686–687).** Fold deliberation cost into problem P and you get F(P), which is itself costly to solve, then F²(P), and so on. Savage (1954, p. 30) already suspected "fruitless and endless regression."
- **Camp 2 (constrained optimization).** Sims's rational inattention (2003, *JME* 50(3):665–690) models attention as a finite-Shannon-capacity channel, and it behaves like a signal-extraction or adjustment-cost constraint [11]. It's a productive formalization. (inference) It relocates the regress rather than dissolving it: someone still chose the capacity. Lipman (1991) argues the regress can be closed in a limited sense [16].

**Ecological rationality: simple rules can win, Gigerenzer & Goldstein (1996, *Psych. Review* 103(4):650–669) [6]**
- Take The Best, explicitly a "satisficing" algorithm, searches cues in validity order and stops at the first one that discriminates. It "matched or outperformed" multiple regression and other integration methods in speed and accuracy on the German-cities task while looking up far fewer cue values (p. 650 abstract; competition pp. 655–660).
- Finance analogue, already filed: 1/N beats 14 optimizing portfolio models out of sample, and sample mean-variance needs ~3,000 months of data to beat 1/N on 25 assets (DeMiguel–Garlappi–Uppal, in [[2026-10-04-knight-risk-vs-uncertainty]]). Estimation error is a deliberation cost paid in basis points.

**Into finance: Lo's adaptive markets hypothesis (2004, *JPM*) [7]**
- Lo takes Simon's satisficing and adds evolutionary dynamics. Loss aversion, overconfidence and overreaction are heuristics fitted to past environments. They look "irrational" when the environment shifts, and market efficiency varies with the fit between the population of participants and the environment [7][13].
- Weakness: Lo calls the framework qualitative, and critics note it offers few sharp falsifiable predictions [7][13].

**Kahneman's reframing (2003, *AER* 93(5):1449–1475) [4]**
- Credits Simon (1955, 1979) for bounded rationality and satisficing.
- States the aim as mapping "the systematic biases that separate the beliefs that people have and the choices they make from the optimal beliefs and choices assumed in rational-agent models." The rational-agent model was the source of the null hypotheses. That keeps the optimum as the yardstick, which is the methodological fork from Simon.

**Satisficing as a trait, and the welfare trade**
- Schwartz et al. (2002, *JPSP* 83(5):1178–1197), seven samples. Maximizing goes with lower happiness, optimism, self-esteem and life satisfaction, and with higher depression, perfectionism and regret [8].
- Iyengar, Wells & Schwartz (2006, *Psych. Science* 17(2):143–150), which opens "Expanding upon Simon's (1955) seminal theory." 548 graduating seniors at 11 schools were tracked through the year's job search. High maximizers took jobs with **20% higher starting salaries** but were less satisfied and reported more negative affect at every stage [9].
- Diab, Gillespie & Highhouse (2008, *JDM*), N=191. A theory-faithful maximizing scale showed no correlation with life satisfaction and a regret correlation of r=.27, against .45 for Schwartz's scale. "The interpretation of maximizers as unhappy may be due to poor measurement of the construct" [10].

## How this connects to the wiki
- **Strengthens `[[prospect-theory]]`.** The page treats Kahneman–Tversky (1979) as the origin. Kahneman's own Nobel lecture places the program downstream of Simon [4], so add the lineage line. (inference) Prospect theory's reference point plays the role of Simon's aspiration level: both split outcomes into satisfactory and unsatisfactory, and behavior changes discontinuously at the line.
- **Strengthens `[[markov-decision-processes]]`.** The page's result is that Bellman optimality with absorbing states reproduces the prospect-theory signatures. That is Simon's scissors argument made formal: what reads as a bias in the agent is the structure of the environment (inference).
- **Strengthens `[[margin-of-safety]]`.** (inference) Graham's margin of safety is a satisficing rule: an aspiration level (price ≤ value × (1 − m)) plus a stopping rule (buy when it clears), with no search for the optimal price. It's queued as its own topic. This brief supplies the procedural-rationality foundation; the Knight brief supplies the maxmin one.
- **Extends `[[2026-10-04-knight-risk-vs-uncertainty]]`.** Under Knightian uncertainty the environment blade dominates: no stable p, so fitted optimizers overfit and fixed rules like 1/N win. Satisficing is the procedure; ambiguity is the environment that rewards it.
- **Extends `[[2026-09-28-bayesian-reasoning-decision-discipline]]`.** Full Bayesian updating is the unbounded benchmark. Conlisk's regress [5] explains why practitioners update coarsely, with round priors and few hypotheses, and when that is defensible rather than lazy.
- **Extends `[[2026-08-06-tree-of-thoughts-as-a-classical-heuristic-search-problem-for]]`.** (inference) "Classical heuristic search" is the Newell–Simon lineage, from Logic Theorist and GPS onward. A ToT stopping rule is a satisficing aspiration level.
- **Extends `[[expert-mental-model]]`.** Chase & Simon (1973) estimated that chess masters hold ~50,000 stored patterns ("chunks"), which makes expert intuition largely recognition [14]. That is the tacit-knowledge store the page says retrieval can't reconstruct. Later work found chunks are larger than Simon proposed [14].
- **Extends `[[finance-career]]` / `[[sales-and-trading]]`.** (inference) A desk's stop-loss, profit target and "good enough fill" are explicit aspiration levels with stopping rules. The lab result that aspiration levels fall as complexity rises [3] predicts worse execution quality on complex instruments unless the aspiration level is set *before* the screen gets busy.
- **New page worth writing: `[[herbert-simon]]`.** Person page covering the economics Nobel 1978 and the 1975 Turing Award with Newell, the AI/cognitive-science line (Logic Theorist, GPS, chunking), and organizational theory (*Administrative Behavior*).
- **New page worth writing: `[[bounded-rationality]]`.** Concept page that maps the three camps (constrained optimization, heuristics-and-biases, ecological rationality) and the by-axis resolution above.
- **New page worth writing: `[[satisficing]]`.** Aspiration level, stopping rule, adaptive aspiration, and the CDM evidence, with the maximizer/satisficer trait literature as a sub-section.
- **New page worth writing: `[[ecological-rationality]]`.** Should wait for next week's Gigerenzer vs. Kahneman brief, which is the adjudication this brief deliberately leaves open.
- **New page worth writing: `[[adaptive-markets-hypothesis]]`.** Lo's evolutionary bridge between efficient markets and behavioral finance.

## Where we're uncertain
- **CDM figures are second-hand.** The 44% / 11.4–80.9% / 77% / 72-of-76 / >$8 numbers come from Caplin & Dean's 2010 companion paper summarizing CDM [3], not the *AER* tables. Next pass: verify against *AER* 101(7). The task, arithmetic-expression dollar amounts, is also far from career or portfolio choice. Treat it as proof of mechanism, not proof of magnitude.
- **Simon's own reception story is unverified.** His 1978 Nobel lecture PDF returned 403 at nobelprize.org. Claims that Stigler and Chicago opposed the prize are blog-sourced and not used here.
- **Thaler's line to Simon is unchecked.** I didn't verify whether Thaler's Nobel lecture or *Misbehaving* credits Simon. The genealogical verdict rests on Kahneman [4], Gigerenzer & Goldstein [6], Lo [7] and Iyengar [9]. If Thaler credits Simon directly as a methodological source, the "ancestor by name, not method" verdict weakens.
- **Take The Best's exact accuracy numbers weren't extracted.** The 1996 abstract's "matched or outperformed" claim is verified. The 20-environment out-of-sample table (Czerlinski, Gigerenzer & Goldstein 1999) was not reached. Secondary sources say TTB ≥ regression on average.
- **Chess numbers are estimates.** The ~50,000-chunk figure is an order-of-magnitude estimate, and later work revised chunk size upward [14].
- **The maximizer literature has a measurement problem [10].** The 20% salary premium [9] is one cohort of 548, self-reported, with attrition to 56% by the third wave.
- **Lo's AMH is mostly unfalsified** because it makes few sharp predictions [7][13].

## If Kenneth wants to push further
- **Gigerenzer vs. Kahneman is next in the queue.** This brief sets that one up. It should adjudicate on the out-of-sample record (the Czerlinski et al. 1999 tables, plus later "less-is-more" replications), not on rhetoric.
- **Personal application: set the reservation level for the S&T search before recruiting season gets complex.** When should a pre-committed aspiration level beat optimal stopping (the 37% secretary-problem rule)? CDM says aspiration drifts down with complexity, so a written threshold is a guardrail, not a nicety.

## Sources

Accessed 2026-10-11. Tiers: **primary** (original work, paper, filing, founder direct), **trade** (established journalism, secondary scholarship), **scraped** (aggregator / blog / vendor / Wikipedia).

1. **Simon, H. A. (1955). "A Behavioral Model of Rational Choice." *QJE* 69(1):99–118.** Content via secondary summaries (arXiv 2104.14002; Hey et al., "Satisficing Revised," York). https://arxiv.org/pdf/2104.14002 · https://www.york.ac.uk/media/economics/exec/heypermanaandrochanahastin/Satisficing%20Revised.pdf — sequential search, aspiration level, stopping rule; "limited rationality." Tier: primary (cited); full text not read this pass.
2. **Simon, H. A. (1956). "Rational choice and the structure of the environment." *Psychological Review* 63(2):129–138.** Via https://www.behavioraleconomics.com/resources/mini-encyclopedia-of-be/satisficing/ and https://en.wikipedia.org/wiki/Satisficing — "satisfice, not optimize"; environment structure. Tier: primary (cited) / scraped (summaries).
3. **Caplin, A., Dean, M. & Martin, D. (2011). "Search and Satisficing." *AER* 101(7):2899–2922,** as summarized in Caplin & Dean (2010), "Enhanced Choice Experiments," pp. 11–12. https://www.columbia.edu/~md3405/Other_Paper_5.pdf · replication data https://www.openicpsr.org/openicpsr/project/116100/version/V1/view — 76 subjects, 44% failure, 77% reservation fit, complexity lowers aspiration. Tier: primary (companion working paper read in full; AER tables not read).
4. **Kahneman, D. (2003). "Maps of Bounded Rationality: Psychology for Behavioral Economics." *AER* 93(5):1449–1475.** https://stafforini.com/works/kahneman-2003-maps-bounded-rationality/ · https://kahneman.scholar.princeton.edu/document/8 — credits Simon; frames the program as deviations from rational-agent optima. Tier: primary (excerpts).
5. **Conlisk, J. (1996). "Why Bounded Rationality?" *JEL* 34(2):669–700.** https://msuweb.montclair.edu/~lebelp/ConliskBdRationalJEL1996.pdf — four reasons (p. 669), effort–accuracy tradeoff (p. 671), regress (pp. 686–687). Tier: primary (read).
6. **Gigerenzer, G. & Goldstein, D. G. (1996). "Reasoning the Fast and Frugal Way: Models of Bounded Rationality." *Psychological Review* 103(4):650–669.** https://www.dangoldstein.com/papers/FastFrugalPsychReview.pdf — Take The Best; Simon's two sides; scissors quote (p. 651). Tier: primary (read pp. 650–651; results tables not extracted).
7. **Lo, A. W. (2004). "The Adaptive Markets Hypothesis: Market Efficiency from an Evolutionary Perspective." *Journal of Portfolio Management*.** https://web.mit.edu/Alo/www/Papers/JPM2004.html · https://papers.ssrn.com/abstract=602222 — satisficing + evolutionary dynamics; biases as heuristics fitted to past environments. Tier: primary (abstract/landing).
8. **Schwartz, B., Ward, A., Monterosso, J., Lyubomirsky, S., White, K. & Lehman, D. R. (2002). "Maximizing versus satisficing: Happiness is a matter of choice." *JPSP* 83(5):1178–1197.** https://pubmed.ncbi.nlm.nih.gov/12416921/ — seven samples; maximizing ↔ lower well-being, higher regret. Tier: primary (abstract).
9. **Iyengar, S. S., Wells, R. E. & Schwartz, B. (2006). "Doing Better but Feeling Worse." *Psychological Science* 17(2):143–150.** https://business.columbia.edu/sites/default/files-efs/pubfiles/874/874.pdf — n=548, 11 schools, +20% salary, lower satisfaction. Tier: primary (read).
10. **Diab, D. L., Gillespie, M. A. & Highhouse, S. (2008). "Are maximizers really unhappy? The measurement of maximizing tendency." *Judgment and Decision Making*.** https://www.cambridge.org/core/services/aop-cambridge-core/content/view/73A1FB6A9BCBC4D0DF2ADA87FBFBD6EC/S1930297500000383a.pdf/are-maximizers-really-unhappy-the-measurement-of-maximizing-tendency.pdf — N=191; no life-satisfaction link on a theory-faithful scale; regret .27 vs .45. Tier: primary (read).
11. **Sims, C. A. (2003). "Implications of rational inattention." *Journal of Monetary Economics* 50(3):665–690.** https://collaborate.princeton.edu/en/publications/implications-of-rational-inattention/ — finite Shannon capacity as a constraint; the constrained-optimization camp. Tier: primary (abstract).
12. **Nobel citation (1978) as quoted in *Acta Oeconomica Pragensia*.** https://aop.vse.cz/doi/10.18267/j.aop.597.pdf — "for his pioneering research into the decision-making process within economic organisations." Tier: trade.
13. **CFA Institute, Enterprising Investor (2015), "The Ultimate Satisfice: Is Irrational Behavior Good for Markets?"** https://blogs.cfainstitute.org/investor/2015/08/31/the-ultimate-satisfice-is-irrational-behavior-good-for-markets — Lo extends satisficing; describes rather than justifies. Tier: trade. Critique of AMH testability via https://shostack.org/archive/2006/04/market-efficiency-from-an-evolutionary-perspective — Tier: scraped.
14. **Chase & Simon (1973) chunking estimates, via Gobet & Simon (1996).** https://www.Gwern.net/doc/psychology/chess/1996-gobet.pdf — ~50,000 chunks (order-of-magnitude); later work found larger chunks. Newell & Simon (1972, p. 55) scissors origin via https://www.psych.uni-goettingen.de/de/cognition/publikationen-dateien-neth-3/2006_graynethschoelles_the-functional-task-environment.pdf. Tier: trade.
15. **"Satisfice" word origin.** https://www.worldwidewords.org/indexes/ww-sat2.html — archaic word revived, not coined. Tier: scraped.
16. **Lipman, B. L. (1991). "How to Decide How to Decide How to…: Modeling Limited Rationality." *Econometrica*.** https://sites.bu.edu/blipman/files/2021/10/how_to_decide1991.pdf — the regress can be addressed in a limited sense. Tier: primary (cited, not read).

### Triangulation notes
- **People satisfice in search.** Triangulated across [3] (lab, choice-process data), [9] (field: job search over one year) and [6] (simulation: a satisficing algorithm performs well). All three converge. [3] is the only one that observes the stopping rule directly.
- **Simon as ancestor of behavioral economics/finance.** Triangulated across [4], [6], [7] and [9]. All credit Simon. They disagree on *what* was inherited: [4] inherits the cognitive-limits blade, [6] and [7] insist on the environment blade. Evidence favors [6]/[7] on fidelity to Simon's text (the 1956 title is literally "…and the Structure of the Environment"), and [4] on influence over what finance actually built.
- **Satisficing = optimization with costs?** Triangulated across [5], [11] and [16]. [11] formalizes the cost usefully, [5] shows a full reduction triggers a regress, and [16] says the regress is tractable in a limited sense. Unresolved formally, and irrelevant for practice: either way you end up using a stopping rule.
- **Maximizers are unhappier.** [8] and [9] say yes. [10] says the effect is largely in the scale's decision-difficulty and alternative-search items, not in having high standards. Evidence favors [10]'s narrower reading: the cost is in the search, not the standard.

Save to: JARVIS/wiki/raw/agents/ford/2026-10-11-simon-bounded-rationality-satisficing.md — ready to /ingest after save.
