---
agent: belfort
query: One-sitting S&T interview prep pack (story, HireVue behaviorals, live-tape trades, technicals, brainteasers, bank questions)
date: 2026-10-14
subject: S&T interview prep, near-term pipeline (Citi Early ID Markets, TD Invest in Success, PGIM Credit, SIG Discovery, Five Rings LINK)
output_type: answer-bank
---

# S&T prep pack, 2026-10-14

**One sitting, ~60 minutes. Don't read this front to back. Drill it.**

| Min | Block | Do this |
|---|---|---|
| 0-10 | §1 Story | Record the 90s story 3 times on your phone. Keep the 3rd take. |
| 10-25 | §2 Behaviorals | Pick #2, #3, #6, #9, #15. Answer each out loud **before** you read the model answer. 60s timer. |
| 25-35 | §3 Markets | Say the "markets this week" script cold. Then pitch Trade 1 from memory. |
| 35-45 | §4 Technicals | Cover the answers and go through all 20. Mark every miss. |
| 45-55 | §5 Brainteasers | Do the math on paper and out loud. A right answer with no method scores 5. |
| 55-60 | §7 Self-grade | Score yourself against the rubric. The lowest two sections are tomorrow's first block. |

**Reuse, not duplication.** This pack sits on top of existing material:
- `os/career/interview-lab/PGIM-HireVue-Prep.pdf`: credit basics and the PGIM answer bank. Still open there: the Merck objection is blank.
- `os/career/desks/2026-10-12-desk-products-guide.pdf`: desk mechanics for Rates, Converts, Exotics and XVA. Use it for the Matthew Johnson (UBS converts) and Adeel Quraish (MS QIS) chats.
- `os/career/interview-lab/evidence.md`: which questions show up most often in public sources. Where a §4/§5 item matches one of its clusters, the cluster rank is given in brackets as (ev #N).
- `os/career/st-workbook/ST-Recruiting-Workbook.xlsx`: the Question Bank and Bank Intel tabs.

---

## 0. The tape you must know cold (as of 10/13 close, plus today's CPI)

S&T interviewers check this first. This is an **unusual regime**: the Fed is *hiking* into an oil supply shock. If you walk in with a "rate cuts" prior, you're done.

| Item | Level | Source |
|---|---|---|
| Fed funds target | **3.75-4.00%**. Hiked 25bp on 9/16, vote 12-0. Statement: "Inflation remains elevated." | [FED-S] |
| Next FOMC | **Oct 27-28** (Dec 8-9 has the SEP) | [FED-C] |
| EFFR / SOFR | 3.88% / 3.89% (10/13) | [FRED-EFFR], [FRED-SOFR] |
| UST 3m / 1y / 2y / 5y / 10y / 30y | 4.26 / 4.48 / **4.79** / 5.00 / **5.21** / 5.56% (10/13 close) | [UST] |
| 2s10s | **+42bp** (10/13), down from +51bp on 10/7 | [UST], [FRED-T10Y2Y] |
| 10y real / 10y breakeven | 2.91% / 2.33% (10/9) | [FRED-DFII10], [FRED-T10YIE] |
| S&P 500 | **7,805.45** (10/13). 2026 high was 7,818.93 on 10/6. +13.8% YTD from 6,858.47 | [FRED-SP500], [CALC] |
| S&P 500 today | about 7,703 intraday, -1.3%, after a hot CPI print (CFD, not the official close) | [TE-E] |
| VIX / VIX3M | **15.27** / 17.96 (10/13). 2026 range: 14.21 (9/22) to 31.05 (3/27) | [FRED-VIXCLS], [FRED-VXVCLS] |
| S&P 20-day realized vol | 9.5% (10d 7.0%, 60d 10.9%) | [CALC] from [FRED-SP500] |
| Brent / WTI futures | about **$106 / $95** (fetched 10/14, untimestamped) | [TE-O] |
| Dated Brent spot / WTI spot | $125.44 / $96.24 (10/6, latest EIA print) | [FRED-DCOILBRENTEU], [FRED-DCOILWTICO] |
| Oil vol (OVX) | **48.77** (10/13). Equity vol is about 15. | [FRED-OVXCLS] |
| HY OAS | 316bp (10/13) | [FRED-HYOAS] |
| 30y mortgage | 7.40% (10/8) | [FRED-MORTGAGE30US] |
| Broad USD index | 121.60 (10/9) | [FRED-DTWEXBGS] |
| Sept CPI (out today) | headline **3.7% y/y** vs 3.6% expected (from 3.4%), +0.6% m/m. Core 2.6% vs 2.5% expected, core m/m 0.3% | [TE-B], [TE-E] |
| Hike odds for October | about **50%** after CPI, up from about 22% before | [TE-B] |

**The anomaly to bring up yourself.** The 3m bill at 4.26% sits **38bp above EFFR** [UST], [FRED-EFFR], so the front end is pricing hikes. The 10y move is mostly **real yield**, 2.91% of 5.24%; breakevens are only 2.33% [FRED]. Read: the market believes the Fed will win on inflation, and it is charging a term premium for the supply.

---

## 1. The 90-second story, S&T version

**Arc:** banking taught me to underwrite → building taught me to test → the market graded me and won → that's the seat I want. Every sentence below traces to a file (see §8). Target length 220 words. Stop talking at the end.

> I'm Kenneth Lionel, a sophomore at Seton Hall studying Mathematical Finance. The short version of my last year is that I kept moving closer to the price.
>
> I started on the banking side. As a deal-sourcing intern at Acquisition Network I screened 300-plus lower-middle-market companies and moved 100-plus to pre-LOI. That taught me to read a P&L for one question: does this cash flow hold up? But a deal can take months to tell you whether you were right.
>
> At the same time I was building. I founded an AI-operations consultancy, Auctus, and shipped eight working systems. Building taught me to test my work against reality, not against my own assumptions.
>
> So I pointed that at markets. I built a model of the Fed's reaction function and scored it walk-forward on 233 meetings: 84.6% directional accuracy against a 68.7% baseline. Then I benchmarked it against fed funds futures, and the market beat me by 18.5 points. That loss is why I'm here. The market is the fastest, most honest grader there is, and I want to sit where that grade comes every day.
>
> Now I'm Co-VP of our student-managed fund. This Friday our team pitches Sterling Infrastructure long. I own the valuation, and the slide I care most about is the probability-weighted return: where the bear case has to be before the trade stops working. That's the way I want to think for a living, and it's why I'm applying to [program].

**Delivery notes**
- The "why S&T over IB" answer is built into paragraphs 2 and 4. If they follow up, go to §2 #3.
- **Founder edge, said in one line if they ask "why should a founder be on a desk":** "A founder gets marked to market by customers every week. I've learned to cut what doesn't work fast. That's the trading instinct."
- Alt. Ego is **not** in the 90s. Use it only for "what do you do outside school?" ("I'm also building a consumer identity platform heading for a beta"). On a desk interview it reads as divided attention unless they ask.
- **The things you never say:** a client signed (none has been), "my model beat the market" (it lost), any Acquisition Network number other than 300+/100+, "chartered" for Unity.
- If the interviewer asks "what was the bear-case weight?": **50.3%**, holding base:bull at 2:1. Expected value is $602.50 (+12.8%) on a 25/50/25 weighting.

---

## 2. HireVue behaviorals: 15 prompts, 60 seconds each

HireVue format: about 30s to prep, a timed answer, often one take. Lead with the answer, run STAR in four beats, and close with one line on what you'd do again. **About 140 words is 60 seconds.** The model answers below are written to be spoken. Turn each into three bullet cues; don't read on camera.

**1. "Tell me about yourself."** (the 60s cut; use the §1 version when you get 90s)
> I'm a Math Finance sophomore at Seton Hall, and over the last year I've moved steadily closer to the price. I started in banking: as a deal-sourcing intern at Acquisition Network I screened 300-plus lower-middle-market companies and took 100-plus to pre-LOI. I founded an AI-operations consultancy, Auctus, and shipped eight working systems. Then I pointed that building at markets. I modeled the Fed's reaction function across 233 meetings and benchmarked it against fed funds futures, and the market beat me. That's what pulled me to trading: the feedback is immediate and honest. Today I'm Co-VP of our student-managed fund, and this program is the next step toward a markets seat.

**2. "Why sales and trading?"**
> **S:** I built a model of the Fed's decisions and wanted to know if it was actually good. **T:** Beating a naive baseline would have been easy. The real test was beating what the market had priced. **A:** I scored it walk-forward on 233 meetings and then ran it against the fed funds futures strip. **R:** It hit 84.6% directionally against a 68.7% always-hold baseline. On the moves that mattered, though, the futures priced them 18.5 points better at the same false-alarm cost. That taught me the job: the market aggregates information better than any single model, so your edge is knowing exactly what's priced and finding the narrow place where it's wrong. S&T is the seat that gets graded on that every day, and that's the feedback loop I want.

**3. "You interned in banking. Why not IB?"**
> I respect banking, and I'd carry its core skill onto a desk. At Acquisition Network I read CIMs and P&Ls for earnings durability across 300-plus companies, and "will this cash flow hold up" is also the first question in a credit or equity trade. What pushed me to markets was the feedback loop. In M&A you can take a target to pre-LOI and not know for a year whether you were right. In markets you're marked every day. The most useful day of my Fed project was the day I lost to the futures strip, because it showed me exactly where I was wrong. I want a job made of those days.

*Interviewer follow-up:* "So is S&T your fallback?" Answer: "No. I applied to the Markets track specifically, and I've spent my time on the Fed model and an order-book simulator, not on more deal work." That's true: your insight-program rule is S&T-only (OUTCRY memory 10-11).

**4. "Sales or trading? Which seat?"**
> Trading, if I have to choose today, because my best work is pricing and testing. I calibrated an order-book simulator against 1.2 million messages of real NASDAQ data, and the tape proved five of my parameters wrong. But I don't think the sales seat is just relationships. At Auctus I built an outbound engine from zero: 970-plus verified targets, 210-plus into active outreach. What it taught me is that sales means knowing what the client needs before they call. I'd want the program to show me where I add more value, and I'd be useful in either seat from day one.

**5. "Why us?"**, two variants. **Lead with the business, not the brand.**
> **Citi:** Three reasons. First, the mix. Markets did $6.1 billion last quarter, and $4.4 billion of that was fixed income [CITI]. Rates and FX is where my Fed work lives, so that's where I want to learn. Second, Services grew 15% to $6.6 billion [CITI], which means Citi sees corporate FX and cash flow that other banks don't. Third, Early ID is built for sophomores. I've already done Citi's Markets S&T certification, and this is the step after it.
>
> **TD Securities:** TD's wholesale bank grew revenue 25% to a record last fiscal quarter, with a 16.7% ROE [TD]. It's a franchise that's growing in the US, and it's sized so a junior gets close to real risk. Invest in Success puts Fixed Income and U.S. Equities on the same two days, and I want to see both before I choose.

*Check before using:* the Citi certification is on your resume as "Markets S&T (Citi)". Be ready to name one module from it, or drop the line.

**6. "Tell me about a time you failed."**
> **S:** Early on at Auctus, my lead lists looked right and weren't: wrong contacts, dead addresses. **T:** I was about to build outreach on data I couldn't trust. **A:** I stopped scaling and built a deterministic evidence gate that scores and filters every lead before anyone touches it. A record that can't be verified doesn't ship. **R:** The pipeline now holds 970-plus verified New Jersey and New York targets, with 210-plus in active outreach. The lesson I keep: I'd rather have a small list I trust than a big one I don't. And the honest part: I haven't signed my first client yet, so the failure isn't fully closed. I measure the business on that.

**7. "Tell me about a time you were wrong."**
> **S:** I built a limit-order-book simulator with a market-making seat and an execution seat. **T:** I'd tested it against my own assumptions and thought it was realistic. **A:** Then I calibrated it against 1.2 million messages of real NASDAQ order-book data. **R:** The tape falsified five of my parameters and exposed one missing mechanism. I also found my market-impact rule was superadditive: splitting an order into 100 pieces cost ten times as much as trading one block, which is backwards from the square-root law. I fixed both, and the corrected model passes 59 of 60 stylized-fact checks. The lesson: test against the real market, not against yourself. Real data will find what you missed.

**8. "Tell me about working on a team."** (the thinnest story here; see the note)
> **S:** Crowe's national case competition, as a team of four. The product was AuraFlow. **T:** We had to deliver a full business model and go-to-market plan. **A:** I built the $1.1 million budget plan behind it and presented it. **R:** [FILL: how you placed, or the judges' feedback]. What I took from it: a budget is where a strategy either holds up or doesn't, so I built it first and let the rest of the plan argue with it.
>
> *Note:* everything outside the brackets is from your resume. Before recording, add one real moment of team friction or division of labor. Without it, this is a 5/10 answer.

