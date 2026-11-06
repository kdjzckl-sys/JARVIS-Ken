# Paul Graham lens — round 1

**Restatement:** MUSTER is a ticker-mapped tape of DoD contract obligations. It is built from USAspending and runs about 90 days late in the prototype. It would be sold as a subscription feed to buy-side A&D analysts and PMs at small and mid hedge funds, to A&D sell-side and S&T desks, and to defense-tech investors.

## Through this lens

**1. Did the idea come from his own life, or from trying to think of a startup (a "sitcom" idea)?** It's a sitcom idea. FACTS §5 records that MUSTER was "chosen by JARVIS overnight 2026-10-13 after drone-compliance died 0-7", and POSITIONING line 6 says "JARVIS made this call for Kenneth overnight." Per "How to Get Startup Ideas" (2012), good ideas get noticed by someone who lives with the problem. This one was taken off a scout's list of wedges to replace an idea that had just been killed. Nobody in that chain, Kenneth included, is on record as having had the problem.

**2. Who is the user, exactly, and how urgent is it for them?** No user can be named. The ICP is a category (PITCH, "Who has it"). The count of buy-side A&D analysts is UNSOURCED (FACTS §2), any existing contact is UNKNOWN, and there have been 0 conversations (FACTS §1, §5). The only evidence about urgency points the other way: across 423 awards of $100M or more, the mean 2-day abnormal return was -11bp, with t = -1.06 (FACTS §4). If award news doesn't move the stock, the person whose job is the stock has no visible reason to want award data urgently. Graham's question is whether users would put up with a bad v1. Here the bad part is the core promise, because the prototype's banner reads "As of 2026-07-10, not today."

**3. What do they use today, and why would they switch?** Today they use terminals, defense.gov checked by hand, the backlog the primes report, ForcedAlpha's same-day ticker-mapped DoD tracker at $299/mo, and HighGround, which raised a $6.5M seed and sells to the same buyer (FACTS §1, §4). The only line saying the current way hurts ("an analyst rebuilds the entity-to-ticker mapping by hand every quarter") is UNSOURCED (FACTS §1). The pitch names a daily tape as the product. On that measure the prototype is worse than the $299 substitute: 90 days late against same-day.

**4. Is there a schlep that scares others off?** Yes, and it's the strongest part of the idea: tracing subsidiaries, JVs and consortium OTAs back to a listed parent. POSITIONING cites GAO-21-501, where $7.2B was booked to one consortium manager. But the prototype skips exactly this work. OTAs aren't in the pull, Bell Boeing is left unmapped, and 52 of the top-100 recipients are unmapped (prototype fine print and KPI card). What it does do is map 20 primes through USAspending's parent field, and ForcedAlpha and a hobby Apify actor already do that (FACTS §1). Per "Schlep Blindness" (2012), a schlep is only an advantage for the founder who takes it on, and nothing on file shows that happening.

**5. Can he get the first 10 users by hand in two weeks, and by what route?** The pitch names no route.
- `channels.md` is copy for LinkedIn, Instagram and X brand pages.
- The 10-14 to 10-27 window logged 0 posts and read NO-READ, and `posts.csv` holds only a header row.
- The landing page's "Request the feed" section ends in "[CONTACT TBD]" and captures nothing (FACTS §3, §5, §6).

A plausible hand route exists but isn't in the pitch: Hall Street Fund/SMIF and Seton Hall alumni, plus the A&D people his S&T recruiting lane already reaches. His only recorded hand-outreach, Auctus (250 contacted, 0 meetings, FACTS §5), gives no reason to expect a fresh lane to convert on its own. "Do Things That Don't Scale" (2013) asks for a first ten recruited by hand. Three weeks in, there isn't one.

**6. Which weekly growth metric would show it's working?** The number of named A&D investors who ask for next week's tape or ask when the feed ships. That number is 0 today and has no baseline, so by "Startup = Growth" (2012) there is nothing to grow yet.

