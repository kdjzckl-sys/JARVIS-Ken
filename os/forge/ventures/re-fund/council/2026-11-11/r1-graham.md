# Paul Graham lens — round 1

**Restatement:** A $5–10MM real estate fund that Kenneth and one college-student friend would raise from accredited angels and institutions and use to buy properties in "untapped" or fast-growing markets. The property type, market, strategy and terms are not yet chosen.

## Through this lens

**1. Organic or sitcom?** "How to Get Startup Ideas" (2012) says the good ideas are noticed: the founder sees something missing in his own life or work. They aren't reached by sitting down to think of a business. PITCH.md:6 lists the problem as UNKNOWN. The pitch names a vehicle and an investor class, but no pain anyone has. Kenneth's real estate exposure is selling AI to realtors (FACTS §5, memory.md:24, os/auctus/MEMORY.md:74) and building RE-tech that has had no clients (FACTS §5, registry.json:56-68, 178-189). None of that is investing, and none of it is watching an investor fail to find what this fund would offer. That is the made-up shape the essay warns about: an idea everyone finds plausible and no named person finds urgent.

**2. Who exactly is the user, and how urgently do they want it?** "Accredited angels or institutions" (PITCH.md:9) covers roughly 24.3M U.S. households plus every LP (FACTS §2). That is the "everyone needs this" pattern. The essay's good shape is a few people who want something badly, and FACTS §7 finds no LP relationship and no soft commitment of any kind. Institutions are the least likely early adopters. The average first-time RE fund was $136mn in 2024, and in the 2015 survey only 9% of LPs under $1bn planned emerging-manager allocations (FACTS §1, §2). For a fund, "tolerating a broken v1" means wiring capital to managers with no record, no asset type and no terms. Bugs cost a software user some patience. Here the cost is the user's principal, so the bar for pull is much higher.

**3. What do they use today, and why switch?** Today the accredited investor already has Fundrise (about $3B AUM, roughly 1%/yr all-in), CrowdStreet (a claimed $4.5B deployed across 337 sponsors), about 2,590 real estate Reg D offerings a year, direct ownership, or a sponsor they already know (FACTS §1). The pitch doesn't say what is wrong with any of these. Its one stated edge, "because we are college students" (PITCH.md:18), gives an LP a reason to discount the fund, not to switch to it. The only case where student status helped is Sample Gates. There the student label came with a Kelley affiliation, a faculty advisor, an investment committee of experienced executives, and a co-invest structure, and it still took 200+ meetings to land 73 LPs (FACTS §1). Those LPs were backing an institution and a mentorship story. This pitch has neither. Whether Seton Hall has a comparable vehicle is unknown (FACTS §7).

**4. Is there a schlep that scares others off?** The work is real: fund formation, a Reg D exemption choice, offering documents, and roughly 128–256+ LP meetings (FACTS §2, §7). But "Schlep Blindness" (2012) gives credit for a schlep only when it guards an unmet need that others avoid. About 2,590 issuers a year pay this cost (FACTS §1), so it is a crowded entry fee, not a moat in front of an open problem. Neutral to negative.

**5. Can Kenneth get the first 10 users by hand in two weeks?** "Do Things That Don't Scale" (2013) would start with people he knows personally. The record has none to start with. No outside capital has been raised in any venture, no property has been owned or syndicated, and no LP relationship exists. The co-manager is UNKNOWN (FACTS §5, §7). His live contacts in the repo are S&T recruiting conversations and realtors from Auctus cold calls (FACTS §5), and none of them is recorded as accredited or as a prospective LP. Whether either founder is accredited, and what students may legally say to prospective LPs, are both unknown (FACTS §7). That last point limits how you can hand-deliver anything here. **Route to the first 10: none named.**