**9. "Tell me about a time you led."** (**gap: there is no HSF leadership story on record**)
> Skeleton: **S:** Co-VP of the Hall Street Fund. I oversee the pitch process and the general-meeting programming, and I interview incoming analysts alongside the Presidents. **T:** [FILL: one specific problem, e.g. a pitch that wasn't ready, a weak analyst class, a meeting format that wasn't working]. **A:** [FILL: what *you* changed]. **R:** [FILL: a number or a visible outcome]. Close: "I've learned leading a fund means setting the standard for what a pitch has to survive."
>
> **Do not invent the FILL.** Your resume says "alongside the Presidents" and "Co-". Keep both. Fallback, if you have nothing by recording time: the STRL deck story from #11, told as leading without authority.

**10. "Tell me about working under pressure."**
> **S:** Our fund team pitches Sterling Infrastructure long this Friday, and I own the valuation slides. **T:** The day before the deadline, our data basis moved to Bloomberg as of October 7. Every number had to follow. **A:** I set one rule: every slide flows from the model, with no hand-typed numbers. That rule caught a wage-shock slide that was still on a Street basis. Its EPS hit was -$1.22, and on our model's own tax and JV basis it's -$1.14. **R:** The deck went in at a $645 target and 20.8% upside, and every figure on my slides traces to a model cell. Under pressure I don't go faster. I go stricter about which number is the source.

