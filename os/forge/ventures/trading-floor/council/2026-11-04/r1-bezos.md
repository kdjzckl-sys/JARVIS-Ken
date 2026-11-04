# Bezos lens — round 1

**Restatement:** A free browser simulator, live at trading-floor-sim.vercel.app, where people recruiting for S&T and markets seats practise market making and order execution on one shared synthetic limit order book, then get a debrief that scores their decisions with luck separated out.

Works drawn on: the PR/FAQ process in *Working Backwards* (Bryar and Carr, 2021); the 1997 shareholder letter (long term, customer obsession); the 2016 "Day 1" letter (customer over competitor, resist proxies); the 2015 letter (Type 1 and Type 2 doors); the 2012 re:Invent fireside remarks on what won't change; and Amazon's flywheel, after Collins's *Good to Great*. All paraphrased. Nothing here is a quote.

## Through this lens

**1. The press release, in the customer's words.** My best draft. Headline: "Trading Floor: get picked off in practice before a desk interview does it to you." First paragraph: "Students recruiting for markets seats can now take both sides of a desk in a browser. Quote as a market maker, work an institutional order on the same book, and get a debrief that says whether you traded well or just got lucky." That is mostly a feature. The benefit the customer is actually buying is "I passed the superday", and the product sits one step back from it. Bank S&T interviews lean on market knowledge and behavioural questions. Prop firms use a spoken "make me a market" game ([salesandtrading.org](https://salesandtrading.org/blogs/st/sales-and-trading-internship-interview-questions); [Tradermath guide](https://www.tradermath.org/knowledge-base/make-me-a-market-guide)). Both formats are already sold at $30–45 a month, and Jane Street gives Figgie away free (FACTS.md §1). Per *Working Backwards*, the FAQ comes right after the release. Its first two customer questions are "how is this better than what I already use?" and "what does it cost?" Today the answers are "59/60 realism and a t-stat gate" and "UNKNOWN" (PITCH.md "How it makes money"). The first answer is a reason the founder is proud. The second isn't an answer yet. The lens's question to Kenneth is "who is the customer quoted in the release?" The answer is nobody. The only candidate is Kenneth, and his own session count is `UNKNOWN` (FACTS.md §5).

**2. The need that won't change in 10 years.** The need is durable: entry is under 1% at Goldman for a third straight year (FACTS.md §2), and candidates will always pay for an edge into a seat like that. Desks will always need people who understand adverse selection. But each customer's need is episodic. It lasts one recruiting season and ends at the offer, so the durable thing is the stream of candidates. No single relationship lasts.

**3. Customer-obsessed or competitor-obsessed?** Neither. The pitch never attacks a competitor, which is good. It is obsessed with the model instead. "Who outside Kenneth would use it" and "what they do today" are both `UNKNOWN` (PITCH.md). Meanwhile the build grew rates, exotics, convertibles and XVA desks across 41 commits (FACTS.md §4–5) with no customer request on record. The 2016 letter warns about managing to proxies. Here the proxies are 59/60 on realism and 383 tests passing, and they have stood in for a customer for two months. The product has been live since 10-20 with a feedback link (prototype: lobby "Send feedback" mailto, `lib/feedback.ts`). No outside session or email is on record, and the LinkedIn ask was drafted but never shown as posted (FACTS.md §5). That's an absence of trying, not a negative result. Either way, no customer has seen it.

**4. The flywheel.** None is built. There are no accounts, no database and no analytics, and practice records live in browser localStorage (FACTS.md §6; README "Sessions are written to a local practice record"). Nothing one user does makes the product better for the next, and every candidate leaves once hired. One small loop is latent. Seeded, replayable tapes (README "Seeds, and the counterfactual") would make a fair "everyone trades seed X" club tournament possible: a club runs it, members compare results, and the next club adopts it. But no shared leaderboard exists, the pitch doesn't name this loop, and TradingInterview already runs it at 49 societies and 1,461 students (FACTS.md §1).

