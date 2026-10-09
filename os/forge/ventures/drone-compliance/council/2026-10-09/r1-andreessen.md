# Andreessen lens, round 1

**Restatement:** A self-serve AI tool for 20-200-person US drone and component makers. The maker uploads a part-number BOM. The tool maps each part against the Drone Dominance Program (DDP) phase rules, Blue UAS status, Covered List / §889 / 1260H exposure and the FCC 65% US-content test, drafts supplier requests for missing evidence, and outputs the program BOM template plus an evidence binder.

## Through this lens

This seat's function is market, read through "The Only Thing That Matters" (pmarchive, 2007). Of team, product and market, market decides. A big market of hungry customers pulls a product out of a startup, and a small or captured market defeats even a good product. "Why Software Is Eating the World" (WSJ, 2011) supplies question 5.

**1. How many real customers, and what do they spend today?**
The sourced buyer count is small and mostly countable by hand:
- 49 DDP qualifiers, 19 in Gauntlet II and 10 selected (FACTS §2, S16/S17).
- More than 30 manufacturers on the Blue Cleared List (FACTS §2, S14).
- 81 vetted companies in the Blue list's handoff to DCMA (Inside Unmanned Systems, 2025-12-05, checked this run).
- Component-maker and FCC-filer counts are UNKNOWN (FACTS §2).

Spend per buyer is not sourced anywhere. No public price exists for Altana, Green UAS or the assessors (FACTS §2, S1/S18), and my own search found no assessor or Green UAS fee. The only ACVs ($12-36k/yr, $1-3k/mo) are marked UNSOURCED. On sourced counts the bottom-up comes to **$0.36-2.16M/yr** (FACTS §2). Stretching the count to all 81 Blue-vetted companies at the top unsourced price still gives about $2.9M/yr.

**2. Growing, flat or shrinking?**
The near-term market is growing, and it is driven entirely by policy:
- DDP is roughly $1B for 200,000+ drones by 2027. Trade press also uses $1.1bn (sUAS News, 2026-04), which settles the FACTS discrepancy in the pitch's favour.
- Phases 3 and 4 tighten in Feb and Aug 2027 (FACTS §4, S6).
- FCC exemptions end 2028-01-01 (FACTS §4, S7).

But this demand is boxed into one two-year procurement program and a short list of gate dates. The version large enough to matter needs rules that aren't law yet: EO 14415's implementing regulation was not found, and the FY27 $74B is "requested, not enacted" (FACTS §2, S23/S35).

**3. Would the market pull it, or must it be pushed?**
The problem has real pull. The RFS says non-compliance "may result in ... forfeiture of payment" (PITCH.md; quote not re-verified, FACTS §4), and one public company, Unusual Machines, signed for exactly this work on 2026-09-03 (FACTS §1, S4).

That pull is already landing on Altana, which sits on the certification path:
- It runs the supply-chain layer of AUVSI Green UAS, a recognized route to Blue (S1/S5/S18).
- It says it certified 30+ DDP Gauntlet I platforms in two weeks (S1). This is vendor-stated; my search found no independent record of Altana as the program's verifier.
- It lets suppliers verify themselves "without a separate subscription" (S1). That undercuts the pitch's third revenue line, suppliers paying once.

In a market of a few dozen buyers, a channel-embedded incumbent leaves a newcomer pushing deal by deal.

**4. What would PMF look like here?**
Roughly a fifth of the identifiable field paying before a gate: about 10 of the ~50 DDP/Blue OEMs paying for a binder ahead of the Phase 3 gate (~Feb 2027), with makers asking for it before being pitched. Even full PMF on that count caps out near the $0.4-2.9M range above. On sourced numbers, the ceiling is a small services-style business, not a venture.

**5. Is software eating a non-software industry here, and is this the software?**
Yes, compliance evidence is spreadsheets, emails and consultants today (FACTS §1, "what makers do today"). But the software already doing the eating is Altana: $1B valuation, ~$322M raised (S2/S3), with AUVSI as its channel (S5).

The prototype makes a second point against the market. On its own sample BOM, the US-content panel says that even if every unverified part proves US, the build reaches 58%, under the 65% line. The covered-country radio and ESC (25% of cost) "decide it, not the paperwork." The money in this problem flows to re-sourcing parts. The product sits on the documentation step beside it, and its purchase is episodic: a binder per phase gate (prototype: "Download BOM template", per-submission binder).

## The deciding reason

The buyer count is sourced, and it is a few dozen to ~80 firms. The spend per buyer is not sourced at all. So the market fails this lens's first test: the counts are real but the dollars are assumed, and even the assumed dollars give $0.4-2.9M/yr. The pull is real (forfeiture of payment, a public company signing), but it already flows to an incumbent embedded in the certification channel. The version of this market big enough to pull a product out of a startup (EO 14415 covering every defense subcontractor) depends on a regulation not yet written. On present evidence a founder would be pushing this, not being pulled.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "A self-serve AI tool for 20-200-person US drone and component makers that maps a part-number BOM against DDP phase rules, Blue UAS, Covered List/§889/1260H and the FCC 65% US-content test, drafts supplier evidence requests, and outputs the program BOM template plus an evidence binder.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "FACTS.md §2: buyer counts are 49 qualifiers / 19 Gauntlet II / 10 selected; >30 Blue Cleared manufacturers; component-maker and FCC-filer counts UNKNOWN",
    "FACTS.md §2: no public price for Altana, Green UAS or assessors; scout ACV $12-36k/yr and $1-3k/mo both UNSOURCED; bottom-up on sourced counts = $0.36-2.16M/yr",
    "FACTS.md §1: Altana ($1B valuation, ~$322M raised) runs AUVSI Green UAS supply-chain layer, states it certified 30+ DDP Gauntlet I platforms, offers free supplier verification, signed Unusual Machines 2026-09-03",
    "FACTS.md §2: EO 14415 implementing regulation not found; FY27 $74B requested, not enacted",
    "https://insideunmannedsystems.com/blue-uas-moves-out-of-diu-to-dcma/ : Blue handoff covers 81 vetted companies (2025-12-05)",
    "https://www.suasnews.com/2026/04/department-of-war-launches-phase-two-of-1-1bn-drone-dominance-programme/ : DDP described as $1.1bn",
    "prototype: US-content panel on the sample BOM reaches 58% even if every unverified part proves US; the covered radio and ESC (25% of cost) 'decide it, not the paperwork'"
  ],
  "falsifier": "A sourced current spend of at least $20k/yr per buyer on this problem (assessor fees, consultant invoices, Altana contracts or priced staff hours) across a buyer pool of at least 150 US drone and component makers, with evidence that small makers cannot buy Altana. Or a published EO 14415 implementing rule with a 2027 compliance date covering defense subcontractors broadly.",
  "kill_condition": "By 2026-11-30, ahead of the ~Feb 2027 Phase 3 gate: if fewer than 3 of 20 DDP/Blue makers can name a current cash spend on supply-chain evidence and accept a priced pilot, the market is too small or already captured, and the idea is dead.",
  "test": "In 14 days, put a priced pilot offer in front of 20 named makers drawn from the 19 Gauntlet II companies and the Blue Cleared List manufacturers: a Phase 3 evidence binder for one BOM at $2,500 per submission or $1,500/month. Pass: at least 3 of 20 agree to a paid pilot or a priced LOI, and at least 5 of 20 state what they spend on this today. Kill: 0-1 of 20.",
  "changed": false,
  "new_evidence": ""
}
```