**11. "Tell me about a disagreement or conflict."**
> **S:** Same pitch. Two days out, the front of our deck said $630 target, 22.8% upside, off a $513 price. My slides said $645 off $534.13. **T:** A pitch committee that sees two targets stops listening to the thesis. **A:** I traced both. The $630 came from an older shared model on October 9 Yahoo inputs. Mine was on the Bloomberg October 7 inputs we'd standardized on. I put the bridge in front of the team and moved the whole deck to one basis. **R:** All 15 slides now carry one target, one price and one date. The lesson: settle disagreements about numbers with the source, not with seniority.

*Check:* "I put the bridge in front of the team" is the one clause the record doesn't show. Say it only if it happened.

**12. "Tell me about a risk you took."**
> **S:** In January I founded Auctus while carrying a full math-finance load. **T:** The risk was time and credibility: I could build for months and have nothing to show. **A:** I sized it. I kept the downside to hours, not money; I held my GPA at 3.9; and I set a measurable bar, verified pipeline before anything else. **R:** Eight working systems and 970-plus verified targets, and no client signed yet. That's an honest open position. I'd take the risk again, because the cost was capped and what I learned compounds: I know how to build a system and how to tell when it's lying to me.

**13. "Tell me about telling someone something they didn't want to hear."** (a sales-seat prompt)
> **S:** At Consult Your Community I was on a small-business engagement doing client analysis and brand strategy. **T:** Our recommendations didn't match what the owner wanted at first. **A:** I kept the recommendation tied to the analysis and worked through it with them, rather than handing them what they asked for. **R:** That engagement is the reason I started Auctus. The lesson, in my own words: you work in the client's best interest even when they don't agree with you at first. That's the sales seat. A client who only hears what they want from you will eventually trade with someone else.
>
> *Never claim* the client adopted the recommendation. The record doesn't say they did.

**14. "What's your biggest weakness?"**
> Most of what I know about markets is self-taught, so nobody has checked my work against the standard a desk would hold it to. That means I can't always tell a view that's good from one that just sounds good to me. I attack it two ways. First, I benchmark against the market instead of a baseline I can beat; that's how I found out my Fed model loses to futures. Second, I put my views in front of traders. This month I've talked with a converts trader at UBS, and I'm asking for exactly that kind of check. A program like this is the fastest fix.

