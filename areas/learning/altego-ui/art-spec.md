# Alt. Ego — archetype art spec

> Written 2026-08-22 from the P0-A parallax test, not from taste. Every rule
> below exists because breaking it produced a visible artifact in a real render.
> Report: https://claude.ai/code/artifact/2d635fbb-213a-49a3-bad4-65b68482e2f9

## Why this file exists

The 12 portraits in `areas/alt-ego/archetype-art/portraits/` were generated at
different times against different prompts. There was never a spec. The result:
5 dark backgrounds, 4 mid, 3 effectively light-mode; subject footprint ranging
26%–84%; one portrait (warrior) 75° off every brand accent. **4 of 12 can be
used as parallax environment plates. 8 cannot.**

Under lock 3 (CSS-only motion) the art *is* the depth. So this spec is not an
art-direction preference — it is a functional requirement of the UI.

---

## The gate (all four are hard requirements)

| # | Requirement | Threshold | Failure mode if broken |
|---|---|---|---|
| 1 | **Dark ground** | corner luminance < 60 | seams become visible the moment a layer moves; near-void grounds hide every edge |
| 2 | **Subject clear of the top band** | < 18% of the top 30% of frame deviates from bg level | the background plate captures part of the subject and duplicates it — a ghost that slides against the real figure |
| 3 | **Low-detail background** | corner σ < 18 | detailed backgrounds read as a glitch under parallax, not as depth |
| 4 | **On-palette** | dominant hue within ~30° of violet `#9D7FFF`, cyan `#6FE2FF`, or gold `#E8B84B` (**corrected 2026-08-22** — see `tokens-actual.md`; the app ships different hexes under different names) | breaks world identity; a green subject belongs to no world |

Run the gate with `platability-gate.py` in this folder. It is deterministic,
needs no model, and takes about a second for the whole set — so it belongs in
the art pipeline as a build-time check, not a review step.

## Composition rules that follow

- **Wide, centred, full-figure.** Sovereign (35% footprint) plates cleanly;
  jester (63%, tight crop) does not. Aim for 30–45% subject footprint.
- **One light source, on-palette,** reading as the world's accent.
- **Faceless** stays — low-poly / obscured, per the standing brand direction.
- **Resolution: raise it.** All 12 are 627×940, which upscales ~1.9× on a 3×
  phone. Acceptable for a background plate, soft for a hero. Target the long
  edge at 1600px+.
- **Consistent framing across the set** — the 12 must read as one cast
  photographed in one session, because the user sees several in sequence during
  the Astra reveal.

## Current status of the set

| Verdict | Archetypes |
|---|---|
| **PASS (4)** | sovereign, creator, caregiver, lover *(lover is marginal — 17.1% against an 18% ceiling)* |
| **FAIL (8)** | explorer, hero, innocent, jester, magician, rebel, sage, warrior |

`hero` is the worst in the set and fails all three geometric checks.

## The open decision

Hue currently encodes **nothing deliberate** — 8 of 12 land nearest solar, which
is Brotherhood's accent, so most of Astra's cast wears another world's colour.
Hue can encode the archetype or the world, not both. **Unresolved; Kenneth's call.**

Two paths, both legitimate:

1. **Regenerate all 12 to this spec.** The free stack (Pollinations / Cloudflare
   FLUX, commercial-safe) already covers it — the constraint was never
   capability, it was the missing spec.
2. **Ship the 4 that pass** and design the reveal around a smaller cast. Cheaper,
   and worth choosing deliberately rather than arriving at by default.
