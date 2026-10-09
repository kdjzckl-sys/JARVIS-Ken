# Hoffman lens — round 1

**Restatement:** A pre-registered, AI-assisted systematic-macro research loop (papers → sealed rules → deflated backtests → hash-chained paper ledger) that tells Kenneth which liquid ETFs to hold. He trades it by hand, on his own capital first and on lenders' or backers' capital later. He is the only user, and a market of other solo or student traders is untested.

## Through this lens

The framework is *Blitzscaling* (Hoffman & Yeh, 2018). It names four growth factors (market size, distribution, gross margin and network effects) and two growth limiters (no product/market fit, and operations that don't scale). The second source is *Masters of Scale*, which keeps returning to one theme: distribution gets designed in before launch, not found afterwards. For a trading firm, the "user" this seat counts is a dollar of capital someone else puts in. So "first 100 users" means the first outside capital, and "to a million" means, literally, the mechanism that gets the book to $1M.

**1. What channel brings the first 100 users, and has Kenneth worked it?** None is named. The only user is Kenneth ("No outside customer and no product revenue in this version", PITCH), and his own capital is UNKNOWN (PITCH; FACTS §7). The deck "asks for nothing until month 6" and goes "to no one outside family before securities counsel reads it" (FACTS §6.6, §6a), and the prototype's own clock puts outside capital at "Oct 2027 at earliest." He has no proven channel to borrow from either. FACTS §5 finds no paying customer or revenue recorded in any of the 27 ventures (Auctus "Zero paying clients"; Alt. Ego's funnel ran 42 views to 6 completes).

**2. Does it spread itself?** No, and in this domain spread works against the product. Kenneth places every order by hand, with no broker API (prototype, "Risk limits"). Nothing on the page invites, shares or improves with a second user. The pitch's own evidence says edges decay as they spread: about 58% of returns lost after publication (PITCH, McLean & Pontiff), and "strategy returns fall as LLM adoption rises" (FACTS §1, Lopez-Lira & Tang). The competitors that scaled had a mechanism built in. Numerai's tournament makes every new modeler improve the meta-model (about $550M AUM, self-reported, FACTS §1). The "later market" version, a tool for other traders, has a known ceiling: Quantopian solved distribution, growing from 10,000 to 210,000+ members, and still handed investors their money back "due to the underperformance of its investment strategies" (FACTS §3).

**3. What is the gross margin at scale, and can it fund paid distribution?** The firm's margin is its spread on capital, and the spread is thin. In RESULTS-v2, S1-U's post-publication Sharpe of 0.59 on 7.4% volatility comes to about 4.4%/yr over T-bills. With DTB3 at 4.05% (`lab/.cache/fred_DTB3.csv`, 2026-10-07), the lab's own borrowing rate of DTB3 + 1.50% leaves about 2.9 pp/yr before tax on borrowed dollars. That's roughly $290 a year per $10k. The forward record behind it is zero sessions (FACTS §6.3), and with a post-publication Sharpe SE of 0.27 the low end of the range puts the spread below zero. There's no product revenue on top of it, so nothing pays for counsel, a fund structure or acquisition. Meanwhile a lender's free substitute, 60/40, beat S1-U by 3.3 pp/yr over the same window (RESULTS-v2).

**4. Is the market winner-take-most, and is speed possible with Kenneth's hours?** It isn't winner-take-most. A small ETF book has no capacity limit and no rival it has to beat to exist, so *Blitzscaling*'s case for giving up efficiency to gain speed doesn't apply. Speed is also deliberately off the table: the pre-registered gate is six months of forward record, reviewed 2027-04-09 (FACTS §5). That's sound risk discipline, and it means there's nothing to scale before April.

**5. What breaks first at 10x?** Operations don't. A monthly hand rebalance of 7 or fewer liquid ETFs (prototype, "Paper book") takes the same minutes at $10k or $100k, so this avoids the hours-scale-linearly trap. The legal side breaks, and it breaks at the second owner of the money, not at 10x. Several people funding one person's trading account looks like an unregistered securities offering until counsel says otherwise: in *Stoiber v. SEC*, notes that funded a broker's own trading account were held to be securities (FACTS §6a). Counsel review is UNKNOWN. Allocator surveys say the old three-year track-record bar has softened: in the 2024 AIMA/Marex survey, half of investors would consider a manager with under a year of record. But they put more weight on transparency and operational readiness, which means a structure this pitch defers to month 12+ (thehedgefundjournal.com, search-result summary).

