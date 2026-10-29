# Secondary and shadow: Kenneth's definition, made computable

Status: **Decided 2026-10-29. Kenneth chose λ = 1, μ = 0.1, kept the draft wheel, wants it ON with the next push after its own gate, and picked the reveal line "Your second archetype comes from your answers, your chart, and how it pairs with your first."** (`SUMMARY.md`, "Decided by Kenneth, 2026-10-29"). The build history follows. It's on branch `feat/secondary-shadow-wheel-2026-10-28` @ `d7b402b`, off `179b1b1`, worktree `altego-wt/rebuild-wheel`, with the switch defaulting to **off**. With the switch off it matches `179b1b1` exactly. `179b1b1` itself is untouched (ultron cleared exactly that commit). Browser suites and an ultron re-gate come after Kenneth's two calls.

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

## Results (sim), 2026-10-29

**Answer first: variety holds at 5 of the 9 settings. The recommended setting is λ = 1, μ = 0.1.** Compared with `179b1b1`, it:
- more than doubles the share of complement secondaries (36 / 33% against 14.5 / 14.8%; random would be 18%);
- puts about half of shadows within 30° of the opposite point (48 / 49% against 11 / 10%);
- keeps planted-shadow recovery level (45.4 / 43.4% against 44.3 / 43.8%);
- keeps combinations above live on every measure (503 / 461 against live's 433 / 430).

The cost is that a different birth date now changes the shadow for 21.5 / 25.6% of people, against 7.5 / 11.1%. Figures are bank 1 / bank 2, users with a clear signal, unless marked.

**How it was measured**
- Build `d7b402b` adds a `SECONDARY_SHADOW` switch to `alt-ego-app.html` (+110 / −10), defaulting to `mode: 'off'`.
- **Parity, switch off vs `179b1b1`:** 0 mismatches in 80,640 fields, 1,680 users per bank, both banks. The command is `node os/altego/benchmark/r3wheel.mjs parity`.
- **Replay.** The tilt reorders only what comes after `ranked[0]`, and early stop's margin is computed before it. So the 9 settings are replayed offline from the engine's own captures (`runs-r3/combos-wheel-off-bank{1,2}.json`).
  - The replay first reproduces the switch-off engine: 0 mismatches in 67,200 fields.
  - A direct engine run at λ 1 / μ 0.1 on bank 1 (`runs-r3/combos-wheel-l1-m0.1-bank1.json`) matches the replay: 0 mismatches in 40,320 fields.
  - Commands: `node os/altego/benchmark/r3wheel.mjs replay` and `... spot l1-m0.1`. The full report is `runs-r3/wheel-replay-report.json`.
- **Users.** These are the same synthetic users as R3's combos run: 1,056 with a clear signal and 624 with no signal, per bank. Each carries a planted shadow drawn uniformly over the 12.
- **The μ grid is sized right.** In the blend branch the top shadow scores 0.8 (median) and leads the second by 0.19 (median), so μ from 0.1 to 0.5 ranges from settling ties to overriding real leads. No rescaled grid was needed.

### Variety: must not fall below live
| Setting | Combos, signal | Combos, no signal | Top-10 share, signal | Verdict |
|---|---|---|---|---|
| live `1b65457` | 433 / 430 | 189 / 180 | 19.9 / 19.3% | baseline |
| `179b1b1` (switch off) | 487 / 475 | 320 / 312 | 15.4 / 18.6% | |
| λ 0.5, μ 0.1 | 519 / 482 | 334 / 324 | 11.4 / 15.2% | pass |
| λ 0.5, μ 0.25 | 486 / 456 | 299 / 296 | 13.1 / 16.9% | pass |
| λ 0.5, μ 0.5 | 433 / 419 | 261 / 252 | 14.7 / 19.2% | **fails** (bank 2: combos, entropy) |
| **λ 1, μ 0.1** | **503 / 461** | **308 / 307** | **12.3 / 16.1%** | **pass** |
| λ 1, μ 0.25 | 467 / 438 | 279 / 279 | 14.7 / 18.0% | pass |
| λ 1, μ 0.5 | 417 / 394 | 234 / 235 | 16.6 / 21.2% | **fails** (combos; bank 2 also top-10, entropy) |
| λ 2, μ 0.1 | 447 / 439 | 281 / 264 | 13.4 / 16.8% | pass, the narrowest margin over live |
| λ 2, μ 0.25 | 415 / 421 | 250 / 238 | 16.4 / 18.8% | **fails** (combos) |
| λ 2, μ 0.5 | 378 / 372 | 210 / 201 | 19.0 / 21.9% | **fails** |

"Pass" means no worse than live on combos, top-10 share, entropy per slot (combo, primary, secondary, shadow) and the largest share per slot, for signal and no-signal users on both banks. μ is what costs variety: a strong shadow tilt makes the shadow a function of the pair.

### Does it do what Kenneth asked? (signal users)
| Setting | Secondary is a complement (90°) | Shadow within 30° of the opposite | Secondary ≠ plain runner-up | Planted shadow recovered |
|---|---|---|---|---|
| `179b1b1` | 14.5 / 14.8% | 11.3 / 9.7% | 0% (the old rule never fires) | 44.3 / 43.8% |
| λ 0.5, μ 0.1 | 25.2 / 24.0% | 47.9 / 49.1% | 19.6 / 18.6% | 44.7 / 43.0% |
| λ 0.5, μ 0.25 | 25.2 / 24.0% | 55.4 / 56.8% | 19.6 / 18.6% | 41.0 / 39.3% |
| **λ 1, μ 0.1** | **36.2 / 33.2%** | **47.5 / 48.8%** | **34.0 / 33.8%** | **45.4 / 43.4%** |
| λ 1, μ 0.25 | 36.2 / 33.2% | 55.8 / 56.7% | 34.0 / 33.8% | 41.1 / 39.3% |
| λ 2, μ 0.1 | 53.1 / 47.2% | 47.1 / 48.2% | 52.5 / 48.5% | 45.5 / 44.3% |

- **Baselines.** Random would put 18% of secondaries at 90° (2 of the 11 others) and 25% of shadows within 30° (3 of 12 positions). Today's secondary sits below random on complements.
- **Planted recovery.** Planted shadows are uniform and independent of type, so the new rule can't add recovery here. μ ≥ 0.25 loses 3-4 points of it, and μ 0.5 loses 9-11. At μ 0.1 it's level. That is a sanity bound, not a target.
- **Where the shadow comes from** at λ 1 / μ 0.1, bank 1: items 12.1%, blend 47.3%, fallback 40.6% (`179b1b1`: 12.1 / 44.1 / 43.8%). The fallback is now the shadow nearest the opposite point, no longer the primary's own pairing. So for ~40% of people the shadow follows from the pair, as Kenneth defined it.

### Who decides the secondary, and the birth date (signal users)
| Setting | Chart only | Complement only | Both | Neither (answers) | Birth-date flip: secondary | Birth-date flip: shadow |
|---|---|---|---|---|---|---|
| `179b1b1` | 31.2 / 30.3% | n/a | n/a | 68.8 / 69.7% | 50.2 / 52.2% | 7.5 / 11.1% |
| λ 0.5 | 21.5 / 21.6% | 8.0 / 7.8% | 11.6 / 10.8% | 58.9 / 59.8% | 52.0 / 53.8% (μ 0.1) | 20.6 / 24.4% (μ 0.1) |
| **λ 1** | **17.0 / 13.3%** | **18.0 / 18.5%** | **16.0 / 15.3%** | **49.0 / 52.9%** | **49.0 / 52.1%** (μ 0.1) | **21.5 / 25.6%** (μ 0.1) |
| λ 2 | 10.1 / 9.3% | 33.3 / 32.8% | 19.1 / 15.7% | 37.4 / 42.2% | 46.0 / 47.8% (μ 0.1) | 22.1 / 25.4% (μ 0.1) |

- **Definitions.** "Chart only" means the secondary changes when the chart term is removed but not at λ = 0. "Complement only" is the reverse. "Both" means either change moves it. "Neither" means the answers alone settle it.
- **The secondary's birth-date sensitivity barely moves (~50%).** The complement bonus is measured from the primary, and the chart still sets the near-ties it acts on.
- **The shadow's sensitivity triples.** The shadow now follows the secondary, and the secondary still moves with the birth date half the time. That is the main cost of the definition.
- **Decision 1(a)'s copy line is no longer true as drafted.** At λ 1 the chart alone decides 13-17% of secondaries, down from ~31%, and the answers settle about half. "Your second archetype leans on your chart more than your answers" would overstate the chart. A line that fits the sim: "Your second archetype comes from your answers, your chart, and how it pairs with your first." Kenneth's call.

### Sensitivity to the three "my call" pairs (λ 1, μ 0.25)
The alternative wheel swaps Sage↔Explorer within Independence (Sage opposite Lover, Explorer opposite Jester) and Magician↔Rebel within Mastery.
- **Variety still passes:** combos 481 / 440 signal, 273 / 275 no signal.
- **Many results move:**
  - the secondary changes for 20.9 / 20.1% of signal users;
  - the shadow changes for 38.5 / 39.2%;
  - either one changes for 49.2 / 49.6%.

**The pairs matter.** They don't decide whether there's variety. They decide which result about half of people see. Kenneth's OK on the wheel is a real product decision, not a formality.

### Two copy notes for the build (not blockers)
1. `rationaleLines` with the switch **off** (that is, `179b1b1` today) says the secondary "avoided pairing with primary's own shadow". That rule has never fired, so the sentence is false today. The switch-on text replaces it. If the switch stays off, the off text needs its own fix.
2. With the switch on, the blend branch's shadow text ("from your pressure choices plus your own words. A close call.") doesn't mention the lean toward the opposite. The fallback has its own honest line ("the shadow across from your primary and secondary taken together").

### What this can't show
Synthetic users carry no real secondary or shadow signal, so the sim measures mechanics and variety, not truth. Whether the wheel is right shows up in the week-1 fit-check labels on the secondary and shadow ("Fits" vs "Sort of"), split by switch on/off if both ever run.

### Next, after Kenneth's two calls
1. Set the chosen λ/μ and the approved wheel in one commit on the branch, switch still off by default. Or turn it on, if Kenneth wants it live with the next push.
2. Run the e2e intake and early-stop browser suites with the switch on.
3. Ultron re-gate (it changes scoring).
4. Fix copy note 1 in either case.
