# Pagani: Chasing Greatness (2026-10-05)

[cutting `../BRIEF.md` + `../midas/beat-sheet.md` v1 for IG Reels, 9:16]

**Two cuts, same skeleton.** The **real-athlete cut** is Kenneth's: he sources the clips and drops them into `slots.md`. The **FALLBACK cut** is built entirely from licensed stock and is already assembled here, in case Rights Manager mutes or removes the real one. Timing, treatment, title, SFX, cards, morph and end card are shared, so swapping one for the other is a V1-track swap, not a rebuild. **Nothing here has been posted, and no agent posts.**

## Start here

| If you want to… | Open |
|---|---|
| See the whole reel now (fallback, SFX baked, no music) | `preview/FALLBACK-stock_cut_SFX-baked_1080x1920_30fps.mp4` |
| …with the royalty-free bed too | `preview/FALLBACK-stock_cut_SFX+bed_1080x1920_30fps.mp4` |
| Drop in your athlete clips | `slots.md` |
| Build it in CapCut | `edl-capcut.md` |
| The look (6 images/s, duotone, grain, cuts) | `treatment-spec.md` |
| The sound, frame by frame | `audio/sound-map.md` (+ `audio/LICENSES.md`) |
| Stock clips, licences, win timecodes | `shortlist.md` |

## What's on disk (all rendered on this box, 1080x1920 @ 30fps)

| Path | What | Frames |
|---|---|---|
| `clips/` | Top stock pick per sport, downloaded and checked by full decode: Mixkit 2274 (basketball, 1080p), Pexels 10340707 (tennis, 4K), Mixkit 8983 (sprint, 720p) | — |
| `frames/<sport>/hold_01..12.png` | The 36 treated stop-motion stills (duotone #06070B to #9D7FFF), CapCut-importable | — |
| `treated/basketball_60f_30fps.mp4` · `tennis_…` · `sprint_…` | 12 holds x 5 frames, grain animating per frame | 60 each |
| `treated/freeze_F180-209_30f.mp4` | Freeze, blend toward bg, hard drop at F195 | 30 |
| `cards/title_chasing-greatness_overlay.png` | CHASING / GREATNESS, Michroma, transparent, centred (x540 y960, 720px wide) | — |
| `cards/chase-your-own-greatness_A…` / `_B…` (+ `_overlay`) | All-white state F210 to F224, OWN-in-violet state F225 to F284 | — |
| `cards/chase-your-own-greatness_F210-284_75f.mp4` | The card section with the OWN switch on the beat | 75 |
| `cards/morph_freeze-to-figure_F285-299_15f_STOCK-FREEZE.mp4` | Frozen sprinter dissolves into the brand figure, which travels into its lockup position (replaces the leap) | 15 |
| `cards/endcard_F300-359_60f.mp4` · `endcard_final_F359.png` | Live brand lockup (leap figure + Michroma ALT. EGO + gold CHASING GREATNESS tagline) on #06070B, violet/cyan glow, www.alt-ego.org | 60 |
| `cover/cover_F180_freeze_chasing-greatness.png` | Midas's cover pick: F180 freeze, darkened 40%, title inside the 1080x1440 grid box | — |
| `audio/sfx_stem_BAKE_12s.wav` | **SFX stem to bake into the export** | 12.000s |
| `audio/bed_stem_120bpm_12s.wav` · `mix_FALLBACK_sfx+bed_12s.wav` | Fallback bed (drop at 7.000s), full mix at -14 LUFS | 12.000s |
| `seq/f0210..f0359.png` | Every frame of the card section, for re-encoding | 150 |
| `build/` | `treat.py` (treatment), `cards.mjs` (cards/morph/end card/cover from the live brand SVGs), `mix.py` (SFX placement + stems), `assemble.sh` (cuts), `onsets.py` (slicing helper) | — |

Rebuild everything, about 3 min: `python build/treat.py && node build/cards.mjs && python build/mix.py && bash build/assemble.sh` (paths relative to this folder's repo root; see each script's header).

Brand source: `C:/Users/lionelke/Downloads/Alt.-Ego-/assets/brand` v1 (`logo-mark.svg`, `logo-tagline.svg`, `source/Michroma-Regular.ttf`, `source/InterTight-*.ttf`), inlined verbatim. The logo isn't redrawn. Background is the brief's #06070B. BRAND.md's "Ink" is #0B0A12, a near-identical but different value; the reel uses the brief's.

## Couldn't be produced here (honest list)

1. **Real-athlete footage.** That's Kenneth's job by his call. `slots.md` is the template.
2. **A free tape-break clip and a free tennis celebration.** Neither exists with commercial terms on Pexels, Mixkit or Pixabay (searched; see `shortlist.md`). The fallback uses the drive from the blocks and the held post-serve stare. Paid fix: one Storyblocks/Artgrid clip each.
3. **Model releases.** No free library provides one you can file (Mixkit likely holds them; Pexels explicitly makes no warranty). The treatment lowers identifiability but doesn't remove the risk.
4. **A true shape-morph** (outline melting into the figure). On-box it's a dissolve-and-travel. A real morph needs After Effects / Runway.
5. **A listening pass.** Every sound is placed and level-measured, and its timing is verified (≤ 23 ms), but nobody has listened to it. One listen on a phone before export.
6. **The trymira_ track.** Unknown name. It can't be baked (commercial song); add it in Instagram's editor.

## Kenneth's remaining steps

1. Source the three athlete clips and cut them to `slots.md` (36 stills).
2. If you want the morph from your own freeze, re-render: `FREEZE_STILL=<your hold 12 png> node build/cards.mjs && bash build/assemble.sh`.
3. Assemble per `edl-capcut.md`, with `audio/sfx_stem_BAKE_12s.wav` on A1. Give it one listen.
4. Export 1080x1920 30fps. In Instagram: add the track with its drop on 7.00s (or post the fallback with the bed baked). Custom cover = `cover/`. Post by hand, then run `/posted`.

Housekeeping flag: the Stop-hook auto-commit has already committed about 200 binaries from this folder (clips, frames, seq, treated, about 190 MB) to local `main`, which is 419 commits ahead of origin and not pushed. I added `.gitignore` for `preview/` only. Whether to untrack the rest or move it to LFS before pushing is your call; I haven't rewritten history.
