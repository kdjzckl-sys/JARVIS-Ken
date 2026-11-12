# Bezos lens — round 1

**Restatement:** A $5–10MM pooled real estate fund that Kenneth and a college-student friend would raise from accredited angels and institutions and deploy into properties in a market and asset type not yet chosen.

## Through this lens

**1. The press release: does it describe a benefit the customer feels?** No. Under the PR/FAQ discipline in *Working Backwards* (Bryar and Carr, 2021), you write the launch release in the customer's words before building anything. Here the customer is an accredited LP, and every line that would carry an LP's benefit is blank: the problem is UNKNOWN (PITCH.md:6), the market, property type and strategy are UNKNOWN (PITCH.md:12), and fees are UNKNOWN (PITCH.md:24). The only concrete differentiator in the release is "Run by two college students" (prototype, screen 1). That's a feature the founder is proud of, and an LP reads it as risk. The FAQ answers itself: the prototype's result screen, "What you'd need before a real commitment", shows PLACEHOLDER on all four items (fees and carry, property type and market, managers' closed deals, offering documents). There's no customer to quote. The page's own counter reads "Soft-circled by others to date: $0".

The one place a student-fund release did get passed around is Sample Gates (FACTS.md §1), and the benefit there is a different product. Its investors are largely IU alumni who invested to support the educational program. An investment committee of the largest investors approves each deal, faculty oversee it, and most of its holdings are LP interests in experienced sponsors' syndications ([WealthManagement.com](https://www.wealthmanagement.com/investment-strategies/how-indiana-university-students-are-deploying-their-own-private-equity-real)). This pitch removes the university wrapper, the experienced committee and the sponsor co-investment, and keeps only the students.

**2. Which need won't change in 10 years?** Accredited investors will still want real-asset yield and diversification, along with what they always want from a manager: trust, a specific thesis, and protection on the downside. The demand is real. FACTS.md §2 counts about 24.3M qualifying households and about $33B a year of real estate Reg D flow. But the pitch offers none of the three things that won't change. It has no track record (FACTS.md §5: "No property owned, bought or syndicated"), no thesis ("wherever there is any emerging market", PITCH.md:12), and no stated downside protection.

**3. Customer-obsessed or competitor-obsessed?** Neither. The pitch is about the founder. The stated edge is "because we are college students" (PITCH.md:18), and the pitch names the vehicle and the type of investor without saying one thing that investor wants. That fits this seat's instant-PASS pattern exactly: "the release only makes sense to the founder."

**4. The flywheel.** Fund management does have a real one: realized returns build LP trust, which brings a larger next fund and better deal flow, which produce more realized returns. It can't start without its first turn, a realized deal, and the inputs for that are at zero. There's no property, no syndication, and no outside capital raised in any venture (FACTS.md §5). Each turn is also slow. Sample Gates Fund I launched in January 2023 and was only fully deployed by October 2025 (FACTS.md §1). Until there's a track record, every LP costs the same to win, about 2.7 meetings each on the Sample Gates ratio (FACTS.md §2). That's the instant-PASS pattern "every customer costs the same to get and serve forever."

**5. Two-way or one-way door?** Per the 2015 shareholder letter's Type 1 / Type 2 split, talking to investors about the concept is a two-way door. Even that carries securities-law questions the clerk couldn't settle (FACTS.md §7: no counsel, and the 506(b) vs 506(c) choice is unknown). The fund itself is a Type 1 door. Taking other people's money creates fiduciary duty for a multi-year life (Sample Gates Fund II runs five years, FACTS.md §1), and the failure mode documented in FACTS.md §3 (Applesway, Tides) is investors losing money. A one-way door raises the bar, and this pitch clears no part of it.

## The deciding reason

I can't write a press release a customer would forward. The customer is an accredited LP, and every benefit line an LP would read is a placeholder. The only concrete differentiator, "run by two college students", lowers what an LP would pay unless a university program wraps it, and in that case the LP is partly funding education rather than buying returns. Fund management has a durable need and a real flywheel, but the flywheel's first turn is a realized deal, Kenneth has none, and the vehicle is a multi-year one-way door with other people's money.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "A $5-10MM pooled real estate fund that Kenneth and a college-student friend would raise from accredited angels and institutions and deploy into properties in a market and asset type not yet chosen.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md:6: Problem UNKNOWN. PITCH.md:12: property type, strategy and target market UNKNOWN. PITCH.md:24: fee and profit-share structure UNKNOWN",
    "PITCH.md:18: the stated edge is 'because we are college students'; both founders' closed deals and prior raises UNKNOWN",
    "prototype: the result screen 'What you'd need before a real commitment' shows PLACEHOLDER on all four items (fees and carry, property type and market, managers' closed deals, offering documents); 'Soft-circled by others to date: $0'",
    "FACTS.md section 5: no property owned, bought or syndicated; capital raised from outside investors in any venture: none on record",
    "FACTS.md section 1: about 2,590 real estate Reg D offerings a year and Fundrise at about $3B AUM already serve the durable need for accredited RE exposure",
    "FACTS.md section 2: Sample Gates ratio of about 2.7 meetings per LP; $5-10MM implies about 128-256+ meetings with no track record to lower the cost per LP",
    "https://www.wealthmanagement.com/investment-strategies/how-indiana-university-students-are-deploying-their-own-private-equity-real : Sample Gates alumni invested to support the educational initiative, an investment committee of the largest investors approves deals, and most holdings are LP interests in established sponsors' syndications. That is a university-wrapped product, not two independent students",
    "FACTS.md section 3: Applesway and Tides show the one-way-door failure mode is LP capital lost"
  ],
  "falsifier": "A one-page PR/FAQ that names a specific market, property type and fee terms, plus a customer benefit an LP couldn't get from an existing sponsor or Fundrise, and that, put to accredited investors with no family tie, gets at least 4 of 10 to say unprompted they'd commit and name the allocation they'd move. Separately, a named experienced sponsor or operator agreeing to co-GP or sit on an investment committee would change the product from 'two students' to 'sponsor plus students' and would reopen this vote.",
  "kill_condition": "Dead if, by 2026-11-25, there's no one-page PR/FAQ naming the target market, property type, fee and carry terms and the LP's benefit in the LP's own words, or if, by 2026-12-15, fewer than 4 of 10 accredited, non-family readers say they'd commit.",
  "test": "Days 1-2: write the one-page PR/FAQ (headline, first paragraph in an LP's words, plus 5 FAQs: market, property type, fees and carry, managers' track record, downside). Day 3: list accredited investors Kenneth already has a real relationship with. Fewer than 10 names fails on the spot. Days 4-14: after checking with counsel, frame it as feedback on a concept, not an offer, and put it in front of those 10. Pass: at least 4 say, unprompted, that they'd invest and name what they'd move the money from (a sponsor, Fundrise, REITs, cash). Under 4 means kill.",
  "changed": false,
  "new_evidence": ""
}
```
