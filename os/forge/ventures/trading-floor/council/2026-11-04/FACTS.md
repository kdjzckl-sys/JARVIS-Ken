# Trading Floor: fact pack (CLERK, round 1, 2026-11-04)

Facts only. No opinion, no vote. Every line cites a source. A number with no primary source is marked `UNSOURCED`.
Repo paths are relative to `C:/Users/lionelke/Downloads/JARVIS/` unless they start with `trading-floor/`, which means `C:/Users/lionelke/Downloads/trading-floor/`.

**Two corrections to PITCH.md that the record supports:**
- **It is deployed.** PITCH.md says "It isn't deployed." Production went public with no login on 2026-10-20 at https://trading-floor-sim.vercel.app after Kenneth said "ship it" and ultron returned SHIP (0 P0/P1). Sources: os/forge/routed/2026-10-20-trading-floor-live.md; os/forge/MEMORY.md lines 134-136; os/forge/audits/2026-10-20-trading-floor-public-deploy.md (frontmatter `verdict: SHIP`). The registry status line is dated 2026-10-18, before the deploy, and still says "Still no deploy" (os/forge/ventures/registry.json, trading-floor `status`). The clerk did not open the URL, so whether it is still live today is unverified.
- **Test count.** PITCH.md says 345. That was the `derivatives-desks` branch. The deployed branch `deploy/vercel-public` has 383/383, re-run by ANVIL (os/forge/audits/2026-10-20-trading-floor-public-deploy.md, "vitest: 17 files, 383/383"; os/forge/ventures/trading-floor/2026-10-20-stark-p2-report.md).

---

## 1. Competitors and substitutes