**One designed-distribution asset, credited:** the hash-chained ledger and the monthly one-pager "anyone can check" (prototype, "Risk limits") are the right trust asset for an emerging manager, and they match what those allocator surveys say they want. The ledger has 0 realized sessions so far, though, and its daily task is proposed, not installed, so "the clock advances only when someone runs it by hand" (FACTS §6.3).

## The deciding reason

By design, this firm has no distribution. Kenneth is the only user and his capital is UNKNOWN. A trading firm's one way to scale is other people's capital, and here that's legally blocked from the second backer onward and scheduled for October 2027 at the earliest. The spread on capital (about 2.9 pp/yr at best, before tax, on zero forward sessions) can't pay to build that channel. A firm with no channel to its second dollar is a personal account. This lens backs the lab as the research habit it already is, not firm-building hours now.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "A pre-registered, AI-assisted systematic-macro research loop (papers, sealed rules, deflated backtests, hash-chained paper ledger) that tells Kenneth which liquid ETFs to hold, traded by hand on his own capital first and on lenders' or backers' capital later; Kenneth is the only user and a market of other solo or student traders is untested.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'No outside customer and no product revenue in this version'; 'Capital sizes: UNKNOWN (Kenneth's own and lenders' both)'",
    "FACTS.md §6.5: Live capital $0, outside capital $0; §6.6/§6a: deck goes to no one outside family before securities counsel; Stoiber v. SEC held notes funding a broker's own trading account to be securities",
    "prototype: the clock puts own capital at Apr 2027 on a pass and outside capital at 'Oct 2027 at earliest'; risk limits say Kenneth places every order himself, no broker API",
    "FACTS.md §5: no paying customer or revenue recorded across 27 ventures; Auctus 'Zero paying clients'; Alt. Ego funnel 42 views to 6 completes",
    "FACTS.md §3: Quantopian grew 10,000 to 210,000+ members and still returned investor money 'due to the underperformance of its investment strategies'",
    "FACTS.md §1: Numerai scaled on a tournament network effect (about $550M AUM, self-reported); Lopez-Lira & Tang: strategy returns fall as LLM adoption rises",
    "RESULTS-v2.md: S1-U post-pub Sharpe 0.59 (SE 0.27) on 7.4% vol, CAGR 6.0% vs 60/40 9.3% (-3.3 pp/yr)",
    "lab/.cache/fred_DTB3.csv: DTB3 4.05% on 2026-10-07, so the lab's borrow rate (DTB3 + 1.50%) is 5.55%, leaving about 2.9 pp/yr spread before tax",
    "FACTS.md §6.3: 0 realized forward sessions; daily ledger task proposed, not installed",
    "https://thehedgefundjournal.com/standing-strong-emerging-manager-survey-2024"
  ],
  "falsifier": "A lawful capital source other than Kenneth's own money commits in writing through a channel he already holds (for example, the Hall Street Fund investment committee voting a dollar allocation to an S1-U sleeve), or the later market shows measured pull: 100+ solo or student traders opting into the monthly ledger report within 14 days from 5 hours of effort or less. Either gives the firm a first channel with evidence.",
  "kill_condition": "Dead as a firm if by 2026-11-09 (the first monthly report) Kenneth's own investable capital is still unstated in the repo and no capital source beyond him has a lawful written commitment; after that it runs only as a personal research habit under its own 2027-04-09 gate.",
  "test": "By 2026-10-23, on 4 hours or less: as HSF co-VP, Kenneth takes S1-U (pre-registration, ledger, kill switch) to the Hall Street Fund's investment committee as a tracked systematic sleeve and asks for a recorded vote with a dollar allocation (paper until the 2027-04-09 gate, real after). Pass: a recorded vote adopting it at 5% or more of the fund's book. No vote, a deferral, a mandate bar or a rejection confirms this PASS.",
  "changed": false,
  "new_evidence": ""
}
```
