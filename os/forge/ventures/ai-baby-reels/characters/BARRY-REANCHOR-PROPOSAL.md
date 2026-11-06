# Barry re-anchor proposal (Nap Time Network)

**Status:** PROPOSAL. Nothing has been generated, locked or changed. Barry's id stays `barry`. `characters/registry.json`, `contracts/characters.md` and `characters/barry/anchor.png` are untouched until Kenneth picks an option and files the decision.
**Written:** 2026-11-06. Free stack only (Workers AI FLUX.1-schnell stills, Remotion, free TTS). $0 spend.

## Why Barry has to change

LAUNCH.md rates Characters RED. The current look prompt is a tuft of slicked-back hair, a navy pinstripe suit jacket, a red power tie and bare feet. That stack (tuft plus dark suit plus tie plus executive-toddler premise) reads as a studio-franchise "boss baby", and an IP complaint on the lead character would take down the channel. The fix is to remove every borrowed signifier at once, not to tweak one:

- **Drop:** slicked tuft, dark suit jacket, pinstripe, necktie (any color), briefcase, bare feet.
- **Keep (these are the joke, not the IP):** the unimpressed half-lidded eyes, the gold wristwatch, the baby bottle held like a coffee mug, the tiny leather executive chair, the oversized phone, the deep gravelly boardroom voice and every catchphrase.
- **Always shod.** Booties or shoes in every frame.
- **Distinct from the cast.** Margot owns mustard, cream and tortoiseshell. Gus owns blue-white stripes and a bald head with one black curl. Lolo owns lavender and an auburn bob. Barry's palette must not overlap any of them.

Both options below keep the "finance-bro CEO" read through props and posture rather than a suit: rolled sleeves, suspenders or a vest, a watch, a bottle in hand.

All look prompts follow `contracts/characters.md` rules: no studio or franchise names, none of "realistic / photo / real baby / newborn", fully clothed, calm seated or standing pose, no glass or alcohol read. They are written for FLUX.1-schnell (positive phrasing only, no negative prompt support) and are meant to be prepended with the global style line verbatim.

---

## Option A: "Teal Cardigan" (cozy-tycoon, rounded and warm)

**Silhouette:** wide pear shape. Big round head, soft shoulders, short stocky limbs, body wider at the hips than the shoulders. The shawl-collar cardigan makes a rounded "V" at the chest that no other cast member has. No hair mass above the head line: the head outline is a clean dome, so a thumbnail reads "round dome plus teal".

**Hair:** two small wispy sandy-blond puffs above the ears, bare dome on top. (Gus has one black curl at the front; Barry has side puffs only.)

**Palette (hex guide for later grading):**
| Role | Color | Hex |
|---|---|---|
| Primary | deep teal | `#1F6F78` |
| Accent | burnt orange | `#C8622B` |
| Base | warm ivory | `#F3EBDD` |
| Shoes | chestnut brown | `#7A4A2B` |

**Wardrobe:** deep teal chunky shawl-collar knit cardigan, buttoned once, over an ivory collared romper with the sleeves rolled to the elbow; burnt-orange suspenders visible over the romper under the open cardigan; chestnut brown leather lace-up booties; oversized gold wristwatch.

**Face and pose anchors:** round rosy cheeks, half-lidded unimpressed eyes, a flat small mouth, one eyebrow slightly raised.

**Look prompt (verbatim candidate for `contracts/characters.md`):**
`a chubby toddler boy with a bare round head and two small wispy sandy-blond puffs of hair above his ears, round rosy cheeks, half-lidded unimpressed eyes, one raised eyebrow, wearing a deep teal chunky shawl-collar knit cardigan over an ivory collared romper with rolled sleeves, burnt orange suspenders, chestnut brown leather lace-up booties, an oversized gold wristwatch`

**Scene prompt tail for consistency (append in anchor sheet only):** `standing in a relaxed pose, full body visible including both booties, plain warm gray background`

**Best at:** warm, approachable boardroom scenes; reads well against Lolo's lavender (teal and lavender are neighbors, orange separates).
**Risk:** teal plus orange is a common animation palette; mitigate with the side-puff hair and the cardigan shape, which carry the identity.

---

## Option B: "Tweed Tycoon" (old-money-toddler, flat cap)

**Silhouette:** egg shape topped by a flat newsboy cap with a short brim. The cap is the thumbnail signal: a low, wide, angled ellipse on top of the head. Squared elbow patches and a vest give a boxy torso against an otherwise round body.

**Hair:** none shown. A few curly chestnut wisps escape at the temples and nape under the cap.

**Palette (hex guide):**
| Role | Color | Hex |
|---|---|---|
| Primary | oatmeal knit | `#D9C7A3` |
| Accent | forest green | `#2F5D3A` |
| Cap and shoes | chestnut tweed | `#6B4A32` |
| Base | cream shirt | `#F5EFE2` |

**Wardrobe:** chestnut brown tweed flat newsboy cap; oatmeal crew-neck sweater vest over a cream button collar shirt with sleeves rolled; forest green elbow-patch-style cuffs at the rolled sleeves; chestnut brown leather brogue-style booties with cream laces; oversized gold wristwatch. No tie, no bow tie, no jacket.

