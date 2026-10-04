---
agent: ford
query: Frank Knight's risk vs. uncertainty — why the distinction still governs portfolio and venture decisions
date: 2026-10-04
mode: litreview
top_finding: "Knight's line was never really 'probabilities vs. no probabilities'. Savage-style agents can always act as if they hold a prior, and Arrow, LeRoy–Singell and Langlois–Cosgel all reject that reading. The distinction survives as a third variable, confidence in the probability itself (Ellsberg's 'ambiguity'), and that variable shows up in the data. 52% of 3,070 US households are ambiguity-averse, and one SD more aversion cuts stock-market participation by 2.0pp, the same effect as $238k less wealth. Sample mean-variance needs about 3,000 months of data to beat 1/N on 25 assets. In VC, 55% of startups terminate at a loss while the 6% that return more than 5x produce about 50% of gross returns. The decision rules that work under Knightian uncertainty don't try to estimate p harder. They bound the worst case across models (maxmin, robust control, margin of safety, affordable loss) or buy information in stages."
connects_to: [finance-career, sales-and-trading, margin-of-safety, prospect-theory, markov-decision-processes, philosophy-domain, philosophy, psychology, 2026-05-20-ford-girard-mimetic-theory, 2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity, uncertainty-aware-hybrid-evaluation]
---

# Frank Knight's risk vs. uncertainty: why the distinction still governs portfolio and venture decisions

## Mode
**litreview.** The question has a hundred-year paper trail and three live camps that disagree on what the distinction even *is*:
- **The originals:** Knight 1921, Keynes 1921/1937.
- **The subjectivist deflationists:** Savage, Arrow, and LeRoy–Singell's reinterpretation.
- **The ambiguity and robustness school:** Ellsberg, Gilboa–Schmeidler, Hansen–Sargent, Kay–King.

The job is to map those camps and then test the claims against portfolio and venture evidence.

## Answer
Knight's distinction does not hold in its textbook form: "risk has probabilities, uncertainty doesn't." Any agent satisfying Savage's axioms acts as if it has a prior. Arrow said in 1951 that Knight's uncertainties "produce about the same reactions in individuals as other writers ascribe to risks" [5], and LeRoy and Singell argue Knight himself accepted subjective probabilities [9]. What survives is sharper and measurable: **how much confidence you can place in the probability itself.** Ellsberg named this "ambiguity" in 1961 [5]. Hansen formalized it as three layers: risk *within* a model, ambiguity *across* models, and misspecification of the whole model family [8].

The distinction still governs decisions because the third variable moves real money. In a representative sample of 3,070 US households, **52% are ambiguity-averse, 10% neutral and 38% seeking.** A one-SD increase in aversion cuts stock-market participation by **2.0pp (8.7% relative to a 23% base)**, which is equivalent to **$238k less wealth** [10].
- **Portfolios:** sample mean-variance optimization needs about **3,000 months** of data to beat naive 1/N on 25 assets, and none of 14 optimizers consistently beat it out of sample [11]. Parameter uncertainty is Knightian in practice even when the model is textbook.
- **Venture:** probabilities are "unknowable until an investment is made." About **55% of VC-backed startups terminated at a loss**, and the **6% returning more than 5x produced about 50% of gross returns** [12].

The rules that perform under these conditions do not estimate p harder. Either they **bound the downside across a set of models** (maxmin [6], Hansen–Sargent robustness [8], margin of safety, affordable loss [13]) or they **buy information in stages** (VC milestones [12]).

## Why we believe it

**1. What Knight and Keynes actually said (primary text read).**
- **Knight's core sentence.** Knight (1921, Part I Ch. I): "a *measurable* uncertainty, or 'risk' proper, as we shall use the term, is so far different from an *unmeasurable* one that it is not in effect an uncertainty at all" [1].
- **Three probability situations** (Part III Ch. VII) [1]:
  - **a priori**: dice, "absolutely homogeneous classification";
  - **statistical**: empirical frequencies;
  - **estimates**, where "there is *no valid basis of any kind* for classifying instances."