**5. Two-way door?** Testing is a Type 2 door, and that is the pitch's strongest point under this lens. The product is already live and free, and Kenneth is HSF Co-VP with direct access to finance students (FACTS.md §5). Charging money is costlier to back out of. Vercel Hobby is non-commercial, Yahoo's terms are an open P2-4, and real bank names are used as seats (FACTS.md §4, §6). All of that has to be cleared before taking a dollar. Hours per week are `UNKNOWN` (PITCH.md), and Kenneth has said Auctus comes first (FACTS.md §5).

**What the customer would feel, credited fairly.** One thing in the prototype is a real benefit nobody in FACTS.md §1 offers. The debrief opens on a verdict sentence and refuses to read P&L below |t| = 2. The retrade then reruns the same tape so you can change one thing (prototype: `Debrief.tsx` header and LuckGate; README "The retrade"). A customer could feel that. But the desk blanks itself below 1024 px (prototype: "narrow screen" notice), so the most-used student device is shut out, while Figgie runs on mobile.

## The deciding reason

Working backwards means the release gets written before the build. Here the build is finished and live, and the release still can't name a customer, a price or a payer. Every customer-side line in PITCH.md is `UNKNOWN`. A cheap two-way door lowers the bar but doesn't remove it. INVEST under this lens needs a release a real customer would forward, and none has been shown to one. It also needs at least a small flywheel. None exists: there are no accounts and no shared state, and customers churn at the offer. So I'm voting PASS. The fix costs little: ten conversations in HSF, not more code.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "A free browser simulator, live at trading-floor-sim.vercel.app, where S&T and markets-seat candidates practise market making and order execution on one shared synthetic limit order book and get a debrief that scores decisions with luck separated out.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "PITCH.md: 'Who outside Kenneth would use it: UNKNOWN'; 'What they do today. UNKNOWN'; 'How it makes money. UNKNOWN. No price or payer has been named.'",
    "FACTS.md §5: 'Outside users: no outside users on record'; deploy carries no analytics, auth or database; LinkedIn feedback-ask drafted 10-20, 'No repo record that it was ever posted'; Kenneth's own session count UNKNOWN",
    "FACTS.md §6 + README: persistence is localStorage only, with no accounts and no shared leaderboard, so nothing compounds across users",
    "FACTS.md §1: TradingInterview £39.95/mo with market-making games across 49 societies / 1,461 students; Tradermath $44.95/mo; Jane Street Figgie free on mobile",
    "prototype: debrief opens on a verdict sentence with a |t|<2 'Not distinguishable from luck' gate and a same-seed retrade (components/Debrief.tsx; README 'The retrade'). A real benefit, but the desk is blocked below 1024 px ('narrow screen' notice, app/page.tsx)",
    "https://salesandtrading.org/blogs/st/sales-and-trading-internship-interview-questions : bank S&T interviews lean on market knowledge and behavioural questions",
    "https://www.tradermath.org/knowledge-base/make-me-a-market-guide : prop-firm interviews use a spoken make-a-market game, already served by paid prep"
  ],
  "falsifier": "At least 4 of 10 markets-seat candidates who are shown a one-page PR/FAQ plus the live link say unprompted that they would pay for it or switch to it, and name what they would stop using (TradingInterview, Tradermath, Figgie). Or a student-society officer asks to run a seeded-tape tournament on it for their members.",
  "kill_condition": "By 2026-11-18, if fewer than 4 of 10 target candidates shown the PR/FAQ say they would pay or switch, Trading Floor is dead as a product and stays only as Kenneth's own prep tool and interview credential.",
  "test": "Days 1-2: write a one-page PR/FAQ (headline, first paragraph, a price of $15/mo or free-for-clubs, and the FAQ 'why this over TradingInterview or Figgie'). Days 3-14: put it and the live link in front of 10 S&T or markets-seat candidates through HSF and Kenneth's finance clubs, in person or by message, with no feature pitch beyond the page. Pass: at least 4 of 10 say unprompted they would pay or switch, each naming what they would stop using. Under 4 is a kill.",
  "changed": false,
  "new_evidence": ""
}
```