**6. What weekly growth metric would show it's working?** The only candidate is soft-circled dollars per week from named accredited individuals, and today that number is $0 (the prototype's result screen). "Startup = Growth" (2012) defines a startup as a company built to grow fast. A $5–10MM fund grows in lumpy closes, and its fee income is capped by AUM. FACTS §2 computes $50k–$200k/yr if a 1–2% fee applied, but that rate is not a pitch term. So the 5–7%-a-week compass doesn't apply. This is a fund-manager business, not a startup in the essay's sense.

**The prototype, read as the user would see it.** The core moment is an LP soft-circling money. On the screen they'd read before doing so, every field an LP checks is an amber placeholder: track record, property type, fees and carry, target market. The result screen then lists four missing items, including "Offering documents: none exist." The header says "Raising now" while the result says "no raise has started." The prototype doesn't show a rough v1 that a user would put up with. It shows that there's no product yet for anyone to want.

**Kenneth, directly:** would you be the user this week? No. You'd be the manager, and whether you're even accredited is unknown. Who are the ten people you'd hand it to first? None are named in the pitch or the repo.

## The deciding reason

There is no user who wants this. The pitch names an investor class instead of a person, and it lists the problem as UNKNOWN. FACTS finds no LP relationship, no soft commitment and no outside capital ever raised. The only stated edge, being college students, makes the product worse for the person who would fund it. The idea came from thinking of a business, not from noticing a missing thing (per "How to Get Startup Ideas"), and two instant-PASS patterns apply: "everyone needs this" and "can't name the first 10."

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "A $5-10MM real estate fund that Kenneth and one college-student friend would raise from accredited angels and institutions and use to buy properties in untapped or fast-growing markets; property type, market, strategy and terms not yet chosen.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md:6: 'Problem: UNKNOWN. The pitch names the product and the investor, not a pain the investor has today.'",
    "PITCH.md:9: user is 'accredited angels or institutions', an investor class, not a named person or a narrow group",
    "PITCH.md:18: the only stated edge is 'because we are college students'",
    "FACTS.md §5: 'Capital raised from outside investors in any venture: none on record' and 'No property owned, bought or syndicated'",
    "FACTS.md §7: no LP relationship or soft commitment found; whether either founder is accredited is unknown; the friend is unknown",
    "FACTS.md §1: substitutes already serve this buyer: Fundrise ~$3B AUM, CrowdStreet $4.5B claimed deployed, ~2,590 RE Reg D offerings/yr",
    "FACTS.md §1: Sample Gates, the one student precedent, needed a university affiliation, faculty advisor, experienced investment committee and 200+ meetings for 73 LPs",
    "FACTS.md §2: first-time RE fund average $136mn (Preqin 2024); 9% of sub-$1bn LPs planned emerging-manager allocations (2015)",
    "prototype: track record, property type, fees/carry and target market are all PLACEHOLDER; the result screen shows 'Soft-circled by others to date: $0' and 'Offering documents: none exist'"
  ],
  "falsifier": "Kenneth produces a written list of 10 named accredited individuals he has a pre-existing personal relationship with, and in discovery conversations at least 3 of them independently describe a private-RE need their current options (Fundrise, sponsors they know, direct ownership) don't meet and ask to see materials when they exist. Alternatively: evidence that the idea came from a specific investor who already asked Kenneth or the friend to find them deals of a defined type.",
  "kill_condition": "By 2026-11-25, Kenneth cannot write down 10 named accredited individuals he personally knows, or cannot name the property type and the specific target market. Either one means there is no user and no product to want, and the idea is dead.",
  "test": "14 days, ending 2026-11-25. Day 1-3: write the names of 10 accredited individuals Kenneth or the friend already knows personally (no general solicitation, no institutions). Get a securities-counsel check on what may be said before any conversation, and if counsel isn't available, don't hold the conversations. Day 4-14: hold 10 discovery conversations about what they invest in now in private real estate and what's missing, with no offer, no terms and no dollar ask. Pass: at least 3 of 10 describe an unmet need unprompted and ask to see a deck once one exists. Fail: fewer than 10 names by day 3, or fewer than 3 of 10 showing pull.",
  "changed": false,
  "new_evidence": ""
}
```
