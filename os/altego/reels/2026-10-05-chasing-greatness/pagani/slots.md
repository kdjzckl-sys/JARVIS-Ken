# Slot template for Kenneth's real-athlete clips

You source the clips (BRIEF.md, "Change 2026-10-05"). Agents don't download broadcast or league footage. Each slot below is fixed in frames and on the beat. Drop your clip in, pick 12 stills to the rules, and every other layer (title, treatment, SFX, cards, end card) already lines up.

Grid: 30fps, 120 BPM. One beat = 15 frames, one hold = 5 frames, 3 holds per beat. **Beats: F0, 15, 30, 45 | 60, 75, 90, 105 | 120, 135, 150, 165 | 180, 195 | 210 …** A "win frame on the beat" means that still starts on one of those frames.

## The four slots

| Slot | Frames | Holds | The clip must contain | Win frame must land on | Min source length | SFX already waiting there (`audio/sound-map.md`) |
|---|---|---|---|---|---|---|
| **1 Basketball** | F0 to F59 | 12 x 5f | The approach/take-off, then **the ball going through the rim** (dunk or game-winner), ideally followed by a reaction (hang, scream, teammates) | **Hold 9 = F40**: ball over or at the rim. **Hold 10 = F45**: ball through the net (beat). Holds 11 to 12: reaction | **2.0s** of continuous action around the make (1.3s before, 0.7s after). A 4 to 6s clip gives room to choose | squeak/bounce per hold, **rim hit F40, swish F45**, crowd from F47 |
| **2 Tennis** | F60 to F119 | 12 x 5f | **The winning shot** (serve/smash/passing shot) and then **the reaction**: fist, roar, dropping to the court | **Hold 4 = F75**: racket on ball (beat). Holds 1 to 3: the wind-up. **Holds 7 to 12 = F90 to F119**: the celebration | The shot plus the reaction. Usually two moments 1 to 4s apart in the source; take stills from both. Uneven spacing is the point | slides F60/65/70, **racket pop F75**, thwock F80, slide F85, **crowd F90** |
| **3 Sprint** | F120 to F179 | 12 x 5f | The drive phase into **the finish: chest through the tape/line**. The last still must be a clean mid-stride frame | **Hold 1 = F120** start of the run (gun). **Hold 10 = F165**: tape/line (beat). **Hold 12 = F175**: the freeze still | 2 to 3s of the final strides, or two pieces (the start for hold 1, the finish for holds 2 to 12) | **gun F120**, feet bed, breath F135, riser from F150, **roar F165** |
| **4 Freeze** | F180 to F209 | 1 still, held | Hold 12 from slot 3, held. Also the **cover** and the still the **morph** at F285 starts from | F180 freeze, F195 hard drop to #06070B | n/a | everything ducks. Riser peaks F194, near-silence F195 to F209 |

## How to cut a clip to 5-frame holds (CapCut)

1. Put the source clip on the timeline at its slot start (e.g. F0).
2. Find the **win frame** first and decide which hold it goes on (table above). Count backwards and forwards in steps to pick the other 11 moments. Steps can be uneven: compress the run-up, stretch the reaction.
3. At each chosen moment: **Freeze**, then set the freeze to 5 frames (0.17s), then delete the moving footage between freezes. Twelve freezes make exactly 60 frames. Check the clip end lands on F59 / F119 / F179.
4. Framing: Fill to 9:16 and scale/move each still so the body sits in the centre third (the title sits at y960 over it).
5. Apply the duotone and grain from `treatment-spec.md`, or put the source in `clips/`, set the 12 times in `build/treat.py`, and run it to get treated 60-frame clips.
6. Before export, check: **no readable league, team, sponsor or broadcast graphics** (the duotone won't hide a logo; crop it out). The bug in a broadcast corner is the most common miss.

## Rebuilding the morph from your freeze

The F285 to F299 morph (frozen athlete dissolves into the brand figure) is rendered from a still. To rebuild it from **your** slot-3 hold 12:

```
FREEZE_STILL="C:/path/to/your_hold_12.png" node os/altego/reels/2026-10-05-chasing-greatness/pagani/build/cards.mjs
bash os/altego/reels/2026-10-05-chasing-greatness/pagani/build/assemble.sh
```

The still must be 1080x1920 (export the freeze frame from CapCut). Then use `cards/morph_freeze-to-figure_F285-299_15f_STOCK-FREEZE.mp4` (re-rendered from your still, same name) at F285.

## Risk you've already accepted, stated once

Real, recognisable athletes from broadcast or league footage can draw a Rights Manager claim (mute or takedown), and a right-of-publicity complaint is possible because this is a brand account. That's why the stock **fallback** cut exists: `preview/FALLBACK-stock_cut_SFX-baked_1080x1920_30fps.mp4`. Both cuts share the same timing, SFX and cards, so swapping takes minutes, not a rebuild.
