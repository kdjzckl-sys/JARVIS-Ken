# Thiel lens — round 1

**Restatement:** A browser-based paper-trading simulator that runs on one synthetic limit order book calibrated to real data. Candidates for markets and S&T seats practise market making and parent-order execution there, and the debrief scores the decision, not the P&L. The pitch is to turn it into a product that candidates other than Kenneth use and pay for.

Framework: *Zero to One* (Thiel with Masters, 2014): ch. 3–5 on the four sources of monopoly and starting small, and ch. 13 "Seeing Green" on the seven questions. Also "Competition Is for Losers" (*WSJ*, 2014). The lines below paraphrase that work and cite it. They are not a voice.

## Through this lens

**1. What is the secret?**
The strongest candidate is in the prototype, not in the pitch. Trading feedback is dominated by the draw, so a sim that scores the decision teaches faster than a game that scores P&L. The prototype does this with a six-width counterfactual on the same seed that is rerun across eight tapes, a luck gate below |t| = 2, and P&L split into capture, adverse selection, carry and fees (README "Seeds, and the counterfactual"; FACTS §6 Debrief).

The insight is real, but it fails the test that most smart people would disagree with it. The README grounds it in the published meta-analytic record on feedback, so it is published knowledge, not a secret.

PITCH.md also names no belief about *candidates* that the incumbents get wrong ("Who outside Kenneth would use it: UNKNOWN"). The question this seat asks Kenneth directly has no answer on file.