- **Profit lives only in the third type.** "It is this *true uncertainty* which by preventing the theoretically perfect outworking of the tendencies of competition gives the characteristic form of 'enterprise' to economic organization as a whole and accounts for the peculiar income of the entrepreneur" [1]. Profit is the return to bearing what cannot be grouped and insured away. Risk that can be grouped "can be reduced to complete certainty by grouping cases" [1], so it earns only a normal return.
- **Keynes 1937, pp. 213–214** [3, full text read]. Roulette, lottery bonds, life expectancy and weather are *not* uncertain in his sense. "The prospect of a European war… the price of copper and the rate of interest twenty years hence, or the obsolescence of a new invention" are. "About these matters there is no scientific basis on which to form any calculable probability whatever. We simply do not know."
- **Keynes's three coping conventions** (p. 214):
  1. treat the present as a better guide than experience justifies;
  2. assume current prices correctly sum up future prospects;
  3. "fall back on the judgment of the rest of the world… a *conventional* judgment."

  Because the foundation is "so flimsy", conventional valuation is "subject to sudden and violent changes" (pp. 214–215). His p. 216 punchline: the demand to hold money is "a barometer of the degree of our distrust of our own calculations and conventions concerning the future", and the liquidity premium "is the measure of the degree of our disquietude" [3]. That is an ambiguity premium, priced, 24 years before Ellsberg named it.
- **Keynes 1921** (*A Treatise on Probability*) is the philosophical root: probabilities can be non-numerical and non-comparable, and evidence has a separate "weight." I did not read the *Treatise* this pass. I cite it only through Hansen [8], who lists "Keynes (1921) and Knight (1921)" as having "questioned our ability to formulate uncertainty in terms of precise probabilities." (Next-pass item.)

**2. The deflationary attack: maybe the distinction is empty.**
- **Arrow 1951** (quoted in Ellsberg [5], fn. 1): "Knight's uncertainties seem to have surprisingly many of the properties of ordinary probabilities, and it is not clear how much is gained by the distinction."
- **Savage's subjective expected utility** makes every situation "risk" by construction, because coherent choice implies a prior. Langlois and Cosgel put it this way: once subjective probability "routed" objective probability, "there is no state of the world whose probability cannot be articulated. By definition, all probabilistic situations are matters of risk" [9b, full text read].
- **LeRoy and Singell (1987, *JPE*)** reinterpret Knight. He "shared the modern view that agents can be assumed always to act as if they have subjective probabilities." By uncertainty he meant situations where **insurance markets collapse** from moral hazard and adverse selection [9, abstract].
- **Langlois and Cosgel (1993)** push back on both. The distinction is "attributable to the classification of instances rather than to the nature of probabilities." Knight insisted on **two** judgments, "the formation of an estimate and the estimation of its value" (Knight p. 227), and the first is qualitative: scoping which outcomes exist at all [9b]. Their Akerlof contrast is useful. In a lemons market everyone agrees what a lemon is. Under Knightian uncertainty the categories themselves are not shared [9b].
- **Savage drew the boundary himself.** He limited his theory to "small worlds" and called applying it everywhere "ridiculous" [14, via the 2026-09-28 Ford brief].
- **The resolution I'd defend.** The deflationists win the *axiomatic* point: you can always write down a prior. They lose the *behavioral and economic* point, which the next three sections show.

**3. Ellsberg (1961): the distinction becomes observable [5, full text read].**
- **The setup.** Three-color urn: 30 red balls, 60 black and yellow in unknown proportion. In the two-urn version, the majority prefer betting on the known urn for *both* red and black. No probability assignment rationalizes that pattern, so subjects violate Savage's P1 or P2, the Sure-thing Principle.
- **Ellsberg's definition of ambiguity:** "a quality depending on the amount, type, reliability and 'unanimity' of information, and giving rise to one's degree of 'confidence' in an estimate of relative likelihoods." He adds that ambiguity "may be high… even where there is ample quantity of information, when there are questions of reliability and relevance… and particularly where there is conflicting opinion and evidence."
- **Who violated, and how.** Debreu, Schlaifer and Samuelson stuck with the axioms. Marschak and Dalkey violated them "cheerfully, even with gusto." Raiffa violated them and "feel[s] guilty about it." Savage was among those who, after reflection, "wish[ed] to persist in their choices" when last tested.
- **Knight was wrong about his own example.** Knight (p. 219) assumed a man ignorant of an urn's composition "would have to act on the supposition that the chances are equal." Ellsberg's subjects did not [5].

