# Thiel lens — round 1

**Restatement:** A self-serve AI "evidence desk" for supply-chain leads at 20-200-person US drone and component makers: upload a part-number BOM, get each line mapped against DDP phase levels, Blue UAS, the FCC Covered List / 65% domestic-content test and §889/1260H, with drafted supplier requests for missing tier-2-to-5 proof and a submission-ready evidence binder.

Lens: *Zero to One* (Thiel with Masters, 2014), ch. 3-5 on monopoly sources and last-mover advantage, ch. 13 "Seeing Green" (the seven questions), and the 2014 WSJ essay "Competition Is for Losers." Paraphrased throughout; no quotes are attributed to the author.

## Through this lens

**1. What is the secret?** None that belongs to the pitch. The premise, that compliance failures sit at tiers 3-5 the maker can't see, is published trade-press consensus from the Gauntlet One findings (FACTS §1, S28), and the incumbent's product is already built on it (Altana's multi-tier "Product Passport", FACTS §1, S1). The wedge came from a scout pass, not from Kenneth (PITCH.md l.3), and "Why Kenneth" is UNKNOWN (l.15). Per ch. 13, anyone who read the same news would build the same thing. That is the "no secret" pattern.

**2. Smallest market it can dominate first, and who is in it?** The market is small and nameable, which is what ch. 5 asks for: 49 DDP qualifiers, 19 in Gauntlet II, 10 selected, and more than 30 Blue-cleared manufacturers (FACTS §2, S14, S16, S17). The trouble is that it already has an owner. Altana "certified 30+ platforms in two weeks" for Gauntlet I and runs the supply-chain layer of Green UAS, a recognized route to Blue (FACTS §1, S1, S5). The Army's PMO UAS contracted SpiderOak in March 2026 for supply-chain and component-provenance analysis of DDP vendors (https://spideroak.com/?p=5477). Kenneth would start with zero share of a market whose verifier seats are filled.

**3. Which monopoly source does it build, and how fast?** The pitch names one real mechanism: suppliers verified once and reused by every OEM (PITCH.md l.13). That's a network effect. Altana already runs it, with a BOM "uploaded once into a shared catalog" and supplier verification "without a separate subscription" (FACTS §1, S1). Charging suppliers to join is therefore up against a free incumbent that sits inside the certification channel. Proprietary tech: none. LLM extraction of datasheets is commodity, and its timing claim is UNSOURCED (FACTS §4). Scale and brand: none. The closest analogue, TradeLens, died because the shared-documentation network never reached the participation it needed (FACTS §3, S19), and that cold start is exactly what a new entrant faces here.

**4. 10x at something that matters, or 20% better at many things?** At best 20% better. The free substitutes are the DCMA template plus a recognized assessor (FACTS §1, S10, S26). The prototype's core move against the tier-3 problem is a drafted email asking the tier-1 vendor to obtain magnet or cell origin "on our behalf" (prototype, ChaseCard/draftBody). That's workflow, not breakthrough. The prototype's own US-content panel concludes that the covered-country radio and ESC (about 25% of the fictional $1,077 BOM; verified US is 36%, best case 58% against the 65% line) "decide it, not the paperwork." The binding constraint is sourcing, and this product doesn't solve it.

**5. Will the position hold in 2036? What erodes it?** No durable position shows. Demand is policy-driven and dated: a two-year ~$1B DDP buy, phase gates through Aug 2027, and FCC exemptions ending 2028-01-01 (FACTS §2, §4). It erodes if Altana moves down-market (it signed a component maker, Unusual Machines, on 2026-09-03, per S4), if assessors bundle evidence prep, if DCMA extends its free tooling, or if the rules change. Expanding into EO 14415 tracing puts it into Govini (>$100M ARR), Exiger and Interos (FACTS §1, S23, S37), a crowded category. The only remaining defence is "we'll move faster," which the lens treats as an instant PASS.

**Seven-question scorecard (ch. 13):**

| Question | Score | Basis |
|---|---|---|
| Engineering | Weak | Commodity extraction, no proprietary data. The prototype's hardest case is decided by a part swap, not evidence. |
| Timing | **Strong** | Real, dated triggers: FCC DA 25-1086 (Dec 2025), the DDP migration schedule (Apr 2026), the July 2026 FCC order and EO 14415 (FACTS §4). |
| Monopoly | Weak | The small market's share is held by Altana and SpiderOak. |
| People | Weak | No defense network, no clearance, wedge not his (PITCH.md l.15, FACTS §5). Another seat owns this question. |
| Distribution | Weak | The incumbent distributes through AUVSI/Green UAS. Kenneth's B2B outbound to date is 53 connects and 0 booked (FACTS §5). Another seat owns this question. |
| Durability | Weak | Rule-contingent, and the network effect is already the incumbent's. |
| Secret | Weak | Public consensus, already productized. |

One strong answer of seven. The lens wants five to carry an INVEST.

## The deciding reason

The one monopoly mechanism the pitch names, a supplier-verification network reused across OEMs, is the right one, and Altana already owns it. Altana offers it free to suppliers and has it wired into the Green UAS route to Blue, and the program's own provenance work went to SpiderOak. Timing is the only strong answer, and it was just as visible to a $1B-valued incumbent that moved in the same window (S4, 2026-09-03). With no secret held by Kenneth and the starting market's share already taken, this is a later entrant competing on price and UX in a category someone else will be the last mover in.

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "A self-serve AI evidence desk for supply-chain leads at 20-200-person US drone and component makers that maps a part-number BOM against DDP phase levels, Blue UAS, the FCC Covered List / 65% domestic-content test and §889/1260H, drafts supplier requests for missing tier-2-to-5 proof, and outputs a submission-ready evidence binder.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1: Altana screens 1260H/889/Blue from a BOM 'uploaded once into a shared catalog', suppliers verify 'without a separate subscription', runs the Green UAS supply-chain layer, and 'certif[ied] 30+ platforms in two weeks' for DDP Gauntlet I (S1, S5)",
    "FACTS.md §4: Altana signed Unusual Machines for Blue Framework documentation on 2026-09-03 (S4), so the incumbent moved in the same timing window",
    "https://spideroak.com/?p=5477: Army PMO UAS contracted SpiderOak (2026-03) for supply-chain and component-provenance analysis of multiple DDP vendors",
    "FACTS.md §1: the tier-3-5 premise is published Gauntlet One trade-press finding (S28), not a private insight",
    "PITCH.md l.3 and l.15: wedge came from the /scout pass, not Kenneth; 'Why Kenneth: UNKNOWN'",
    "FACTS.md §2: starting market is 10-49 DDP entrants and >30 Blue manufacturers; sourced-count bottom-up is $0.36-2.16M/yr on an UNSOURCED price",
    "FACTS.md §3: TradeLens shared-documentation network died for lack of industry participation (S19)",
    "prototype: the tier-3 chase is a drafted email asking tier 1 to obtain magnet/cell origin 'on our behalf'; the US-content panel concludes the covered-country radio and ESC 'decide it, not the paperwork' (verified 36%, best case 58% vs the 65% line)"
  ],
  "falsifier": "Primary evidence that a named segment, e.g. at least 5 of the 49 DDP qualifiers or 30+ Blue manufacturers, or the component suppliers beneath them, was priced out of, refused by or not reachable through Altana, Green UAS or their assessor and assembles tier-3 evidence by hand; plus a data asset Kenneth could own that Altana's trade-data network lacks, such as signed tier-3 attestations. Either would give a secret and an uncontested starting share.",
  "kill_condition": "By 2026-10-23: if fewer than 5 of 10 discovery calls with DDP or Blue-applicant makers report a tier-3 evidence gap that Altana, Green UAS or their assessor did not close for them, or if fewer than 1 component supplier says it would pay to be verified once for reuse, the idea is dead.",
  "test": "List the 49 DDP qualifiers and 30+ Blue-cleared manufacturers from public sources and book 10 calls with supply-chain leads or COOs. Pass needs at least 5 of 10 saying, in their own words, that (a) tier-3 magnet, cell or fab evidence cost them time or payment in Gauntlet II or the Phase 2 submission, (b) they are not served by Altana, Green UAS or their assessor, citing price, access or scope, and (c) they would pay at least $1k/month for a separate tool. Also needs at least 1 tier-2/3 supplier willing to pay for reusable verification. Anything under 5 of 10 confirms this PASS.",
  "changed": false,
  "new_evidence": ""
}
```