**2. What is the smallest market it can dominate first, and who is in it?**
The obvious starting market is undergrads who pay for prep for markets seats. The clerk's arithmetic gives about $0.75–1.87M/yr, on shares that are `UNSOURCED` (FACTS §2). A small market is the right shape per ch. 3, but this one already has an owner:
- TradingInterview organises market-making games for 1,461 students across 49 societies in 16 countries (FACTS §1).
- Tradermath sells market-making games and order-book practice (FACTS §1).
- Figgie is free (FACTS §1).
- The FloorIQ link is QuantRival, an iPhone app with a waitlist. It has 30 games, including a card-deck market-making game, and will be free with a subscription (https://flooriq-eim.pages.dev/).

Trading Floor starts with zero share of a niche that is already served. That is the inverse of "a big share of a small market."

**3. Which of the four monopoly sources does it build, and how fast?**
None today.
- **Proprietary tech:** no. The repo's own research brief calls the engine "structurally a hand-rolled ABIDES RMSC". ABIDES is open source, and JPMorgan maintains a fork. V1 took about 10 hours of commits (FACTS §1, ABIDES row; FACTS §4). Anyone with the same agents can reproduce it.
- **Network effects:** no. It is single-player, has no accounts and keeps data in localStorage only (FACTS §6).
- **Economies of scale:** none at this size.
- **Branding:** none. No outside user is on record (FACTS §5).

**4. Is it 10x better at something that matters, or 20% better at many things?**
It is plausibly 10x deeper on realism: 59/60 checks against a real LOBSTER tape, FIFO queue position, Hawkes arrivals and informed flow (FACTS §6). But the candidate does not buy realism. The interview prep guides are anecdotal, not firm disclosures. They describe timed mental math, verbal "make a market" games that already score inventory and adverse selection, and probability. Order books appear as a coding round in which the candidate implements a matching engine (https://www.techinterview.org/companies/citadel-securities/ ; https://www.techinterview.org/post/3233476306/market-making-interview-trading-games/).

The incumbents are built around exactly those formats. Measured against the candidate's real job, passing the interview, Trading Floor is overbuilt on a dimension the buyer doesn't pay for, not 10x on one they do.

**5. Will the position hold in 2036, and what erodes it?**
There is no position to hold yet, and the forces run the wrong way:
- **Build cost has collapsed to hours** (FACTS §4). That helps every competitor too.
- **Employers give practice tools away free:** Jane Street's Figgie app (May 2024) and Forage (FACTS §1, §4). That pushes the candidate tier toward $0.
- **The incumbent has the distribution.** One with 49 societies can add an order-book mode faster than Trading Floor can find 49 users.
- **The inputs are borrowed.** The LOBSTER data is "not ours to redistribute", and Yahoo's terms bar automated access. P2-4 is still open (FACTS §4).

**The seven questions** (ch. 13), scored plainly:

| # | Question | Score | Basis |
|---|---|---|---|
| 1 | Engineering | Strong craft, weak moat | Not proprietary; an open-source pattern; v1 in about 10 hours |
| 2 | Timing | Weak | "Why now: UNKNOWN" (PITCH); no 24-month change found (FACTS §4) |
| 3 | Monopoly | Weak | Zero share of a niche an incumbent already organises |
| 4 | People | Weak for a product | He has insider knowledge as a candidate, but "Auctus comes first", his YC application answers "commit exclusively", and Alt. Ego is the biggest bet (FACTS §5) |
| 5 | Distribution | Weak | No analytics and no outside users; the LinkedIn ask is still a draft with no record of posting (FACTS §5) |
| 6 | Durability | Weak | No accounts, data, network or brand |
| 7 | Secret | Weak | Real but consensus, and tied to nothing a payer is missing |

That is 0 strong answers out of 7, against a bar of 5. The pitch also hits an instant-PASS pattern: it would compete on features (realism, debrief depth) in a crowded category, against priced incumbents and free tools built by employers.

## The deciding reason
Trading Floor is an honest and technically serious simulator, but this lens finds no secret and no monopoly path.
- Its distinctive insight, scoring the decision and not the P&L, is published consensus.
- Its starting market is already organised by TradingInterview and flanked by free tools from employers.
- Its engine follows a reproducible open-source pattern.
- With localStorage and no accounts, it builds no network and no data asset that compounds.

Per ch. 3 and "Competition Is for Losers", that means entering a feature war with zero share. This seat exists to refuse that.

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "A browser paper-trading simulator on one synthetic, real-calibrated limit order book where markets/S&T candidates practise market making and parent-order execution and get a debrief that scores the decision rather than the P&L, proposed as a product other candidates would use and pay for.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1: TradingInterview runs market-making games and multiplayer tournaments for 1,461 students across 49 student societies in 16 countries, at £39.95/mo; Tradermath sells market-making games and order-book practice; Jane Street's Figgie is free",
    "FACTS.md §1 ABIDES row: the repo's own brief calls the engine 'structurally a hand-rolled ABIDES RMSC' (open source, JPMorgan fork)",
    "FACTS.md §4: v1 went from first commit to working in about 10 hours on 2026-09-05; data inputs LOBSTER 'not ours to redistribute' and Yahoo terms bar redistribution (P2-4 open)",
    "FACTS.md §2: B2C arithmetic about $0.75M-$1.87M/yr, on UNSOURCED shares",
    "FACTS.md §5-6: no accounts, no analytics, localStorage only; no outside users on record; LinkedIn feedback ask DRAFT, no record of posting",
    "PITCH.md: 'Who outside Kenneth would use it: UNKNOWN'; 'Why now: UNKNOWN'; 'How it makes money: UNKNOWN'",
    "prototype: debrief splits P&L into spread capture / adverse selection / inventory carry / fees, greys out below |t|=2, reruns the tape at six widths then across eight tapes (README; components/Debrief.tsx per FACTS §6)",
    "https://flooriq-eim.pages.dev/ : QuantRival, an iPhone app on a waitlist, 30 timed games including a card-deck market-making game, free plus subscription",
    "https://www.techinterview.org/companies/citadel-securities/ : prep guides (anecdotal) describe interviews as mental math, verbal market-making games and probability, with order books tested as a coding round"
  ],
  "falsifier": "Any one of: (a) at least 5 of 20 markets/S&T candidates or trading-club leads, asked open-ended before seeing the product, name microstructure (adverse selection, queue, inventory) as the gap in their prep and say TradingInterview, Tradermath and Figgie do not cover it; (b) a university finance lab or trading club commits to a pilot replacing Windows-only, licence-priced RIT with a browser-native calibrated book, which is a starting market where a competition format could become a network effect; (c) firm-level evidence that S&T intern interviews test order-book or queue reasoning that card and verbal market-making games do not.",
  "kill_condition": "Dead if, by 2026-11-18, Kenneth cannot name a starting market of 20-50 people that no incumbent already serves, or fewer than 5 of 20 starting-market calls state the premise in their own words.",
  "test": "In 14 days Kenneth lists 20 markets/S&T candidates and trading-club leads from his own channels (HSF, Stillman Exchange, alumni outreach at a 31% reply rate) and holds 20 short calls. He asks what their current prep misses before showing anything. Pass: at least 5 of 20 name order-book microstructure as the gap unprompted AND say their current tool does not cover it, AND at least 2 commit to a price (a pre-order or a club-licence ask). Below 5 of 20, the premise is rejected and the build stays a personal tool.",
  "changed": false,
  "new_evidence": ""
}
```