*Check:* the UBS conversation (Matthew A. Johnson, 10/4) is on record. The JPM and MS calls (10/7, 10/9) have no logged outcome, so don't cite them unless they happened.

**15. "Tell me about something happening in markets right now."**
> This morning September CPI came in at 3.7% against 3.6% expected [TE-B], with energy doing most of the work. Odds of an October hike roughly doubled, to about 50% [TE-B]. For context, the Fed already hiked to 3.75-4.00% in September [FED-S], and it did that into an oil shock. The interesting part to me is that the 10-year is at 5.2% [UST], but breakevens are only 2.33% [FRED-T10YIE]. The selloff is real yields, not inflation expectations. The market believes the Fed wins; it just charges more to hold duration. What I'm watching is the October 27-28 meeting: does the Fed validate the hike pricing or lean on December?

---

## 3. Markets

### 3a. "Pitch me a trade": the template (90 seconds, seven beats)

1. **The trade in one line:** instrument, direction, size in risk units (DV01, delta, vega), not notional.
2. **What's priced:** the current level, with the number. "2s10s is +42bp."
3. **Why the market's wrong:** your variant view in one sentence, plus one data point.
4. **Catalyst and horizon:** a date.
5. **Expression:** why this instrument and not the obvious alternative.
6. **Cost of waiting:** carry plus roll per month. Interviewers love this beat, and most candidates skip it.
7. **Risk:** what kills it, the stop level, max loss, and target. State reward:risk.

### 3b. Trade 1 (rates): 2s10s flattener, DV01-neutral

- **Trade:** long $10mm 10y UST and short about $41mm 2y UST. DV01 is about $7.7k a side, so P&L is about **$7.7k per bp** of flattening [CALC: par-bond modified duration 7.72 (10y at 5.21%) vs 1.89 (2y at 4.79%), hedge ratio 4.09].
- **Priced:** 2s10s at **+42bp** (10/13) [UST]. The front end already prices hikes: 3m bill 4.26% vs EFFR 3.88% [UST], [FRED-EFFR].
- **View:** the next leg is the long end outperforming. The 10y is at 5.2%, a high not seen since 2007 [TE-B], and the move is real yield (2.91% real vs 2.33% breakeven) [FRED]. A Fed that is still hiking (12-0 in September [FED-S]; Williams says one more this year may be appropriate [TE-B]) into an oil supply shock is a growth negative, and growth negatives get bought in the 10-year. Meanwhile the front end stays pinned by the Fed. A hawkish Fed flattens the curve either way: the front sells off, or the long end rallies on growth.
- **Catalyst / horizon:** FOMC **Oct 27-28** [FED-C]. Horizon 2-6 weeks.
- **Expression:** a spread, not an outright short in 2s. The spread isolates the curve view and strips out most of the level beta. The sharper version, if you're asked: express the Fed path in SOFR futures or meeting-dated OIS.
- **Cost of waiting:** **negative carry.** Shorting the 2y means paying 4.79% and earning about 3.89% in repo [FRED-SOFR], and the 2y also rolls down 31bp a year (1y at 4.48%) against you. Net carry plus roll is about **-2.2bp per two weeks, or -14.6bp per quarter** [CALC]. That's why the horizon is short: the trade has to work by the meeting.
- **Risk:** (1) a supply/term-premium bear-steepener. Industry projects $4.1tn of AI-related debt by 2030, and Treasury buybacks are seen as having limited effect [TE-B]. (2) Hormuz reopens, oil collapses, hikes get priced out, and the curve bull-steepens. (3) The Fed signals a pause.
- **Levels:** entry +42, **target +27** (+15bp ≈ +$116k), **stop +52** (-10bp ≈ -$77k). That's 1.5:1 before carry. Say the carry out loud.

### 3c. Trade 2 (equity derivatives): 1-month SPX 95/90 put spread

- **Trade:** buy the 7,415 put and sell the 7,025 put (95% / 90% of 7,805.45), about 35 days to expiry [FRED-SP500].
- **Price (ILLUSTRATIVE, not a quote):** Black-Scholes with r 4.2%, q 1.2%, and skew assumed at 20% vol for the 95% strike and 23.5% for the 90% strike. The 95% put is about 49.4pt, the 90% put about 16.2pt, so the spread costs about **33pt** and pays at most **390pt**, roughly **11.8:1** [CALC]. **Pull a live chain before you quote this in a room.**
- **Priced:** the S&P was at a 2026 high a week ago (7,818.93 on 10/6) and is up 13.8% YTD [FRED-SP500], [CALC]. VIX is 15.27 with VIX3M at 17.96, an upward-sloping curve: calm now, risk later [FRED].
- **View:** equities are priced for a soft landing while the macro tail is fat. The Fed is hiking [FED-S], oil vol is 48.8 [FRED-OVXCLS], the 10y real yield is 2.91% [FRED-DFII10], and HY spreads are a tight 316bp [FRED-HYOAS]. Today showed how sensitive the market is: a one-tenth CPI beat was worth about -1.3% intraday [TE-E].
- **Catalyst / horizon:** FOMC Oct 27-28 [FED-C] and Q3 bank earnings. BofA fell more than 7% today on a trading miss [TE-E].
- **Expression:** a spread, because **implied is above realized**: 15.27 VIX vs 9.5% 20-day realized [CALC]. You're paying the variance risk premium. Selling the 90% put gives back the richest part of the skew and caps the cost. Max loss is the premium.
- **Risk:** the S&P grinds higher, vol gets crushed after the FOMC, and theta bleeds. Size it so the premium is a loss you'd take: for example, 25bp of NAV.
- **Show the other side:** "A vol seller would say the 6-point implied-over-realized gap is the trade. I'd be selling that gap into a Fed that's hiking into an oil shock. I'd rather pay a capped premium."

