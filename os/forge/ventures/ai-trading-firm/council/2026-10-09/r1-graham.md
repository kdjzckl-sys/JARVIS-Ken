# Paul Graham lens — round 1

**Restatement:** An AI-built, pre-registered research lab with a hash-chained forward paper ledger. It produces systematic macro and trend ETF strategies that Kenneth trades by hand with his own capital, and later with borrowed capital. The "firm" earns trading returns, and today Kenneth is its only user.

Function on this council: users and idea origin. Who wants this badly enough to use a broken v1? The six seat questions below come from `seats/graham.md` and are answered in order. Each is tied to PITCH.md, FACTS.md or the prototype.

## Through this lens

**1. Organic or sitcom?** It's mixed. The interest in markets is organic. Kenneth is aiming at an S&T seat, is co-VP of the Hall Street Fund, and has already built the FOMC Engine and Trading Floor (FACTS §5). The *firm* is the made-up part. Kenneth's own words start from the structure he wants ("ai-native trading firm… pitch decks for people to loan me capital", PITCH.md), not from a problem he hit. The problem paragraph is a base rate about other people (Barber et al.), and FACTS §5 finds no live trading history or P&L of his own. "How to Get Startup Ideas" (2012) says the strongest ideas are ones the founder wants himself and can build. Kenneth meets that for the research habit. He doesn't meet it for a firm with lenders, which is the sitcom-shaped part of this pitch.

**2. Who is the user, and is the want urgent?** Kenneth is the only named user. The PITCH lists the second group ("other solo or student traders") as "UNKNOWN and untested", and FACTS §2 can't compute a bottom-up for it. The firm's other counterparty is lenders, and none is named. The deck may not go past family before securities counsel reads it, and no counsel review is on record (FACTS §6a). Even the founder-user's pull is unproven so far. Live capital is $0, there are 0 realized forward sessions, the daily task is "proposed, not installed", and his Trading Floor session count is UNKNOWN (FACTS §5, §6.3).

**3. What do they use today, and is it bad enough to switch?** The substitute is buy-and-hold, and the product's own output says it's better. No trial beat SPY's post-publication Sharpe on its own window, and the only trial to beat 60/40 is a WATCH (S5). The real-money candidate, S1-U, compounded 6.0%/yr after publication, against 14.6% for SPY and 9.3% for 60/40 (RESULTS-v2.md, post-publication table). The prototype's chart headline concedes it: "Buy-and-hold made more. The paper book fell far less." Even "fell less" isn't a reason to switch. S1-U's post-publication Sharpe is 0.59 against 0.78 for 60/40, so a smaller 60/40 allocation beats it on risk-adjusted terms. For a lender, DBMF is a 0.85%-fee, $5.6B fund that can be bought today (FACTS §1). The substitute isn't bad, so nobody has a reason to switch.

**4. Is there a schlep that scares others off?** Yes, and it's the best thing here. Pre-registration, deflating the Sharpe for every trial, leak tests, vintage caveats and a ledger nobody can quietly edit (prototype stations 02–05). Retail tools like Composer's "Trade With AI" skip all of it (FACTS §1). "Schlep Blindness" (2012) says a schlep like this counts for an idea when someone on the other side wants the problem solved. Here the schlep's honest output is "you have no edge over the index". That truth is valuable to Kenneth, but nobody pays for it or lends against it.

**5. Can Kenneth get the first 10 users by hand in two weeks?** He is user 1. The only plausible hand route to users 2–10 is Hall Street Fund members and math-finance classmates who trade their own accounts, and none is named in PITCH.md or FACTS.md. For lenders, the paying side of the firm, there is no legal two-week route: the deck stays with family until counsel reads it (FACTS §6a). "Do Things That Don't Scale" (2013) needs a nameable first cohort recruited by hand, and this pitch can't name one.

**6. What weekly growth metric would show it's working?** None, for the firm. "Startup = Growth" (2012) defines a startup as a company designed to grow fast. It separates startups from businesses that aren't built to grow fast, however newly founded they are. A personal book whose own backtests compound at 6–9% a year, rebalanced monthly, is that second kind of business. Its forward record has a 6-month gate (2027-04-09), and a week of its returns is noise. The only metric that could move weekly is users other than Kenneth, and that number is 0.