**4. Formal decision rules for ambiguity (primary).**
- **Gilboa and Schmeidler (1989):** maxmin expected utility, J(f) = min over P ∈ C of ∫u∘f dP, where C is a closed convex *set* of priors. It is axiomatized by replacing full independence with **certainty-independence** and adding **uncertainty aversion** [6, read via OCR'd PDF and abstract]. It rationalizes the Ellsberg pattern.
- **Hansen's Nobel lecture (2014)** sets out three sources of uncertainty [8, full text read]:
  - "(i) risk conditioned on a model, (ii) ambiguity about which is the correct model among a family of alternatives, and (iii) potential misspecification of a model or a family of possible models."
  - He frames it as a **two-stage lottery**: stage 1 picks the model (ambiguity), stage 2 draws the outcome (risk).
  - Bayesian averaging collapses the two stages. Ambiguity aversion keeps them separate.
  - His answer to Knight's "existence of a problem of knowledge depends on the future being different than the past" paradox: "the most productive response is not to abandon models but to exercise caution in how we use them."
- **Robustness in practice.** Hansen–Sargent robustness minimizes over models within a relative-entropy neighborhood of a benchmark. The agent "behaves as if… optimizing using the worst-case martingale." Hansen concedes that ambiguity aversion "often will have empirical implications similar to (possibly extreme) risk aversion" [8].
- **Maenhout (2004, *RFS*)** applies robustness to portfolio choice. It "dramatically decreases the demand for equities", and reasonable parameters generate a **4–6% equity premium** [15, abstract]. Knightian concern is one candidate answer to the equity-premium puzzle.
- **Kay and King (2020)** take the non-formal route. They replace risk/uncertainty with **resolvable vs. radical uncertainty**. Their alternatives to probability are asking "What is going on here?", building a **reference narrative** while accepting it "may be wrong", and prioritizing robustness and resilience [16, via review]. Vicky Pryce's criticism is that it is thin on implementation; firms facing true catastrophe "ceased production and just waited" [16].

**5. Portfolio evidence: ambiguity moves allocations.**
- **Dimmock, Kouwenberg, Mitchell and Peijnenburg (2016, *JFE*)** used Ellsberg-urn questions with real incentives on the RAND American Life Panel: 3,258 respondents, 3,070 usable, $23,850 paid out [10, full text read].
  - **Distribution:** 52% averse, 10% neutral, 38% seeking.
  - **Participation and allocation:** +1 SD aversion → −2.0pp participation (8.7% relative), equivalent to 0.41 SD of wealth ($238k). −4.0pp in equity share (7.8% of a 51.4% conditional mean).
  - **Composition:** aversion predicts less foreign stock, *more* own-company stock, and under-diversification.
  - **Crisis behavior:** ambiguity-averse holders were more likely to actively sell in 2008–09.
  - **Competence:** effects are stronger in people with low financial competence, which is the Heath–Tversky competence hypothesis.
  - **Prices:** aversion raises the equity premium in calibration, but "heterogeneity mitigates the effect… as ambiguity-averse and -seeking agents have opposite demands."
- **DeMiguel, Garlappi and Uppal (2009, *RFS*):** none of 14 optimizers consistently beat 1/N across seven datasets on Sharpe, certainty equivalent or turnover. The estimation window needed is about 3,000 months for 25 assets and about 6,000 for 50 [11, abstract and summary]. (inference) This is Hansen's layer (ii) in a portfolio: the "risk" model is right, but the parameters are unknowable at usable sample sizes. The robust choice beats the optimal one.

**6. Venture evidence: Knight's estimates in their natural habitat.**
- **Kerr, Nanda and Rhodes-Kropf (2014, *JEP*)** [12, full text quotes]:
  - p. 28: "This uncertainty is fundamentally different from risk, as Knight (1921) stressed… With Knightian uncertainty, these probabilities are not known, and even the form of the potential outcomes may be unclear."
  - p. 25: success is "virtually impossible to know… until one has actually invested in it."
  - p. 30: "About 55 percent of startups that received venture capital… were terminated at a loss, and only 6 percent of them returned more than five times their investment. This 6 percent group… accounted for about 50 percent of the gross return."
  - pp. 33–34: VCs stage financing to milestones "at which information is revealed", and an important role is "to shut down ventures for which they are receiving bad signals."
  - p. 35: falling experimentation costs (cloud, open source) changed which bets get made.
- **Sarasvathy's effectuation (2001)** studied expert entrepreneurs (15+ years, multiple ventures, at least one IPO) managing "Knightian uncertainty." One principle is **affordable loss**: size the commitment by what you can lose, not by expected return [13, via summary].
- (inference) Staging, affordable loss and maxmin share one structure. None needs a point estimate of p. All three bound the loss under the worst plausible model, keep the option to learn, and let upside stay uncapped.

## How this connects to the wiki
- **Strengthens: `[[finance-career]]` / `[[sales-and-trading]]`.**
  - Keynes's p. 216 line, liquidity preference as "a barometer of… distrust", is the cleanest pre-modern statement of an ambiguity premium.
  - Hansen's three layers [8] are directly useful on a desk: risk inside the model (vol), ambiguity across models (which regime?), misspecification (is the model wrong?). Flight-to-quality days are layer (ii) and (iii) events, not vol events.
  - Dimmock et al.'s crisis-selling result [10] is that behavior, measured.
- **Strengthens: `[[margin-of-safety]]`.** Graham's margin of safety is maxmin [6] done by hand. You value under a pessimistic member of the prior set and buy only if that still clears. The page currently cites only one Berkshire scout. Gilboa–Schmeidler and Hansen give it a formal foundation.
- **Extends: `[[prospect-theory]]`.** Prospect theory covers *risk* attitudes, with known p. Ellsberg covers attitudes to *unknown* p. The 52/10/38 split [10] shows ambiguity attitude is heterogeneous and not reducible to risk aversion. Dimmock et al. control for risk aversion and the effect survives. A full behavioral decision model needs both layers.
- **Extends: `[[markov-decision-processes]]`.** (inference) Robust MDPs, which take a min over a transition-kernel uncertainty set, are the control-theory twin of Hansen–Sargent. The page's absorbing-state result implies ambiguity matters most near ruin.
- **Extends: `[[2026-05-20-ford-girard-mimetic-theory]]`.** Keynes's third convention, "conform with the behavior of the majority… a *conventional* judgment" [3, p. 214], is mimetic desire applied to valuation. Under Knightian uncertainty, imitation is the default epistemics, which explains why conventions break "suddenly."
- **Extends: `[[2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity]]`.** That paper's "ambiguity" is Ellsberg's informational sense: the amount, reliability and unanimity of information. Its finding that resolving ambiguity most improves "constraint adherence" fits Langlois–Cosgel's point that the first Knightian judgment is *scoping the categories*, not estimating p.
- **Extends: `[[uncertainty-aware-hybrid-evaluation]]`.** Calling the oracle when surrogate uncertainty is high is VC staging [12] in engineering form: pay for information exactly where model confidence is lowest.
- **Extends: `[[philosophy-domain]]` / `[[philosophy]]` / `[[psychology]]`.** Keynes 1921 vs. Ramsey/de Finetti (are all probabilities numerical?) is a core epistemology fault line. The psychology side is the Heath–Tversky competence effect [10].
- **Extends (raw Ford briefs, no pages yet):**
  - `2026-09-28-bayesian-reasoning-decision-discipline`: Savage's small world is Knight's risk, and the large world is Knight's uncertainty. Hansen's de Finetti quote, "any opinion… is only vaguely acceptable", is the Bayesian camp conceding the point [8].
  - `2026-09-14-map-is-not-the-territory-model-failure-modes`: Hansen's layer (iii), misspecification, is the formal version of mistaking the map for the territory.
  - `2026-08-02-ergodicity-vs-expected-value` and `2026-08-09-taleb-antifragility-convexity-barbell`: maxmin plus uncapped upside is the barbell. Kay–King's "resilience" is the same instinct without math.
  - `2026-07-28-soros-reflexivity-epistemology-markets`: Keynes's conventions are prevailing biases that "suddenly break down", the same shape as a reflexive boom/bust.
- **Contradicts: nothing in the wiki directly.** The live contradiction is LeRoy–Singell [9] vs. Langlois–Cosgel [9b] on what Knight meant, and Arrow [5] vs. Dimmock et al. [10] on whether it matters behaviorally.
- **New pages worth writing:**
  - `[[knightian-uncertainty]]` (concept, hub): Knight's three probability types, the Keynes 1937 passage, the three rival readings (measurability, insurability, classification), and Hansen's three layers.
  - `[[ambiguity-aversion]]` (concept): the Ellsberg urns, Gilboa–Schmeidler maxmin, smooth ambiguity, the 52/10/38 split and the household-portfolio puzzles.
  - `[[robust-control-hansen-sargent]]` (concept): entropy-ball worst case, the observational equivalence to high risk aversion, and Maenhout's equity premium.
  - `[[frank-knight]]`, `[[john-maynard-keynes]]`, `[[lars-peter-hansen]]` (people). Knight also anchors the Chicago-school lineage relevant to the finance track.
  - `[[effectuation]]` (concept): Sarasvathy's affordable loss, with a direct read across to Kenneth as a founder.
  - `[[naive-diversification-1-over-n]]` (concept): DeMiguel et al. Estimation error as Knightian uncertainty in portfolio construction.
  - `[[expected-utility-theory]]`: now a fifth Ford brief flags it, with Savage's SEU as the target Ellsberg attacks.

## Where we're uncertain
- **Knight's exact paragraph numbers.** Quotes [1] came from Econlib chapter text via a summarizing fetch, verbatim but without paragraph IDs. The page numbers 219, 225, 226, 227 and 233 come via Ellsberg [5] and Langlois–Cosgel [9b]. Verify against the 1921 edition before quoting in an interview.
- **Keynes 1921 not read.** The "weight of evidence" link is secondary only, via [8].
- **LeRoy–Singell is abstract-level** [9]. Their reading is represented through the abstract and Langlois–Cosgel's summary of it, not their full argument.
- **DeMiguel's 3,000-month figure** is from the abstract and summaries, not the full text. Maenhout's 4–6% is abstract-level.
- **Kay–King is second-hand.** I accessed only a review; the book was not read and their own site refused the connection. Treat [16] as tier-trade, and the "reference narrative" mechanics as underspecified.
- **Kerr et al.'s VC distribution.** The 55%/6%/50% figures are quoted from the paper, but I did not verify the underlying dataset (period, vintage, sample). Those numbers are for VC-backed startups, a selected population, not all new ventures.
- **Observational equivalence.** Hansen concedes ambiguity aversion often looks like extreme risk aversion in prices [8], and Dimmock et al. find heterogeneity mutes the price effect [10]. So the *household* evidence is strong and the *asset-pricing* evidence is weak. Do not claim ambiguity aversion explains the equity premium. Claim only that it is one candidate.
- **Is ambiguity aversion a bias or rational?** Unresolved. Raiffa says drill people on the axioms [5]. Gilboa–Schmeidler and Hansen say it is a rational response to a set of priors. This brief takes no side on the normative question. It only claims the behavior is real and priced.
- **Sarasvathy** is via summary [13], not the AMR text.

## If Kenneth wants to push further
1. **Concept pass on Hansen's three layers applied to one trade.** Take a rates or FX position and write down layer (i) (vol), layer (ii) (which regime model: Fed-on-hold vs. cut-cycle) and layer (iii) (what would make both models wrong). Then size it with a maxmin rule against Kelly. This is a strong S&T interview answer because it shows you know where the vol number stops being the risk.
2. **Dossier on Knight himself.** Read Part III Ch. VII–VIII of *RUP* in full, plus LeRoy–Singell and Langlois–Cosgel, and settle the measurability vs. insurability vs. classification reading. That determines whether "Knightian uncertainty" in VC pitch decks is being used correctly. Usually it isn't.

## Sources

Accessed 2026-10-04. Tiers: **primary** (original work, paper, filing, founder direct), **trade** (established journalism, secondary scholarship), **scraped** (aggregator / blog / vendor / Wikipedia). Verification: **[FT]** = full text read this pass; **[AB]** = abstract or search summary only; **[EX]** = verbatim excerpts via fetch, not the whole work.

1. **Knight, F. H. (1921). *Risk, Uncertainty and Profit*. Houghton Mifflin.** https://www.econlib.org/library/Knight/knRUP.html (Part I Ch. I; Part III Ch. VII: https://www.econlib.org/library/Knight/knRUP.html?chapter_num=9) — measurable vs. unmeasurable uncertainty; three probability types; "true uncertainty" as the source of profit. Tier: primary. [EX]
2. **Arrow, K. J. (1951). "Alternative Approaches to the Theory of Choice in Risk-taking Situations." *Econometrica* 19, 404–437.** Not accessed directly; the pp. 417/426 skepticism quote is via [5], fn. 1. Tier: primary. [EX via 5]
3. **Keynes, J. M. (1937). "The General Theory of Employment." *Quarterly Journal of Economics* 51(2), 209–223.** https://www.hetwebsite.net/het/texts/keynes/keynes1937qje.pdf — "We simply do not know" (pp. 213–214); three conventions; money as "barometer of… distrust" (p. 216). Tier: primary. [FT]
4. *(Keynes 1921, *A Treatise on Probability*, not accessed; cited via [8].)*
5. **Ellsberg, D. (1961). "Risk, Ambiguity, and the Savage Axioms." *Quarterly Journal of Economics* 75(4), 643–669.** https://web.archive.org/web/20250907122408/https://www.dklevine.com/archive/refs47605.pdf — urn experiments; P1/P2 violations; definition of ambiguity; Arrow 1951 quote; Savage persisting in violation; Knight's p. 219 intuition contradicted. Tier: primary. [FT]
6. **Gilboa, I. & Schmeidler, D. (1989). "Maxmin expected utility with non-unique prior." *Journal of Mathematical Economics* 18(2), 141–153.** https://www.tau.ac.il/~igilboa/pdf/Gilboa_Schmeidler_MMEU.pdf — maxmin over a convex set of priors; C-independence plus uncertainty aversion. Tier: primary. [FT, poor OCR; abstract and axioms confirmed]
7. *(Savage 1954 accessed via [14].)*
8. **Hansen, L. P. (2014). "Nobel Lecture: Uncertainty Outside and Inside Economic Models." *Journal of Political Economy* 122(5), 945–987.** https://larspeterhansen.org/wp-content/uploads/2016/10/Uncertainty-Outside-and-Inside-Economic-Models.pdf — three components (risk / ambiguity / misspecification); two-stage lottery; Gilboa–Schmeidler and Hansen–Sargent robustness; observational similarity to extreme risk aversion. Tier: primary. [FT]
9. **LeRoy, S. F. & Singell, L. D. (1987). "Knight on Risk and Uncertainty." *Journal of Political Economy* 95(2), 394–406.** https://ideas.repec.org/a/ucp/jpolec/v95y1987i2p394-406.html — Knight accepted subjective probabilities; uncertainty means insurance-market collapse. Tier: primary. [AB]
9b. **Langlois, R. N. & Cosgel, M. M. (1993). "Frank Knight on Risk, Uncertainty, and the Firm: A New Interpretation." *Economic Inquiry* 31(3), 456–465.** https://richard-langlois.uconn.edu/wp-content/uploads/sites/1617/2019/09/Knight-Econ-Inquiry-1993.pdf — classification reading; the two judgments; critique of LeRoy–Singell as Whig history. Tier: primary (secondary scholarship on Knight). [FT]
10. **Dimmock, S. G., Kouwenberg, R., Mitchell, O. S., Peijnenburg, K. (2016). "Ambiguity aversion and household portfolio choice puzzles: Empirical evidence." *Journal of Financial Economics* 119(3), 559–577.** https://repub.eur.nl/pub/80063/DKMP-JFE-2016.pdf — N = 3,070; 52/10/38; −2.0pp participation per SD; $238k wealth equivalence; crisis selling; competence effect. Tier: primary. [FT]
11. **DeMiguel, V., Garlappi, L., Uppal, R. (2009). "Optimal Versus Naive Diversification: How Inefficient is the 1/N Portfolio Strategy?" *Review of Financial Studies* 22(5), 1915–1953.** https://ideas.repec.org/a/oup/rfinst/v22y2009i5p1915-1953.html — 14 models don't beat 1/N; about 3,000-month window for 25 assets. Tier: primary. [AB]
12. **Kerr, W. R., Nanda, R., Rhodes-Kropf, M. (2014). "Entrepreneurship as Experimentation." *Journal of Economic Perspectives* 28(3), 25–48.** https://dash.harvard.edu/server/api/core/bitstreams/7312037e-5984-6bd4-e053-0100007fdf3b/content — Knightian framing (p. 28); 55% loss / 6% >5x / ~50% of returns (p. 30); staging (pp. 33–34); experimentation cost (p. 35). Tier: primary. [EX]
13. **Sarasvathy, S. D. (2001). "Causation and Effectuation." *Academy of Management Review* 26(2), 243–263; and the RealNetworks case on Knightian uncertainty.** https://effectuation.org/publications-library/effectuation-in-the-management-of-knightian-uncertainty-evidence-from-the-realnetworks-case — affordable loss; expert-entrepreneur sample. Tier: primary. [AB]
14. **Binmore, K. "Making Decisions in Large Worlds" (UCL), on Savage (1954), *Foundations of Statistics*.** https://discovery.ucl.ac.uk/14433/1/14433.pdf — small vs. large worlds; Savage's "ridiculous". Tier: primary. [FT in the 2026-09-28 Ford brief; not re-read]
15. **Maenhout, P. J. (2004). "Robust Portfolio Rules and Asset Pricing." *Review of Financial Studies* 17(4), 951–983.** https://ideas.repec.org/a/oup/rfinst/v17y2004i4p951-983.html — robustness cuts equity demand; 4–6% equity premium. Tier: primary. [AB]
16. **Pryce, V. (2020-04-24). Review of Kay, J. & King, M., *Radical Uncertainty: Decision-Making Beyond the Numbers* (Bridge Street / Norton, 2020). Society of Professional Economists.** https://www.spe.org.uk/reading-room/book-reviews/radical-uncertainty — reference narratives; "What is going on here?"; the implementation critique. Tier: trade. [FT of review; book not read]

### Triangulation notes
- **Knight's distinction is not "probabilities vs. none".** [9] (insurability reading), [9b] (classification reading) and [5] (Arrow's skepticism) converge on rejecting the naive measurability reading, from three directions. They disagree on the replacement. [9b] has the better textual support, with Knight's "estimate of an estimate", p. 227. **Strong on the negative claim, contested on the positive one.**
- **Confidence in p is a real, separate variable.** [5] (thought experiment plus sophisticated subjects), [6] (axiomatization), [8] (formal three-layer decomposition) and [10] (incentivized field survey, N = 3,070, robust to risk-aversion controls) converge across theory, lab and field. **Strong.**
- **Ambiguity moves portfolio choice.** [10] directly; [15] in theory; [3] (liquidity preference as distrust) historically. Asset-*pricing* magnitude is not triangulated: [10] says heterogeneity mutes it, and [8] says it is observationally close to risk aversion. **Household level strong, price level provisional.**
- **Estimation uncertainty defeats optimization.** [11] empirically and [8] conceptually (layer ii). Only one empirical primary, but a famous and widely replicated one. Next pass: add Kan–Zhou (2007) or Garlappi–Uppal–Wang (2007) for a second.
- **Venture returns are Knightian, and staging or affordable loss is the response.** [12] (data plus staging mechanism), [13] (expert-entrepreneur behavior) and [1] (profit as the return to uninsurable uncertainty) converge. The 55/6/50 numbers are single-source. Next pass: verify against Hall–Woodward (2010) or Correlation Ventures data.
- **The narrative/resilience response (Kay–King).** [16] only, via a review, partly echoed by [8]'s "caution in how we use [models]". **Not triangulated; hold as framing, not evidence.**