### 3d. "Walk me through the markets this week" (75-second script)

> The story is the Fed hiking into an oil shock, and this week it got sharper. **Rates:** the 10-year closed Tuesday at 5.21% and the 2-year at 4.79%, so 2s10s is +42, flatter by about 9bp since last Wednesday [UST]. This morning's CPI came in at 3.7% against 3.6% expected [TE-B], and October hike odds went from about 22% to about 50% [TE-B]. The Fed's already at 3.75-4.00 after September's hike [FED-S], and the next meeting is the 27th-28th [FED-C]. **Equities:** the S&P was at a 2026 high last week, about 7,819 [FRED-SP500]. Today it's off about 1.3% [TE-E] on CPI, plus chips: ASML said it can't keep up with fab demand. In banks, Citi's Markets revenue was up 6% [CITI] and Morgan Stanley beat on equities, but BofA fell more than 7% on a trading miss [TE-E]. **Commodities:** Brent futures are around $106 and WTI around $95 [TE-O], with dated Brent spot much higher, $125 on the last EIA print [FRED-DCOILBRENTEU]. That's a backwardated, physically tight market. Hormuz is still disrupted [IEA], and there's new Red Sea risk on Saudi-Houthi tension [TE-B]. Oil vol is near 49 while equity vol is 15 [FRED]. **Credit** is calm: HY at 316bp [FRED-HYOAS]. **What I'm watching:** whether the Fed validates October or leans on December, and whether equity vol catches up to rates and oil vol.

**Common traps:** don't call 2s10s "inverted" (it's +42). Don't say "the Fed is cutting." Don't quote dated Brent spot as "the Brent price"; the futures price is the headline number. Don't quote the 14 Oct intraday S&P as a close.

---

## 4. Technical rapid-fire: 20 questions, one-line answers

Cover the right side. Say the answer in under 15 seconds.

