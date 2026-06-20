---
agent: pagani
parent: midas
query: "Productionize Midas's 06-20 execution pack into a build-ready production package — EDL/shot-by-shot for 'The Other One' reel + C1 'The reveal' gen shots (exact Pollinations URLs + Colab-LTX prompts + assembly), build-ready Canva card specs, and the creator asset-kit visual spec (3 plug-in B-roll clips + end-card template + aspect/export specs). Free stack only, faceless owned lane, never automate publishing."
date: 2026-06-20
mode: production-package
platforms: [instagram, tiktok, youtube_shorts]
source_concept: midas/2026-06-20-8week-launch-engine-execution + midas/2026-06-20-altego-faceless-archetype-reel
top_artifact: "One build-ready production package: a shot-by-shot EDL for 'The Other One' (6 gen shots) + C1 'The reveal' (5 gen shots), each with a copy-paste Pollinations URL (URL-encoded prompt, seed-family note), the exact Colab-LTX animate prompt, clip duration and the CapCut/Canva finish step; 11 build-ready Canva card specs (reel 5/7/8 + C1/C2/C3/C5 cards) with layout/type/motion; the CREATOR ASSET KIT visual spec (3 plug-in B-roll clips reusing C1/Other-One plates, an end-card lockup template, 9:16+1:1+16:9 export specs); and the explicit Canva-path-vs-manual-Colab-LTX split per shot."
---

# Alt. Ego — Production Package: "The Other One" reel + C1 "The reveal" + Creator Asset Kit

[production-package mode]

## TL;DR
This is the build leg. Midas shipped the cuts; I turn them into something Kenneth can sit down and build tonight. For every generated shot in "The Other One" reel (6 shots) and C1 "The reveal" (5 shots), there's a **copy-paste Pollinations URL** (prompt already URL-encoded, params locked to `width=1080&height=1920&nologo=true&model=flux&enhance=true`, with a seed-family note so the recurring figure stays consistent), the **exact Colab-LTX animate prompt**, the **clip duration**, and the **assembly/finish step** (which CapCut cut, which beat to sync to, which Canva text to burn). Then 11 **build-ready Canva card specs** with exact layout, type, and motion. Then the **creator asset kit visual spec** — 3 plug-in B-roll clips (generated once, reusing the same plates so there's no duplicate work), an end-card/logo-lockup Canva template, and 9:16 / 1:1 / 16:9 export specs. Every animate step is flagged **MANUAL Colab-LTX** — no GPU on this box, no auto-export claimed. FREE stack only: Pollinations/Cloudflare FLUX-schnell stills, LTX-Video animate. Faceless on owned. Nothing here publishes itself — Kenneth exports and posts by hand.

