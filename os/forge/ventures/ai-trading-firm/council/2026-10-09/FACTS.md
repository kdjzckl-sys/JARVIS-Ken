# FACTS: ai-trading-firm (clerk, round 1)

Clerk pack for the Pitch Council run `os/forge/ventures/ai-trading-firm/council/2026-10-09/`. Facts only, no opinion, no vote. Repo paths are relative to the JARVIS root. Web figures marked "self-reported" come from the company itself, and "secondary" means a review or aggregator site. `UNSOURCED` means no primary source was found. `UNKNOWN` means no file or source states it.

---

## 1. Competitors and substitutes

### What a solo trader does today with no product
- **Buy and hold.** Over each strategy's own post-publication window, SPY's Sharpe ranged 0.65–0.80 and 60/40's ranged 0.56–0.78 (`lab/results/RESULTS-v2.md`, "Post-publication against buy-and-hold"). The comparison against the lab's own trials is in §6 below.
- **Trade on discretion.** Fewer than 1% of Taiwan day traders (1992–2006) earned predictable positive abnormal returns net of fees (Barber, Lee, Liu, Odean 2014). 97% of Brazilian index-futures day traders who kept at it for 300+ days lost money (Chague, De-Losso, Giovannetti 2020). Both are cited in `research/2026-10-09-algo-research-dossier.md` §1.
- **Buy a trend/managed-futures ETF** (see the ETF rows below).
- **Pass a prop-firm evaluation** and trade the firm's money under its rules (see the prop-firm rows below). The dossier lists this as one of the "cleaner" legal lines (`dossier` §5).
- **Join a student-managed fund.** Kenneth is already co-VP of one, the Hall Street Fund (§5).

