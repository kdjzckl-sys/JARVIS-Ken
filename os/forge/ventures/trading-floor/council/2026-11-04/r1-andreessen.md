# Andreessen lens — round 1

**Restatement:** A free, browser-based paper-trading simulator on one synthetic limit order book, in which S&T and markets candidates take the market-making and execution seats and get a debrief that scores the decision (spread capture net of adverse selection, implementation shortfall) instead of P&L. Kenneth built it for his own prep and is asking whether to make it a product other people pay for.

Lens: market first, per "The Only Thing That Matters" (pmarchive, 2007). Of team, product and market, market decides. A great market pulls a product out of a startup, and a weak one beats a good team and a good product. Q5 also uses "Why Software Is Eating the World" (WSJ, 2011). This is a paraphrase of the framework, not a voice.

## Through this lens

**1. How many real potential customers exist, and what do they spend on this problem today?**
The buyer the pitch names is a candidate, and the sourced spend is about $130 per buyer per prep cycle: Tradermath charges $129.95 for 6 months and TradingInterview £149.70 (FACTS.md §1). The pool size rests on an `UNSOURCED` share. FACTS.md's own arithmetic gives **$0.75M–$1.87M/yr** at a 10–25% share of 57,564 finance degrees (FACTS.md §2). The university side has a $1.20M/yr list-price ceiling (StockTrak's claimed 60,000 students × $19.99). The RIT licence price isn't published. The one observed engaged pool is 1,461 students in one organised event (FACTS.md §1). PITCH.md names no price and no payer ("How it makes money. UNKNOWN"), so the instant-PASS pattern applies to the pitch as written: the buyer and the spend are unnamed, and the market size rests on an unsourced share.

