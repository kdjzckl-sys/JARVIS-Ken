---
agent: board
date: 2026-10-07
decision: decisions/2026-10-07-hult-venture-equity-and-brotherhood-ip.md
mode: default (5 seats, 1 debate round, fresh eyes)
seats: chairman (Operator), kenny (Capital), berkshire (Bear, effort high), ultron (Adversary, effort high), maybach (Domain), ford (Fresh eyes, cold)
---

# Board deliberation: Hult retention venture, equity (D1) and Brotherhood IP (D2)

## Questions
- **D1:** the co-founder equity structure for Kenneth plus 1-3 enrolled student co-founders, with Hult's 10% FD warrant on top.
- **D2:** how the venture gets to use Alt. Ego's Brotherhood mechanics. Options: a field-limited license, an assignment, a clean-room build, or something else.

Facts pack: os/forge/hult-campus/README.md, PILOT.md; bugatti briefs 2026-10-07-hult-prize-altego-fit and 2026-10-07-hult-campus-retention-market; os/altego/entity/formation-questions.md; areas/alt-ego/raise/brief.md.

## Step 0, restate gate: PASSED
All five restatements matched on both questions.

## Step 1, round-1 positions (isolated)
- **Operator.** D1: proceed with conditions. Co-founder-led, Kenneth <50% (a majority makes him the operator and displaces the Alt. Ego raise before 11-02). Nothing formed before 12-15; form only after the 2026-27 Hult terms are confirmed. D2: defer any transfer and never assign. The December pilot can run on off-the-shelf tools.
- **Capital.** D1: a 3-person team at 50/30/20. Hult EV ≈ $56 (1/18,000 × $1M). Because the warrant is sized at the final payment, founders lose an extra 10%×d to any round raised inside the tranche window; a competent investor counts the warrant in the pre-money. D2: a license after formation and assignment, perpetual, irrevocable, royalty-free, with no grant-back. An assignment leaks 46-60% of the moved value.
- **Bear.** D1: no written promise until an entity exists. Then a 4-year vest, the cliff after the campus-round result, par repurchase, 83(b). The outcome lead earns status by filing the IRB. Kill dates: 11-02, 12-15, 2027-03-31. D2: defer. Form, assign, then a terminable license with improvements assigned back.
- **Adversary.** Surfaced **the Unlicense on the Alt. Ego repo** (initial commit ccc63db, private, 1 collaborator). D1: a CIIAA on day one; lists what can't be undone (vested shares, a filed 83(b), verbal promises). D2: a clean-room build from a spec, with fully separate Class A infrastructure. A fork carries the PRDs plus unsafe patterns: client-settable `altego.auth.disable`, browser-direct LLM calls, isolation by convention only at `server/routes/_db.js:14`. Brotherhood has no server routes. The history scan found no live secrets.
- **Domain.** D1: Kenneth holds personally; no Alt. Ego equity goes to venture co-founders; disclose the time cap to YC. Venture co-founders don't fix Alt. Ego's solo-founder risk. D2: a license after formation, with detailed protective terms (field, non-exclusive, no sublicense, change-of-control termination, no brand use, grant-back, no PII). The real cost is attention, plus a possible public null result on Brotherhood-style mechanics.

## Step 2, anonymized cross-read (seats ranked A-E)
- Most seats ranked the Adversary's position (D) first: it was the only D2 that survived the Unlicense. The Bear's dated kill conditions (C) were ranked first by Operator and Adversary.
- Capital ranked its own position last after the Unlicense evidence.

## Step 3, debate (1 round)
- **D2 moves.** Operator, Capital, Bear and Domain all moved to clean-room, each citing the Unlicense and the fork's unsafe patterns, which counts as new evidence. The Adversary refined its position, conceding Capital's point that "clean room isn't clean if Kenneth writes it" by requiring a non-Kenneth builder, and kept a terminable license as the fallback.
- **D1, Kenneth's stake.** Below 50% from Operator, Bear and Domain. Capital moved to ≤40% because under clean-room Kenneth contributes no IP. The Adversary was silent on the number.
- **Irrevocable vs. terminable.** Capital (irrevocable, protects co-founders and Hult's warrant) against Adversary and Bear (terminable; a consumer acquirer must not get the mechanics for good). Moot under clean-room; kept as protected dissent.
- **Dissent quota.** D1 was 5/5 proceed-with-conditions, so the Bear was assigned the "do not proceed" case: the ≈$56 EV, the four open YC gaps, weak evidence (+2pp best, null peer-mentoring RCT), the IRB timing, and the fact that co-founder hours are better spent on an Alt. Ego co-founder. The Bear's own final position stayed proceed-with-conditions, with no venture work before 11-02.

## Step 4, fresh eyes (ford, verdict only)
1. The Unlicense can be replaced unilaterally **now**, since the repo is private. "At formation" is too late, because a team member who sees an Unlicensed copy breaks the clean room. Adopted. The Chair adds that the 1 outside collaborator means a copy may already have been received.
2. A CIIAA, restricted stock and an 83(b) need an issuer. "CIIAA day one" plus "form nothing before 12-15" is impossible as written. Carried as Unresolved #2.
3. The kill condition contradicted "no equity promise" and used AND. Fixed: founder memo, OR logic.
4. A December pilot with outcome surveys is human-subjects research before approval. Fixed: usability only.
5. Hult T&C: at least 51% of equity with listed eligible members, and submissions must be "original work of the Participants". A clean-room builder from outside the team can't take equity. Adopted.
6. YC disclosure of the venture and its Brotherhood lineage. Adopted.

## Notes on how the board was run
- The restatement and the round-1 position were collected in the same dispatch to save a turn. The gate was evaluated before any analysis was used, and it passed.
- All seats ran on Claude. Diversity came from role, slice and isolation only (BOARD.md §3), and that matters here: four seats converged in round 2 on evidence one seat surfaced.
- No numbers were fabricated. Unmeasured: the venture's valuation, legal costs, the code's share of the value, whether the Unlicense is effective, and the SHU IRB turnaround.
