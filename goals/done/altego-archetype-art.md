# Goal: A complete Alt. Ego archetype-art system â€” 12 archetype portraits + the primary/secondary/shadow fusion
owner: pagani
verify: ultron
gate: cmd `powershell -NoProfile -Command "$p=(Get-ChildItem 'areas/alt-ego/archetype-art/portraits/*.png','areas/alt-ego/archetype-art/portraits/*.jpg' -ErrorAction SilentlyContinue).Count; if ($p -ge 12 -and (Test-Path 'areas/alt-ego/archetype-art/fusion/fusion-recipe.md')) { exit 0 } else { Write-Host \"portraits=$p/12\"; exit 1 }"` exits 0
status: done
completed: 2026-08-02
review: once

North-star this serves: **the Astra Identity Card is the growth loop** (`areas/alt-ego/astra-reveal-loop.md`). The card's cinematic archetype visual (Â§3, element 2) is what separates it from a BuzzFeed quiz. This loop produces that visual system â€” one canonical portrait per locked archetype, plus the recipe that fuses a user's **primary + secondary + shadow** into their personal "Alt Ego" avatar (the shareable at the heart of the K-factor).

**Source of truth: the LOCKED taxonomy.** The 12 archetypes are `astra-reveal-loop.md` Â§4a â€” Sovereign, Sage, Warrior, Creator, Magician, Lover, Explorer, Rebel, Caregiver, Hero, Innocent, Jester. Do NOT invent, rename, or add. Each portrait uses that archetype's own essence + House + motto as the art brief. Input-signal naming (Cores/Frequencies/Arenas) lives in `areas/alt-ego/origin-map-taxonomy.md` â€” it feeds the archetype, it is NOT a separate character set.

**Generation stack: free-first, no Higgsfield** (`areas/alt-ego/marketing-stack.md`). Pollinations (no key, `curl`/urllib â€” proven working, see `archetype-art/samples/`) for drafts; Cloudflare Workers AI FLUX.1-schnell (Apache, commercial-safe) for published renders. Faceless always; commercial-safe license on anything that ships.

**Aesthetic LOCKED (Kenneth, 2026-07-13):** **Hybrid â€” PS1 low-poly form, premium cinematic grade.** Faceted polygonal PSX geometry (honors the friend's PS1 ask) rendered with the dark cinematic color grade + volumetric fog (holds the premium brand). Free-stack achievable but needs heavier prompt weighting / a reroll or two per archetype. All 12 renders + the fusion inherit this spine.

## Art brief (the locked prompt spine every portrait inherits)
- **Format:** 9:16 portrait (Story-native, matches the Identity Card share surface) + a 4:5 cut.
- **Constants:** faceless (masked/silhouette, never a real or synthetic face), dark, cinematic, minimal, tarot-card composition, teal-and-amber grade, volumetric fog, matte.
- **Per-archetype variable:** the emblem + palette + posture drawn from that archetype's Â§4a essence/House/motto (e.g. Sovereign â†’ crowned silhouette on an obsidian throne, "Govern yourself first").
- **Seed-locked** per archetype for consistency (the free-stack character-consistency workaround, `marketing-stack.md`).

## Fusion recipe (the personal "Alt Ego" avatar)
`fusion/fusion-recipe.md` documents how a reveal result (primary + secondary + shadow, per `astra-reveal-loop.md` Â§4) becomes ONE composited figure: primary = the body/silhouette, secondary = the palette/aura, shadow = what's fracturing through it. v1 = single prompt-fusion generation; v2 = 3-portrait composite. This is the card's hero image, personalized.

- [x] 12 canonical archetype portraits rendered (one per Â§4a archetype), seed-locked, in `archetype-art/portraits/`
      <!-- 2026-07-13: all 12 rendered via Pollinations/FLUX (seeds 11-73), gate PASS 12/12. DRAFT tier
           (FLUX default = possibly dev-backed â†’ drafts/tests only per marketing-stack.md; publish re-render below). -->
- [x] `archetype-art/portraits/manifest.json` â€” archetype â†’ filename â†’ seed â†’ prompt (reproducibility)
- [x] `fusion/fusion-recipe.md` â€” the primary+secondary+shadow â†’ one-avatar recipe + 1 worked example rendered
      <!-- 2026-07-13: recipe (primary=body / secondary=palette / shadow=fractures) + SovereignÃ—SageÃ—Rebel
           render at fusion/example-sovereign-sage-rebel.jpg. Deterministic seed-per-triad = stable avatar. -->
- [x] Aesthetic locked by Kenneth â€” **Hybrid: PS1 low-poly form, premium cinematic grade** (2026-07-13)
- [ ] Ultron gate: re-render the publish set on **Cloudflare FLUX.1-schnell (Apache, commercial-safe)** â€”
      the current 12 are DRAFTS on Pollinations/FLUX (validated aesthetic + pipeline), NOT publish-cleared
- [ ] Wired into the Astra Reveal card (`astra-reveal-loop.md` Â§3 element 2) as the visual source (Stark + Pagani)

## Remaining = BOTH blocked on Kenneth (checked 2026-07-14, cannot auto-finish â€” honest)
1. **Commercial-safe re-render** â€” needs a free image key on file. NONE present: no Cloudflare token
   (`CLOUDFLARE_ACCOUNT_ID` + `CLOUDFLARE_API_TOKEN`) and no `~/.hf_token`. **ACTION:** add ONE free key â€”
   Cloudflare Workers AI *or* HuggingFace Inference â€” then I re-render all 12 + the fusion on FLUX.1-schnell
   (Apache) and check the Ultron box. Until then the 12 stay draft-tier (fine for internal / concept, not publish).
2. **Card wiring** â€” the standalone Astra Reveal page is Phase-1 DESIGN, not built (`astra-reveal-loop.md` Â§9);
   the engine (`const ARCHETYPES`) lives in `Alt.-Ego-/alt-ego-app.html`. Wiring these portraits into a live
   Identity-Card render is a Stark **product build** carrying the identity-data **privacy gate** (Â§10.4) â€”
   a scoped, Ultron-gated feature, NOT a fire-and-forget dispatch. **ACTION:** greenlight it as its own build
   (say "build the Astra card render") and I'll put Stark on it against the app, landing reviewable + gated.
   The integration contract is already done: `portraits/manifest.json` + `fusion/fusion-recipe.md`.