**Tarpit check (the seat's instant-PASS list).** The AI or crowdsourced quant fund is a well-known idea with dead predecessors. Quantopian had 210,000+ members and up to $250M from Point72, and it returned money "due to the underperformance of its investment strategies." Sentient was liquidated in under two years (FACTS §3). The new reason offered is that LLMs make research cheap. That doesn't address what killed those firms, and the lab reproduced the same cause on day one, with every trial trailing SPY after publication.

## The deciding reason

The only user is Kenneth, and the product's own output tells that user to hold the substitute. After publication no trial beat SPY's Sharpe, and the real-money candidate compounded 6.0% against 9.3% for 60/40. Beyond Kenneth, the pitch can't name anyone who wants it: the student-trader market is UNKNOWN, and lenders can't legally be approached before counsel and can buy DBMF instead. This is the AI-quant tarpit, and the pitch gives no new reason that answers the old cause of death. Keep it as the $0-a-day personal research habit it already is. Don't build it into a firm.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "An AI-built, pre-registered research lab with a hash-chained forward paper ledger that produces systematic macro and trend ETF strategies for Kenneth to trade by hand with his own and later borrowed capital, the firm earning trading returns; Kenneth is the only user.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §6: No trial beat SPY's post-publication Sharpe on its own window; S5, a WATCH, is the only trial that beat 60/40",
    "RESULTS-v2.md post-publication table: S1-U CAGR 6.0% vs SPY 14.6% and 60/40 9.3% (2012-05-01 to 2026-10-08); S1-U Sharpe 0.59 vs 60/40 0.78",
    "PITCH.md: 'Later, possibly other solo or student traders. That second market is UNKNOWN and untested.' and 'No outside customer and no product revenue in this version.'",
    "FACTS.md §6a: 'The deck stays draft-only and goes to no one outside family before securities counsel reads it'; counsel review: none on record",
    "FACTS.md §5: Kenneth's own live trading history or P&L: none found; Trading Floor sessions UNKNOWN",
    "FACTS.md §6.3: realized forward sessions 0; the daily task is proposed, not installed; live capital $0, outside capital $0",
    "FACTS.md §3: Quantopian (210,000+ members, up to $250M from Point72) returned money 'due to the underperformance of its investment strategies'; Sentient liquidated in under two years",
    "FACTS.md §1: DBMF, 0.85% fee, $5.61B AUM, is a lender's off-the-shelf substitute",
    "prototype: chart headline 'Buy-and-hold made more. The paper book fell far less.'; the book section says no trial beat SPY; status strip shows Live capital $0 and Outside capital $0"
  ],
  "falsifier": "Named pull from someone other than Kenneth. Either at least 3 of 10 named student traders or student-fund PMs ask, unprompted, to run the lab on their own accounts after seeing the honest 10-trial table, or a named lender who has seen that no trial beats SPY still commits to lend on a counsel-approved structure. Either would show a narrow, deep user group and flip this vote.",
  "kill_condition": "By 2026-10-23, if no one other than Kenneth has asked to use the lab (fewer than 3 of 10 named peers shown it), the firm frame is dead. It stays a $0-a-day personal research habit with no further build time, and the lab's own pre-registered gate on 2027-04-09 decides only whether Kenneth risks his own money.",
  "test": "From 2026-10-12 to 2026-10-23, Kenneth hand-shows the prototype page to 10 named people who trade their own accounts or run student-fund books, starting with Hall Street Fund members. He shows the research machine and the honest 10-trial table only: not the deck, no ask for money, no signals handed over. Pass: at least 3 ask, unprompted, to run it themselves or ask when they can. Secondary founder-pull check: Kenneth runs `today` by hand on at least 8 of the 10 sessions. Fewer than 3 askers confirms PASS.",
  "changed": false,
  "new_evidence": ""
}
```