### Crowdsourced and AI quant funds
| Name | What it does | Price to user | Funding / scale | Source |
|---|---|---|---|---|
| **Numerai** | A hedge fund trading on models submitted by outside data scientists through a tournament | n/a | $30M Series C at a $500M valuation (Nov 2025), backed by university endowments, USV, Shine and Paul Tudor Jones. AUM about $550M, up from about $60M three years earlier. J.P. Morgan Asset Management committed up to $500M of capacity (Aug 2025). 2024 net return 25.45%. **All self-reported (press release).** | https://decrypt.co/349433/numerai-raises-30-million-series-c-led-by-top-university-endowments-at-500-million-valuation?amp=1 ; https://fintech.global/2025/11/24/numerai-lands-30m-to-scale-ai-powered-hedge-fund/ |
| **Quantopian** (dead) | A crowdsourced algo platform with its own fund. See §3 | Free community | $48.8M venture funding. Up to $250M allocation from Point72 (2016). 210,000+ members (Aug 2018) | https://en.wikipedia.org/wiki/Quantopian |
| **Sentient Investment Management** (dead) | A market-neutral AI hedge fund (machine learning and evolutionary algorithms) | n/a | Parent raised $143M (Li Ka-shing's VC, Tata). The fund had under about $100M; +4% in 2017, flat in 2018; liquidation announced Sept 2018, less than two years after launch | https://www.bloomberg.com/news/articles/2018-09-07/ai-hedge-fund-sentient-is-said-to-shut-after-less-than-two-years (paywalled; figures from syndicated copies in search results) |

### Retail algo / research platforms
| Name | What it does | Price | Funding / scale | Source |
|---|---|---|---|---|
| **QuantConnect** | Cloud backtesting and live algo trading | Free (no live trading). Researcher $84/mo ($888/yr, 2 live nodes). Team $168/mo. Trading Firm $480/mo. Institution $1,272/mo | User count and funding not stated on the page: `UNSOURCED` | https://www.quantconnect.com/pricing.md |
| **Composer** | No-code strategy builder with backtest and automated execution. Added "Trade With AI" (plain English to a backtested strategy) in Oct 2025. US only; its own SEC/FINRA broker-dealer | App Store: "plans starting at $4/month (billed annually)". A 2022 profile: $24/mo or $288/yr. Sources conflict | $6M seed extension in 2022 (Left Lane Capital), more than $11M total at that time. Later totals conflict ($11M vs $16.7M) | https://betakit.com/?p=341480 ; https://apps.apple.com/us/app/composer-ai-trading/id6471564746 |

### AI or LLM trading products for retail
| Name | What it does | Price | Scale / record | Source |
|---|---|---|---|---|
| **Composer "Trade With AI"** | See above | See above | See above | as above |
| **AIEQ** (Amplify AI Powered Equity ETF, launched 2017) | An "AI-powered" equity ETF. It took over the assets of the actively managed AI Powered Equity ETF and became index-tracking on 2024-01-29 | 0.75% expense ratio | 3-year annualized return 4.8% vs VTI's 9.1%; $102M AUM (Jan 2023 article). No current verified AUM found | https://www.etf.com/sections/news/move-over-chatgpt-ai-powered-etf-outperforms-year ; https://etfdb.com/advisor_reports/AIEQ/ |
| **LLM headline-sentiment signals** (the research, not a product) | GPT-4 headline scores predict next-day returns, most strongly in small stocks and on negative news. "Strategy returns fall as LLM adoption rises." | n/a | n/a | Lopez-Lira & Tang (arXiv 2304.07619v6), per `dossier` §3 |

### Prop-firm funded-trader evaluations
| Name | What it does | Price | Scale | Source |
|---|---|---|---|---|
| **Topstep** | Futures "Trading Combine" evaluation, then a funded account; 90/10 split (secondary) | $50K Combine: $49/mo promo + $149 activation (secondary; list price reported higher; sources conflict). 50K rules: $3,000 target, $2,000 max loss | "$1.5B+ paid out to prop firm traders" all time; "7,000+ traders paid weekly" (**self-reported**) | https://www.topstep.com/ ; https://blog.traderspost.io/article/topstep-pricing-evaluation-guide |
| **FTMO** (since 2015) | Paid evaluation ("Challenge"), then simulated funded capital up to $200,000 | Not shown on the homepage. Secondary figures for the $100K tier conflict ($540–$619) | "4.5 million+" customers, "$650 million+" rewards paid, 140+ countries (**self-reported**) | https://ftmo.com/en/ |
| **Apex Trader Funding** | Futures evaluation; 100% of the first $25K, 90% after (secondary) | Moved from a monthly subscription to one-time pricing in March 2026 (secondary) | Payout totals cited by reviews conflict ($570M–$660M+): `UNSOURCED` (the official site returned 403) | search results only |
| **Industry pass and payout rates** | — | — | Pass rates 5–10% (self-reported, unaudited). The Funded Trader's CEO (Mar 2025): about 20% of funded traders get paid; 1–2% of entrants overall. The dossier cites a different source: "roughly half of those who pass get a payout, about 7% of entrants." About 60% of firms launched 2020–2023 are no longer operating (one publisher's tracking). | https://www.financemagnates.com/forex/only-1-in-20-traders-pass-prop-firm-challenges-reports-the-funded-trader/ ; https://thepropfirmguide.com/prop-firm-statistics/ ; `dossier` §4 |

### Managed-futures / trend ETFs a lender could buy instead
| Ticker | What it does | Fee | AUM | Source |
|---|---|---|---|---|
| **DBMF** (iMGP DBi, since 2019-05-08) | Aims to emulate a group of CTA hedge funds | 0.85% | $5.61B (page undated; passed $5B on 2026-09-18 per a Business Wire release). 1-year total return 22.71%; 9.99%/yr since inception | https://stockanalysis.com/etf/dbmf |
| **CTA** (Simplify, sub-advised by Altis Partners) | Active managed futures | 0.75% | About $1.56B (Jul 2026) | https://etf.pionline.com/fund/CTA ; https://www.sec.gov/Archives/edgar/data/1810747/000182912622018294/simplifyetf_485bpos.htm |
| **KMLM** (KraneShares Mount Lucas Managed Futures Index Strategy) | Managed-futures index strategy | 0.90% | $392.7M (2026-08-24 snapshot) | https://stockanalysis.com/stocks/kmlm/ |

---

## 2. Market size

**Product revenue.** In this version the only customer is Kenneth. "No outside customer and no product revenue" (`PITCH.md`). Revenue = his capital × the realized return, and his capital is `UNKNOWN` (§7).

**Arithmetic on the lab's own numbers (illustrative only, before tax and costs beyond 5 bps).** Over the post-publication window 2012-05-01 to 2026-10-08, S1-U compounded at 6.0%/yr, SPY at 14.6% and 60/40 at 9.3% (`RESULTS-v2.md`). On $10,000 that is about $600/yr, $1,460/yr and $930/yr respectively.

