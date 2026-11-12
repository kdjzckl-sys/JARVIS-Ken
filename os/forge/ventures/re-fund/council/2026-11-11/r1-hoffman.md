# Hoffman lens — round 1

**Restatement:** A first-time $5–10MM real estate fund that Kenneth and a college-student friend would raise from accredited angels and institutions and deploy into properties in a market and asset type not yet chosen.

Lens sources: *Blitzscaling* (Hoffman and Yeh, 2018), for the growth factors (market size, distribution, gross margin, network effects) and the growth limiters (product/market fit, operational scalability), and the *Masters of Scale* theme that distribution gets designed before launch, not found after it. This seat's function is distribution and scale only.

## Through this lens

**1. What exact channel gets the first 100 users, and has Kenneth worked it?** The "users" are LPs: 47–94 at Sample Gates' ~$107k average check, or at most 25–50 on the 506(c) $200k-minimum path (FACTS.md §2). PITCH.md names no channel at all. FACTS.md §5 records "Capital raised from outside investors in any venture: none on record". The channel Kenneth has pushed hardest, cold outreach for Auctus, shows zero paying clients, 0 dials, sends or meetings from 10-27 to 11-01, and 130 drafts unsent (FACTS.md §5). The lens requires a pitch that leans on a channel with no results behind it to say what's different this time. This pitch doesn't name a channel, so it can't.

**2. Does it spread itself, or does every user cost a sale?** Every LP costs a sale, and a heavy one. A fund has no network effect between LPs. Rule 506(b) prohibits general solicitation, which limits offers to people with a pre-existing, substantive relationship ([SEC](https://www.sec.gov/capitalraising/building-blocks/general-solicitation)). 506(c) permits public marketing only with verification or the $200k/$1M minimums (FACTS.md §4). The closest working model, Sample Gates Fund II, took 200+ meetings for 73 investors (~2.7 per LP), and it had a university brand, a faculty advisor and an executive investment committee behind it. On the same ratios this fund needs about 128–256+ meetings (FACTS.md §1, §2). The "launch early, embarrassed v1" lever doesn't carry over either. The prototype shows the first version an LP would see: four of the facts an LP needs (track record, property type, fees and carry, target market) are PLACEHOLDER, and "Soft-circled by others to date: $0".

**3. Gross margin at scale, and can it buy growth?** Fees are UNKNOWN (PITCH.md:24). At an assumed 1–2% management fee (the rate itself is `UNSOURCED`), $5–10MM yields $50k–$200k/yr before expenses, against $15k–$50k+ in formation legal (also `UNSOURCED`) (FACTS.md §2). That's about $1–2k/yr per $100k LP. It's enough to justify a few warm meetings per LP. It can't fund paid acquisition, and 506(b) rules out paid advertising anyway. Carry, if there is any, depends on performance and arrives years later.

**4. Winner-take-most? Is speed possible on Kenneth's hours?** No. Real estate Reg D runs at about 2,590 offerings a year (FACTS.md §1, computed), which is a fragmented market, so blitzscaling's case for speed over efficiency doesn't apply. Scale here is sequential: a Fund I record earns a bigger Fund II, and institutions are the scale channel. Those institutions back first-time RE funds averaging $136mn (Preqin) and gave first-time managers 12% of capital in 2025, down from 26% in 2019 (secondary) (FACTS.md §1, §2). Kenneth has about 3.5 h/day against plans that ask for 5.5–7 (FACTS.md §5).

**5. What breaks first at 10x?** Deal sourcing, underwriting and asset management break first, and all three scale linearly with the two managers' hours. Applesway is the scale-failure case: 7,000 units in four years on passive-investor equity, then a $229M debt default, 3,200 units lost, and asset-management failures cited (FACTS.md §3). That's this seat's instant-PASS pattern, "operations scale linearly with Kenneth's hours."

**What cuts the other way:** the sale is high-touch, but the large LP checks can pay for it, so the instant-PASS pattern "high-touch sale the price can't support" only partly applies. 50–100 LPs is a small number. Unit economics aren't the binding constraint. The channel is.

## The deciding reason

A fund wins LPs one trust-based, relationship-gated conversation at a time. It has no network effect and no embedded virality, and securities rules limit public marketing, so its only working first channel is a warm network of accredited investors who already trust the managers. FACTS.md shows no capital ever raised from outside investors, no property owned, and a co-manager whose identity and network are UNKNOWN. The pitch names no channel, which is weaker than the "post content and do outreach" instant-PASS. Distribution hasn't been designed, and the one channel that could work hasn't been shown to exist.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "A first-time $5–10MM real estate fund that Kenneth and a college-student friend would raise from accredited angels and institutions and deploy into properties in a market and asset type not yet chosen.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: no distribution channel named; fees UNKNOWN (PITCH.md:24); friend's track record UNKNOWN (PITCH.md:18)",
    "FACTS.md §5: 'Capital raised from outside investors in any venture: none on record.'",
    "FACTS.md §5: Auctus zero paying clients; 0 dials, sends or meetings 10-27..11-01; 130 Outlook drafts unsent",
    "FACTS.md §1/§2: Sample Gates Fund II $7.83M from 73 investors after 200+ meetings; on those ratios $5–10MM needs about 128–256+ meetings",
    "FACTS.md §2: $50k–$200k/yr fee revenue at an assumed 1–2% (rate UNSOURCED) vs $15k–$50k+ formation legal (UNSOURCED)",
    "FACTS.md §3: Applesway, 7,000 units in four years, then $229M default and asset-management failures",
    "FACTS.md §5: about 3.5 h/day available vs plans asking 5.5–7 h/day",
    "prototype: soft-circle card reads 'Soft-circled by others to date: $0'; track record, property type, fees and target market all PLACEHOLDER",
    "https://www.sec.gov/capitalraising/building-blocks/general-solicitation"
  ],
  "falsifier": "Evidence that the founders already hold the warm channel a fund needs: at least 40 named accredited individuals or institutions with a pre-existing relationship to Kenneth or the friend, of whom at least 3 give non-binding indications totaling $500k or more; or an established sponsor (university program, operating real estate firm, anchor LP) committing brand, deal flow or seed capital.",
  "kill_condition": "By 2026-11-25, the two founders can't list 40 accredited contacts with a pre-existing, substantive relationship to either of them, or the warm round yields under $250k in non-binding indications. Either one means the idea is dead.",
  "test": "14 days, 10-hour budget, warm network only (no public posting, no offering documents, feedback conversations only). Days 1–3: both founders list every accredited individual or institution they have a pre-existing relationship with. Days 4–14: feedback conversations with the strongest names. Measure hours spent and dollars indicated. Pass: at least 40 names listed and $500k or more in non-binding indications from at least 3 people, i.e. at least $50k indicated per hour. Kill: under 15 names or under $250k indicated.",
  "changed": false,
  "new_evidence": ""
}
```
