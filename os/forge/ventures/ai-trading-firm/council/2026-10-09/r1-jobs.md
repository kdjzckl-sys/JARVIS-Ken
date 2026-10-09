# Steve Jobs lens — round 1

**Restatement:** A private research lab that turns published trend, rates and news-sentiment papers into pre-registered ETF strategies, paper-trades them on a tamper-evident ledger for six months, then gives Kenneth a monthly list of target weights to trade his own money (and later borrowed money) by hand. Kenneth is the only user.

Lens sources, paraphrased and never quoted: the 1997 WWDC closing Q&A (start from the customer experience and work back to the technology; focus means saying no to good ideas), the 1997 product-line cut to four products on a 2x2 (Isaacson, *Steve Jobs*, ch. 25), the BusinessWeek 1998 interview (the product has to show people what they want), and Isaacson's account of end-to-end control and of simplicity as subtraction.

## Through this lens

**1. The one moment.** The first screen is "How the firm turns a paper into a position" with a status strip reading *Forward record day 0 · Live capital $0 · Outside capital $0*, and the seven-station machine opens on station 05, Paper record (13 ledger lines). The action is clicking stations and filtering ten trial cards. The result the page builds toward is the paper book: a monthly weight list (S1-U: UUP 41%, SPY 18%, EFA 14%, DBC 10%, EEM 8%, GLD 8%) for Kenneth to type into a broker himself (prototype `firm-data`; FACTS §6.1). The chart over that result is headed "Buy-and-hold made more. The paper book fell far less," and the trial section says of SPY, "No trial beat it." For a product whose only output is a return, that result is the whole experience. It is honest and well built, but it is functional rather than delightful, because the core moment tells its one user that the free alternative won.

**2. One sentence.** The true sentence is easy: "a lab that paper-tests published trading rules for six months before Kenneth risks his own money." That sentence has no firm, no AI and no lenders in it. The pitch's name, "AI-native trading firm," is the part that needs a paragraph to explain, which is one of this lens's instant-PASS patterns.

**3. What Kenneth cut.** In his own words, nothing. His 2026-10-09 ask covers strategies, papers, macro rates, news sentiment, a training floor and loan decks (PITCH.md), which is three products: a strategy engine, an execution simulator and a capital raise. The page does carry a good refusal list (ETFs only, no options or crypto, real money at 1.0x, no broker API, no outside money before counsel), but its heading reads "Risk limits · proposed, Kenneth to confirm," so the build wrote the no's and Kenneth hasn't signed them. At the portfolio level this is venture 27 in a registry with 20 at prototype or later, and the compass never mentions trading (FACTS §5). Focus, in the 1997 cut, came from subtracting products, and this pitch adds one.

**4. Experience first, or technology first?** Technology first. The first word is "AI-native," and the why-now opens with "LLM agents cut the cost of a research loop to near zero," which FACTS §4 marks UNSOURCED. The strategies that passed are a 2012 trend rule (Moskowitz, Ooi & Pedersen) run on six ETFs, and the only piece that depends on an LLM, the news layer, holds 39 headlines with no scorer and no schedule (FACTS §6.4). Take the AI out and the user's moment doesn't change, so the technology found a use that doesn't need it.

**5. Would someone show it to a friend unprompted?** Unknown, leaning no. The page is unusually honest (every trial is shown, the dead one included), so it might travel as an S&T recruiting artifact. That's a different product, though, and nobody shows a friend a book that lost to SPY on every post-publication window. There is also no outside user to test this on (PITCH.md marks the second market UNKNOWN).

**End to end.** "Kenneth places every order himself. No broker API" is the right safety call. It also means the seam between the signal and the position, the step that decides the user's result, sits outside the product, by design. A one-ticker substitute owns that whole path: DBMF emulates a group of CTA funds for 0.85% and holds $5.61B (FACTS §1). The simple version of this experience already exists and costs one click.

**What this seat asks Kenneth:** What are the three things v1 will not do, written by you rather than proposed to you?

## The deciding reason

This product's experience is its result, and the prototype presents that result honestly as a loss to the one-click substitute. "Buy-and-hold made more." No trial beat SPY's post-publication Sharpe, and the GO-PAPER books compound at 6.0–7.7% a year against SPY's 14.6% and 60/40's 9.3% over the same window (FACTS §6.2). Nothing else on the page (seven stations, three side inputs, ten trials, a ledger, a simulator, a deck) changes what the user ends up with. The one thing that would show focus, Kenneth's own list of no's, is still marked "proposed." Building a firm around a core moment that loses to doing nothing is the opposite of focus. The focused version of this idea is the research habit, and a habit doesn't need a firm.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "A private research lab that turns published trend, rates and news-sentiment papers into pre-registered ETF strategies, paper-trades them on a tamper-evident ledger for six months, then gives Kenneth monthly target weights to trade his own (later borrowed) money by hand; Kenneth is the only user.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "prototype: the growth-of-$1 section is headed 'Buy-and-hold made more. The paper book fell far less.' and the trial section says of SPY 'No trial beat it.'",
    "prototype: the first-screen status strip reads Forward record day 0, Live capital $0, Outside capital $0",
    "prototype: the refusal list is headed 'Risk limits · proposed, Kenneth to confirm', so the no's are not Kenneth's yet",
    "FACTS.md §6.2: no trial beat SPY's post-publication Sharpe; GO-PAPER CAGRs are S1-LF 7.7% and S1-U 6.0% vs SPY 14.6% and 60/40 9.3% (2012-05 to 2026-10-08)",
    "FACTS.md §6.4: the news collector (the only LLM-dependent piece) holds 39 headlines with no scorer and no schedule",
    "PITCH.md: Kenneth's words ask for strategies, papers, macro rates, news sentiment, a training floor and loan decks in one product",
    "FACTS.md §5: the registry lists 27 ventures, 20 at prototype or later, and compass.md does not mention trading",
    "FACTS.md §1: DBMF emulates a group of CTA hedge funds in one ticker for 0.85%, with $5.61B AUM"
  ],
  "falsifier": "Either of these flips the vote: (1) shown the page cold, at least 2 of 5 peers who trade their own accounts ask unprompted to see the next monthly report, which would show the disciplined-process experience has pull on its own; or (2) a pre-registered v3 trial, with near-duplicates counted by cluster, beats SPY's post-publication Sharpe on its own window, which would give the core moment a result worth building a product around.",
  "kill_condition": "Dead as a firm if, by 2026-11-09 (the first monthly report), the ledger records fewer than 15 of the roughly 22 sessions since day 0 because the record only advances by hand, or if at the 2027-04-09 gate no paper strategy's forward record beats 60/40 over the same window.",
  "test": "By 2026-10-23, Kenneth (the council contacts no one) puts the prototype page in front of 5 Hall Street Fund members or peers who trade their own accounts: unguided, no narration, 3 minutes each, no money asked. Pass: at least 4 of 5 can say in one sentence what it does and why they would follow its book instead of holding SPY or a trend ETF such as DBMF, and at least 2 ask unprompted to see the next monthly report. Fewer than 2 asking confirms this PASS.",
  "changed": false,
  "new_evidence": ""
}
```
