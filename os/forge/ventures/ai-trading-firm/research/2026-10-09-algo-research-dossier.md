---
date: 2026-10-09
author: ANVIL (forge)
venture: ai-trading-firm
status: research brief. Citations were checked against abstracts or publisher pages this session unless marked otherwise.
---

# The research behind the strategy book

**Bottom line.** The literature supports three things a solo trader can actually run: trend
following across asset classes, carry/trend timing of bond duration, and slow
news-and-uncertainty regime signals. It doesn't support discretionary day trading,
and the best-known Fed-calendar anomaly may already be gone. LLM headline sentiment
is real, but it's strongest in small stocks, it decays as adoption rises, and it can
only be validated FORWARD. Any backtest inside a model's training window leaks.

Every rule built from these papers is fixed in `../lab/PREREGISTRATION.md`.

## 1. Base rates. Read these first.

| Paper | Finding | What it means here |
|---|---|---|
| Barber, Lee, Liu, Odean (2014), *J. Financial Markets* 18:1-24, "The Cross-Section of Speculator Skill" | Taiwan day traders, 1992-2006. **Less than 1%** can predictably and reliably earn positive abnormal returns net of fees. | Discretionary intraday trading isn't the business. The book is systematic and holds positions for days to months. |
| Chague, De-Losso, Giovannetti (2020), FGV EESP WP 525, "Day Trading for a Living?" | Brazilian index-futures day traders who persisted 300+ days: **97% lost money**. 1.1% earned more than the minimum wage. No evidence of learning. | "I'll get better with practice" isn't supported. The Trading Floor sim trains execution and microstructure intuition, which is a different skill from picking direction. |
| McLean & Pontiff (2016), *J. Finance*, "Does Academic Research Destroy Stock Return Predictability?" | 97 published predictors earn **26% less** out of sample and **58% less** after publication. | Every strategy below is reported before and after its paper's publication date. Expect roughly half the paper's number. |
| Harvey, Liu, Zhu (2016), *Rev. Financial Studies* 29(1):5-68, "...and the Cross-Section of Expected Returns" | With multiple testing, a new factor needs **t > 3.0**, not 2.0. "Most claimed research findings in financial economics are likely false." | The lab counts its trials and deflates the Sharpe ratio. |
| Bailey & Lopez de Prado (2014), *J. Portfolio Management* 40(5):94-107, "The Deflated Sharpe Ratio" | Corrects the Sharpe ratio for the number of trials and for non-normal returns. | The lab's GO-PAPER gate is DSR > 0.95 at N = 7 trials. |

## 2. Macro and rates