**Managed futures / CTA industry AUM.** Measured sizes disagree by more than 2x. One report set BarclayHedge's record $347B against eVestment's $135B (https://hedgefundalpha.com/news/barclayhedge-reporting-a-new-record-high-of-347-billion-in-managed-futures-but-evestment-showing-just-135-billion-of-assets/). The BarclayHedge total has included Bridgewater: one year it was $337B with Bridgewater and about $215B without (https://www.rcmalternatives.com/?p=8630). A search snippet of ION/BarclayHedge pages gave $339.4B at Q4 2024, but the page wasn't fetched: `UNSOURCED`.

**Trend ETFs (listed above).** DBMF + CTA + KMLM ≈ $7.6B combined (sum of the figures above; their as-of dates differ).

**Prop-firm evaluation industry.** About $2–4B a year in global evaluation revenue (2025, an "industry estimate"; there's no central database) (https://thepropfirmguide.com/prop-firm-statistics/). The most popular account size is $100K, about 45% of purchases (same source, estimate).

**Retail participation.** Retail is 20–25% of US equity volume on average, with a 35% peak in April 2025 (JPMorgan). Record retail net inflows into US stocks in 2025 were about $308B (Reuters) (https://cdn4.benzinga.com/markets/tech/26/01/49671587/retail-investors-historic-2025-streak-record-inflows-record-influence).

**Bottom-up for the "later" market (other solo/student traders).** A bottom-up can't be computed. The pitch marks this market `UNKNOWN` and untested (`PITCH.md`). The number of buyers is `UNSOURCED`. Observed price points: QuantConnect Researcher $888/yr; Composer $4–$24/mo.

**Lenders to an individual's trading account.** Market size `UNSOURCED`. Legally constrained (§6a).

---

## 3. Closest failed attempt

**Quantopian (2011–2020).** Founded by John Fawcett and Jean Bredeche. It raised $48.8M from Spark, Khosla, Bessemer, Point72 Ventures and a16z. In July 2016 Steve Cohen announced that Point72 would put up to $250M behind Quantopian-sourced algorithms. The community grew from 10,000 (2013) to 210,000+ members (Aug 2018). In February 2020 it announced it would return investors' money "due to the underperformance of its investment strategies." It announced its shutdown in November 2020 and took the community platform down on 2020-11-14. Wikipedia quotes Fawcett: crowd-sourcing alpha "was a moonshot." The team disclosed plans to join Robinhood. Source: https://en.wikipedia.org/wiki/Quantopian.
- Fawcett said the market-neutral strategy hadn't produced results for at least two years before Feb 2020. The article says the company gave no reason for closing the community services (https://www.businessofbusiness.com/articles/how-quantopian-died-shut-down-quant-investment-robinhood/).
- Search results cite a 2016 Quantopian paper finding that backtest metrics offered "little value in predicting out of sample performance." The paper itself wasn't fetched: `UNSOURCED` as a primary.

**Sentient Investment Management (2016–2018).** An AI hedge fund liquidated in less than two years after +4% in 2017 and flat in 2018, with under about $100M AUM (https://www.bloomberg.com/news/articles/2018-09-07/ai-hedge-fund-sentient-is-said-to-shut-after-less-than-two-years).

**Kenneth's own prior attempt in this domain.** The FOMC Engine lost to a free yield-curve proxy at calling the direction of the Fed's move, 65.3% vs 91.7%. Its news/text features made log loss worse at every regularization level and ship OFF (`dossier` §2; `registry.json` entry `rate-exposure`).

---

## 4. Timing: what changed in the last 24 months

- **The PDT rule is gone.** SEC approval came in Release No. 105226 (2026-04-14). FINRA Regulatory Notice 26-10 (published 2026-04-20) replaces the pattern-day-trader designation and the $25,000 minimum with intraday margin standards. Effective 2026-06-04; firms may phase in until 2027-10-20 (https://www.finra.org/rules-guidance/notices/26-10). This matches `PITCH.md` and `dossier` §4.
- **LLM news sentiment exists, and it decays.** GPT-4 headline signals predict returns, but "strategy returns fall as LLM adoption rises" (Lopez-Lira & Tang v6, Oct 2025). LLM backtests carry look-ahead bias (Glasserman & Lin 2023). Both are in `dossier` §3. The lab therefore runs news forward-only (`venture README.md`).
- **Institutional money moved toward crowd/AI quant.** J.P. Morgan AM committed up to $500M of capacity to Numerai in Aug 2025 (self-reported, sources in §1).
- **Trend ETF flows.** DBMF passed $5B in Sept 2026 (https://stockanalysis.com/etf/dbmf).
- **Rates backdrop on the day of the pitch.** The 10Y closed at 5.295% and a 30Y auction cleared at 5.618%, "highest since Aug 2000" (Kenny brief in `journal/daily/2026-10-09.md`). The lab models borrowed dollars at DTB3 + 1.50%/yr (`lab/PREREGISTRATION.md`).
- **The pitch's claim "LLM agents cut the cost of a research loop to near zero"** has no cost figure attached: `UNSOURCED`. What is on record: both pre-registrations, both backtests and the ledger were produced on one day, 2026-10-09 (`PREREGISTRATION.md`, `PREREGISTRATION-v2.md`, `ledger.jsonl` timestamps). The proposed daily task costs $0 and uses no LLM (`os/forge/proposals/2026-10-09-trading-lab-daily-task.md`).

---

## 5. The founder

**Who he is, per the repo**
- College student majoring in Mathematical Finance. CLAUDE.md §1 says "college freshman… Currently on semester break." Newer files say sophomore: `compass.md` ("a 4.0 sophomore year") and extro drafts ("a Mathematical Finance sophomore", "class of '29") (`JARVIS/wiki/raw/agents/extro/2026-10-06-extro-daily.md`; `.../2026-10-02-daily-pass-1721.md`). The files conflict. Age 19 appears only in `PITCH.md`.
- Founder of Auctus Systems & Ops and of Alt. Ego. "Alt. Ego is the biggest bet; Auctus Systems & Ops is the cashflow business." Career target: S&T at an investment bank or in asset management. Investment Banking Intern at Acquisition Network (CLAUDE.md §1).
- **Hall Street Fund (Seton Hall's student-managed fund): co-VP.** Extro drafts say "the Hall Street Fund elected me co-VP" (`extro/2026-10-02-daily-pass-1721.md`, `extro/2026-10-06-extro-daily.md`), and "the Co-VP seat ships inside the HSF title line" (`bin/resume/README.md`). Earlier roles there: Equity Research Analyst, PM, Freshman Ambassador, Aug 2025 onward (`JARVIS/wiki/raw/chats/2026-06-16-chatgpt-memory-export.md`). An agent-drafted outreach mentions "a $155k live book" (`wiki/raw/agents/pirate/2026-08-09-the-cie-correction-had-a-twin-and-the-index-that-was-never-a-directory.md`). That is draft text, unverified; the dossier lists HSF AUM and mandate as unknown (`dossier`, "What wasn't verified"). A 200-share Merck position came from his thesis, per an extro draft (`extro/2026-10-02-daily-pass-1721.md`).

**How compass.md ranks his bets**
- The bet: "compound on all fronts at once: Alt. Ego (the biggest bet), Auctus (the cashflow engine), a 4.0 sophomore year, and a high-performance body." Targets by Dec 2027: Auctus $100k MRR; Alt. Ego 10M beta users plus seed funding; a 4.0 for 3 semesters; an S&T internship at JP Morgan; multi-sport athlete (`compass.md`).
- The compass doesn't mention trading, a trading firm or this venture (`compass.md`, full read).
- Non-negotiables: 8+ h sleep, 4+ gym days/wk, 15+ min reading/day, quality time for himself and others, healthy diet. It names the "busy founder… while two companies stall" as the path he's walking away from (`compass.md`).
- The compass is dated "Refreshed: 2026-06-20 / Next refresh due: 2026-09-18" and hadn't been refreshed as of 2026-10-09 (`compass.md`).

**Live bets and their state (registry, 27 entries)**
- `os/forge/ventures/registry.json` lists **27 ventures**: live 1 (Auctus), beta 1 (Alt. Ego), building 3 (PropSignal, Wall Street OS, FOMC Engine), prototype 16, research 3 (WARRANT, Keel, ai-trading-firm), idea 2 (Holdfast, Autism Dating App), parked 1 (drone-compliance). **Live + building + prototype = 20** (21 counting beta).
- No status line among the 27 records a paying customer or revenue. Auctus: "Zero paying clients. Stanton lost" (2026-10-07). Alt. Ego: "Friends beta… 7-day funnel: 42 views, 15 starts, 6 completes." PropSignal: "There has never been a real client org." Most prototypes read "No client on record" or "no outside users" (`registry.json`).
- Prior Pitch Council verdicts: Alt. Ego KILL 1-6 (2026-10-08); drone-compliance KILL 0-7 (2026-10-09) (`registry.json`).
- Dated kill checks on other ventures: Keel 2026-11-28; Auctus 2026-12-01; WARRANT 2026-12-15 (tripwire 2026-11-15); Holdfast 2026-12-15; Wall Street OS 2026-09-30, date already passed (`registry.json`); Trading Floor 2026-12-05, needing at least 10 sessions (`projects/trading-floor.md`).

**Time commitments on record (2026-10-09)**
- S&T recruiting: Blackstone and Piper Sandler applications due 2026-10-09 (about 80 min, 0 submitted at brief time); 37 small-firm S&T drafts merged, first sends Tue 10-13 (`journal/daily/2026-10-09.md`).
- Auctus: the NYAMB event on 10-27 is "the strongest near-term Auctus prospect concentration"; 472 phone-only leads in the Fri/Sat cold-call queue (`journal/daily/2026-10-09.md`).
- WARRANT: "Until 11-15, only the two co-founder talks are allowed" (`registry.json`).
- Training 4–5x/week, plus a return to sprint training, lacrosse and basketball (CLAUDE.md §1).
- "Journal dark 14d+: non-negotiable tracking is blind. Self OS has zero loops." (`journal/daily/2026-10-09.md`).

**Track record relevant to this venture**
- FOMC Engine: deployed on Vercel and refreshed on weekdays; outside users not measured (`registry.json`). It lost to a free curve proxy, 65.3% vs 91.7% (§3).
- Trading Floor: v1 shipped locally on 2026-09-05; 59/60 realism checks against real tape; "No deploy and no outside users on record" (`registry.json`; `projects/trading-floor.md`). Sessions Kenneth has traded: `UNKNOWN` (stored in browser localStorage, not the repo).
- Kenneth's own live trading history or P&L: none found in the repo (`UNKNOWN`).
- **Ratified kill check on this venture:** none. `decisions/` has no file mentioning ai-trading-firm (grep, 0 hits), and the registry's `kill_check` is null (`registry.json`). The pre-registered gate is 6 months of forward paper record, reviewed 2027-04-09 (`PREREGISTRATION.md`; `venture README.md`).

---

## 6. The prototype

> **CHAIR ADDENDUM (ANVIL, 2026-10-09, written after the clerk's glob; the clerk's original line is kept below).** A prototype page now exists: `os/forge/ventures/ai-trading-firm/prototype/index.html`. `prototype/build_page.py` builds it from the lab's output files only. It shows the seven-station research-to-capital machine, all 10 trials, the paper book's target weights from the 2026-10-08 signal, growth of $1 since 2003-08 against 60/40 and SPY, and the gate clock. It's published privately to Kenneth at https://claude.ai/artifact/4TWiUNQPduQKzsF1Jxnr2t. Seats should read `index.html` (the data sits in its `firm-data` JSON block). The backer deck's slide sources are at `C:/Users/lionelke/AppData/Local/Temp/claude/C--Users-lionelke-Downloads-JARVIS/fed40a12-9dac-40f2-a705-8a764d5995d0/scratchpad/deck/project/slides/*.html`.

**There is no `prototype/` folder and no `index.html`** (glob of `os/forge/ventures/ai-trading-firm/**`; superseded by the chair addendum above). What exists:

1. **The lab** (`lab/`): a stdlib-Python CLI with no UI and no broker. The commands are `run.py backtest`, `backtest-v2`, `today`, `mark`, `verify`, plus `news/collect.py` (`lab/README.md`). v1 reproduced 23/23 tests and an identical RESULTS.md on rerun (`os/forge/MEMORY.md` 2026-10-09).
   - **The user's action:** run `today` after the close and read a signals JSON of target weights. For example, S1-U's target from the 2026-10-08 signal is UUP 41.4%, SPY 17.7%, EFA 14.5%, DBC 10.2%, EEM 8.2%, GLD 8.2%, with expected fill 2026-10-12 (`lab/paper/signals-2026-10-08-v2.json`). Kenneth would place every order himself (`PITCH.md`; `venture README.md`).
   - **The result:** a markdown results report and an append-only, hash-chained ledger.
2. **The 10 trials and verdicts at N = 10** (`lab/results/RESULTS-v2.md`; rules in `lab/PREREGISTRATION.md`, `lab/PREREGISTRATION-v2.md`). Gate for GO-PAPER: DSR > 0.95, post-publication Sharpe > 0.30, and positive at 10 bps.

| id | what | verdict | DSR (N=10) | post-pub Sharpe | SPY Sharpe, same window | 60/40 Sharpe, same window | excess CAGR vs 60/40 | post window |
|---|---|---|---|---|---|---|---|---|
| S1-LS | trend long/short, 2.0x cap | WATCH | 0.703 | 0.11 | 0.80 | 0.78 | -6.9 pp | 2012-05-01→ |
| **S1-LF** | trend long/flat, 2.0x cap | **GO-PAPER** | 0.951 | **0.52** | 0.80 | 0.78 | -1.6 pp | 2012-05-01→ |
| S2 | pre-FOMC drift | DEAD | 0.506 | -0.20 | 0.75 | 0.70 | -7.8 pp | 2016-01-01→ |
| S3 | bond carry + trend | WATCH | 0.308 | 0.25 | 0.65 | 0.58 | -5.7 pp | 2018-02-01→ |
| S4 | news-sentiment regime (DNSI) | WATCH | 0.735 | 0.04 | 0.79 | 0.56 | -6.0 pp | 2022-06-01→ |
| S5 | policy-uncertainty contrarian | WATCH | 0.891 | 0.68 | 0.71 | 0.66 | +1.8 pp | 2015-01-01→ |
| BOOK | inverse-vol blend | WATCH | 0.983 | 0.23 | 0.79 | 0.56 | -5.3 pp | 2022-06-01→ |
| **S1-U** | trend long/flat, 1.0x (unlevered) | **GO-PAPER** | 0.971 | **0.59** | 0.80 | 0.78 | -3.3 pp | 2012-05-01→ |
| **BOOK-EW** | equal-weight blend of S1-U/S3/S4/S5 | **GO-PAPER** | 0.977 | **0.48** | 0.79 | 0.56 | -2.7 pp | 2022-06-01→ |
| S6 | FOMC-cycle even weeks | WATCH | 0.902 | 0.08 | 0.72 | 0.59 | -6.5 pp | 2019-10-01→ |

   - Tally: **3 GO-PAPER, 6 WATCH, 1 DEAD** (`RESULTS-v2.md`; `registry.json`).
   - **No trial beat SPY's post-publication Sharpe on its own window.** The closest was S5 at 0.68 vs 0.71. S5 is the only trial that beat 60/40, on both Sharpe (0.68 vs 0.66) and CAGR (+1.8 pp/yr), and it is WATCH, not GO-PAPER (`RESULTS-v2.md`).
   - GO-PAPER post-publication CAGRs vs benchmarks: S1-LF 7.7%, S1-U 6.0% vs SPY 14.6% / 60/40 9.3% (2012-05→2026-10-08). BOOK-EW 7.5% vs SPY 17.2% / 60/40 10.2% (2022-06→, 1,093 days) (`RESULTS-v2.md`).
   - S1-U full-sample: Sharpe 0.61, CAGR 8.7%, maxDD -19.0%, from 1994. Post-publication maxDD -15.4% (`RESULTS-v2.md`).
   - S1-LF clears the DSR gate by 0.0008 at N = 10 (`venture README.md`). It runs 1.58x average gross, so it needs margin (`RESULTS-v2.md`; `PREREGISTRATION-v2.md`).
   - Both Fed-calendar trades died after publication. S6's Sharpe went from 0.63 (1994–2013) to 0.08 (2019-10+) (`RESULTS-v2.md`).
   - Caveats the lab prints itself: S4, S5, BOOK and BOOK-EW run on today's revised sentiment vintages ("optimistic by an unknown amount"); the ETF universe was "chosen in 2026 with hindsight"; no taxes, margin calls or market impact are modeled. Adding near-duplicate trials (S1-U, BOOK-EW) lowered the cross-trial variance and softened the DSR bar, an open methodology item (`RESULTS-v2.md` "What this does NOT model"; `venture README.md` 1b).
3. **Forward record.** The ledger started 2026-10-09T19:18:28Z and has 13 lines: genesis, 7 v1 signals, 1 mark, the v2 prereg record and 3 v2 signals. At the only mark (2026-10-08), every strategy's status is "pending" (`lab/paper/ledger.jsonl`). **Realized forward sessions: 0.** Expected first fills: 2026-10-09 (v1) and 2026-10-12 (v2). The daily task that advances the record is **proposed, not installed**, so "the clock advances only when someone runs it by hand" (`os/forge/proposals/2026-10-09-trading-lab-daily-task.md`). The real-money gate is 6 months of forward record with realized Sharpe > 0 and maxDD no worse than 1.5x the backtest maxDD (`PREREGISTRATION.md`).
4. **News collector.** `lab/news/headlines.jsonl` holds 39 lines. It has no scorer and no schedule ("it collects only when it is run") (`lab/README.md`).
5. **Capital.** **Live capital: $0. Outside capital: $0** (`registry.json`; `venture README.md`).
6. **The backer deck.** A private claude.ai artifact (https://claude.ai/artifact/H9FUxFtePwixZWh6UCfMBP), 13 slides, "asks for nothing until month 6" (`PITCH.md`). It is staged: "no money now, his own capital first at month 6, outside capital only at month 12+ with counsel" (`os/forge/MEMORY.md` 2026-10-09). The clerk could not open it, so its content is `UNKNOWN` beyond those lines.
7. **Trading Floor** (separate venture, `C:/Users/lionelke/Downloads/trading-floor`, :3043). It trains execution: two seats (market making and execution) on one limit order book; real price paths via live or replay; drills scored on decisions. "It does not generate direction" (`projects/trading-floor.md`; `venture README.md`).

### 6a. Legal facts on borrowing money to trade (not legal advice)
- **Reves v. Ernst & Young (1990):** every note is presumed to be a security unless it closely resembles a listed non-security type (consumer loans, home mortgages, bank character loans…), weighing motive, plan of distribution, public expectations and risk-reducing factors (`dossier` §5).
- **Stoiber v. SEC (D.C. Cir., decided 1998-12-08):** a broker borrowed $495,000 from thirteen customers (1991–1993) on unsecured promissory notes with 2–5-year terms and fixed rates of 6–12%. Most of the money went to his own commodities trading account. The court held the notes were securities under Reves (https://caselaw.findlaw.com/court/us-dc-circuit/1381500.html; `dossier` §5).
- The dossier's reading: a deck asking several people for loans that fund one's own trading account is "an unregistered securities offering until a lawyer says otherwise," at a fixed rate too. Pooling in a futures account raises CFTC commodity-pool questions. Taking a cut of profits raises investment-adviser questions. Antifraud liability applies either way. Family money is "the grey zone" (`dossier` §5).
- The venture's standing rule: "The deck stays draft-only and goes to no one outside family before securities counsel reads it" (`venture README.md`). Counsel review: none on record (`UNKNOWN`).

---

## 7. Capital Kenneth has to trade

`UNKNOWN`. No repo file states Kenneth's own investable capital or any lender's capacity. `PITCH.md`: "Capital sizes: UNKNOWN (Kenneth's own and lenders' both)." A grep of the repo for brokerage/account/capital terms found nothing stating an amount.

---

## 8. Open unknowns

- Kenneth's own capital and any lender's capital (`PITCH.md`; §7).
- Whether a second market (other solo or student traders) exists: `UNKNOWN`, untested (`PITCH.md`). No buyer count found (§2).
- Forward performance: 0 realized sessions (§6.3). The 6-month gate falls on 2027-04-09.
- Whether the daily ledger task will be installed. Until it is, the record advances only on manual runs (`proposals/2026-10-09-trading-lab-daily-task.md`).
- How the LLM news-sentiment layer performs: nothing is scored yet, and it can only be validated forward (`lab/README.md`; `dossier` §3).
- How the deck reads, and whether securities counsel has reviewed it (§6.6, §6a).
- Hall Street Fund AUM, and whether its mandate allows a systematic sleeve (`dossier`).
- How many Trading Floor sessions Kenneth has run (localStorage, not the repo).
- Kenneth's personal trading history (none in the repo).
- The methodology items open before v3: cluster-counting near-duplicate trials, fill timing for S2/S6, hashing the code at process start (`venture README.md` 1b).
- QuantConnect and Composer user counts, Apex payout totals, the current authoritative managed-futures AUM: not found or conflicting (§1, §2).

Sources: 46 cited, 7 UNSOURCED.