**Face and pose anchors:** round rosy cheeks, half-lidded unimpressed eyes, a faint smirk of someone who owns the building, one hand holding a baby bottle like a coffee mug.

**Look prompt (verbatim candidate for `contracts/characters.md`):**
`a chubby toddler boy wearing a chestnut brown tweed flat newsboy cap with curly chestnut wisps at his temples, round rosy cheeks, half-lidded unimpressed eyes, a small smug smirk, an oatmeal knit sweater vest over a cream collared shirt with rolled sleeves and forest green cuffs, chestnut brown leather brogue booties with cream laces, an oversized gold wristwatch`

**Scene prompt tail (anchor sheet only):** `standing in a relaxed pose, full body visible including both booties, plain warm gray background`

**Best at:** instantly distinct on a feed thumbnail; the cap works as a prop gag (he tips it for emphasis, never removes it).
**Risk:** the cap can occlude the eyes at low camera angles; keep close-ups at eye level. Reads slightly older than 12-18 months; add "toddler proportions" if FLUX ages him up.

---

## Comparison

| Axis | A: Teal Cardigan | B: Tweed Tycoon |
|---|---|---|
| Thumbnail signal | teal plus orange suspenders | flat cap silhouette |
| Distance from old look | high (no jacket, no tie, no tuft) | highest (hat changes the whole head outline) |
| Overlap with cast palette | none | none |
| Consistency risk in FLUX stills | low (no hat to drift) | medium (cap shape and tilt drift between seeds) |
| Reads "CEO" | via suspenders, watch, bottle | via vest, cap, watch, bottle |
| Prop-gag potential | low | high (cap tip) |

**Recommendation: A**, because stills generation is the only visual engine on the free stack and the cap in B is the likeliest element to drift between beats (LAUNCH.md already flags hair drifting between beats). Pick B if channel distinctiveness matters more than render consistency.

## After Kenneth picks (agent work, all $0, deferred until C: has room)

1. Generate 4-5 candidate stills of the chosen look via the Workers AI FLUX.1-schnell still CLI, one seed each, into `characters/barry/candidates/`. Pick one, save as `characters/barry/anchor.png`.
2. Update `anchor_sha256` and `locked_at` for `barry` in `characters/registry.json`. The id, voice (`Charon`, gemini-tts) and catchphrases do not change.
3. Replace Barry's look-prompt line in `contracts/characters.md` with the chosen prompt.
4. Edit the two `shot_prompt` strings that still name the old outfit: `scripts/abr-20261110-02.json` ("red tie slightly askew") and `scripts/abr-20261113-02.json` ("pinstripe suit jacket, tie flapping slightly").
5. Re-run `node build/creative/validate.mjs`, then re-review the first 20 reels' Barry beats.

Note for the dialog pass done alongside this proposal: `abr-20261114-02` beat 4 used to say "The footage shows a red tie"; it now says "a necktie". If Option A or B is chosen, replace it with a wardrobe-correct clue (A: "orange suspenders", B: "a flat cap") when step 4 is run.

---

## Draft decision note (for Kenneth to file himself; do not file from an agent)

Suggested path: `decisions/2026-11-06-barry-reanchor.md`

```markdown
# 2026-11-06: Barry Bottlesworth is re-styled to remove the studio-franchise read

**Status:** active
**Decided by:** Kenneth. Option chosen: <A Teal Cardigan | B Tweed Tycoon>.
**Scope:** the `ai-baby-reels` venture only (`os/forge/ventures/ai-baby-reels/`), character `barry`. Under `contracts/characters.md`, a look change needs a note and Kenneth's yes.
**Does not touch:** Barry's id (`barry`), voice (gemini-tts `Charon`), personality, catchphrases or series roles. Margot, Gus, Lolo are unchanged. The wholesome-only rules in STRATEGY.md and the 2026-11-04 authorization still bind.

## What changes
- Retire: slicked tuft, navy pinstripe suit jacket, red power tie, bare feet.
- New look prompt: <paste the chosen verbatim prompt from characters/BARRY-REANCHOR-PROPOSAL.md>.
- Always shod, no necktie in any variant, no briefcase.
- New anchor generated on the free stack (Workers AI FLUX.1-schnell), registry sha and `locked_at` updated, two shot_prompts edited.

## Why
- The old outfit plus tuft plus executive-toddler premise reads as a studio-franchise character (LAUNCH.md, Characters RED). An IP complaint against the lead character threatens the whole channel and costs more than any re-render.
- The jokes live in the voice, props and writing, not the suit, so nothing of value is lost.

## Cost
$0 (free generation stack). Costs a few hours of re-anchoring and a re-review of Barry beats in the 20 scripted reels. No reel has posted, so no live asset is replaced.

**Kill condition:** if the new anchor still reads as a known franchise character to Kenneth or to any outside reviewer shown it cold, or if three consecutive stills fail to hold the outfit across seeds, revert to proposing the other option.
**Kill check:** 2026-11-13
```
