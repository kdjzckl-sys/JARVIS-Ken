# Steve Jobs lens — round 1

**Restatement:** MUSTER is a web tape and data feed that maps DoD contract obligations from USAspending to the public tickers that receive them, sold to buy-side and sell-side A&D analysts and defense-tech investors.

Lens sources: the 1997 WWDC closing Q&A (start from the customer experience and work back to the technology; focus means saying no to good ideas), Isaacson, *Steve Jobs* (2011), ch. 25 (the product line cut to a four-cell grid), the 1998 BusinessWeek interview (the product has to show people what they want), and Isaacson's account of end-to-end control and simplicity. These are paraphrased. Nothing below is a quote.

## Through this lens

**1. The one moment, and whether it delights.** I opened `prototype/tape.html`. The page is built around a ticker that got paid: a 20-row table of obligations over 7, 30 and 90 days, where each card links out to its usaspending.gov award. Before the user reaches that moment they read an orange banner: "As of 2026-07-10, not today… about 90 days late". On today's date (11-06) the newest row is 119 days old, and the "7d" column covers a week that ended in July. Below the table, the "newest" cards are mostly paperwork rather than news: GD shows three rows of $99M each described only as "funding", LMT shows $104.0M "inc 5 funding mod with admin updates", and NOC's $438.3M "admin modification to change dcma name" sits in the 90-day leaderboard. The moment is functional and honestly labelled, but it isn't delightful. The user has to separate new money from administrative churn on their own.

**2. One sentence a non-expert understands.** The sentence is "Every DoD obligation, resolved to the public company it moves, as a daily tape" (PITCH.md). A non-expert needs the landing page's lede ("Headlines report contract ceilings. Revenue follows obligations.") before it means anything. The bigger problem is that the prototype contradicts two of the sentence's words. It isn't *every* obligation: 20 tickers, 42% of $137.4B, 52 of the top-100 recipients unmapped, and OTAs excluded (FACTS §6). It isn't *daily* either, since the data runs 90 days late under PGI 204.604 (FACTS §4). The sentence describes a product that doesn't exist yet. The prototype shows a different one.

**3. What Kenneth cut.** The page itself is spare: no login, search, filters or alerts (FACTS §6). That spareness comes from build scope, though, not from a decision. The only refusal list on file is POSITIONING's "What this is not" (no clearance, ITAR, CMMC or CUI), which limits compliance scope, not product. The cut that would actually focus the product has been declined: POSITIONING says "a real product has to ingest both: defense.gov for speed, USAspending for the full obligation record". To deliver its own one-liner, v1 needs two sources and two promises. At the portfolio level nothing was cut either. MUSTER was "chosen by JARVIS overnight" after drone-compliance died 0-7, it isn't named in compass.md, and it sits beside WARRANT, Holdfast, AI Baby Reels, Auctus and Alt. Ego (FACTS §5). The ch. 25 lesson is to cut the line to the few things that matter. This venture is a new line on the grid, and nothing it replaced has been named.

**4. Experience-first or technology-first.** It started from the data. The pitch's own build fact is "built from the USAspending API at $0" (PITCH.md), the origin is berkshire's wedge #2 picked off a scout list (POSITIONING), and the analyst's actual morning is UNKNOWN because there have been 0 conversations (FACTS §1, §7). That is the reverse of the WWDC ordering: a free dataset in search of a user. The prototype makes the cost visible. The experience the pitch promises (fresh, every dollar, "who got paid" before the press release) is the one the chosen data source can't produce.

**5. Would someone show it to a friend unprompted.** Empirically this is UNKNOWN: nothing was ever posted and the distribution window read NO-READ (FACTS §3, §5). Through the lens, the forwardable moment would be a small name getting real money the market hasn't seen. In the prototype that moment is absent by construction. KTOS has $0 over 7 days, PLTR has $0 over 7 days, AXON and BWXT are $0 in every column, and OTAs, where POSITIONING's own GAO example says the hidden defense-tech money flows, are excluded. ForcedAlpha already shows the fresh version, daily from defense.gov, with ticker mapping and every row labelled new award, mod or IDIQ ceiling, which is the triage MUSTER's cards lack (FACTS §1). The one item a user would forward already ships elsewhere, and does the job better.

## The deciding reason

The experience is the product. In MUSTER's prototype, the first thing the user reads is a banner saying the product isn't what its name promises: the "daily tape" is 119 days old, and its "newest" rows are funding and admin modifications. The tape has visible craft (an honest unmapped count, an EDGAR link on every revenue figure, restraint in the layout), but it applies that craft to a moment a competitor already delivers fresher and better triaged. The fix POSITIONING proposes adds a second source rather than cutting to one essential moment. That is the opposite of the focus this lens requires.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "MUSTER is a web tape and data feed that maps DoD contract obligations from USAspending to the public tickers that receive them, sold to buy-side and sell-side A&D analysts and defense-tech investors.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "prototype: tape.html opens with an orange banner 'As of 2026-07-10, not today. USAspending posts DoD contract data about 90 days late' directly under the 'Who got paid' tagline; on 2026-11-06 the newest row is 119 days old",
    "prototype: 'Newest large actions' is dominated by administrative churn (GD $99.0M/$99.7M/$99.6M 'funding', LMT $104.0M 'inc 5 funding mod with admin updates'); 'Largest actions (90d)' includes NOC $438.3M 'admin modification to change dcma name'",
    "prototype: the defense-tech rows show near nothing (KTOS 7d $0, PLTR 7d $0, AXON and BWXT $0 in every column); fine print excludes OTAs",
    "PITCH.md: one-liner 'Every DoD obligation, resolved to the public company it moves, as a daily tape' vs FACTS.md §6: 20 tickers, 42% of $137.4B, 52 of top-100 recipients unmapped",
    "POSITIONING.md: 'A real product has to ingest both: defense.gov for speed, USAspending for the full obligation record'; the only 'What this is not' list covers compliance scope, not product scope",
    "FACTS.md §1: ForcedAlpha parses defense.gov daily, maps 40+ contractors to tickers, labels each row new award / modification / IDIQ ceiling; Pro $299/mo",
    "FACTS.md §5: MUSTER was 'chosen by JARVIS overnight 2026-10-13 after drone-compliance died 0-7' and is not named in compass.md; 0 buyer conversations"
  ],
  "falsifier": "Five target users (buy-side or sell-side A&D analysts or PMs) shown the tape unguided: at least 4 find a ticker they cover and say what the number tells them that they didn't already have, and at least 2 ask to forward it or for the next update. Or: a revised one-source prototype whose core moment (same-day, new money only, mods and admin churn filtered out) is judged better than ForcedAlpha's tracker by at least 3 of those 5 side by side.",
  "kill_condition": "By 2026-11-20, if the tape has not been put in front of 5 A&D analysts, PMs or defense-tech investors, or fewer than 2 of them ask to keep receiving it, MUSTER is dead as a product and survives at most as a content source under the 2026-10-13 decision.",
  "test": "Within 14 days (by 2026-11-20), Kenneth sits 5 target users (A&D buy-side or sell-side analysts, or defense-tech investors) in front of tape.html with no explanation and watches. Pass: at least 4 of 5 reach the core moment (name what a ticker's obligation number means for a name they cover) within 30 seconds unaided, and at least 2 of 5 ask to forward it or to get the next update. Kill: 2 or fewer reach it, or 0 ask.",
  "changed": false,
  "new_evidence": ""
}
```