| Product | What it does | Price (public) | Funding / scale (public) | Source |
|---|---|---|---|---|
| **TradingInterview** (tradinginterview.com + marketmakinggames.com) | Trading-interview prep: 1,071 questions, 13 courses, 11 interactive market-making games, multiplayer tournaments | £39.95/mo; £89.85 per 3 mo; £149.70 per 6 mo | "Since 2020". Its Global Market Making Games: 49 student societies in 16 countries, 1,461 students in the campus qualifiers (Oct 3-27). Societies include Imperial, LSE, Columbia, Waterloo. 4.7 on Trustpilot | https://www.tradinginterview.com/pricing/ (fetched 2026-11-04) |
| **Tradermath** | Trading/quant interview prep: mental-math drills, online-assessment practice, firm-specific tests, market-making games, order-book coding practice | $29.95 per 2 wks; $44.95/mo; $129.95 per 6 mo. No free tier listed | "Trusted by thousands of applicants" (no exact count) | https://tradermath.org (fetched 2026-11-04) |
| **FloorIQ** | Says it is built for quant trading interviews; has a pricing page | Not read | Not found | https://flooriq-eim.pages.dev/ (search snippet only, unverified) |
| **Rotman Interactive Trader (RIT)**, U. of Toronto | Order-driven market simulator plus a sequence of decision cases, licensed to universities; runs the Rotman International Trading Competition | Institutional licence, price not published. A free demo server is open 24/7 | Haskayne (Calgary) licence funded by bp Canada, which also uses RIT for in-house trader training. Windows only | https://software.umich.edu/titles/rotman-interactive-trader ; https://haskayne.ucalgary.ca/labs/finance-trading/trading-software/competitions ; https://uottawa.libguides.com/financelab/Trading ; https://pages.stern.nyu.edu/~jhasbrou/Teaching/POST%202015%20Fall/classNotes/RITIntro.pdf |
| **Rotman International Trading Competition (RITC)** | Annual student trading competition on RIT | Entry terms not checked | 35 universities in 2025 (Babson placed 7th); other reports say "40+ universities" | https://entrepreneurship.babson.edu/rotman-trading-competition-2025/ ; https://www.ru.is/en/news/students-compete-and-succeed-in-rotman-international-trading-competition |
| **StockTrak** | Classroom portfolio and trading simulations for professors | $19.99 per student account (18-week course option); $15,000 site licence for up to 2,000 accounts/yr | 1,000 professors in 30 countries, 60,000 students a year (its own claim) | https://www.stocktrak.com/?p=214522 ; https://www.stocktrak.com/college-personal-finance-simulations/ |
| **TraderEx** (Schwartz, Weber, Sipress) | Equity-market simulation (order book, call auction, dealer, block markets), bundled with textbooks | Book price only (Wiley 2010); the 2022 Springer text is open access | Academic; scale not found | https://wiley-vch.de/en/areas-interest/finance-economics-law/mastering-the-art-of-equity-trading-through-simulation-978-0-470-46485-4 ; https://link.springer.com/10.1007/978-3-030-74817-3 |
| **Jane Street Figgie** | Free card trading game Jane Street designed in 2013 to teach trading basics; mobile app released May 2024; also at figgie.com | Free | Jane Street (employer-built) | https://www.janestreet.com/culture/street-view/level-up-your-trading-skills-with-the-new-figgie-app/ ; https://figgie.com/faqs |
| **Forage** (formerly InsideSherpa) | Free virtual job simulations built by employers | Free to students | Series A $9.3M (Lightspeed, 2020); Series B $25M (Blackbird, 2021); totals reported from $34.7M to $49M; CB Insights lists it as acquired (EAB). 1M+ students. Whether employers pay for each program: `UNSOURCED`. No S&T-specific program surfaced | https://edtechreview.in/news/4953-virtual-work-experience-program-forage-funding-25m-series-b-blackbird ; https://www.cbinsights.com/company/insidesherpa/financials ; https://www.founders.unsw.edu.au/node/691 |
| **IBKR Student Trading Lab** | Paper brokerage accounts for students for the academic year | Free | Interactive Brokers | https://www1.interactivebrokers.com/edu/en/main.php |
| **ABIDES / abides-jpmc-public** | Open-source agent-based market simulator for research. The repo's own research brief calls Trading Floor's engine "structurally a hand-rolled ABIDES RMSC" | Free, open source | JPMorgan maintains a fork | JARVIS/wiki/raw/agents/vision/2026-09-05-market-simulator-design-canon.md lines 22, 36-38 |
| **No product at all** | Candidates read guides, practise mental math, and play market-making games with friends or clubs. TradingInterview organises those games through student societies (row 1) | $0 | Share of candidates who do only this: `UNSOURCED` | https://www.tradinginterview.com/pricing/ (societies); the rest `UNSOURCED` |
| **Kenneth's own substitute** | Before and alongside Trading Floor: Interview Desk (390 question clusters, "built for Kenneth's own prep; no outside users") and a 60-minute S&T prep pack | n/a | n/a | os/forge/ventures/registry.json (interview-desk); journal/daily/2026-10-14.md line 114 |

## 2. Market size

