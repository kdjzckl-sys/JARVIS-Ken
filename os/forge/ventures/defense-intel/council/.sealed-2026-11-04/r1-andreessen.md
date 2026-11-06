# Andreessen lens — round 1

**Restatement:** MUSTER is a subscription data feed that maps DoD contract obligations (pulled from USAspending, about 90 days late) to the public company that receives them. It is sold to buy-side A&D analysts and PMs at small and mid hedge funds, to A&D sell-side and S&T desks, and to defense-tech investors.

## Through this lens

The framework comes from two essays. In "The Only Thing That Matters" (pmarchive, 2007), market is the variable that decides. A market full of real buyers pulls even an average product out of a startup, and a market without them sinks a good team and a good product. In "Why Software Is Eating the World" (WSJ, 2011), the big outcomes come from software taking over industries that weren't software industries. So this seat asks about buyers, budget and pull. It doesn't judge the tape's polish, the team or the moat.

1. **How many buyers are there, and what do they spend today?** Nobody knows the buyer count. FACTS.md §2 marks the primary ICP (buy-side A&D analysts and PMs) `UNSOURCED` and concludes "no bottom-up TAM can be computed from sourced numbers". My own search for a headcount found none either. What is sourced is the price of the closest substitutes, and it is low: HigherGov at $500–2,500/yr and ForcedAlpha Pro at $2,868/yr (FACTS §1). Quiver's government-contracts dataset is sold as a commodity feed through QuantConnect, and an Apify actor that maps USAspending awards to companies charges $200 per 1,000 companies (search, links below). MUSTER's own $3,600–10,800/seat ladder is "ASSUMPTION" that no customer has seen (FACTS §2). At ForcedAlpha's price, $1M ARR takes 349 accounts from a pool nobody has counted.

2. **Is the market growing, flat or shrinking?** The categories around it are growing. Investment managers spent about $2.8bn on alt data in 2025, up about 17% (Neudata, FACTS §2), and defense-tech VC reached $35.4B across 415 deals in H1 2026 (PitchBook first look, trade tier, FACTS §4). That growth is pulling funded entrants into this exact slice. HighGround raised a $6.5M seed on 2026-06-17 for defense capital-markets intelligence, and ForcedAlpha already sells a ticker-mapped DoD tracker (FACTS §1, §4). A growing category where funded players arrived first is a market for those players. It doesn't yet show a market for a version that runs 90 days late.

3. **If the product were good, would the market pull it?** The evidence on file says no. What funds pay for is alpha. Berkshire's event study of 423 DoD awards of $100M+ found no announcement reaction: mean 2-day CAR of -11bp, t -1.06. The one SMID post-lag lead fails a Bonferroni correction (FACTS §4). The prototype's own banner reads "As of 2026-07-10, not today". Meanwhile the timely source, DoD's daily announcements of $7.5M+, is free at defense.gov, and ForcedAlpha already maps it to tickers for $299/mo (FACTS §1). The rows a buyer sees first in the tape are mostly funding and admin mods, for example NOC $438.3M for "admin modification to change dcma name". That is raw data, not a signal a desk would line up for. There have been 0 conversations and 0 signups, and the request form ends in "[CONTACT TBD]" (FACTS §6). So no pull could have shown up even if it existed. That doesn't make the evidence neutral. The burden of proof is on the pitch, and it hasn't been met.

4. **What would PMF look like, concretely?** Buy-side A&D desks paying at or above the ForcedAlpha anchor of about $300/seat/mo, and renewing. $1M ARR means roughly 93 seats at $900/mo or about 350 accounts at $239/mo (FACTS §2 arithmetic). The first number to watch is at least 3 of 20 targeted analysts accepting a paid pilot. Today the count is 0 asked, 0 accepted.

5. **Is this software eating a non-software industry?** No. Software ate government-contract intelligence years ago. On the government side Govini has >$100M ARR. BGOV and GovWin/HigherGov serve the contractor side. Quiver, Thinknum and ForcedAlpha serve investors, and HighGround is now funded to do the same with AI-assistant delivery (FACTS §1, §4). MUSTER is a mapping layer on a public API that needs no key. It would be a feature inside a category already full of software, not the software that eats an industry.

## The deciding reason

The market MUSTER needs hasn't been measured, and every sourced signal about it is negative. The buyer count is UNSOURCED. The closest substitutes cost $239–300 a month or nothing. And the one quantitative test of whether the underlying data moves prices found that it doesn't at announcement, while MUSTER's version arrives 90 days later. That trips two of this lens's instant-PASS patterns: the market size is unsourced, and buyers have no budget line for a lagged dataset that has shown no signal. In a hungry market you'd see people paying for bad substitutes. Here the substitutes are cheap, and funded entrants already own the timely version.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "MUSTER is a subscription feed mapping DoD contract obligations (from USAspending, ~90 days late) to the public company that receives them, sold to buy-side A&D analysts and PMs at small and mid hedge funds, A&D sell-side/S&T desks and defense-tech investors.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §2: buy-side A&D analysts and PMs (the primary ICP) have no count found, UNSOURCED; no bottom-up TAM can be computed from sourced numbers",
    "FACTS.md §1: ForcedAlpha maps daily DoD announcements to tickers, Pro $299/mo or $2,868/yr; HigherGov $500 / $2,500 per yr",
    "FACTS.md §4: berkshire event study, 423 awards of $100M+, mean 2-day CAR -11bp, t -1.06; the SMID post-lag lead fails Bonferroni",
    "FACTS.md §4: HighGround $6.5M seed on 2026-06-17 for defense capital-markets intelligence",
    "FACTS.md §2: every MUSTER price is ASSUMPTION and no customer has seen one; FACTS.md §5: 0 conversations",
    "prototype: tape.html banner reads 'As of 2026-07-10, not today'; top 90d rows include NOC $438.3M 'admin modification to change dcma name'; site/index.html 'Request the feed' ends in [CONTACT TBD] with no capture",
    "https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/quiver-quantitative/us-government-contracts",
    "https://apify.com/datasignalslab/gov-contract-awards-monitor"
  ],
  "falsifier": "At least 3 of 20 targeted buy-side A&D analysts or PMs agreeing to a paid pilot at >= $300/seat/mo for the lagged feed, or a sourced count of >= 300 buy-side A&D seats with a named budget line for contract data, or berkshire's pre-registered out-of-sample H-SMID test passing after multiple-test correction (which would give funds a reason to pay for 90-day-late data).",
  "kill_condition": "By 2026-12-15, fewer than 3 named buy-side A&D buyers have agreed in writing (paid pilot, LOI or pre-order) to pay >= $300/seat/month for the feed.",
  "test": "After the /decide entry that the 2026-10-13 decision requires before a second window, Kenneth sends a priced pilot offer (delayed tape plus daily CSV, $300/seat/mo, 30-day paid pilot) to 20 named buy-side A&D analysts or PMs at small and mid funds. Run it for 14 days. Pass: >= 3 of 20 accept the paid pilot or sign an LOI at that price. Kill: <= 1 of 20.",
  "changed": false,
  "new_evidence": ""
}
```