| Paper | Finding | Strategy |
|---|---|---|
| Moskowitz, Ooi, Pedersen (2012), *J. Financial Economics*, "Time Series Momentum" | Significant TSMOM in **all 58** liquid futures across equity indices, currencies, commodities and bonds. It persists 1-12 months and partially reverses at longer horizons. | **S1** (ETF proxy: 12-month sign, vol-scaled) |
| Hurst, Ooi, Pedersen (2017), *J. Portfolio Management*, "A Century of Evidence on Trend-Following Investing" | Positive returns and low correlation to traditional assets in every decade for over a century, across 67 markets. Sources disagree on the start date (1880 vs 1903). | supports S1 |
| Koijen, Moskowitz, Pedersen, Vrugt (2018), *J. Financial Economics* 127(2):197-225, "Carry" | Carry predicts returns across asset classes, bonds included. Publication details verified; the bond-specific results were NOT re-read this session. | **S3** (carry leg: 10y-3m slope > 0) |
| Asness, Moskowitz, Pedersen (2013), *J. Finance*, "Value and Momentum Everywhere" | Momentum and value premia show up across asset classes, bonds included. Cited from memory, not re-verified this session. | **S3** (trend leg) |
| Lucca & Moench (2015), *J. Finance* 70:329-371, "The Pre-FOMC Announcement Drift" | Since 1994, **more than 80% of the US equity premium** was earned in the 24h before scheduled FOMC announcements (NY Fed's own summary of the 2012 draft; the published version says "sizable fractions"). | **S2** |
| Kurov, Wolfe, Gilbert (2021), *Finance Research Letters* 40, "The Disappearing Pre-FOMC Announcement Drift" | With data through 2019, **the drift essentially disappeared after 2015**. Other work disagrees: Ignatieva & Ohashi (2025, *Applied Economics*) still find it, though short-lived. | S2 is tested 1994-2011 / 2012-15 / 2016+. Expect it to be DEAD. |
| Cieslak, Morse, Vissing-Jorgensen (2019), *J. Finance* 74(5):2201-2248, "Stock Returns over the FOMC Cycle" | Since 1994, the equity premium was earned **entirely in even weeks** of FOMC cycle time (weeks 0, 2, 4, 6). | Candidate for v2. Deliberately NOT in v1, to keep the trial count honest. |
| Baker, Bloom, Davis (2016), *Q. J. Economics*, "Measuring Economic Policy Uncertainty" | Newspaper-based EPU index, daily, free on FRED (USEPUINDXD) from 1985. | data source for S5 |
| Brogaard & Detzel (2015), *Management Science* 61(1):3-18 | **Higher EPU forecasts HIGHER excess market returns**: +1 SD -> +1.5% over 3 months (6.1% annualized). Uncertainty is a priced risk. | **S5** (contrarian: lean in when EPU spikes) |

**Kenneth's own evidence here.** In the Rate Exposure work, a free yield-curve proxy
beat the FOMC Engine at calling the direction of the move, 91.7% to 65.3%
(`os/auctus/rates/README.md`, 2026-09-17). The fomc-engine's news/text features
made its log loss worse at every regularization level, so they're shipped OFF.
Translation: Fed decisions are priced, and beating the futures strip on "what will
the Fed do" isn't an edge. The rates edges a small account can reach are risk
premia (carry, trend), not forecasts.

## 3. News sentiment

| Paper | Finding | How we use it |
|---|---|---|
| Tetlock (2007), *J. Finance* 62:1139-1168, "Giving Content to Investor Sentiment" | High media pessimism (WSJ "Abreast of the Market") predicts **downward pressure, then reversal** to fundamentals. Noise-trader story, not information. | Short-horizon and contrarian. Needs point-in-time text, which we don't have historically. |
| Shapiro, Sudhof, Wilson (SF Fed WP 2017-01; *J. Econometrics*), "Measuring News Sentiment" | Built a lexicon for economic news. The **Daily News Sentiment Index** (1980 to today, free, updated weekly) is a geometrically decaying trailing average. | **S4**, labeled HYPOTHESIS: the paper is about macro, not a trading rule. |
| Loughran & McDonald (2011), *J. Finance*, "When Is a Liability Not a Liability?" | General-purpose negative-word lists misclassify finance text, so they built finance-specific dictionaries. Cited from memory. | the future Class C scorer for the headline collector |
| Ke, Kelly, Xiu (2019), NBER WP 26186, "Predicting Returns with Text Data" | A supervised sentiment model (SESTM) on Dow Jones Newswires beats generic sentiment scores. News is priced in **with a delay that's larger for small and volatile firms**, and it's tradeable after costs (per the 2020 abstract). | Design target for v2, once the forward archive exists |
| Lopez-Lira & Tang (2023, v6 Oct 2025), arXiv 2304.07619, "Can ChatGPT Forecast Stock Price Movements?" | GPT-4 headline scores predict next-day returns, strongest in **small stocks and on negative news**. v6 uses post-cutoff headlines. **Strategy returns fall as LLM adoption rises.** | This is the "AI-native" angle, and it's a crowded, decaying trade. Single-name small caps carry the highest costs. |
| Glasserman & Lin (2023), arXiv 2309.17322, "Assessing Look-Ahead Bias in Stock Return Predictions Generated by GPT Sentiment Analysis" | LLM backtests carry look-ahead bias (the model knows what happened next) AND a "distraction effect" (what it knows about the company bends its sentiment reading). Anonymized headlines did better in sample. | The reason the collector starts NOW, forward-only, and why company names should get stripped before scoring. |

## 4. Market structure facts that change the plan

- **The Pattern Day Trader rule is going away.** The SEC approved FINRA's amendments
  to Rule 4210 on 2026-04-14. They remove the $25,000 PDT minimum and replace it with
  risk-based intraday margin. Effective 2026-06-04; brokers have until 2027-10-20 to
  implement, and Schwab said it would stop counting day trades on June 8. Sources are
  broker and education sites, not the SEC release itself, so check primary before
  relying on it.
  (https://advisorservices.schwab.com/story/sec-approves-scrapping-25000-day-trader-minimum)
- **Prop-firm "funded trader" evaluations are a fee business.** Self-reported pass
  rates run about 5-20%. Roughly half of those who pass get a payout, about 7% of
  entrants. There's no audited industry data; it's community and firm-reported.
  (https://thepropfirmguide.com/prop-firm-statistics/,
  https://www.financemagnates.com/forex/only-1-in-20-traders-pass-prop-firm-challenges-reports-the-funded-trader/)

## 5. Raising money to trade: the legal line (not legal advice)

- **Reves v. Ernst & Young (1990):** every note is *presumed* to be a security. The
  presumption falls only if the note closely resembles a listed non-security type
  (consumer loans, home mortgages, bank character loans...) once you weigh motive,
  plan of distribution, public expectations and other risk-reducing factors.
- **Stoiber v. SEC (D.C. Cir. 1998)** is the closest fact pattern. A broker borrowed
  $495,000 from thirteen customers on fixed-rate unsecured notes, mostly to fund
  **his own commodities trading account**. The court held the notes were securities.
  His separate borrowing from his parents, with no notes, wasn't part of the action.
  (https://caselaw.findlaw.com/court/us-dc-circuit/1381500.html)
- So a deck shown to several people, asking for loans that fund your trading account,
  is **an unregistered securities offering until a lawyer says otherwise**. That's
  true at a fixed interest rate, not only with profit-sharing. Pooling money in a
  futures account adds CFTC commodity-pool questions. Taking a cut of the profits
  adds investment-adviser questions. Antifraud liability applies to any securities
  offering, registered or not, and that's exactly where an unlabeled backtest becomes
  dangerous.
- The lines that are cleaner: your own capital; a prop-firm evaluation (you trade
  their money under their rules, and their lawyers carry this); a student-managed
  fund's mandate; getting hired onto a desk. Family money is the grey zone. A
  documented loan from one parent isn't Stoiber's thirteen customers, but get the
  structure looked at before money moves.

## What wasn't verified

- The exact 24h basis-point drift figure in the published Lucca & Moench.
- The bond-specific coefficients in Koijen et al. (2018).
- The Shapiro et al. *J. Econometrics* volume and pages (the working paper was verified).
- Hall Street Fund AUM and whether its mandate allows a systematic sleeve: (unknown).

## Sources

- https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101
- https://www.gwern.net/doc/economics/2016-mclean.pdf
- https://www.nber.org/papers/w20592
- https://papers.ssrn.com/abstract=2460551
- https://www.trendfollowing.com/whitepaper/Century_Evidence_Trend_Following.pdf
- https://www.nber.org/papers/w19325
- https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html
- https://libertystreeteconomics.newyorkfed.org/2012/07/the-puzzling-pre-fomc-announcement-drift
- https://ideas.repec.org/a/eee/finlet/v40y2021ics1544612320315956.html
- https://stern.nyu.edu/sites/default/files/assets/documents/cycle_paper_cieslak_morse_vissingjorgensen.pdf
- https://pubsonline.informs.org/doi/suppl/10.1287/mnsc.2014.2044
- https://www.columbia.edu/~pt2238/papers/Tetlock_Media_Sentiment_JF.pdf
- https://www.frbsf.org/wp-content/uploads/wp2017-01.pdf
- https://www.frbsf.org/research-and-insights/data-and-indicators/daily-news-sentiment-index/
- https://www.nber.org/papers/w26186
- https://arxiv.org/abs/2304.07619v6
- https://arxiv.org/abs/2309.17322
- https://caselaw.findlaw.com/court/us-dc-circuit/1381500.html