The one larger budget line I found isn't the pitch's buyer. Banks pay outside vendors to train analysts they have already hired. Fitch Learning shows reported UK turnover of about £29.6M, all products, per a company-data profile seen only as a search summary (https://open.endole.co.uk/insight/brand/87591-fitch-learning). Training The Street says it runs live programmes for interns and analysts at "nearly 200 banks and corporate businesses" (https://trainingthestreet.com/training-street-hires-bob-wieczorek-head-asset-management-capital-markets-practice/, also a search summary, page not opened). That is an enterprise sale to an employer, and PITCH.md doesn't propose it.

**2. Is the market growing, flat or shrinking? What's driving it?**
Candidate pressure is rising: Goldman applications went from 315,126 (2024) to about 360,000 (2025), and acceptance stayed under 1% through 2026 (FACTS.md §2, §4). Seats look flat. About 51,000 front-office staff at H1 2025 was "in line with" the prior year, but FACTS.md marks that summary figure `UNSOURCED`, and my search returned the same unopened snippet. Non-bank liquidity providers' revenue grew 22% in the year to May 2025 (https://news.bloomberglaw.com/capital-markets/market-maker-revenue-surges-22-as-new-class-takes-more-ground). That widens the prop-trading segment the incumbents already target. So buyers are growing modestly, but what drives it is more competition for a fixed number of seats. Each buyer still buys once, for one season.

**3. If the product were good, would the market pull it, or would it have to be pushed customer by customer?**
The category shows some pull. Candidates pay $30–45/mo for TradingInterview and Tradermath, and 49 student societies ran a market-making competition (FACTS.md §1). What they pay for is passing the assessment: mental math, online-assessment practice, firm-specific tests and simple market-making games (FACTS.md §1, rows 1–2). Employers give the "learn to trade" job away free: Jane Street's Figgie since May 2024, and Forage (FACTS.md §1, §4). Trading Floor sells depth past what an interview tests: queue position, adverse-selection attribution, a luck gate, XVA desks (prototype: Debrief, /desks). Every candidate would have to be convinced that microstructure-by-doing is what wins the seat, which is the "convince each customer the problem exists" pattern. Measured pull since the 2026-10-20 public deploy is zero. It also can't be measured: no analytics, no signup, no price, and the LinkedIn ask was drafted and never posted on record (FACTS.md §5, §6).

**4. What would PMF look like here, concretely?**
For candidate prep, outside users would come back without prompting during a recruiting season and pay at a stated price. My bar: at least 5% of targeted visitors leave an email at a stated price, and paid buyers follow. In dollars, about 400 concurrent paid seasons at about $130 is roughly $52k/yr. That is 3–7% of the FACTS.md arithmetic pool (5,756–14,391 buyers), and it would show niche fit, not a venture. Nothing on disk is near either number. Kenneth's own session count is `UNKNOWN` (FACTS.md §5).

**5. Is this a non-software industry about to be eaten by software, and is this the software that eats it?**
Not on the candidate side. Trader-training simulation has been software for decades (RIT, StockTrak, TraderEx, TradingInterview's games, Figgie; FACTS.md §1), and it competes with free tools that employers build themselves. The one possible software-eats-the-classroom wedge is bank new-hire training (the live programmes above), but that is a different buyer and a different sales motion. It also collides with unresolved facts: real bank names as seats with no legal review, Yahoo data terms still open as P2-4, and Vercel Hobby's non-commercial licence (FACTS.md §6, §7).

**Asked of Kenneth directly: who already spends money on this problem, and how much?** Candidates spend about $130 a season on assessment prep. Universities spend up to $15,000 per StockTrak site licence. Banks spend on analyst training through Fitch Learning and Training The Street. None of them is spending on the job this product does, and the pitch names none of them as its payer.

## The deciding reason

The sourced market for the buyer the pitch names is a $0.75–1.87M/yr niche, and even that range rests on an `UNSOURCED` share. It churns by construction: a candidate buys for one recruiting season and then leaves the market. Two paid incumbents already serve it at $30–45/mo, and employer-built substitutes price the job at $0. A market that size and shape can't pull a product out of a startup. There's also no pull to read: the app has been public for 15 days with no price, no signup and no analytics, and no payer is named. The one real budget line nearby is bank new-hire training. It belongs to a buyer the pitch doesn't name and is reached through enterprise sales, so it is a different company. It isn't a reason to put time into this one.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "A free browser-based paper-trading sim on one synthetic limit order book where S&T/markets candidates play the market-making and execution seats and get a decision-scored debrief instead of P&L, which Kenneth built for his own prep and asks whether to sell to others.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'How it makes money. UNKNOWN. No price or payer has been named.'",
    "FACTS.md §2: B2C arithmetic $0.75M-$1.87M/yr, resting on an UNSOURCED 10-25% share of 57,564 finance degrees; spend about $130 per 6-month plan",
    "FACTS.md §2: B2B university ceiling $1.20M/yr (StockTrak 60,000 students x $19.99); employer spend UNSOURCED",
    "FACTS.md §1: paid incumbents TradingInterview (GBP 39.95/mo) and Tradermath ($44.95/mo) sell assessment prep; Jane Street Figgie and Forage are free",
    "FACTS.md §5-6: public since 2026-10-20 with no analytics, auth or database; no outside user on record; LinkedIn ask never posted on record",
    "prototype: lobby offers campaign, drills and free play with no price, no signup and only a mailto feedback link (app/page.tsx 1203-1266)",
    "https://open.endole.co.uk/insight/brand/87591-fitch-learning (search summary: Fitch Learning reported UK turnover about GBP 29.6M; the bank-training budget belongs to a buyer the pitch does not name)",
    "https://news.bloomberglaw.com/capital-markets/market-maker-revenue-surges-22-as-new-class-takes-more-ground (non-bank LP revenue +22%: the segment grows modestly, as competition for fixed seats)"
  ],
  "falsifier": "A named payer with budget showing up at scale: at least 3 of 20 priced pilot offers accepted (finance-club or university-lab leads at >= $500/semester, or a bank or prop-firm training lead), OR at least 5% of at least 300 targeted candidates leaving an email at a stated price of $99/season, OR a primary source showing the trading-interview-prep niche has at least 10,000 paying buyers a year.",
  "kill_condition": "By 2026-12-05, no outside user has paid or committed to pay (zero paid pre-orders and fewer than 3 of 20 priced pilot offers accepted). Then Trading Floor is dead as a product and stays a personal prep tool and interview credential.",
  "test": "14 days: put a priced pre-order page (a $99 recruiting-season pass, with email capture and a count of unique visitors) in front of at least 300 targeted S&T and trading candidates through about 10 finance-club leads (HSF included) and the drafted LinkedIn post. In parallel, send the same priced pilot offer to 20 university finance-lab or club leads at $500/semester. A paid page can't run on Vercel Hobby's non-commercial licence, so the hosting has to change first. Pass: at least 5% of visitors leave an email at the stated price AND at least 3 paid pre-orders, OR at least 3 of 20 pilot acceptances. Kill: fewer than 2% emails and 0 paid.",
  "changed": false,
  "new_evidence": ""
}
```