1. **Where are fed funds, the 10y and 2s10s?** Fed funds 3.75-4.00% after the 9/16 hike [FED-S]; 10y 5.21%, 2y 4.79%, 2s10s +42bp (10/13) [UST]. (ev #17)
2. **Draw price vs yield.** Inverse and convex: for the same move, price rises more when yields fall than it drops when yields rise. ΔP/P ≈ -D_mod·Δy + ½·C·Δy². (ev #21)
3. **Macaulay vs modified vs DV01?** Macaulay is the PV-weighted average time to cash flow. Modified = Mac/(1+y/k), the % price change per 1.00 of yield. DV01 = D_mod × P × 0.0001. A 10y par bond at 5.21% has mod duration ≈ 7.72, so DV01 ≈ **$772 per $1mm** [CALC]. A lower coupon or a lower yield means longer duration.
4. **Rates go 4% to 5%. What happens to a 5y zero's duration?** Macaulay stays exactly 5. Modified dips from 5/1.02 = 4.90 to 5/1.025 = 4.88 (semiannual). DV01 falls more, because the price fell too. (ev #31)
5. **Explain convexity, and who's short it.** Second-order price sensitivity. Option-free bonds are long convexity. Callables and MBS are short it, because prepayments shorten them when rates fall, which is why mortgage hedging amplifies rate moves (30y mortgage rate 7.40% [FRED]). (ev #2)
6. **What's an inverted curve, and is ours?** Short yields above long yields, usually pricing cuts or recession. Ours isn't (2s10s +42), but bills above funds (3m 4.26% vs EFFR 3.88%) mean hikes are priced [UST], [FRED-EFFR]. (ev #3)
7. **Carry and roll-down on a 2y?** Carry = yield minus repo: 4.79 - 3.89 ≈ +90bp/yr. Roll = the gain from aging down a positive curve: 2y at 4.79 to 1y at 4.48 ≈ 31bp/yr [UST], [FRED-SOFR], [CALC].
8. **What's repo?** A sale plus an agreed repurchase, i.e. a collateralized loan. SOFR is the overnight Treasury repo rate (3.89% on 10/13 [FRED-SOFR]). A "special" issue repos below GC because everyone wants to borrow it to short.
9. **Swap spread vs swap rate?** Swap spread = swap rate minus the same-tenor Treasury yield. Long-end USD swap spreads have been negative because of dealer balance-sheet costs for holding Treasuries and heavy supply, not because swaps have "negative credit risk." (ev #9)
10. **FRA vs swap?** An FRA locks one future period. A swap is a strip of FRAs, and the par swap rate = (1 - DF_T)/annuity. (ev #28)
11. **You own Ford bonds. Hedge the rate risk.** DV01-match with short Treasury futures or a pay-fixed swap. Credit-spread risk (CS01) is left over, and CDS covers that. (ev #27)
12. **Nominal vs real vs breakeven?** Nominal ≈ real + breakeven: 10y 5.24 ≈ 2.91 TIPS + 2.33 BE (10/9) [FRED]. Right now the selloff is in real yields, not inflation expectations.
13. **Put-call parity, and the arb?** C - P = S·e^(-qT) - K·e^(-rT). If C - P is rich, sell the call, buy the put, buy the stock and borrow PV(K), which locks in the difference.
14. **Why is ATM call delta slightly above 0.5?** At S = K, d1 = (r - q + σ²/2)·√T/σ > 0, so N(d1) > 0.5. Drift plus lognormal skew. (ev #10)
15. **Delta vs gamma, and why gamma matters?** Delta = ∂V/∂S, the hedge ratio. Gamma = ∂Δ/∂S, which peaks ATM near expiry. A long-gamma book earns ½Γ(ΔS)² when it rehedges and pays for that in theta. (ev #4, #16)
16. **Your stock rallies. Does your call's delta go up or down?** Up. A long call is long gamma, so delta rises toward 1 as it moves into the money. For a put, delta goes toward 0. (ev #16)
17. **Long straddle: what's your risk?** Long gamma, long vega, short theta, roughly zero delta at inception. You win if realized vol beats implied. (ev #24)
18. **Price a 1y ATM straddle on a $100 stock at 30% vol, fast.** ≈ 0.8 × S × σ × √T = **$24**. A 1-month SPX straddle at VIX 15.27 ≈ 0.8 × 0.1527 × √(30/365) ≈ **3.5%**, about 273pt [FRED-VIXCLS], [CALC]. (ev #23)
19. **Why does a low-delta option still matter?** Cheap convexity: more gamma and vega per premium dollar, and it pays in a jump. A 5-delta put is a tail hedge, not a lottery ticket. (ev #1, the #1 most-reported question)
20. **Contango vs backwardation, and where is oil?** Futures above spot means contango (financing plus storage); futures below spot means backwardation (convenience yield, scarcity). Oil is backwardated: dated Brent spot was $125.44 (10/6) [FRED] against front futures around $106 [TE-O], because of Hormuz and Red Sea disruption [IEA], [TE-B]. (ev #8)

**Bonus FX forward (ILLUSTRATIVE):** F = S × (1 + r_quote·T)/(1 + r_base·T). The higher-rate currency trades at a forward discount (covered interest parity). EURUSD 1.10, USD 4.5%, EUR 2.0%, 1y: F = 1.10 × 1.045/1.02 ≈ **1.127**.

---

## 5. Brainteasers and mental math: 10 drills (SIG / Five Rings style)

Say the method before you say the number. Give the first-order answer, then refine.

1. **Expected flips to the first head? To HH? To HT?** **2.** For HH, set E = ½(1 + E_H) + ½(1 + E) and E_H = ½(1) + ½(1 + E), which gives **6**. HT = **4**: once you have an H, you just wait for a T. (ev #5)
2. **Roll a die and get paid the face value. You may re-roll once. Fair value?** Keep 4, 5, 6 (above 3.5): ½·5 + ½·3.5 = **4.25**. With two re-rolls, keep only 5 and 6 at the first roll: ⅓·5.5 + ⅔·4.25 = **4.67**.
3. **Make a market on the sum of three dice.** Mean 10.5, SD = √(3 × 35/12) = √8.75 ≈ **2.96**. Quote **10 @ 11**. *Follow-up:* you see one die is a 6. Re-center at 6 + 7 = 13 and quote 12.5 @ 13.5. (ev #15)
4. **P(sum of 7 with two dice)? P(at least one 6 in 4 rolls)? P(at least one double-six in 24 rolls)?** **1/6** (6 of 36). 1 - (5/6)^4 = 671/1296 ≈ **51.8%**. 1 - (35/36)^24 ≈ **49.1%**. That's the de Méré paradox: take the first bet, not the second. (ev #11)
5. **Coin wins 60% at even odds. What fraction of the bankroll do you bet?** Kelly f* = p - q = **20%**. Growth per bet = 0.6·ln1.2 + 0.4·ln0.8 ≈ **+2.0%**. *Follow-up:* betting 40% (2× Kelly) gives growth ≈ 0.6·ln1.4 + 0.4·ln0.6 ≈ -0.2%. At about twice Kelly, a winning edge stops compounding and starts losing.
6. **Two coins are flipped. I tell you at least one is heads. P(both heads)?** **1/3** (HH, HT, TH are equally likely). If I tell you *the first* is heads, it's **1/2**. The information set matters, and that's exactly what SIG tests.
7. **Roll a die repeatedly and bank the sum. A 1 wipes you out and ends the game. When do you stop?** Another roll gains (5/6)(average of 2 to 6 = 4) = 20/6 and loses S/6. Keep rolling while 20/6 > S/6, so **stop at S ≥ 20**.
8. **Expected rolls to see all six faces?** 6(1 + ½ + ⅓ + ¼ + ⅕ + ⅙) = 6 × 2.45 = **14.7**.
9. **A test is 99% accurate and prevalence is 1%. You test positive. P(sick)?** Out of 10,000 people: 99 true positives and 99 false positives, so **50%**. Base rates dominate.
10. **Mental-math sprint (target 60s total):** 17 × 23 = **391**. 0.35² = **0.1225**. √0.1 ≈ **0.316** (ev #25). 7/8 = **0.875**. 1/7 ≈ **0.142857**. 1.05^10 ≈ **1.63** (rule of 72: about 14.4 years to double at 5%). Dominoes in a double-six set = 7·8/2 = **28** (ev #22). 4.79% of $41mm ≈ **$1.96mm**.

---

## 6. Five smart questions per firm (each grounded in something verified)

Ask two at most per conversation. The best question references their numbers and then asks how the job works.

**Citi (Early ID, Markets).** Q3'26 results were released 10/13 [CITI].
1. "Rates and currencies were flat year over year in Q3, $2.97bn, in a quarter when the Fed hiked and 10s hit multi-decade highs. Was that clients de-risking, or market-making that gave back on the volatility?"
2. "Spread products grew 13% to $1.42bn. How much of that is financing and securitized products versus flow credit, and where do juniors sit?"
3. "Prime balances were up more than 40% while equity derivatives revenue fell. What's driving hedge-fund leverage demand right now?"
4. "Services grew 15% to $6.6bn. How does that corporate cash and FX flow show up for the Markets FX desk?"
5. "Jane Fraser said Citi is pulling forward investment for an 'AI-driven future.' On the trading floor, where has that landed first: pricing, e-trading, or sales coverage?"

**TD Securities (Invest in Success).** FQ3'26 (quarter ended Jul 31) [TD].
1. "Wholesale revenue grew 25% to a record. How much of that came from Global Markets versus TD Cowen's equity and advisory businesses, and does it hold up in a hiking cycle?"
2. "As a Canadian bank's dealer in New York, where does TD Securities win against the bulge brackets in rates and FX?"
3. "Since Cowen, how has U.S. Equities changed the cross-sell into fixed-income clients?"
4. "With oil vol near 49 [FRED-OVXCLS] and Brent above $100 [TE-O], what are energy corporates actually hedging, and how far out?"
5. "Invest in Success guarantees an on-site interview for the 2028 Summer Analyst program. What did the participants who converted do differently in those two days?"

**SIG (Discovery, Capital Markets track: sell-side research, derivatives sales, ETF sales).**
1. "How does SIG price a binary event contract, like the midterm markets in the Predictions Cup [SIG], differently from a digital option on an index? Is there a hedge, or is it pure inventory risk?"
2. "SIG is day-one liquidity provider on the Robinhood joint venture that bought MIAXdx (closed Jan 20, 2026 [RH]). How do you make markets on a venue with no trading history?"
3. "What does a derivatives salesperson at a market maker do that one at a bank doesn't?"
4. "SIG is known for decision training through poker. Which habit from that carries most directly into ETF or options market-making?"
5. "Oil vol is near 49 and equity vol near 15 [FRED]. When vol is that dislocated across assets, is it ever a trade for a vol market maker, or just two different risks?"

**Five Rings (LINK 2027).** The firm describes itself as prop trading "in a multitude of... markets, established and esoteric" and says it goes from "insight to implementation within days or weeks"; LINK covers network protocol stacks, distributed systems, C++23 and automated trading system programming [5R].
1. "You say ideas go from insight to implementation in days or weeks. Where's the usual bottleneck: research validation, infrastructure, or risk sign-off?"
2. "LINK teaches protocol stacks. For your strategies, where does latency stop mattering and model quality take over?" (Bridge to your order-book simulator.)
3. "In esoteric markets with no deep history, how do you decide a backtest is good enough to size?" (Bridge: your Fed model lost to the futures strip.)
4. "How do traders and developers split ownership of a live strategy?"
5. "What separates the LINK participants who come back for the summer?"
*Be straight on the gap:* you have Python and TypeScript, no C++. Say "I want to learn the systems layer," and don't pretend.

**PGIM (Public & Private Credit externship).** PGIM merged public fixed income and private credit into one credit unit under John Vibert in June 2025. On May 14, 2026 it launched an investment-grade private credit CIT for DC plans, and it reported a $1.2tn credit platform, $1.4tn AUM and $264bn in private credit [PGIM].
1. "Since public and private credit came together under John Vibert, how do the two sides share a view on the same borrower?"
2. "The IG private credit CIT is valued daily inside DC plans. How do you handle liquidity and marks on private placements in that wrapper?"
3. "All-in yields are high with the 10y at 5.2% [UST], but HY spreads are only 316bp [FRED-HYOAS]. Is the desk adding duration, spread, or neither?"
4. "What does the Portfolio Analysis Group's day look like across the PMs, traders and the quant team?"
5. "Middle-market private credit is mostly floating-rate. With the Fed hiking again [FED-S], how are you watching interest coverage?" (Bridge: earnings durability from your Acquisition Network work.)

*Status check:* the role file shows PGIM applied 9/21, application closing 10/21. Your note said the HireVue was due 10/12, and nothing on disk shows it was completed. Confirm in the PGIM portal today.

---

## 7. Grade yourself (desk bar: 6 = average candidate, 8+ = an offer)

Score every section on **both axes**: right (mechanics, numbers, no mismatches) and delivered (structure, no hedging, answer stated first).

| Section | 10 | 8 | 6 | 4 |
|---|---|---|---|---|
| **Story (§1)** | Arc, not a list; under 95s; every number exact; ends at the seat | Arc clear; 1 filler phrase; ≤100s | Chronological list with a "why S&T" bolted on | Over 2 min, or a number you can't defend |
| **Behaviorals (§2)** | Answer in the first sentence; real stakes; a number; one-line lesson; ≤60s | STAR complete; slightly long | Generic ("I'm a team player"); no number | Hypothetical or invented; blames others |
| **Markets (§3)** | Levels right within 5bp/1%; the variant view stated; carry and stop given unprompted | Levels right; view clear; forgot carry | Describes the market and never takes a view | Wrong regime ("Fed cutting"), invented level |
| **Technicals (§4)** | 19-20 correct, each under 15s, with a number | 16-18 | 12-15, or right but slow and hedged | <12, or EV/levered-style mismatches (DV01 sign, delta direction) |
| **Brainteasers (§5)** | Method out loud first, right answer, handles the follow-up | Right with a clean method; one stumble | Right but no method shown (counts as 5) | Freezes or guesses |
| **Questions (§6)** | Cites their number and asks how the job works | Specific to the firm, no number | Generic ("what's the culture") | "What does your bank do?" |

**Overall** = average of the six. Below 7 means you're not ready for a superday. Re-drill the bottom two sections tomorrow before anything new.

**Log it.** Write the date, section scores, and the exact questions you missed. When a real interview asks you something, add it to `os/career/interview-lab/`. That becomes the first evidence that's actually yours.

---

## 8. Fact trace (no claim about Kenneth without a file)

| Claim used | Source |
|---|---|
| Seton Hall, BS Math Finance, 3.9, class of 2029, sophomore | `areas/career/profile.yml`, memory `user_education_recruiting_facts` |
| Acquisition Network: 300+ screened, 100+ to pre-LOI. **Past tense: role ended Mar 2026** | `bin/resume/content.py` ACQ (Kenneth-stated numbers) |
| Auctus founded Jan 2026; 8 systems; 970+ verified / 210+ outreach; **no client signed** | `content.py` AUCTUS, `profile.yml` blurbs |
| Evidence gate / lead-list failure; weakness framing | `os/career/interview-lab/pgim-hirevue-prep.html` |
| FOMC engine: 233 meetings, 84.6% vs 68.7%, futures 18.5pts better at equal false-alarm cost | `content.py` FOMC (generated from the engine README) |
| Trading Floor: 1.2M NASDAQ msgs, 5 params + 1 mechanism falsified, 59/60, superadditive impact | `content.py` TFLOOR |
| HSF Co-VP, officer scope "alongside the Presidents" | `content.py` HSF |
| STRL: pitch 10/16, slides 9-12, $645 / +20.8% / $534.13, $630 vs $645 conflict, wage shock -$1.14 vs -$1.22, EV $602.50, bear break-even 50.3% | memory `project_strl_bam_pitch` |
| Crowe: team of four, AuraFlow, $1.1M budget | `content.py` CROWE |
| CYC lesson (verbatim intent) | `profile.yml` blurbs.auctus_origin |
| Markets S&T (Citi) certification | memory `user_education_recruiting_facts` |
| Spoke with Matthew A. Johnson (UBS converts) 10/4 | `areas/network/contacts/matthew-a-johnson.md` |

**Conflicts flagged, not resolved:**
1. Belfort's brief says Acquisition Network is current. `content.py` says it ended Mar 2026 (Kenneth, 8/27). This pack uses past tense.
2. The FOMC resume line says "fitted on 36 years" and the call card says "36 years". Scoring covered 233 meetings from 1997 to 2026. Say "233 meetings" and the question can't trip you.

---

## Sources (tags used inline)

- **[UST]** U.S. Treasury Daily Par Yield Curve, 10/13/2026 close (no 10/12 print, bond-market holiday): https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2026
- **[FED-S]** FOMC statement, 2026-09-16: https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm
- **[FED-C]** FOMC 2026 calendar: https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
- **[FRED-x]** St. Louis Fed FRED, pulled 2026-10-14. Series: DGS2/DGS10, T10Y2Y, EFFR, SOFR, DFII10, T10YIE, SP500, VIXCLS, VXVCLS, OVXCLS, DCOILBRENTEU, DCOILWTICO, BAMLH0A0HYM2 (HYOAS), MORTGAGE30US, DTWEXBGS. URL pattern: https://fred.stlouisfed.org/series/SERIES_ID
- **[TE-B]** Trading Economics, US 10-year, news items dated 9/28, 10/13 and 10/14/2026: https://tradingeconomics.com/united-states/government-bond-yield
- **[TE-E]** Trading Economics, US stock market (CFD-based), 10/14/2026: https://tradingeconomics.com/united-states/stock-market
- **[TE-O]** Trading Economics, Brent / crude, fetched 10/14/2026 with no timestamp on the page: https://tradingeconomics.com/commodity/brent
- **[IEA]** IEA August 2026 Oil Market Report, via Hydrocarbon Engineering, 2026-09-02: https://www.hydrocarbonengineering.com/refining/02092026/iea-continued-hormuz-disruptions-strain-global-oil-supplies-and-inventories/
- **[CITI]** Citigroup 3Q'26 earnings release (8-K ex. 99.1), 2026-10-13: https://www.sec.gov/Archives/edgar/data/0000831001/000110465926115323/c-ex99d1.htm
- **[TD]** TD Bank Group Q3 FY2026 Wholesale Banking, Pulse 2.0, 2026-08-30: https://pulse2.com/td-wholesale-banking-net-income-jumps-87-as-revenue-rises-25-to-record-level/
- **[PGIM]** PGIM press release, 2026-05-14: https://www.pgim.com/au/en/borrower/about/newsroom/press-releases/pgim-launches-first-private-credit-CIT-to-broaden-defined-contribution-market-access
- **[RH]** Robinhood newsroom, Susquehanna JV / MIAXdx (announced 2025-11-25, closed 2026-01-20): https://robinhood.com/newsroom/robinhood-prediction-markets-joint-venture/
- **[SIG]** Susquehanna Predictions Cup (Oct 1 to Nov 4, 2026): https://sig.com/predictions-cup/
- **[5R]** Five Rings LINK 2027 posting: https://job-boards.greenhouse.io/fiveringsllc/jobs/5394515008 and https://fiverings.com/
- **[CALC]** Computed here from the cited inputs: par-bond modified duration and DV01, carry and roll, 20-day realized vol from FRED SP500 closes, illustrative Black-Scholes put spread with assumed skew, YTD return.
