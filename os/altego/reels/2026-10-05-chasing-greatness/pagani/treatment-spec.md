# Stop-motion treatment spec

This applies to **any** footage, whether the stock fallback or Kenneth's real-athlete clips. Timing comes from `../midas/beat-sheet.md` (120 BPM, 30fps timeline). The on-box version is `build/treat.py`; each step below says how to do it by hand in CapCut.

## The numbers

| Parameter | Value | Why |
|---|---|---|
| Timeline | 30fps, 1080x1920, 360 frames (12.0s) | Midas grid |
| Stop-motion rate | **6 images per second = every image held 5 frames** | 5 frames divides the 15-frame beat into exactly 3 holds. The brief's 8fps gives a 4/4/4/3 pattern that drifts off the beat (Midas's correction). |
| Holds per sport | 12 (60 frames) | Basketball F0 to F59, tennis F60 to F119, sprint F120 to F179 |
| Sampling | One source frame per hold, at an exact time. Spacing can be uneven: compress the shot, stretch the reaction | Stop-motion is a picked sequence of moments, not a speed effect |
| Crop | 9:16 from the source height, reframed **per hold** to follow the subject | A reframe that jumps from hold to hold reads as part of the style, not an error |
| Tone (before duotone) | contrast 1.30, brightness -0.02, gamma 0.92 | Silhouettes go solid. Highlights are pulled down so white text holds on the brightest area |
| **Duotone** | luminance mapped linearly: black to **#06070B** (reel background), white to **#9D7FFF** (brand violet) | One ink, one accent. Gold is saved for the end-card tagline (brand rule: gold once per composition) |
| Text contrast check | white title over the brightest duotone value (#9D7FFF): about 3.3:1 | Passes WCAG large-text 3:1. Title is Michroma at ~70px+ |
| **Grain** | luma-only noise, strength 16, temporal + uniform. Applied **after** the holds, so it changes on every frame | The picture stutters at 6 images/s while the grain keeps moving on every frame. That contrast is what makes it look like film rather than a frozen video |
| Vignette | angle PI/4.5 | Pulls the eye to the centre title |
| Cuts | **Hard cuts only**, on the downbeat: F60, F120, F180, F210, F300 | No dissolves between sports. The locked title over changing footage carries the continuity |
| Freeze F180 to F209 | Last sprint hold is held. F180 to F194: blend toward #06070B, 0 to about 50%. **F195: hard drop to #06070B.** Grain continues on the black | Matches the audio: riser peaks F194, near-silence F195 to F209 |
| Title | CHASING / GREATNESS, Michroma, paper #F2EFFA, widest line 720px, centred x540 y960, locked F0 to F199, alpha fade to 0 over F200 to F209 | Midas: it must not move a pixel across the cuts |

## Where the win frames land (fallback cut)

| Sport | Source times per hold (s) | Win frame |
|---|---|---|
| Basketball (Mixkit 2274) | 4.000, 4.167 … 5.833 (even 1/6s steps) | hold 9 = F40 ball over the rim (5.33s), hold 10 = F45 through the net (5.50s), on the beat |
| Tennis (Pexels 10340707) | 2.60, 3.13, 3.47, **3.63**, 3.80, 3.97, 4.13, 4.60, 5.10, 5.60, 6.10, 6.60 | hold 4 = **F75** racket contact, on the beat. Holds 8 to 12 = the held stare (no celebration exists in free stock) |
| Sprint (Mixkit 8983) | 14.167 … 16.000 (even 1/6s steps), crop centre moving 0.24 to 0.55 of the frame width | hold 10 = **F165** full stride (where the tape would be). Hold 12 (16.00s, both runners airborne) = the freeze still and the cover |

## Doing it by hand in CapCut (for Kenneth's real-athlete clips)

1. Project settings: 1080x1920, **30fps**.
2. For each sport, scrub the source to the 12 moments you want (`slots.md` says which must be where) and use **Freeze** (or export a still) on each one. Set every still to **0.17s = 5 frames**. Twelve stills make 60 frames.
3. Canvas: **Fill**, then drag/scale each still so the body sits in the centre third. Different framing per still is fine; that's the style.
4. **Duotone**: Adjust, Saturation -100, Contrast +30, Highlights -10. Then add a **Filter** or **Overlay** layer: a solid #9D7FFF layer set to blend mode **Screen** at about 85% over a #06070B base, or use CapCut's "Duotone" effect if your version has it, with shadow #06070B and highlight #9D7FFF. Do this once on an adjustment layer covering F0 to F179 so all three sports match.
5. **Grain**: Effects, Film Grain (or "Noise"/"VHS" set low) on one adjustment layer covering F0 to F209, at about 20%. It has to animate per frame, so don't use a still grain overlay.
6. Freeze: duplicate the last sprint still for F180 to F209. Opacity keyframe on a #06070B solid above it: 0% at F180, 50% at F194, **100% at F195**.
7. Or skip steps 4 to 6: run `build/treat.py` on your clips (put them in `clips/`, edit the times in `SPORTS`), which renders the treated 60-frame clips exactly to this spec.
