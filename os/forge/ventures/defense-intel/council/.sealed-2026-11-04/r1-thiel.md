# Thiel lens — round 1

**Restatement:** MUSTER is a subscription feed that takes DoD contract obligations from the public USAspending API, including modifications and net of deobligations, and resolves each to the listed company that receives it. It is sold to buy-side A&D analysts and PMs, to A&D sell-side and S&T desks, and to defense-tech investors. Today the tape covers 20 tickers and runs about 90 days late.

Lens sources: *Zero to One* (Thiel with Masters, 2014), ch. 13 "Seeing Green" for the seven questions and ch. 3–5 for the four monopoly sources and last-mover advantage. Also "Competition Is for Losers" (*WSJ*, 2014) on escaping competition. Paraphrased throughout.

## Through this lens

**1. What is the secret, in one sentence most smart people would disagree with?**
The candidate secret is the landing-page lede: "Headlines report contract ceilings. Revenue follows obligations" (site/index.html). Put as a secret: the market misprices defense names because nobody resolves obligations to tickers. The one test of that premise came back null. Berkshire's study of 423 awards of $100M+ found a mean 2-day CAR of -11bp, t -1.06. Its single positive result was a SMID post-lag lead of +311bp, which fails Bonferroni across about 30 tests (FACTS §4). The tape's own fine print also calls its obligations-to-revenue column "context, not a signal" (prototype). The pitch never states the belief in Kenneth's words, and POSITIONING records that JARVIS picked this venture overnight (FACTS §5). So no secret has been demonstrated.

**2. What is the smallest market it can dominate first, and who exactly is in it?**
The pitch names buy-side A&D analysts and PMs at small and mid hedge funds. FACTS §2 marks their count UNSOURCED, and no bottom-up TAM can be computed. No list of the 20–50 starting customers exists, and there have been 0 conversations (FACTS §5). The narrowest slice where the premise could hold is SMID names where DoD dollars are large relative to revenue. That is exactly where the prototype is thinnest: KTOS $66.6M and MRCY $41.7M over 90 days, BWXT and AXON $0, with OTAs excluded (prototype fine print). So the market it could own is unnamed, and the data in it is weakest.

**3. Which of the four monopoly sources does it build, and how fast?**
None of them.
- *Proprietary technology:* no. It is a hand-built `ticker_map.py` over a keyless public API, built in 124 calls (prototype method footer).
- *Network effects:* no. A data feed doesn't get more valuable as more funds buy it.
- *Economies of scale:* no. Marginal cost is near zero for every competitor too.
- *Branding:* no. The name is unverified and nothing has been posted (FACTS §3, §5).

Per ch. 3–5, the likely last movers in this market are funded players: HighGround ($6.5M seed, 2026-06-17, same buyer slice), Govini (>$100M ARR) and BGOV (FACTS §1).

**4. Is it 10x better at something that matters, or 20% better at many things?**
It is incremental, and it is late. Quiver has built a USAspending-to-ticker government-contracts dataset covering 748 US equities, daily, since 2019-10-15. That dataset is limited to new contracts and leaves out modifications (QuantConnect dataset page). ForcedAlpha already maps DoD's same-day announcements to 40+ tickers for $299/mo (FACTS §1). MUSTER adds modification-level netting and an audit trail, but it covers 20 tickers, leaves 52 of the top-100 recipients unmapped and arrives 90 days later than ForcedAlpha (prototype). Some of the added modification rows look like noise to the user, for example a NOC row of $438.3M described as "admin modification to change dcma name" (prototype). That makes it roughly 20% better on one axis and worse on timeliness. It does not clear 10x.

**5. Will this position hold in 2036? What erodes it?**
No. The input is public and keyless (FACTS §4, "already public and keyless before this window"). The only asset is a mapping table that Quiver already automates. Cheaper entity resolution erodes that table further, and any terminal vendor can add the field. There is also a structural problem. If the SMID lead turned out to be real alpha, selling it to many funds is what would arbitrage it away. The durability story has nothing to rest on except speed, which is an instant-PASS pattern for this seat.

