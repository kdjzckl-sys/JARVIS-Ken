# Segments in `screen-recording-2026-10-06.mp4`

Source: Kenneth's desktop capture, 1920x1200 at 30fps, 509.06s, with its own AAC audio. **That audio is never used.** No agent downloaded anything; the recording is the only footage source.

How these were found: a contact sheet at 1 frame every 2s across the full 509s, then 2 to 6 fps sheets around each candidate, then single frames with a pixel grid for crop coordinates. All times are **recording** seconds and were read off frames.

## Video picture inside the recording (cropdetect + eyeball)

| Segment | Picture rect (screen px) | What's around it |
|---|---|---|
| MJ (doc), Djokovic | x 0 to 1920, y 62 to 1138 (16:9, full-screen player) | YouTube controls/progress bar along the bottom edge on some frames. Crops stay at y ≥ 64 and ≤ 1136 |
| Bolt | x 240 to 1680, y 62 to 1140 (4:3 SD, pillarboxed) | Black pillars. At 418 to 425s, YouTube settings menus are open over the right of the picture |

## What's in the recording, by time

| Time (s) | Content |
|---|---|
| 0 to 13 | Windows Settings (Microphone); not footage |
| 14 to 146 | MJ documentary: 1998 Finals Game 6 "last shot," cut with interview |
| 124 to 132 | 1982 NCAA title game (UNC vs Georgetown), in the same doc |
| 146 to 206 | "The Last Shot vs Utah Jazz (1998)" again, in a small browser window (lower res, UI around it) |
| 216 to 410 | Paris 2024 men's singles gold-medal match highlights: Djokovic vs Alcaraz, celebrations, medal ceremony |
| 410 to 501 | Beijing 2008 men's 100m final (SD, NBC): start, race, celebration |

## Missing: the 1988 free-throw-line dunk

It is **not in the recording**. I checked every 2s across the whole file and ran finer sheets on all basketball sections. The only basketball is the 1998 last shot (twice) and the 1982 NCAA shot. The basketball slot uses the **1998 last shot**. To use the dunk, Kenneth needs to record it and drop it in; `build/real.py` takes new times in a minute.

## Peak frames chosen (12 holds per slot, 5 frames each)

### Basketball: MJ, 1998 Finals G6 (F0 to F59)

| Hold | Frame | Rec. time | Moment |
|---|---|---|---|
| 1 to 4 | F0 to F15 | 78.667, 78.833, 79.000, 79.333 | High-angle crossover on Russell, Russell going down |
| 5 to 6 | F20 to F25 | 79.667, 80.333 | Side angle, drive, Russell falls |
| 7 | F30 | 81.167 | Rising into the shot (from behind) |
| 8 | F35 | 81.500 | Ball above his head, release |
| **9** | **F40** | **82.833** | **Ball above the rim** (win frame, per beat sheet) |
| **10** | **F45 (beat)** | **83.167** | **Ball through the net** |
| 11 to 12 | F50 to F55 | 106.000, 106.500 | Both arms up, roaring (celebration close-up) |

Also in the recording, not used: the famous held follow-through "pose" on the overhead wide angle (~105.5 to 117s). It's too wide to read in 9:16.

### Tennis: Djokovic, Paris 2024 match point (F60 to F119)

| Hold | Frame | Rec. time | Moment |
|---|---|---|---|
| 1 to 3 | F60 to F70 | 361.000, 361.200, 361.400 | Rally, wide broadcast angle. Stop-motion crash-zoom onto Djokovic (far court) |
| **4** | **F75 (beat)** | **361.567** | **Match-point forehand, mid-swing** (confirmed by zooming the raw frame: red shirt, white shorts = Djokovic) |
| 5 | F80 | 362.200 | Alcaraz stretches, ball past him |
| 6 to 7 | F85, **F90 (beat)** | 364.000, 364.500 | Djokovic arms out, reaction |
| 8 | F95 | 365.600 | Roaring at the net |
| 9 to 10 | F100, **F105 (beat)** | 382.200, 382.700 | Hands over his face, then the scream (close-up) |
| 11 to 12 | F110 to F115 | 386.000, 388.700 | Drops to the clay, then **head down on the clay** |

### Sprint: Bolt, Beijing 2008 100m final (F120 to F179)

| Hold | Frame | Rec. time | Moment |
|---|---|---|---|
| 1 | F120 (beat, gun) | 424.900 | Start: field in the blocks/rising (no menu overlay at this time) |
| 2 to 9 | F125 to F160 | 446.000 to 449.150 (0.45s steps) | Wide tracking shot, Bolt pulling away |
| **10** | **F165 (beat)** | **449.733** | **Arms flung wide before the line** (cut to close-up) |
| 11 | F170 | 449.833 | Arms wide |
| **12** | **F175** | **449.933** | **Arms fully spread = the FREEZE still** (F180 to F209), the cover, and the start of the morph |

## Anything that looked wrong

- **Bolt is SD.** The 4:3 picture is 1440x1078 in the recording but is upscaled 480-line broadcast. The 9:16 holds are soft: wide holds are a 360x640 crop scaled to 1080x1920 (3x). Duotone and grain hide most of it, but it's the weakest-resolution section. A higher-res source of the same race would fix it.
- **Djokovic hold 4 is a 2.4x zoom** of a far-court player in a 1080p broadcast. It reads as a figure mid-swing, not as a face. That's deliberate (crash zoom), but it's soft.
- **Bolt's arms don't fit in 9:16.** His arm span is about 1350px of a 1440px picture. I tried a letterboxed band: it kept the "9.68 / OMEGA" timer and wind gauge in frame and made the image small. The final uses a full-bleed 552x980 box (x 659 to 1211, y 100 to 1080) that sits between the WR box, NBC bug, wind gauge and timer, so his arms run out of frame on both sides.
- **Broadcast marks still visible:** "NBA" on the stanchion in basketball hold 10, "PARIS 2024" signage and Olympic rings on the court wall in tennis holds 6 to 7, Olympic rings in the far-court wall on hold 1. Score bugs, the NBC bug and the OMEGA timer are cropped out.
- **The recording carries YouTube UI:** progress bars, a settings menu at 418 to 425s, and a different window at ~428 to 445s. None of it is inside any chosen crop.