## Production source
- Primary: `midas/2026-06-20-8week-launch-engine-execution` (the 5-platform pack — C1 hero shot list, C2/C3/C5 cards, the creator asset kit Part 2).
- Reel: `midas/2026-06-20-altego-faceless-archetype-reel` ("The Other One" — already has per-shot Pollinations + LTX prompts; I'm productionizing them into copy-paste URLs + an assembly EDL, not re-prompting from scratch).
- Stack: `areas/alt-ego/marketing-stack.md` — Pollinations/Cloudflare FLUX-schnell stills, Colab-LTX manual animate, NO Higgsfield, commercial-safe licenses only, faceless owned, never automate publishing.
- Strategy spine (wedge): bugatti 06-20 carried through Ferrari/Midas — **identity made SOCIAL + PROVABLE** (Build/Higher-Self + Prove/Brotherhood), 18+ self-development NOT companion. The reveal is the hook; plan + proof is the differentiator.

---

## PART 0 — How to use this package (the operator loop)

The whole package runs on one repeatable per-shot loop. Do it once, you can do all 11 gen shots.

1. **Still (agent-free, you click it):** open the shot's Pollinations URL in a browser. It returns a 1080×1920 PNG. Generate **3–5 candidates** by changing only the `&seed=` value; pick the cleanest faceless one (FLUX will occasionally resolve a face — reject those). Save it as the start frame. *Backup if Pollinations quality is weak: Cloudflare Workers AI FLUX-schnell (free token, same commercial-safe license) — same prompt, higher control.*
2. **Animate (MANUAL Colab-LTX — there is no GPU on this box, no headless free export):** open the LTX notebook (`.tmp/altego-reel/altego_reel_ltx_colab.ipynb`, the no-quota fallback surface), upload the start frame, paste the shot's LTX animate prompt, run the image-to-video cell, download the ~3–4s clip. *Alt surface: HF Space `Lightricks/ltx-video-distilled` — free but ~3 clips/day quota; use Colab for the full batch.*
3. **Finish (CapCut + Canva, manual):** drop clips on the timeline in EDL order, hard-cut on the listed beats, beat-sync the cold→warm light turn to the audio swell, burn the on-screen text, export ONE clean 1080×1920 master (NOT a TikTok download — watermark kills cross-post reach). Captions/CTAs per platform come from Midas's brief.

**Seed-family rule (consistency across recurring-figure shots):** the same lone figure recurs across multiple shots in each piece. Generate the figure's first shot, find the seed that gives a clean faceless silhouette in the right world, then **reuse that exact seed (and the shared style tail) on every other figure shot in the same piece.** It won't be pixel-identical (FLUX isn't a character-lock model), but a locked seed + identical style tail + always-faceless framing (from-behind / backlit / silhouette / flare-over-face) keeps the figure reading as ONE person across the cut. Seeds I've pre-assigned below are starting points — if a better faceless candidate appears at a different seed, lock THAT one and propagate it.

**License gate on every URL:** all URLs use `model=flux` on Pollinations (FLUX-backed, commercial-safe schnell-class). Do not swap to FLUX-dev for published output. Animate stays LTX-Video only.

---

## PART 1 — EDL / shot-by-shot production package

### 1A — "THE OTHER ONE" reel (6 gen shots + 3 Canva cards) · 9:16 1080×1920 · ~26s

Style tail reused on every figure shot (the seed-family glue), already authored by Midas:
`cinematic vertical 9:16, no visible face, anonymous silhouette, film grain, shallow depth of field, dark cinematic, premium, high contrast`

**Cold→warm arc (the load-bearing finish note):** shots 1→6 walk from cold teal/charcoal into warm amber/gold. The single most important assembly move is **beat-syncing shot 6's emergence-into-warm-light to the audio swell** (the sub-pulse Midas specced lands here). That turn is the retention device — the visual resolves as the idea resolves. Cut on it, don't bury it.

---

**OTHER-ONE SHOT 1 — tunnel mouth (gen) · 3.0s · TC 0.0–3.0 · seed family A (lock first)**

- Pollinations URL (copy-paste; vary only `&seed=` for candidates):
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20male%20figure%20seen%20from%20behind%20in%20full%20silhouette%2C%20standing%20still%20at%20the%20mouth%20of%20a%20long%20dark%20concrete%20tunnel%2C%20faint%20cold%20blue%20light%20glowing%20at%20the%20far%20end%2C%20volumetric%20haze%2C%20wet%20concrete%20floor%20reflecting%20the%20distant%20light%2C%20deep%20shadows%2C%20no%20visible%20face%2C%20anonymous%2C%20moody%2C%20teal%20and%20charcoal%20color%20grade%2C%20film%20grain%2C%20anamorphic%2C%20shot%20on%20cinema%20camera%2C%20shallow%20depth%20of%20field%2C%20dark%20minimal%2C%20atmospheric%2C%20high%20contrast%2C%20premium?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=1011
```
- LTX animate prompt (MANUAL Colab): `Slow cinematic push-in toward the silhouetted figure at the tunnel mouth; the distant cold light flickers faintly; thin haze drifts; figure stands almost still, subtle breathing. Locked-off slow dolly in. 3s.`
- Finish: first clip on timeline. Burn top-third text `there's a version of you, you play in your head` at 0.6s (text BEFORE VO — visual scroll-stop). VO line in at 0.6s. Cold teal grade — this is the coldest frame; do not warm it.

**OTHER-ONE SHOT 2 — pre-dawn runner (gen) · 3.5s · TC 3.0–6.5 · seed family A**

- Pollinations URL:
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20runner%20seen%20from%20behind%20mid-stride%20on%20an%20empty%20wet%20asphalt%20road%2C%20pre-dawn%20blue%20hour%2C%20cold%20breath%20visible%20in%20the%20air%2C%20faint%20headlamp%20glow%2C%20distant%20streetlights%20bokeh%2C%20low%20fog%20at%20ground%20level%2C%20no%20visible%20face%2C%20anonymous%20athlete%20silhouette%2C%20moody%20cold%20blue%20grade%2C%20film%20grain%2C%20motion%20energy%2C%20atmospheric%2C%20shallow%20depth%20of%20field%2C%20dark%20cinematic%2C%20premium?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=1011
```
- LTX animate prompt: `Camera tracks smoothly behind the running figure; legs and arms in steady running motion; breath fog drifts back; subtle handheld bob; streetlight bokeh shifts in parallax. 3.5s.`
- Finish: hard cut from shot 1. Burn `he wakes before you do`. VO continues. Still cold blue — the arc hasn't turned yet.

**OTHER-ONE SHOT 3 — tunnel walk toward light (gen) · 3.0s · TC 6.5–9.5 · seed family A**

- Pollinations URL:
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20male%20figure%20walking%20away%20from%20camera%20through%20a%20dark%20concrete%20tunnel%20toward%20a%20growing%20warm%20light%20at%20the%20end%2C%20rim-lit%20silhouette%2C%20volumetric%20god%20rays%2C%20haze%2C%20wet%20reflective%20floor%2C%20deep%20shadows%20transitioning%20to%20warm%20glow%20ahead%2C%20no%20visible%20face%2C%20anonymous%2C%20teal-to-amber%20color%20transition%2C%20film%20grain%2C%20anamorphic%20flare%2C%20cinematic%2C%20premium%2C%20high%20contrast?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=1011
```
- LTX animate prompt: `Steadicam follows the figure walking away through the tunnel toward the warm light; the light grows brighter and warmer as he advances; god rays shift; haze drifts. Smooth forward follow. 3s.`
- Finish: hard cut. Burn `he doesn't flinch in the rooms you flinch in`. **This is the teal→amber transition frame** — let the grade begin warming here; it sets up the shot-6 payoff.

**OTHER-ONE SHOT 4 — spotlight in void (gen) · 3.0s · TC 9.5–12.5 · seed family A**

- Pollinations URL:
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20male%20figure%20standing%20in%20a%20single%20hard%20top-down%20spotlight%20inside%20a%20pure%20black%20void%2C%20shoulders%20back%2C%20faint%20atmospheric%20haze%20catching%20the%20light%20cone%2C%20dramatic%20chiaroscuro%2C%20no%20visible%20face%2C%20anonymous%20silhouette%2C%20theatrical%2C%20minimal%2C%20isolated%2C%20warm%20white%20key%20light%20against%20total%20black%2C%20film%20grain%2C%20premium%2C%20cinematic%2C%20high%20contrast?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=1011
```
- LTX animate prompt: `Near-static; the spotlit figure breathes slowly, shoulders settling; haze drifts through the light cone; the faintest sway. Locked-off, minimal motion. 3s.`
- Finish: hard cut. Burn `you've met him. you just never named him.` Warm-white key against black — the bridge frame between cold and warm.

**OTHER-ONE SHOT 5 — "name him" turn card (CANVA) · 3.5s · TC 12.5–16.0**
→ See Canva card spec REEL-C5 in Part 2. Optional drift bg is a gen plate (URL below) animated behind the card.

- Optional drift-bg Pollinations URL (only if you want motion behind the card; otherwise a 3% Canva zoom on a still is enough):
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20abstract%20near-black%20background%2C%20slow%20drifting%20dust%20particles%20and%20faint%20warm%20embers%2C%20subtle%20volumetric%20haze%2C%20minimal%2C%20dark%2C%20atmospheric%2C%20film%20grain%2C%20no%20text%2C%20premium%2C%20soft%20warm%20glow%20at%20the%20bottom%20edge?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=2020
```
- LTX (only if animating the bg): `Slow drifting dust and faint embers across a near-black frame; gentle warm glow pulse at the bottom; no camera move. 3.5s.`
- Finish: this is the narrative TURN — the audio sub-pulse begins building into this card. Text IS the shot (Canva). VO: "Naming him is the whole thing. An unnamed version is a daydream."

**OTHER-ONE SHOT 6 — emerge into warm light (gen) · 4.0s · TC 16.0–20.0 · seed family A · THE PAYOFF FRAME**

- Pollinations URL:
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20male%20figure%20walking%20toward%20camera%20emerging%20from%20a%20dark%20tunnel%20into%20full%20warm%20golden%20light%2C%20strong%20backlight%20and%20lens%20flare%20obscuring%20the%20face%20completely%2C%20face%20lost%20in%20glare%2C%20anonymous%2C%20rim-lit%20shoulders%2C%20volumetric%20warm%20haze%2C%20dust%20particles%20in%20the%20light%2C%20amber%20and%20gold%20grade%2C%20hopeful%20resolve%2C%20film%20grain%2C%20anamorphic%20flare%2C%20cinematic%2C%20premium%2C%20shallow%20depth%20of%20field?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=1011
```
- LTX animate prompt: `Slow push-in as the figure walks toward camera out of the dark into warm light; lens flare blooms and intensifies, keeping the face hidden; dust particles float through the light. Slow dolly in. 4s.`
- Finish: **beat-sync this clip's flare-bloom to the audio swell — this is the cold→warm payoff, the single most important sync in the cut.** Warmest frame in the reel. Burn `Alt. Ego — a way to actually live as him`. *This frame is also the YT thumbnail source for C1 (see 1B) — export a still here too.*

**OTHER-ONE SHOT 7 — character-sheet UI tease (CANVA) · 3.0s · TC 20.0–23.0**
→ See Canva card spec REEL-C7 in Part 2. Burn `name yours.` VO: "Not a tracker. A second identity you train."

**OTHER-ONE SHOT 8 — end card (CANVA) · 3.0s · TC 23.0–26.0**
→ See Canva card spec REEL-C8 in Part 2. Hold 3s, no motion. Optional VO tail: "He's already in there."

---

### 1B — C1 "THE REVEAL" (the hero) — 5 gen shots + 3 Canva cards · 9:16 1080×1920 · ~22s

C1 has more product-UI content than the reel, so it's **more Canva-heavy**: shots 3 and 5 are figure-PLATE (gen) + persona/plan-CARD (Canva) composites. Generate the plate, build the card in Canva, composite the card over the plate in CapCut. Seed family B for C1's figure (distinct world from the reel; reuse seed across C1 shots 2/4/6).

C1 style tail (seed-family glue for C1): `cinematic vertical 9:16, no visible face, anonymous silhouette, film grain, shallow depth of field, dark cinematic, premium, high contrast`

**C1 SHOT 1 — black title card (CANVA) · 1.0s · TC 0.0–1.0**
→ Canva card C1-TITLE in Part 2. White serif resolves on black, faint particle drift. Silent — text owns the 1s scroll-stop. (Optional drift bg = the same drift plate URL from OTHER-ONE shot 5, seed 2020.)

**C1 SHOT 2 — default-self backlit figure (gen) · 3.0s · TC 1.0–4.0 · seed family B (lock first)**

- Pollinations URL:
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20dark%20male%20figure%20standing%20still%2C%20backlit%2C%20face%20completely%20obscured%20in%20shadow%2C%20the%20version%20on%20autopilot%2C%20cold%20blue%20color%20grade%2C%20deep%20shadows%2C%20faint%20rim%20light%2C%20volumetric%20haze%2C%20no%20visible%20face%2C%20anonymous%20silhouette%2C%20still%20and%20heavy%2C%20film%20grain%2C%20anamorphic%2C%20shot%20on%20cinema%20camera%2C%20shallow%20depth%20of%20field%2C%20dark%20minimal%2C%20atmospheric%2C%20high%20contrast%2C%20premium?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=3030
```
- LTX animate prompt: `Very slow push-in on the still backlit figure; faint haze drifts; the figure stands motionless, only the slightest breathing. Heavy, static, cold. Slow dolly in. 3s.`
- Finish: burn `the version on autopilot`. VO at 1.4s: "There's a version of you running on autopilot right now." Coldest grade — the "before."

**C1 SHOT 3 — persona-card assembling over figure (gen PLATE + CANVA card composite) · 5.0s · TC 4.0–9.0 · seed family B**

- Pollinations URL (the figure PLATE — the card is built in Canva and composited on top in CapCut):
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20dark%20male%20figure%20standing%20backlit%20in%20cold%20blue%20haze%2C%20face%20obscured%2C%20centered%20with%20negative%20space%20around%20him%20for%20a%20UI%20overlay%2C%20no%20visible%20face%2C%20anonymous%20silhouette%2C%20deep%20shadows%2C%20volumetric%20atmosphere%2C%20film%20grain%2C%20cinematic%2C%20premium%2C%20high%20contrast%2C%20dark%20minimal?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=3030
```
- LTX animate prompt (plate only): `Subtle slow push on the backlit figure; haze drifts; figure near-still. Hold the negative space steady for an overlay. 5s.`
- Finish: composite Canva card **C1-PERSONA** (dark/gold persona card: archetype name types in, three stat bars fill, one trait line resolves) over the animated plate in CapCut. Burn `then it showed me the other one`. VO: "Then it showed me the version I keep almost being — and named him." Grade begins shifting toward gold as the card resolves.

**C1 SHOT 4 — leveled-up figure moving into light (gen) · 5.0s · TC 9.0–14.0 · seed family B · THE BUILD BEAT**

- Pollinations URL:
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20male%20figure%20climbing%20a%20staircase%20toward%20warm%20light%2C%20moving%20with%20intent%2C%20rim-lit%20silhouette%2C%20cold%20blue%20foreground%20transitioning%20to%20warm%20amber%20light%20ahead%2C%20volumetric%20god%20rays%2C%20haze%2C%20no%20visible%20face%2C%20anonymous%2C%20determined%20posture%2C%20teal-to-amber%20color%20transition%2C%20film%20grain%2C%20anamorphic%20flare%2C%20cinematic%2C%20premium%2C%20high%20contrast?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=3030
```
- LTX animate prompt: `Camera follows the figure climbing the stairs with intent toward the warm light; light grows warmer as he ascends; god rays shift; subtle motion energy. Smooth follow. 5s.`
- Finish: **hard cut here — this is the cold→warm turn; the visual change that survives the 35–50% retention dip.** Burn `then it built the plan`. VO: "It didn't stop at who I am. It turned it into the week — what he'd do, the rooms he'd show up in." This shot = the Build differentiator (the wedge made visible).

**C1 SHOT 5 — "this week" plan card (CANVA, over optional warm plate) · 4.0s · TC 14.0–18.0 · THE PROVE BEAT**
→ Canva card **C1-PLAN** in Part 2 (minimal weekly plan: 3 quest lines, one marked `shared with your circle`). The single most load-bearing wedge moment in the cut. Burn `and made me do it in front of people`. VO: "And it puts it in front of a circle that's watching. You don't get to quietly flake." Build over a near-black warm-gradient bg (Canva) — no gen plate strictly needed; if you want depth, reuse the shot-6 emerge plate dimmed underneath.

**C1 SHOT 6 — emerge into warm light, face in flare (gen) · 2.0s · TC 18.0–20.0 · seed family B**

- Pollinations URL:
```
https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20male%20figure%20emerging%20fully%20into%20warm%20golden%20light%2C%20walking%20toward%20camera%2C%20face%20completely%20lost%20in%20strong%20lens%20flare%20and%20backlight%2C%20never%20resolves%2C%20anonymous%2C%20rim-lit%20shoulders%2C%20volumetric%20warm%20haze%2C%20dust%20particles%20in%20the%20light%2C%20amber%20and%20gold%20grade%2C%20hopeful%20resolve%2C%20film%20grain%2C%20anamorphic%20flare%2C%20cinematic%2C%20premium%2C%20shallow%20depth%20of%20field?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=3030
```
- LTX animate prompt: `Slow push-in; the figure emerges fully into warm light; lens flare blooms over the face keeping it hidden; dust drifts. Slow dolly in. 2s.`
- Finish: burn `not a character. you, leveled up.` VO: "Not someone else. Not a character to escape into. You — leveled up, on purpose." Warmest frame. **Export a still here as the YT thumbnail (burn 3 words: `THE OTHER ONE`).**

**C1 SHOT 7 — end card (CANVA) · 2.0s · TC 20.0–22.0**
→ Canva card **C1-END** in Part 2. Near-black, warm gradient from bottom. Silence.

**C1 cross-post note (from Midas):** export the clean master. TikTok = primary (comment-bait caption), IG = the longer ad caption (save-bait), YT Shorts = title-thumbnail unity, thumbnail from shot 6. NEVER export the TikTok download for the YT/IG re-post (watermark tanks reach).

---

## PART 2 — Build-ready Canva card specs

All cards: 9:16, 1080×1920, near-black base (`#0A0A0B`), warm accent only where noted (`#E8B873` muted gold — NOT bright; premium-restrained). Type set in a clean condensed sans (Canva: **Archivo / Anton-for-display-only / Khand**) for UI/label text and a quiet serif (**Cormorant / Playfair**) only for the C1 title beat. White at ~85% opacity, soft 30% drop-shadow so it survives bright AND dark frames. **No emoji, no all-caps body, no kinetic bounce — text sits still.** Sincerity gate.

> **UNDER-PROMISE RULE (hard):** no brand kit is locked. Every UI tease (REEL-C7 persona/character sheet, C1-PERSONA, C1-PLAN) must stay **restrained — 60% revealed, blurred edges, low-detail.** Do NOT render a polished RPG dashboard. If the real Astra/Higher-Self UI is softer or less gamified, these cards mislead the waitlist. Build them as *atmosphere with a hint of structure*, not a product screenshot. If the UI direction is unknown at build time, placeholder these three and finalize last.

### "The Other One" reel cards

**REEL-C5 — "name him" turn card** (shot 5, 3.5s)
- Layout: centered. Near-black, optional drift-bg plate behind (seed 2020) at 40% opacity.
- Type: `name him.` — large, ~140px, condensed sans, white 90%, centered upper-middle. Below it, ~48px, white 60%: `an unnamed version is just a daydream.`
- Motion: slow 3% Canva zoom-in over 3.5s. Faint warm glow rising from bottom edge begins here (arc warming).
- This is the narrative turn — keep it dead simple; the restraint IS the design.

**REEL-C7 — character-sheet UI tease** (shot 7, 3.0s) — RESTRAINED, under-promise
- Layout: dark minimal "character sheet," vertically centered, 60% revealed with edges fading to black.
- Elements (low-detail, no readable labels): a blank **name field** with a single blinking cursor; **three thin horizontal stat bars** partly filled (~40/65/30%), no numbers; **one quest line** at the bottom (a short dim text row with a small unchecked circle).
- Type: minimal, ~36–42px, white 50–70%, condensed sans. No headers, no icons beyond the cursor + circle.
- Motion: cursor blink only; everything else still. Edges fade to black (vignette mask). This is the ONLY product look in the reel — keep it a tease, not a screen.

**REEL-C8 — end card** (shot 8, 3.0s)
- Layout: near-black, centered. Faint warm gradient rising from bottom (carry shot-6 warmth).
- Type: `Alt. Ego` wordmark large (~120px, condensed sans, white 95%); under it `beta this year` (~44px, white 60%); tagline at lower third `the other one is already in there` (~40px, gold 70%).
- Motion: none. Hold 3s.

### C1 "The reveal" cards

**C1-TITLE — black title card** (shot 1, 1.0s)
- Layout: pure black, centered serif text resolving (fade-in 0–0.6s). Optional faint particle drift bg (drift plate, 30%).
- Type: `The app told me who I actually am.` — quiet serif (Cormorant/Playfair), ~64px, white 90%, centered.
- Motion: text fades/resolves in over 0.6s, holds to 1.0s. Silent.

**C1-PERSONA — persona card assembling** (shot 3 overlay, composited over the figure plate, 5.0s) — RESTRAINED, under-promise
- Layout: a dark/gold "persona card" panel (~70% frame width) floating over the figure plate's negative space. Rounded-rect, near-black fill `#0A0A0B` at 92%, thin 1px gold `#E8B873` border at 40%.
- Elements (assemble in sequence over 5s): (1) archetype NAME types in at top (~56px condensed sans, gold 80%) — use a placeholder like `LEDGER` or `THE OPERATOR`; (2) **three thin stat bars** fill left-to-right (staggered), no readable numbers; (3) one **trait line** resolves at bottom (~32px, white 60%, e.g. `closes the loop · doesn't negotiate with the snooze`).
- Motion (Canva): name typewriter-in → bars wipe-fill staggered → trait line fade-in. Keep it minimal; blur the card edges 2–3px so it reads as atmosphere, not a polished screen.

**C1-PLAN — "this week" plan card** (shot 5, 4.0s) — THE PROVE BEAT, RESTRAINED
- Layout: minimal weekly-plan panel over near-black warm-gradient bg. Same panel style as C1-PERSONA (consistency = it's the same product).
- Elements: a small header `this week` (~36px, white 50%); **3 quest lines** stacked (each = small unchecked circle + a dim short text row, ~34px, white 60%); the **third line carries a small gold tag** `shared with your circle` (~28px, gold 80%) — this tag is the single most important pixel in the whole hero; it's the Prove wedge. Make it legible but not loud.
- Motion: lines fade in top-to-bottom; the `shared with your circle` tag lands LAST with a subtle gold glow pulse (the Prove beat punctuation). Sync the tag's appearance to the VO word "circle."

**C1-END — end card** (shot 7, 2.0s)
- Layout: near-black, warm gradient from bottom.
- Type: `Alt. Ego` wordmark (~110px); under it `become yourself, on purpose` (~40px, gold 70%); below `beta 2026 · waitlist in bio` (~36px, white 55%).
- Motion: none. Hold 2s.

### C2 / C3 / C5 cards (from Midas's 5-platform pack)

**C2-TITLE-SLAM — split-screen title** (C2 shot 1, 2.0s)
- Layout: hard vertical split. LEFT half `DEFAULT` (desaturated, cold grey), RIGHT half `ALTER-EGO` (warm gold-lit). Same silhouette plate on both sides, two grades (generate ONE figure plate, duplicate, grade each half — see C2 gen note below).
- Type: `DEFAULT` / `ALTER-EGO` corner labels (~40px, condensed sans, 70% opacity, one per half). Center slam line over the seam: `Same person. Two characters. One is a choice.` (~64px, white 90%, lands hard at 0.3s).
- Motion: text SLAM (fast scale-down-to-rest, the one allowed punch in the package — it's a hard-split format, not a sincerity-bed). Hold split.
- *C2 figure plate (one prompt, graded twice):* `https://image.pollinations.ai/prompt/cinematic%20vertical%209%3A16%2C%20lone%20male%20figure%20standing%2C%20centered%20silhouette%2C%20neutral%20cinematic%20lighting%2C%20no%20visible%20face%2C%20anonymous%2C%20deep%20shadows%2C%20volumetric%20haze%2C%20film%20grain%2C%20shallow%20depth%20of%20field%2C%20dark%20cinematic%2C%20premium%2C%20high%20contrast?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed=4040` — grade left half desaturated/cold in CapCut, right half warm gold.

**C2-END — end card** (C2 shot 7, 3.0s)
- Layout/type: near-black, warm gradient. `Alt. Ego` wordmark; `cast the one you keep almost being` (~40px, gold 70%); `beta 2026 · waitlist in bio` (~36px, white 55%). No motion.

**C3-END — "name your alter ego" CTA card** (C3 shot 4, 3.0s)
- Layout: near-black, faint warm bottom glow (carry C3's warm shift from shot 3).
- Type: `Drop your alter ego's name below.` (~56px, white 90%, centered); below `Best ones get early access first.` (~40px, gold 75%).
- Motion: gentle fade-in; no bounce. This card's job is the comment CTA — clarity over flair.

**C5-PERSONA-ANNOTATED — Reddit persona-card still** (C5, single image, NOT a video)
- This is the ONE image C5 needs (Reddit self-post). Reuse the **C1-PERSONA** card look, but annotate it with the three moves as small side labels: `reveal` (pointing at the name/archetype), `plan` (pointing at a mini weekly-plan strip), `prove` (pointing at a `shared with circle` tag).
- Layout: persona card centered; three thin annotation lines/labels (~30px, white 60%) with hairline leader lines to the relevant element. Keep it diagram-clean, near-black, restrained.
- Export: single 1080×1920 PNG (or 1080×1350 4:5 for Reddit's feed crop — export both, 4:5 reads better in-feed). No motion.

---

## PART 3 — CREATOR ASSET KIT (visual spec)

The owned cuts are the hook library; **this kit is what 15–30 seeded creators drop into their own face-forward footage.** Generate each clip ONCE, clean, at the best quality the free stack gives, then it becomes the shared kit. **These reuse plates already specced above — do not re-prompt from scratch; pull the exact start frame, re-run LTX a touch longer/cleaner.** Faceless + generic-archetype so no creator's own face clashes.

> **Owned-vs-creator split (carry Ferrari/Midas's flag):** the owned @altego channel stays 100% faceless. Seeded creators ARE face-forward — that's the format, by design, and it does NOT violate the owned-faceless rule. These B-roll clips are the faceless connective tissue creators cut between their own face shots. Confirm Kenneth is comfortable with the split (flagged three times up the chain now).

### The 3 plug-in B-roll clips (~3–4s each, 9:16 master)

**B-ROLL A — "the default self"** (reuse C1 SHOT 2 plate, seed 3030)
- Start frame: the C1-shot-2 Pollinations URL above (default-self backlit figure, cold blue). Generate one clean candidate.
- LTX animate prompt: `Very slow push-in on the still backlit figure in cold blue; faint haze drifts; the figure is heavy, motionless, only subtle breathing. Locked-off, minimal. 4s.`
- Use: the "before/autopilot" beat in a creator's edit. Cold, still, anonymous.

**B-ROLL B — "the persona card assembling"** (reuse C1 SHOT 3 plate + C1-PERSONA card)
- Start frame: the C1-shot-3 figure plate (seed 3030), with the C1-PERSONA Canva card composited over the negative space.
- LTX animate prompt (plate): `Subtle slow push on the backlit figure; haze drifts; near-still, holding negative space for the overlay. 4s.` Then composite the assembling persona card (name types in, bars fill) over it in CapCut/Canva.
- Use: the "reveal" beat — drops in when a creator narrates the app naming their sharper self. RESTRAINED (under-promise rule applies — same blurred, 60%-revealed card).

**B-ROLL C — "emerge into the light"** (reuse "The Other One" SHOT 6 plate, seed 1011)
- Start frame: the OTHER-ONE-shot-6 Pollinations URL above (emerge into warm light, face in flare).
- LTX animate prompt: `Slow push-in as the figure emerges from dark into warm golden light; lens flare blooms keeping the face hidden; dust particles float. Slow dolly in. 4s.`
- Use: the "after/leveled-up" payoff beat. Warmest clip — the emotional close of a creator's edit.

**Distribution:** drop the 3 master clips (9:16) + the 1:1 and 16:9 variants + the end-card template + Midas's 1-page brief into a single Google Drive folder. Manual send to each creator (NEVER automated). Each creator also gets their unique bio-link/UTM (Kenneth/extro own that).

### End-card / logo-lockup Canva template (for creators to tail their clip)

- A reusable Canva **template** (share as "make a copy" link, not a flattened export) so creators can drop it on the end of their own video.
- Layout: near-black, warm gradient from bottom. `Alt. Ego` wordmark centered; under it `become yourself, on purpose`; below `beta 2026`. A small `@altego` handle bottom-center. One editable text field for the creator's own `waitlist → [their UTM]` line.
- Motion: none (hold 2–3s). Keep it identical to C1-END / REEL-C8 so the brand reads consistent across every creator's tail.
- **Restraint:** no brand kit locked — wordmark is the condensed sans treatment, NOT a final logo. Flag to creators it's a pre-launch lockup.

### Aspect / export specs (all three deliverables: reel, C1, B-roll kit)

| Variant | Dimensions | Use | How to make from the 9:16 master |
|---|---|---|---|
| **9:16 (primary)** | 1080×1920 | IG Reels, TikTok, YT Shorts | the master export |
| **1:1** | 1080×1080 | IG feed, some creator edits, X | Canva resize from master; center-crop the figure, re-key the text to fit the square safe zone (text moves from top-third to centered) |
| **16:9** | 1920×1080 | YT landscape, X player, creator desktop edits | Canva resize; the figure shots letterbox/center-crop OK (silhouettes are vertical-friendly); rebuild end cards horizontally |

- Export ONE clean 1080×1920 master per piece from CapCut/Canva (no watermark), THEN derive 1:1 and 16:9 from it in Canva. Do NOT re-generate per aspect — retarget the finished master.
- For gen stills you want in multiple aspects, you *can* re-run the Pollinations URL with `width=1080&height=1080` or `width=1920&height=1080` (same prompt, same seed) — but for finished motion, retarget the master, don't re-animate.

---

## PART 4 — Canva path vs manual Colab-LTX path (explicit)

The hard line, per shot type, so nobody waits on an auto-export that doesn't exist:

| Step | Path | Automated? | Surface |
|---|---|---|---|
| **Still / start frame** | Pollinations URL (click in browser) | Semi — agent-curl-able, but you pick the cleanest faceless candidate by eye | `image.pollinations.ai` (no key) · backup: Cloudflare Workers AI FLUX-schnell (free token) |
| **Animate (image→video)** | **MANUAL Colab-LTX** | **NO — manual notebook run. No GPU on this box, no free headless export.** | Colab: `.tmp/altego-reel/altego_reel_ltx_colab.ipynb` (no quota) · alt: HF Space `Lightricks/ltx-video-distilled` (~3 clips/day) |
| **Canva cards** | Canva (build by hand from specs above) | NO — manual build | Canva free |
| **Composite + cut + text burn + beat-sync** | CapCut (+ Canva for text) | NO — manual edit | CapCut free + Canva free |
| **Aspect retargets (1:1, 16:9)** | Canva resize from the master | NO — manual | Canva free |
| **Publish** | **Kenneth posts by hand** | **NEVER automated** | per Midas's per-platform captions/CTAs |

**What I (Pagani) can actually run agent-side right now:** generate the Pollinations stills (curl/WebFetch, no key). Everything past the still — animate, card-build, edit, export, publish — is a manual surface. This package ships the start frames + exact LTX prompts + which notebook, never a claimed auto-export. That's the honest line the stack mandates.

---

## Connect to Alt. Ego
- **Loop fed:** acquisition (the owned faceless hook-library cuts + the creator B-roll kit that lets 15–30 seeded creators carry reach). C1's plan/prove cards prime engagement → Brotherhood (retention).
- **Metric it should move:** waitlist signups (UTM per concept + per creator); leading indicators = IG save-rate (>3% target, Midas) + TikTok comments/view (>0.5% target). The package's job is to make the wedge (reveal → plan → **prove**) *buildable today on free tools* so the W1/W2 milestones (first reveal-format post W1; 15–30 creators live by end W2) aren't blocked on production.

## Feedback up the chain (to Midas / Ferrari)
- **Production confirms the wedge is build-ready on the free stack — with one real risk: the UI cards.** C1-PERSONA, C1-PLAN, and REEL-C7 are the only places the package can over-promise. I built them restrained (60% reveal, blurred, no readable detail). **If the Astra/Higher-Self UI direction isn't even roughly known by build time, finalize these three cards LAST** — placeholder them in the first cut, and don't let a polished RPG dashboard ship to a waitlist the product can't match. This is the #1 production risk, downstream of Midas's #1 strategy risk (reveal demo-ability by W2).
- **Seed-family consistency is a real production cost.** FLUX isn't a character-lock model; the figure will drift across shots even with a locked seed. The faceless framing (from-behind/silhouette/flare) is what saves it — it hides the drift. Budget 3–5 candidate generations per figure shot. If consistency cracks on a key shot, Cloudflare Workers AI gives more control at the same license.
- **The B-roll kit is genuinely zero-extra-work** because every clip reuses a plate already generated for the reel/C1. Generate the reel + C1 first; the kit falls out of those exports. Flag that ordering to Kenneth so he doesn't generate twice.
- **One allowed motion exception:** the C2 title SLAM. Everything else holds the sincerity-bed (still text). C2 is a hard-split format where the slam IS the format — kept it, flagged it, didn't let it leak into the sincerity-coded cuts.

## Where I'm uncertain
- **UI tease vs no brand kit (the recurring flag).** Three cards lean on a product UI that isn't locked. Mitigated by restraint, but real product footage (if the reveal is demo-able by W2) beats any mockup. If it isn't, these cards seed the *concept*, not the product — weaker proof, still ships faceless. Don't finalize them blind.
- **Pollinations facelessness hit-rate.** FLUX will sometimes resolve a face despite the prompt. Baked the mitigation into framing + seed-locking, but expect candidate-culling. If the hit-rate is poor on a given shot, switch that shot to Cloudflare Workers AI.
- **Seed numbers are starting points, not guarantees.** I pre-assigned seed families (A=1011, B=3030, C2=4040, drift=2020) for organization. The real lock happens when Kenneth generates and picks the cleanest faceless candidate — propagate whatever seed wins, not necessarily mine.
- **VO + audio are not mine to ship.** This package covers picture (stills → animate → cards → assembly). VO (Midas recommends Kenneth records 4 lines audio-only, face off) and the commercial-cleared cinematic-ambient track (YT Audio Library / Pixabay) are the finish-layer inputs the editor adds. Flagging so picture-complete isn't mistaken for reel-complete.

Brief landed at JARVIS/wiki/raw/agents/pagani/2026-06-20-altego-production-package-reel-c1-creator-kit.md — ready to /ingest when you want it processed.