**The seven questions (ch. 13), scored plainly**
- Engineering: weak. Not 10x over Quiver or ForcedAlpha.
- Timing: weak. Nothing new unlocked the data, and the 24-month change in FACTS §4 is funded competitors arriving.
- Monopoly: weak. No named small market and no mechanism.
- People: weak on file. 0 conversations and no named A&D contact (FACTS §5).
- Distribution: weak. The 10-14 to 10-27 window logged 0 rows, and the request form reads "[CONTACT TBD]" (FACTS §3, §6).
- Durability: weak. Public input plus a replicable mapping.
- Secret: unproven. The only test is null after correction.

That is 0 strong answers out of 7. INVEST needs 5.

**This seat's direct question to Kenneth: what do incumbents get wrong?** Unknown. No file holds Kenneth's own answer.

## The deciding reason

This fails the secret test in both directions. The premise that the market misses obligations was tested once, and announcements showed no reaction (t -1.06). The idea of mapping public contract data to tickers is not hidden either: Quiver has done it for 748 equities since 2019, and ForcedAlpha does it same-day for $299/mo. What remains is modification-level netting on 20 names, 90 days late. That is a feature in a market that already has competitors, which "Competition Is for Losers" says to escape rather than enter, and none of the four monopoly sources protects it.

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "MUSTER is a subscription feed that resolves DoD contract obligations from the public USAspending API, including modifications and net of deobligations, to the listed company that receives them, sold to buy-side A&D analysts and PMs, A&D sell-side and S&T desks and defense-tech investors; today it covers 20 tickers and runs about 90 days late.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §4: Berkshire event study, 423 awards of $100M+, mean 2-day CAR -11bp, t -1.06; the only positive (SMID +311bp, days 63-83) fails Bonferroni across ~30 tests",
    "https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/quiver-quantitative/us-government-contracts: Quiver builds a USAspending-to-ticker contracts dataset, 748 US equities, daily since 2019-10-15 (new contracts only, no mods)",
    "FACTS.md §1: ForcedAlpha maps DoD's same-day contract announcements to 40+ tickers; Pro $299/mo ($2,868/yr annual)",
    "FACTS.md §1: HighGround $6.5M seed 2026-06-17 in the same buyer slice; Govini >$100M ARR",
    "FACTS.md §4: the underlying obligations data was already public and keyless before the 24-month window",
    "prototype: tape.html is as of 2026-07-10 (90 days late), covers 20 tickers, leaves 52 of the top-100 recipients unmapped, uses a hand-built ticker_map.py over 124 keyless calls, labels its obligations/revenue column 'context, not a signal', and shows a NOC $438.3M 'admin modification to change dcma name' among the largest actions",
    "FACTS.md §2: buy-side A&D analyst count UNSOURCED; no bottom-up TAM computable; FACTS.md §5: 0 conversations"
  ],
  "falsifier": "Two things together would flip this vote. First, Berkshire's pre-registered out-of-sample H-SMID test shows the post-lag obligation lead surviving multiple-testing correction (placebo p < 0.01 after correction). Second, at least 5 named buy-side analysts or PMs covering SMID A&D names say, in their own words on a call, that modification-inclusive, ticker-resolved obligation data is something they cannot get today from Quiver, ForcedAlpha, BGOV or their terminal, and that it would change a position.",
  "kill_condition": "By 2026-11-19: if the H-SMID out-of-sample test fails correction, or fewer than 5 named buy-side A&D analysts or PMs confirm the premise in their own words and say no incumbent serves it, MUSTER has no secret and is dead.",
  "test": "14 days, $0. (1) Run Berkshire's pre-registered H-SMID out-of-sample test exactly as written, desk work only. (2) Name 20 buy-side analysts or PMs who cover SMID A&D (KTOS, AVAV, MRCY, CW, PSN) and get calls with them. Pass = H-SMID passes after correction AND at least 5 of the 20 say in their own words that they lack modification-level obligation data by ticker and that Quiver, ForcedAlpha and BGOV don't provide it. Either half missing = fail.",
  "changed": false,
  "new_evidence": ""
}
```