**Demand pressure (all divisions, not S&T only).** Goldman Sachs got about 360,000 internship applications for about 2,600 seats in 2025, a 0.72% rate, down from 2% in 2013 (https://www.efinancialcareers.com/news/internship-acceptance-rates-banking-finance ; https://fortune.com/2025/06/16/goldman-sachs-internship-summer-analysts-wall-street-tpg-olaplex-red-lobster). 315,126 applications in 2024 (same sources). Under 1% for a third straight year in 2026, with no applicant count released (https://fortune.com/2026/06/08/exclusive-goldman-sachs-intern-acceptance-rate-falls-below-1-for-third-straight-year/).

**Seats on the desks that hire.** At the 12 largest investment banks in Q1 2020, front-office Equities was about 15,800 and FICC about 16,200, so roughly 32,000 in markets (sales, trading and research), per Coalition (https://www.thetradenews.com/?p=70371). A later figure, about 51,000 total front office (IBD plus markets) at H1 2025, appeared in a search summary attributed to Financial News and Crisil Coalition Greenwich. The primary page wasn't opened: `UNSOURCED`.

**Bottom-up, B2C (US candidates paying for prep):**
- Pool: 57,564 degrees in Financial Management Services (CIP 52.08, all degree levels) in 2024 (https://datausa.io/profile/cip/financial-management-services; the page doesn't name its data source). US business bachelor's degrees: 391,375 in 2020-21, per Statista citing NCES (https://www.statista.com/statistics/185334/number-of-bachelors-degrees-by-field-of-research).
- Share of that pool going for markets seats: `UNSOURCED`.
- Spend per buyer: about $130 for a 6-month plan (Tradermath $129.95; TradingInterview £149.70), per the rows above.
- Arithmetic, not an estimate: 10% of the pool (`UNSOURCED` share) × $129.95 = 5,756 × $129.95 ≈ **$0.75M/yr**; 25% (`UNSOURCED`) = 14,391 × $129.95 ≈ **$1.87M/yr**.
- Observed engaged pool in one organised event: 1,461 students across 49 societies in 16 countries (TradingInterview, above).

**Bottom-up, B2B (universities):** StockTrak's claimed 60,000 students/yr × $19.99 = **$1.20M/yr**. That is a ceiling if every student paid list price. StockTrak's actual revenue: `UNSOURCED`. Site licence: $15,000 for 2,000 accounts. RIT licence price isn't published. RITC drew 35-40+ universities (sources above).

**Bottom-up, B2B (employers):** what firms spend on trader-training or candidate simulators: `UNSOURCED`. The one observed case is bp Canada using RIT in-house and funding a university licence (Haskayne, above). Jane Street (Figgie) and Forage's employers give their simulations to candidates free.

**Revenue of the trading-interview-prep niche** (TradingInterview, Tradermath): not found, `UNSOURCED`.

## 3. Closest failed attempt

No failure of a market-making or limit-order-book training startup turned up in search. The closest shutdowns found are student paper-trading products:
- **StockLinkU** (Greenville, SC, launched 2012) apparently shut down around 2015-16. A competitor-run site (HowTheMarketWorks, StockTrak's family) says it "struggled to gain an audience or establish a niche" after moving from free to paid. The post says the cause is not confirmed. Last updated 2016-02-09. https://www.howthemarketworks.com/?p=8730
- **TD Ameritrade U**, a paper-trading app for professors and students on TD Ameritrade's platform, closed registration; Spring 2019 was its last semester. No reason given. https://www.stocktrak.com/td-ameritrade-u-closes-registration/
- In-repo, adjacent but a different product: **ai-trading-firm** (whose one-liner says "Trading Floor trains the operator") got a council KILL 0-7 on 2026-10-09 (os/forge/ventures/registry.json; os/forge/ventures/ai-trading-firm/council/2026-10-09/VERDICT.md).

## 4. Timing: what changed in the last 24 months

- May 2024: Jane Street shipped Figgie as a free mobile app. An employer now gives candidates a trading game for free (Jane Street link above).
- 2024-2026: Goldman applications rose from 315,126 (2024) to about 360,000 (2025), and the acceptance rate stayed under 1% through 2026 (sources in §2).
- Current season: TradingInterview runs an organised inter-society market-making competition (49 societies, 16 countries; world final 12 December, per the page fetched 2026-11-04).
- Build cost, from the repo: v1 (book, flow, both seats, debrief, 66 tests) went from first commit to "Am I getting better" in one day, 2026-09-05, about 10 hours of commits. The repo has 41 commits through 2026-10-20 (trading-floor/.git/logs/HEAD, lines 1-17 and 41; projects/trading-floor.md "shipped 2026-09-05").
- Free inputs it depends on: LOBSTER's free sample tapes (calibration; raw data "not ours to redistribute", trading-floor/README.md) and Yahoo's undocumented chart endpoint (live and replay prices). Yahoo's terms bar automated access and redistribution. ultron logged this as P2-4, "Kenneth's call", still open (os/forge/audits/2026-10-20-trading-floor-public-deploy.md lines 182-194, 534).
- PITCH.md lists "Why now" as UNKNOWN. No source found ties a 24-month change to this product specifically.

## 5. The founder (repo files only)

**Status and load**
- Full-time sophomore at Seton Hall, Mathematical Finance, 3.9, class of 2029 (os/career/applications/2026-11-02-yc-w27-auctus-answers.md lines 13, 17). CLAUDE.md still says "college freshman... currently on semester break". The 11-02 file is newer.
- His stated split: "mornings to things that move the needle in terms of auctus and in the evenings to where i work on current projects" (same file, line 9).
- YC W27 application with **Auctus**. Kenneth chose "take a leave of absence, commit exclusively = Yes"; "Auctus comes first"; "four projects in negotiation" and $0 signed. The company application was saved and **not submitted**; the founder video is required and blocks submit (same file, lines 10-11, 17, 25, 44, 59).
- Other roles: IB intern at Acquisition Network (CLAUDE.md §1). HSF Co-VP (os/career/prep/2026-10-14-st-prep-pack.md line 310). Clubs: Hall Street Fund, CYC, High Finance Club, Stillman Exchange, Unity chapter in chartering (YC file line 34). Training 4-5x/week (CLAUDE.md §1).
- Compass non-negotiables: 8+ hours of sleep, gym 4+ days a week, reading 15 minutes a day, protected personal time (compass.md lines 23-29).
- Chairman steer, 2026-11-01: "The pattern since June has been fleet supply-complete / human execution zero" (journal/daily/2026-11-02.md line 14).

**How compass.md ranks the live bets** (refreshed 2026-06-20; the refresh due 2026-09-18 is overdue: compass.md lines 3-4)
1. Alt. Ego, "the biggest bet" (compass.md line 7). Friends beta, 7-day funnel 42 views / 15 starts / 6 completes; council KILL 1-6 on 10-08; kill check 2026-11-06 (os/forge/ventures/registry.json; os/forge/2026-11-04-all-ideas-council.md line 24).
2. Auctus, "the cashflow engine" (compass.md line 7). Zero paying clients; kill check 2026-12-01 (registry).
3. School: a 4.0 year (compass.md lines 7, 13). Body (line 15).
4. Career: an S&T internship at JP Morgan or JPMAM by December 2027 (compass.md line 14). Trading Floor isn't named in the compass. Its project file files it under `areas/career` (S&T recruiting) (projects/trading-floor.md line 5).
- Other forge kill checks in the next 6 weeks: Keel 2026-11-28 (founder test 0/10), WARRANT 2026-12-15 (tripwire 11-15), Holdfast 2026-12-15, MUSTER 2026-12-15 (registry).

**Track record relevant to this venture**
- Built it himself with agents: 41 commits, 2026-09-05 to 2026-10-20 (trading-floor/.git/logs/HEAD).
- Uses it as an interview credential. The S&T prep pack lists "Trading Floor: 1.2M NASDAQ msgs, 5 params + 1 mechanism falsified, 59/60, superadditive impact" as a talking point (os/career/prep/2026-10-14-st-prep-pack.md line 309). It's listed under "things built" in the YC application (YC file line 32).
- Own usage: PITCH.md says "he... uses it". The app writes its session record to browser localStorage only (trading-floor/README.md "Sessions are written to a local practice record"; trading-floor/hooks/useSessionLedger.ts), so no session count exists on disk. Kenneth's session count: `UNKNOWN`.
- Outside users: "no outside users on record" (registry status, 10-18). After the 10-20 deploy, no feedback email, session or user count was found anywhere in the repo. The deploy carries no analytics, auth or database (os/forge/ventures/trading-floor/2026-10-20-stark-vercel-report.md "Not done"), so outside use can't be measured from the app.
- Channel worked for this venture: a LinkedIn feedback-ask post drafted 10-20 ("I need people who actually trade to break it"), status "DRAFT, READY. Kenneth posts by hand" (os/career/posts/2026-10-20-trading-floor.md lines 3, 10). OUTCRY refused to post it for him under the draft-only wall (os/career/MEMORY.md line 59). No repo record that it was ever posted.
- Feedback path: a mailto link in the lobby and debrief to his Seton Hall student address. It prefills three prompts plus scenario, mode, symbol and seed (trading-floor/lib/feedback.ts).
- Related channel numbers: his alumni LinkedIn outreach got 29 replies from 94 first touches (31%) (os/career/MEMORY.md line 52). Distribution-first tests on WARRANT and MUSTER: "Still 0 conversations" and "0 customers, 0 conversations" (registry). Other self-built tools: Interview Desk ("no outside users") and Sales Trainer ("0 reps logged") (registry).

**Kill checks on this venture**
- No ratified kill check. `decisions/` has no file that mentions Trading Floor (grep, 2026-11-04), and the registry `kill_check` is `null`.
- Self-set and unratified, in the project file: "Kill check: 2026-12-05. Kill or shelve if Kenneth has not run at least 10 sessions by then" (projects/trading-floor.md lines 139-141).
- Effect of this verdict: forge-owned and early stage, so "can move a stage. KILL parks; GREENLIGHT -> validating" (os/forge/2026-11-04-all-ideas-council.md line 13).

## 6. The prototype

The repo is `C:/Users/lionelke/Downloads/trading-floor`, with branch `deploy/vercel-public` checked out (trading-floor/.git/HEAD). It's Next.js 15.5.28 and React 19 (trading-floor/package.json). The same code is in production at https://trading-floor-sim.vercel.app (see the corrections at the top). Read, not run.

**Screens, in order**
1. **Lobby** (trading-floor/app/page.tsx, `SessionSetup`). Header: "Trading Floor", a mode badge (live, replay or simulated; "amber anywhere in this app means exactly this"), a rank chip and a "Send feedback" button. One line: "Both sides of the desk, one order book, paper money." The primary card is the next campaign scenario. Two secondary cards: **Drills** ("Read the flow" or "Get flat", 45 s each, "One decision, immediate ground truth. Repeat.") and **Free play**. Free play opens a drawer with price source (Live / Replay / Simulated, with greyed options explained in words), instrument (6 names, some locked until conduct bars are met), session length 2-30 min, position limit 500-25,000 sh, drawdown limit $5k-$200k, and a seed. Below: rank bar, session ledger, the "Am I getting better?" panel and "Names still locked". The footer says it is a simulation only, paper money, and connects to no broker.
2. **Campaign**: 9 scenarios in 3 tiers ("Show up", "Stop paying the spread", "The overnight book", "Somebody knows something", "It leaks before it prints", "A short leash", "Both sides of the desk", "Into the close", "A day on the desk"). Pass bars are stated before trading, "No objective is P&L", every attempt gets a fresh seed, and scenarios always run on a simulated tape (trading-floor/lib/engine/scenarios.ts lines 5-40, 378-487).
3. **Pre-open briefing**: symbol, mid, source, length, seat, limits and opening inventory, with one button, "Open the session [Space]" (app/page.tsx `PreOpenBriefing`).
4. **The desk**: a top bar with the seat toggle (Making `[` / Execution `]`), session P&L, time left, speed 1/2/4/8x and pause. Three columns: chart plus time and sales plus news; the book ladder (click a price to quote); and the seat panel. The market-making panel has quote, auto-quote, pull and flatten. The execution panel works a parent order as take now, TWAP or rest. In the last minutes a closing-auction panel appears (MOC/LOC on Nasdaq timings). Under the columns sit a blotter and a keyboard rail (B/S cross, J/K join, Q quote, F flatten, C cancel, ? help). Below 1024 px wide the desk is replaced by a "narrow screen" notice and the clock pauses (app/page.tsx lines 396-410, 422-660).
5. **Debrief**: the verdict sentence comes first. P&L is split into spread capture, adverse selection, inventory carry and fees. Below |t| = 2 a "Not distinguishable from luck" gate shows. Fair value is revealed only after the close. A counterfactual reruns the same tape at six quoting widths, then runs the winning width across eight other tapes. "Retrade this tape" sits beside the scenario score, the XP/rank update and a feedback link (trading-floor/components/Debrief.tsx lines 97-138, 236, 278-331; README "Seeds, and the counterfactual").
6. **/desks**: Derivatives Desks. Pick a seat from named dealers (JPMorgan, Goldman Sachs, Morgan Stanley, Citi, BofA) or clients (BlackRock, Blackstone, PIMCO, Citadel, Bridgewater, a corporate treasurer). Rates come live from the NY Fed and FRED or from a dated snapshot. The cycle is RFQ, then quote (model mid ± bid/offer ± XVA), then hedge, with a risk panel. The README says "Profiles are flavour... no claim about any firm"; equity index, issuer, vols and spreads are illustrative (trading-floor/app/desks/page.tsx; trading-floor/README.md "Derivatives desks").

**The one action and the result:** post a two-sided quote, or work a parent order, on a shared book. The result is a debrief that scores the decision on attribution and the luck gate, not on raw P&L.

**Facts about the build**
- Realism harness: 59 of 60 checks across six names, against a real LOBSTER tape (AAPL 2012-06-21, plus INTC and GOOG). Trade-sign ACF lag-1 still misses (0.28 vs a real 0.71-0.87) (trading-floor/README.md "Is the tape realistic?").
- Instruments: 6 (SPY, AAPL, NVDA, JPM, TSLA, XOM) in trading-floor/data/instruments.json. A 10-20 brief planned 19 stocks plus 7 ETFs and dropped FX and futures with evidence. The report on disk stops after its plan section (os/forge/ventures/trading-floor/2026-10-20-stark-instruments-report.md), so whether that expansion shipped is unverified.
- No accounts, no database, no analytics; persistence is localStorage only (stark Vercel report "Not done"; README).
- Hosting: ultron's precondition notes that Vercel Hobby "is licensed for non-commercial use" (audit lines 32-38). Kenneth's scope is a hobby team (os/forge/MEMORY.md line 134).

## 7. Open unknowns

From PITCH.md (UNKNOWN there, still unknown):
- Who outside Kenneth would use it.
- What those users do today.
- Why now.
- How it makes money: no price and no payer named.
- Hours per week Kenneth would put in.
- Whether the realism score transfers to a market.

Not found by the clerk:
- Any outside sessions, users or feedback emails since the 2026-10-20 public deploy. The app measures none of these, and none are on disk.
- Whether the LinkedIn feedback-ask post was ever published.
- Kenneth's own session count: localStorage only, so the self-set ≥10-sessions check by 12-05 can't be read from the repo.
- Whether https://trading-floor-sim.vercel.app is still live (not fetched).
- An S&T-specific count of candidates or intern seats per year. Only firm-wide (Goldman) and 2020 bank-level figures were found.
- Revenue or user counts for TradingInterview, Tradermath or FloorIQ; RIT's licence price.
- Whether any bank or trading firm pays for third-party candidate or trainee simulators (one case: bp Canada with RIT). Who pays Forage.
- Whether using Yahoo data on a paid product is permissible. P2-4 is open and is Kenneth's call.
- Whether the 19-stock / 7-ETF expansion shipped.
- Whether naming real banks and funds as seats is acceptable on a commercial product (README calls the profiles "flavour"; no legal review on file).
- Whether the YC W27 application was submitted after 11-02.

Sources: 60 cited, 10 UNSOURCED.
