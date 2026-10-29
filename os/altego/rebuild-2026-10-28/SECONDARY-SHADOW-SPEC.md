# Secondary and shadow: Kenneth's definition, made computable

Status: **DRAFT, waiting on Kenneth's OK of the wheel below.** Nothing is built yet. It ships behind a switch on a branch off `179b1b1`, never on `179b1b1` itself (ultron cleared exactly that commit).

## Kenneth's decisions (2026-10-28, his words)
1. Birth date and the secondary: **(a), keep it.** The chart keeps its say in the secondary, and the copy says so.
2. The dead "secondary must not be the primary's own shadow" rule (`alt-ego-app.html:8202`): **define it.** "The secondary should be a complement to the primary and the shadow is almost the opposite of the primary and secondary combined."

## What the code does today (`179b1b1`)
- **Secondary** = the runner-up score (`ranked[1]`). The exclusion rule at :8206 compares an archetype id with a shadow id, so it never fires (R3: 0 of 1,680 users).
- **Shadow** (`selectShadow`, :7980): the shadow round decides when it's clear (>= 5 items, lead >= 0.25). Otherwise a blend of item scores and free-text markers decides. The fallback is the primary's own paired shadow (Sovereign -> Tyrant).
- Nothing in the engine or the docs says which archetypes complement or oppose each other. `docs §7.4` says only "secondary cannot equal primary's own shadow".

## The map: a wheel of the 12
"Complement" and "opposite" need positions. Deriving them from the chart's own sign rules (`SIGN_RULES`, :7485) **doesn't work**. Half the archetypes' sign hints are spread around the zodiac (Lover's focus is 0.10, Sage's 0.16, Hero's 0.25), and the result puts Sovereign opposite Warrior and Explorer opposite Jester. Script: `archwheel.py` in the JARVIS session scratchpad.

Draft instead, from Mark & Pearson's four-motive archetype wheel (*The Hero and the Outlaw*, 2001), which Alt. Ego's 12 map onto almost one-to-one. In it, Independence is opposite Belonging, and Mastery is opposite Stability:

| Angle | Archetype | Motive | Opposite (180 deg) | Complements (90 deg) |
|---|---|---|---|---|
| 0 | Innocent | Independence | Warrior | Hero, Caregiver |
| 30 | Sage | Independence | Jester | Rebel, Sovereign |
| 60 | Explorer | Independence | Lover | Magician, Creator |
| 90 | Hero | Mastery | Caregiver | Warrior, Innocent |
| 120 | Rebel | Mastery | Sovereign | Jester, Sage |
| 150 | Magician | Mastery | Creator | Lover, Explorer |
| 180 | Warrior | Belonging | Innocent | Caregiver, Hero |
| 210 | Jester | Belonging | Sage | Sovereign, Rebel |
| 240 | Lover | Belonging | Explorer | Creator, Magician |
| 270 | Caregiver | Stability | Hero | Innocent, Warrior |
| 300 | Sovereign | Stability | Rebel | Sage, Jester |
| 330 | Creator | Stability | Magician | Explorer, Lover |

**Judgment calls to check:**
- Alt. Ego has a **Warrior** where the source wheel has the Everyman. I put Warrior in that Belonging slot ("Carry the weight": endurance, solidarity).
- The order *within* each motive is mine. That choice sets the exact opposites:
  - Strong pairs: Sovereign/Rebel, Lover/Explorer, Caregiver/Hero.
  - Weaker pairs: Sage/Jester, Innocent/Warrior, Magician/Creator.
- Editing the wheel means changing one array; the mechanism doesn't change.

## Mechanism: soft, so the variety survives
A hard version would destroy the variety Kenneth said he liked: the secondary would be one of the 2 archetypes at 90 deg, and the shadow a fixed function of the pair. That gives at most 24 primary/secondary/shadow combos, or 132 if only the shadow rule is hard, against 487 today. So both rules are **tilts**: the person's answers still decide when they're clear.
- **Secondary** = the highest of `score_k + λ · sin²(θ_k − θ_primary)` over k ≠ primary. The bonus is 1 at 90 deg and 0 for the same motive and for the opposite. λ is in keyword-hit units (the unit early stop uses). A real second signal in the answers beats it.
- **Shadow:** take the target point opposite the primary+secondary blend, on the wheel. That is the score-weighted circular mean of θ_primary and θ_secondary, plus 180 deg. Each shadow sits at its own archetype's angle (Tyrant at Sovereign, 300 deg).
  - When the shadow round is clear, it still decides.
  - In the blend branch, add `μ · (1 + cos(θ_owner(s) − target)) / 2`.
  - The fallback becomes the shadow nearest the target, replacing the primary's own pairing.
  - "Almost the opposite": shadows near the target get the most help, and the exact opposite isn't forced.

## Interaction with decision 1(a)
The chart decides about half of secondaries today because the also-rans sit nearly tied. The complement bonus acts on those same near-ties, so it will take part of the chart's say. The sim measures the split (chart / complement / answers). The 1(a) copy line ("Your second archetype leans on your chart more than your answers") waits for that number, because it may stop being true.

## Gate before it can ship
R3's vm combos sim (no browser) on both banks, at λ in {0.5, 1, 2} and μ in {0.1, 0.25, 0.5}, against live `1b65457` and `179b1b1`:
- Variety: combos, top-10 share, entropy per slot. **Must not fall below live** (standing requirement).
- How often the secondary differs from the runner-up, and the shadow from today's pick. Who decides the secondary.
- Birth-date flip per slot.
- Planted-shadow recovery. Caution: if the sim plants each type's own paired shadow, the new rule loses by construction. Report it, and don't tune to it.
- Then the e2e intake and early-stop suites, then a re-gate by ultron (it changes scoring).

The sim can't say whether the wheel is *true*. Week-1 fit-check labels on the secondary and shadow ("Fits" vs "Sort of") can.
