# Sound map: Chasing Greatness

Synced sound design (BRIEF.md "## Audio"): one diegetic hit per stop-motion image or scene, over a 120 BPM bed with the drop at 7.00s. Frame time = frame/30 s. The map works for any footage that follows `../slots.md`, because it is keyed to holds, not to a specific clip.

Rendered on-box from `../build/mix.py` (the event table below is generated from that script, so the two can't drift). Measured: every transient lands within 0 to 0.7 frames (≤ 23 ms) of its target frame. The mix is -14.1 LUFS integrated, -1.5 dBTP.

## Stems on disk

| File | What | Use |
|---|---|---|
| `sfx_stem_BAKE_12s.wav` | SFX only, 48 kHz stereo, 12.000s | **Bake this into the export** (Kenneth's change: SFX baked, song added in the IG editor) |
| `bed_stem_120bpm_12s.wav` | Royalty-free fallback bed: "Motivating Mornings" (Mixkit), retimed 121.1 to 120 BPM, drop on its bar line placed at **7.000s**, ducked to near-silence 6.50 to 7.00s (F195 to F209) | Only if no Instagram-editor track is added |
| `mix_FALLBACK_sfx+bed_12s.wav` | Both, bed at -5 dB under the SFX, loudnorm -14 LUFS | Fallback cut with music baked |

## Shape of it

- **F0 to F179**: a hit on every hold. On-beat holds (F0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165) carry the loud, defining sound. Off-beat holds get quieter squeaks, bounces and slides, so the stop-motion stutter is *heard*.
- **Hard audio cuts on the picture cuts** (F60, F120): crowds are cut off with the picture, not faded.
- **F180 to F209 freeze**: riser peaks at F194, then **near-silence F195 to F209** (bed at 3%, no SFX). The gap is what makes the drop land.
- **F210**: bass hit + bed drop on CHASE YOUR OWN GREATNESS.
- **F265 to F299**: whoosh building to F297 under the freeze-to-figure morph.
- **F300**: logo impact + sub layer.

## Event table

| Frame | Time (s) | Hold / beat | Sound | Source file | In (s) | Len (s) | Gain dB |
|---|---|---|---|---|---|---|---|
| F0 | 0.000 | H1 sneaker squeak, take-off (title + first still on screen) | sq1 | `freesound-71224_30-sneaker-squeaks.mp3` | 4.655 | 0.35 | -3 |
| F5 | 0.167 | H2 ball bounce | bnc | `mixkit-2085_basketball-bouncing.wav` | 0.100 | 0.30 | -9 |
| F10 | 0.333 | H3 squeak | sq1 | `freesound-71224_30-sneaker-squeaks.mp3` | 5.095 | 0.30 | -9 |
| F15 | 0.500 | H4 ball hits floor (beat) | gnd | `mixkit-2083_ball-hitting-ground.wav` | 0.230 | 0.40 | -3 |
| F20 | 0.667 | H5 squeak | sq2 | `freesound-88502_sneaker-squeak-rubber.mp3` | 7.000 | 0.35 | -9 |
| F25 | 0.833 | H6 bounce | bnc | `mixkit-2085_basketball-bouncing.wav` | 0.100 | 0.30 | -10 |
| F30 | 1.000 | H7 squeak (beat) | sq1 | `freesound-71224_30-sneaker-squeaks.mp3` | 4.385 | 0.30 | -3 |
| F35 | 1.167 | H8 floor tap | gnd | `mixkit-2083_ball-hitting-ground.wav` | 0.230 | 0.35 | -10 |
| F40 | 1.333 | H9 ball over the rim: rim hit (win moment) | rim | `mixkit-2093_basketball-hard-hit.wav` | 0.085 | 0.40 | -1 |
| F45 | 1.500 | H10 swish through the net (beat) | swish | `freesound-518048_basketball-net-swish.mp3` | 5.030 | 0.70 | 0 |
| F45 | 1.500 | H10 net layer | net | `mixkit-2084_basketball-hitting-net.wav` | 0.155 | 0.50 | -5 |
| F47 | 1.567 | H10-11 crowd erupts, hard-cut at F60 with the picture | cheer | `mixkit-462_huge-crowd-cheering-victory.wav` | 1.230 | 0.43 | -5 |
| F50 | 1.667 | H11 landing squeak | sq2 | `freesound-88502_sneaker-squeak-rubber.mp3` | 4.640 | 0.30 | -8 |
| F55 | 1.833 | H12 loose ball | bnc | `mixkit-2085_basketball-bouncing.wav` | 0.100 | 0.15 | -12 |
| F60 | 2.000 | H1 shoe slide into the serve (beat, hard cut) | clay | `freesound-479289_claycourt-slide.mp3` | 93.840 | 0.45 | -4 |
| F65 | 2.167 | H2 slide | clay | `freesound-479289_claycourt-slide.mp3` | 109.645 | 0.30 | -10 |
| F70 | 2.333 | H3 slide | clay | `freesound-479289_claycourt-slide.mp3` | 119.455 | 0.30 | -11 |
| F75 | 2.500 | H4 racket pop at contact (beat) | pop | `freesound-338122_tennis-ball-being-hit.mp3` | 4.040 | 0.60 | 0 |
| F75 | 2.500 | H4 pop layer | pop2 | `freesound-710041_tennis-ball-hit.mp3` | 0.475 | 0.35 | -7 |
| F80 | 2.667 | H5 ball thwock, far court | pop | `freesound-338122_tennis-ball-being-hit.mp3` | 7.845 | 0.40 | -9 |
| F85 | 2.833 | H6 slide, follow-through | clay | `freesound-479289_claycourt-slide.mp3` | 13.430 | 0.40 | -9 |
| F90 | 3.000 | H7-12 crowd reaction (beat), hard-cut at F120 | clap | `mixkit-362_stadium-crowd-light-applause.wav` | 4.100 | 1.00 | -4 |
| F105 | 3.500 | H10 crowd swell layer (beat) | cheer | `mixkit-462_huge-crowd-cheering-victory.wav` | 5.370 | 0.50 | -11 |
| F118 | 3.933 | riser: inaudible start, builds F150, peaks F194 | riser | `mixkit-790_cinematic-trailer-riser.wav` | 0.000 | 2.57 | -3 |
| F120 | 4.000 | H1 starter gun (beat, hard cut) | gun | `freesound-452815_cap-gun-bang.mp3` | 0.020 | 1.00 | 0 |
| F120 | 4.000 | H1-12 spikes / feet under the drive phase | feet | `freesound-250538_group-running-concrete.mp3` | 1.000 | 2.00 | -9 |
| F135 | 4.500 | H4 breath (beat) | breath | `freesound-609482_running-breathing-panting.mp3` | 1.660 | 1.50 | -9 |
| F165 | 5.500 | H10 roar at the line (beat); dies out by F194 | roar | `mixkit-3022_stadium-joy-shouting-crowd.wav` | 5.340 | 0.97 | -2 |
| F210 | 7.000 | DROP: bass hit on CHASE YOUR OWN GREATNESS | bass | `mixkit-2299_short-bass-hit.wav` | 0.050 | 1.10 | 0 |
| F297 | 9.900 | frozen sprinter -> brand figure (whoosh peaks F297, starts ~F265) | whoosh | `mixkit-1492_cinematic-whoosh-fast-transition.wav` | 1.050 | 1.33 | -3 |
| F300 | 10.000 | end card: logo impact | logo | `mixkit-2900_movie-logo-intro-impact.wav` | 4.420 | 2.00 | -2 |
| F300 | 10.000 | end card: sub layer under the logo hit | bass | `mixkit-2299_short-bass-hit.wav` | 0.050 | 1.10 | -5 |

## Known soft spots

- **Spikes are a bed, not per-hold hits.** No free CC0/Mixkit recording of track spikes; the feet layer is a group running on concrete (Freesound 250538). An individual spike crunch per hold would be better if a clean one turns up.
- **Starter "gun" is a cap gun** (Freesound 452815). That's what a starter pistol fires, so it reads right, but it's a little thin. Layer the bass hit under it if it needs weight.
- **Tennis crowd is generic stadium applause**, not tennis-specific polite applause plus a roar.
- I haven't listened to anything: placement, levels and timing are measured, not auditioned. The mix needs one listen on phone speakers before export. The likely fixes are the sneaker-squeak level (the 30-squeak file varies) and whether the clay slides read as slides at 6 images/s.

## Doing it in CapCut instead

Import `sfx_stem_BAKE_12s.wav` at F0 on its own track. It's already frame-placed. To re-place one sound: the source files are in `src/`, and the table gives the frame, the in-point inside the file and the gain. Each sound's transient sits at its In (s), so align that point to the frame.
