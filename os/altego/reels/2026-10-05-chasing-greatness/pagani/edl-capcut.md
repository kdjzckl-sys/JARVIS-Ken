# Edit decision list (CapCut)

Project: **1080x1920, 30fps, 360 frames = 12.00s.** Frame Fn starts at n/30 s (CapCut shows `00:00:SS:FF` at 30fps; F165 = 00:05:15). Timing follows `../midas/beat-sheet.md` v1.

## Tracks (bottom to top)

| Track | Content |
|---|---|
| V1 picture | the sports slots, freeze, black, morph, end card |
| V2 adjustment | duotone + grain over F0 to F209 (skip it if you use the pre-treated clips) |
| V3 title | `cards/title_chasing-greatness_overlay.png` F0 to F209 |
| V4 cards | CHASE YOUR OWN GREATNESS states (or use the pre-rendered MP4) |
| A1 SFX | `audio/sfx_stem_BAKE_12s.wav` at F0. **This gets baked into the export** |
| A2 bed | `audio/bed_stem_120bpm_12s.wav` at F0. **Fallback only**: mute it if you add a track in Instagram's editor |

## The cut

| # | In | Out | Frames | Beats | V1 picture | Overlay / text | Audio cue (in A1 already) | Transition |
|---|---|---|---|---|---|---|---|---|
| 1 | F0 | F59 | 60 | 1 to 4 | **Basketball**, 12 holds x 5f. Fallback: `treated/basketball_60f_30fps.mp4`. Real: slot 1 | Title locked centre from **F0** (no black opener) | squeak F0, bounce/squeak per hold, rim F40, **swish F45**, crowd F47 | — |
| 2 | F60 | F119 | 60 | 5 to 8 | **Tennis**, 12 holds. Fallback: `treated/tennis_60f_30fps.mp4` | Title unchanged | slide F60, **pop F75**, thwock F80, crowd F90 | **hard cut** F60 |
| 3 | F120 | F179 | 60 | 9 to 12 | **Sprint**, 12 holds. Fallback: `treated/sprint_60f_30fps.mp4` | Title unchanged | **gun F120**, feet, breath F135, riser from ~F150, **roar F165** | **hard cut** F120 |
| 4a | F180 | F194 | 15 | 13 | Freeze: hold 12 held, fading toward #06070B to ~50% | Title unchanged | riser peaks F194, roar out | **hard cut** F180 (freeze) |
| 4b | F195 | F209 | 15 | 14 | **#06070B**, grain only | Title alpha fade 100 to 0% over **F200 to F209** | near-silence | **hard drop** F195. Fallback: 4a+4b = `treated/freeze_F180-209_30f.mp4` |
| 5a | F210 | F224 | 15 | 15 | #06070B | `cards/chase-your-own-greatness_A_F210-224_all-white_overlay.png` (full card, no type-on) | **bass hit / drop F210** | **hard cut**. Optional single-frame #6FE2FF flash at F210 (off in the renders) |
| 5b | F225 | F284 | 60 | 16 to 19 | #06070B | `..._B_F225-284_own-violet_overlay.png`: **OWN turns violet** on the beat | bed continues | instant swap at F225 |
| 6 | F285 | F299 | 15 | 20 | **Morph**: frozen sprinter returns, pushes in 8%, dissolves F291 to F297. Brand figure fades in from F289 at body size over the athlete and travels into its end-card position by F299 | CHASE text fades out F285 to F290 | whoosh (peaks F297) | use `cards/morph_freeze-to-figure_F285-299_15f_STOCK-FREEZE.mp4`, or re-render from your freeze (`slots.md`) |
| 7 | F300 | F359 | 60 | 21 to 24 | **End card**: `cards/endcard_F300-359_60f.mp4` (mark already in place; wordmark + gold tagline settle F300 to F310, violet/cyan glow behind; www.alt-ego.org fades in F315 to F323 at 80%) | — | **logo impact + sub F300** | no fade-out at the end (it breaks the loop) |

Total 60+60+60+30+75+15+60 = **360** ✓.

## One-drop assembly (fastest path)

The fallback cut is already assembled on-box: `preview/FALLBACK-stock_cut_SFX-baked_1080x1920_30fps.mp4` (SFX baked, no music). For the real-athlete cut, rebuild only V1 F0 to F179 (slots 1 to 3) and the freeze still in CapCut, and lay everything else over it: title PNG, cards MP4s, SFX stem. Nothing downstream moves.

## What CapCut has to finish by hand (manual list)

- [ ] **Real-athlete slots 1 to 3**: pick and freeze 36 stills from your clips per `slots.md`. Agents can't do this (Kenneth sources the footage).
- [ ] **Re-render the morph from your freeze** (`FREEZE_STILL=... node build/cards.mjs`), or do it in CapCut: keyframe the freeze still's opacity 100 to 0 over F291 to F297 and scale 100 to 108% over F285 to F299. Add `cards/endcard_final_F359.png`'s mark separately, opacity 0 to 100 over F289 to F295, and keyframe its position/scale from body size (about 860px, centred y1010) to the end-card mark box (top-left x350 y575, 380px square) by F299. A true shape-to-shape morph (the outline melting into the figure) needs After Effects / Runway; on-box and in CapCut it's a dissolve-and-travel.
- [ ] **SFX re-time for your footage**: the stem fits the fallback's win frames. If your rim/contact/tape still lands on the same hold as `slots.md` says, nothing moves. If a win frame lands on a different hold, nudge that one SFX (sound-map lists every placement).
- [ ] **Music**: either keep the A2 fallback bed (royalty-free, licence logged), or mute A2, export SFX-only, and add the trymira_ reference track in Instagram's editor with its drop on the cut to CHASE YOUR OWN GREATNESS (7.00s). The track name is still unknown; read it off that reel's audio label.
- [ ] Captions: none needed. No spoken audio.
- [ ] Export: 1080x1920, 30fps, H.264, high bitrate, AAC.