**Asked of Kenneth directly: would you use it yourself this week?** Nothing in the repo says he would. He covers A&D names on no desk on file, and the only recorded users of the tape are the agents that built it.

My two searches (2026-11-05) looked for a documented analyst workflow or workaround for obligation-to-ticker mapping. They turned up only vendor products, most of them already in FACTS §1, and no sign of buyers hacking their own solution.

## The deciding reason

An agent picked this idea overnight to stand in for a killed one. Three weeks and one dedicated distribution window later, not one named person has asked for it: 0 conversations, 0 posts, and "[CONTACT TBD]" where the request form should be. The one piece of evidence on urgency, no announcement reaction across 423 large awards, suggests the named buyers don't need award data faster. Those who do want it can already buy a same-day version for $299/mo, while this v1 runs 90 days late. This seat's INVEST needs a narrow group showing pull and a hand-made route to the first ten. MUSTER has neither: it is a sitcom idea, plausible to everyone and urgent to no one, in a category with both funded and cheap substitutes.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "A ticker-mapped tape of DoD contract obligations, built from USAspending and running ~90 days late in the prototype, sold as a subscription feed to buy-side A&D analysts/PMs at small and mid hedge funds, A&D sell-side/S&T desks and defense-tech investors.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §5: MUSTER was 'chosen by JARVIS overnight 2026-10-13 after drone-compliance died 0-7'; POSITIONING line 6: 'JARVIS made this call for Kenneth overnight'",
    "FACTS.md §1/§5: 0 conversations; observed buyer behavior UNKNOWN; any existing contact at an A&D desk, fund or defense-tech VC UNKNOWN",
    "FACTS.md §1: 'An analyst rebuilds the entity-to-ticker mapping by hand every quarter' is UNSOURCED",
    "FACTS.md §4: berkshire event study, 423 awards of $100M+, mean 2-day CAR -11bp, t -1.06",
    "FACTS.md §1: ForcedAlpha already ships a same-day ticker-mapped DoD tracker, Pro $299/mo; HighGround $6.5M seed, same buyer",
    "prototype: tape.html banner 'As of 2026-07-10, not today', USAspending posts DoD data ~90 days late",
    "prototype: OTAs excluded, JVs (Bell Boeing) unmapped, 52 of top-100 recipients unmapped, so the schlep is named but not done",
    "prototype: site/index.html 'Request the feed' ends in '[CONTACT TBD]' with no capture",
    "FACTS.md §3/§5: distribution window 10-14 to 10-27 read NO-READ, 0 posts; posts.csv header row only"
  ],
  "falsifier": "Three or more named A&D investors (buy-side analyst/PM, A&D sell-side, or defense-tech VC; not friends or recruiters) who, after seeing the tape, ask for the next edition or ask when it ships. Or sourced evidence that A&D analysts today hand-build or pay for an obligation-to-ticker map that ForcedAlpha's $299 tracker doesn't cover, which would source the UNSOURCED 'rebuilds by hand every quarter' line.",
  "kill_condition": "By 2026-11-19, either Kenneth has not personally put the tape in front of 10 named A&D investors, or fewer than 3 of them have asked to keep receiving it or asked when it ships. Either way MUSTER is dead.",
  "test": "Before starting, file the /decide entry that the 2026-10-13 decision requires for a second window, naming the channel change (hand delivery instead of posting). Then, from 2026-11-05 to 2026-11-19, Kenneth sends the current tape himself to 10 named people covering A&D: buy-side at small/mid funds, A&D sell-side associates, and defense-tech VC associates. He reaches them through Hall Street Fund/SMIF and Seton Hall alumni and his S&T networking lane, with one question: what do you use for this today, and do you want next week's? Pass: at least 3 of 10 ask to keep receiving it or ask when it ships, and at least 1 names the tool or workflow it would replace. Kill: 0 or 1 of 10.",
  "changed": false,
  "new_evidence": ""
}
```
