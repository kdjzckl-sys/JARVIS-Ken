# Pagani: Chasing Greatness (2026-10-05)

[cutting `../BRIEF.md` + `../midas/beat-sheet.md` v1 for IG Reels, 9:16]

**Two cuts, same skeleton.** The **real-athlete cut** is Kenneth's: he sources the clips and drops them into `slots.md`. The **FALLBACK cut** is built entirely from licensed stock and is already assembled here, in case Rights Manager mutes or removes the real one. Timing, treatment, title, SFX, cards, morph and end card are shared, so swapping one for the other is a V1-track swap, not a rebuild. **Nothing here has been posted, and no agent posts.**

## REAL-athlete cut v3: real-time, natural colour (2026-10-06, latest)

- **`preview/REAL-athlete_cut_v3-framed_1080x1920_30fps.mp4`**: the uncropped picture scaled to the full 1080 width on #F4F3F0 paper. MJ and Djokovic play in a 16:9 window; Bolt's SD source is 4:3, so his window is 4:3. Broadcast graphics are visible because nothing is cropped.
- **`preview/REAL-athlete_cut_v3-fullbleed_1080x1920_30fps.mp4`**: 9:16 crops, as loose as the graphics allow, with hqdn3d + lanczos + unsharp.
- Both are 12.000s / 360 frames with the SFX stem only. The footage plays in real time with hard cuts on beats. Peaks stay on their marks: rim F40, swish F45, forehand F75, Bolt's arms F165 to F179 (0.53x slow-mo into the freeze). There's a 3-frame freeze-hit on F45 and F75. Colour is natural, `normalize` at strength 0.45, with a trace of grain. No AI upscaling.
- Scripts: `build/real_v3.py` (VARIANT=framed|fullbleed), `build/cards_v3.mjs` (v2 cards + stronger title shadow + 2x tagline/URL, live Inter Tight tagline), `build/assemble_real_v3.sh <variant>`. Covers: `cover/cover_F180_freeze_chasing-greatness_REAL_v3-{framed,fullbleed}.png`.

### v3 + Bolt's original audio

- `preview/REAL-athlete_cut_v3-framed_boltaudio_1080x1920_30fps.mp4` and `preview/REAL-athlete_cut_v3-fullbleed_boltaudio_1080x1920_30fps.mp4` (both 12.000s / 360f).
- Audio = `audio/mix_boltaudio_12s.wav`. The broadcast audio from the recording plays under F120 to F200, in sync with the picture cuts: 424.400s, 448.733s, then 449.733s running at 1x through the freeze, faded out F190 to F200. The SFX stem has the sprint feet, breath and roar removed (`audio/sfx_stem_noSprintFoley_12s.wav`); the gun and riser stay. The whole mix is two-pass loudnormed to -14.0 LUFS, -1.5 dBTP. Script: `build/bolt_audio.py`.

## REAL-athlete cut v2: editorial (2026-10-06)

- **`preview/REAL-athlete_cut_v2-editorial_1080x1920_30fps.mp4`**: 12.000s, 360 frames, SFX stem only. Same grid, holds, crops and SFX as v1.
- **Grade:** no duotone. It's natural and desaturated (saturation 0.20) with lifted blacks (curves 0→0.075), gentle contrast (0.90), slightly cool balance, and lighter grain (luma 7 vs 16). No vignette. Script: `build/real_v2.py`; holds in `frames_real_v2/`.
- **Type:** "Chasing Greatness" and "Chase / your **own** / greatness" are set in **Inter Tight Italic** (a true italic; OFL font at `build/fonts/`). Sentence case, dead centre on both axes, 760px measure. The two cards are the same size. "own" gets its accent from weight (560 to 900 at F225), not colour. The title is white over footage, then flips to ink at the F195 drop to paper. Michroma survives only inside the logo wordmark, and it isn't slanted.
- **Light end card + morph:** #F4F3F0 paper, black figure and ALT. EGO, grey tagline, black www.alt-ego.org (`cards_v2/endcard_LIGHT_*`, `cards_v2/morph_bolt-to-black-figure_F285-299_15f_LIGHT.mp4`). The dark variant is kept at `cards_v2/endcard_DARK_final.png`. Cover: `cover/cover_F180_freeze_chasing-greatness_REAL_v2.png`.
- Rebuild: `python build/real_v2.py && FREEZE_STILL=<abs>/frames_real_v2/sprint/hold_12.png node build/cards_v2.mjs && bash build/assemble_real_v2.sh`.
- Fixes in both v1 and v2 (v1 re-rendered): the mouse pointer parked on the MJ doc (screen ~898,644) is painted out with `delogo`. Tighter crops keep the "4 Gold Medal Points" bug, the courtside scoreboard and the Bolt wind gauge out of frame.

## REAL-athlete cut (2026-10-06, from Kenneth's own screen recording)

- **`preview/REAL-athlete_cut_SFX-baked_1080x1920_30fps.mp4`**: 12.000s, 360 frames, 1080x1920 @30fps, H.264 + AAC. The audio is the SFX stem only: the recording's own audio isn't in it, and there's no music bed (Kenneth adds the trymira_ audio in the IG app, drop on 7.00s).
- Peak timecodes and what's missing: `source/segments.md`. MJ = **1998 last shot** (the 1988 free-throw dunk isn't in the recording). Djokovic = the Paris 2024 match-point forehand plus the collapse to the clay. Bolt = Beijing 2008 with arms wide at F165 to F175. The F175 still is the freeze.
- Holds: `frames_real/<sport>/hold_01..12.png`. Treated clips: `treated/REAL_*`. Morph from Bolt's freeze: `cards/morph_freeze-to-figure_F285-299_15f_REAL-BOLT.mp4` (frames in `seq_real/`). Cover: `cover/cover_F180_freeze_chasing-greatness_REAL.png`.
- Rebuild: `python build/real.py && VARIANT=real FREEZE_STILL=<abs path>/frames_real/sprint/hold_12.png node build/cards.mjs && bash build/assemble_real.sh`.
- All media is git-ignored (`reels/.gitignore`, plus `pagani/.gitignore` for `preview/`).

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
