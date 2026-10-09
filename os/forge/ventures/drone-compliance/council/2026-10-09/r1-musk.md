# Elon Musk lens — round 1

**Restatement:** A self-serve AI tool for 20-200-person US drone and component makers. It takes a part-number BOM, maps each part against the Drone Dominance Program's phased supply-chain framework, Blue UAS status, Covered List / §889 / 1260H exposure and the FCC 65% domestic-content test, drafts the supplier evidence requests, and returns the program's BOM template plus an evidence binder.

## Through this lens

The lens draws on three sources, all paraphrased and none quoted. First, first-principles cost reasoning from his public interviews (e.g. TED 2013): price the raw inputs, then ask why the finished thing costs so much more. Second, the idiot index and the five-step "algorithm" as Walter Isaacson describes them in *Elon Musk* (2023): question every requirement and name its owner, delete, simplify, accelerate, and automate last. Third, the importance-over-odds test from his interviews.

**1. What does the incumbent cost, what's the floor, and what's the idiot index?**
Nobody publishes a price for the incumbent: Altana, Green UAS and the Blue assessors list no fee (FACTS §2). The prices that are known are zero or close to it:
- The DCMA BOM template is free (FACTS §1).
- Altana's suppliers verify their tier "without a separate subscription", and Altana says it certified 30+ Gauntlet I platforms in two weeks (FACTS §1, vendor claim).
- The Army UAS program office has contracted SpiderOak to do supply-chain, ownership and component-provenance assessments of participating vendors ([soldiersystems, 2026-03-17](https://soldiersystems.net/2026/03/17/spideroak-selected-by-the-program-office-for-us-army-unmanned-aircraft-systems-pmo-uas-to-support-drone-dominance-program/)).

The step the AI automates is reading datasheets and certificates. Its floor is compute, about dollars per BOM (my estimate, UNSOURCED). The step that actually costs money is getting a tier-3 magnet or cell maker to sign a provenance letter when the OEM has no contract with it. That step's floor is supplier cooperation, and software doesn't lower it. So the idiot index can't be computed, because the numerator is unknown. And the inputs I can price are already near zero.

**2. Which requirements are assumed rather than true, and who owns each one?**
No requirement has an owner:
- PITCH.md l.3 says the wedge came from the scout, not from Kenneth or a customer.
- Price, buyer staffing and "why Kenneth" are all UNKNOWN (PITCH.md l.7, l.13, l.15).
- The one requirement that creates urgency, forfeiture of payment for non-compliance, wasn't re-verified, because the RFS PDF couldn't be decoded (FACTS §4).
- The phase contents come from trade press, not the schedule itself (FACTS §7).

The algorithm's first step is to question any requirement without a named owner. Here that's every one of them.

**3. What can v1 delete? Is it optimizing something that shouldn't exist?**
Most of the roughly ten requirements in the pitch can go:
- The Blue lookup: the DCMA list is free.
- Covered / §889 / 1260H screening: Altana, Z2Data and SiliconExpert already sell it (FACTS §1).
- The FCC 65% track: a second market whose size is UNKNOWN.
- List-change monitoring: the algorithm automates last.
- The supplier-pays-once network: TradeLens died because "full global industry collaboration" was never achieved (FACTS §3), and Altana already gives supplier verification away.

What survives is a service done by hand: fill one DDP vendor's template and chase the tier-2-to-5 evidence before Phase 3 (~Feb 2027).

The prototype shows that even this optimizes the wrong thing. In its own (fictional) sample BOM, verified US content is 36% of a $1,077 build. If every evidence gap closes, it reaches only 58%, still under the 65% line. The panel says the two covered-country parts, 25% of cost, "decide it, not the paperwork." The deciding lever is swapping those parts, and the product doesn't do that. Its output is four email drafts, and three of them ask a tier-1 supplier to go ask someone else ("You have no direct contact there"). It labels itself "decision support, not certification."

**4. What are the unit economics at 100 customers and at 10,000?**
- **Buyers on record:** 49 qualifier entrants, 19 to Gauntlet II and 10 selected. There are also >30 Blue manufacturers and 60+ makers on a vendor list (FACTS §2). These overlap heavily, so call it about 30-60 OEMs.
- **At 100 customers:** that's already more than the sourced OEM count, so it needs component makers, and their count is UNKNOWN. At the scout's UNSOURCED $12-36k ACV, 100 customers is $1.2-3.6M ARR.
- **At 10,000 customers:** drones don't have that many buyers. The only route is EO 14415's wider tracing mandate, whose rule and covered population are UNKNOWN (FACTS §2). That market belongs to Altana (~$322M raised) and Govini (>$100M ARR).
- **Cost floor nobody has priced:** whether a part-number BOM counts as CUI is unresolved (FACTS §7). If it does, the vendor needs DFARS 7012 hosting. DoD's own estimate for a small entity's CMMC Level 2 assessment cycle is about $100-105k per three years, before the controls are built ([GT Law](https://www.gtlaw.com/en/insights/2025/10/recapping-cmmc-level-2-considerations-for-government-contractors); secondary summaries of 32 CFR 170, Federal Register not read). At 10 customers × $24k (UNSOURCED price), that's about 15% of revenue a year. That's before NIST 800-171 implementation, E&O for the reliance exposure (FACTS §7) and CAC. The repo's only measured CAC input is Auctus: 53 connects, 0 booked (FACTS §5).

This is an instant-PASS pattern: economics that only close at a scale with no sourced path to it.

**5. Is the outcome important enough to justify Kenneth's hours?**
Defense supply-chain integrity matters, but this slice is document assembly for a few dozen makers. The incumbent is a $1B company already built into AUVSI Green UAS and DDP Gauntlet I (FACTS §1), and the program has contracted its own assessor. Importance over odds justifies poor odds only when the outcome is large. Here the outcome is modest and the odds are poor. The ask is about 15-20 Kenneth-hours (FACTS §5), and the compass doesn't mention defense.

## The deciding reason

The AI in this pitch collapses the cheapest step in the cost stack: reading documents, which is already close to free through the DCMA template, Altana's free supplier verification and the program's contracted assessor. The expensive steps sit outside the product: tier-3-to-5 supplier cooperation, swapping covered-country parts, and the assessment itself. The prototype's own sample says the paperwork can't move the outcome. With no incumbent price there's no idiot index to collapse. With 30-60 sourced buyers and an unpriced CUI-hosting floor, the economics close only at a scale that has no path to it.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "A self-serve AI tool for 20-200-person US drone and component makers that maps a part-number BOM against the Drone Dominance Program's phased supply-chain framework, Blue UAS, Covered List/§889/1260H and the FCC 65% test, drafts supplier evidence requests, and returns the program's BOM template plus an evidence binder.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1: the DCMA BOM template / DDP submission package is free; Altana offers BOM upload into a shared catalog, Blue/§889/1260H screening, and supplier verification 'without a separate subscription', and says it certified 30+ Gauntlet I platforms in two weeks",
    "FACTS.md §2: no public price for Altana, Green UAS or the Blue assessors; the $12-36k ACV is UNSOURCED; sourced buyers are 49 qualifier entrants, 19 to Gauntlet II, 10 selected, >30 Blue manufacturers; component-maker and FCC-filer counts UNKNOWN",
    "FACTS.md §7: the ITAR/CUI status of a part-number BOM is unresolved and decides whether hosting must be ITAR- or DFARS-7012-grade; reliance/E&O exposure UNKNOWN",
    "FACTS.md §3: TradeLens shut because 'full global industry collaboration has not been achieved', which is the same requirement as the pitch's supplier-pays-once network",
    "PITCH.md l.3: the wedge came from the /scout pass, not from Kenneth; price, buyer staffing and 'why Kenneth' are UNKNOWN",
    "prototype: the US-content panel shows 36% verified of a $1,077 sample BOM and 58% if every evidence gap closes, still under the 65% line; it says the covered-country radio and ESC (25% of cost) 'decide it, not the paperwork'",
    "prototype: the result is 4 drafted emails, 3 of them asking a tier-1 supplier to get evidence from a tier-2/3 maker ('You have no direct contact there'); output labeled 'decision support, not certification'",
    "https://soldiersystems.net/2026/03/17/spideroak-selected-by-the-program-office-for-us-army-unmanned-aircraft-systems-pmo-uas-to-support-drone-dominance-program/ : the PMO UAS contracted SpiderOak for supply-chain, ownership and component-provenance assessments of participating vendors",
    "https://www.gtlaw.com/en/insights/2025/10/recapping-cmmc-level-2-considerations-for-government-contractors : DoD estimates a small entity's CMMC Level 2 triennial assessment cycle at about $100-105k before implementing controls (secondary summary; Federal Register not read)"
  ],
  "falsifier": "A measured idiot index: at least 3 small US drone or component makers paying >= $20k all-in (assessor/consultant/Altana fees plus internal hours) per DDP or Blue supply-chain submission, for a pack Kenneth can produce by hand in <= 20 hours; plus export counsel confirming a part-number BOM is not CUI, so there is no DFARS 7012 / CMMC hosting floor.",
  "kill_condition": "Dead if by 2026-10-23 fewer than 3 of the 10 discovery-call makers report >= $20k all-in per supply-chain submission, or if most say Altana or the program's own assessor already produces their evidence at little or no cost to them.",
  "test": "In the 10 discovery calls the pitch already asks for (by 2026-10-23), ask each maker for the dollar and hour cost of its last DDP or Blue supply-chain submission, and what Altana, an assessor or a consultant quoted. Then hand-build one Phase-3 evidence pack on one willing maker's non-controlled BOM subset and log Kenneth-hours and supplier response. Pass: >= 3 of 10 report >= $20k per submission AND the hand-built pack takes <= 20 Kenneth-hours, i.e. an idiot index >= 10 at an assumed $100/h.",
  "changed": false,
  "new_evidence": ""
}
```
