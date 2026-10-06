# Chasing Greatness: every cut, measured (2026-10-06)

This covers 9 renders, which come down to 6 distinct designs (the "boltaudio" files are audio-only variants of v3). Numbers are from `runs/2026-10-05-chasing-greatness/2026-10-06.json`. Blur is footage-only (F0-F179), 0 = sharp. Hook = motion (TI) in the first 1.5s. None of these has been posted, so there's no audience data yet.

| Cut | Look | Blur | Loss to IG proxy | Hook motion | Saturation | True peak |
|---|---|---|---|---|---|---|
| FALLBACK stock | violet duotone, stop-motion, dark | 4.94 | 0.30 | 6.2 | 9.2 | 0.0 (clips) |
| v1 real | violet duotone, stop-motion | 8.62 | **0.55** | 11.1 | 14.2 | 0.0 (clips) |
| v2 editorial | desaturated, stop-motion, paper cards | 9.87 | 0.11 | 11.7 | **4.2** | 0.0 (clips) |
| v3 framed | real-time, 16:9 window on paper | **6.12** | **0.04** | 16.5 | 7.4 | -1.4 (Bolt-audio variant) |
| v3 full-bleed | real-time, 9:16 crop | 10.55 | 0.09 | 33.5 | 24.1 | -1.4 (Bolt-audio variant) |
| **v4 full-bleed + whips** | v3 full-bleed + whips/punches/flash | 10.63 | 0.07 | **38.4** | 23.9 | -1.4 |

## Pros and cons

**FALLBACK stock (licensed stock, violet duotone).**
- Pros: zero rights risk. The sharpest footage of the set, because it comes from clean 1080p/4K stock. Fully on the old dark brand palette.
- Cons: the weakest hook by far (TI 6.2, no detected cuts). Anonymous athletes, so there's no "that's MJ" recognition. Dark (luma 22-46) reads murky on a phone. The audio clips at 0.0 dBTP.
- Verdict: insurance only. Post it if Rights Manager kills the real cut.

**v1 real (duotone, stop-motion).**
- Pros: real athletes. Tight, rhythmic 5-frame holds.
- Cons: the duotone erases the jerseys, so recognition dies, and the duotone is the main thing worth having. Biggest compression loss in the set (0.55). Soft (8.6). Clips.
- Verdict: dead. It has every cost of real footage and none of the benefit.

**v2 editorial (desaturated, stop-motion, paper cards).**
- Pros: it introduced the light paper end card and the italic Inter Tight type, both of which carry forward. Its "Chase your own greatness" card is the most legible of the dark/light cards.
- Cons: saturation 4.2 is near-grey, so athletes are recognisable only by silhouette. Stop-motion halves the motion against real time. Soft (9.9). Clips.
- Verdict: superseded by v3/v4. Keep its type and cards, drop its grade and stop-motion.

**v3 framed (real-time, uncropped window).**
- Pros: the sharpest real footage (6.1, about 42% sharper than full-bleed) because the picture is shrunk, not enlarged. The lowest compression loss (0.04). The most "editorial" and the closest to the vetted.cv reference.
- Cons: the footage fills only about a third of the screen (a 1080x608 window on a 1920 frame), so it's small on a phone. Broadcast graphics show (score bug, NBC, timer). Half the hook motion of full-bleed. The title sits across the window edge.
- Verdict: the right pick if crisp and honest beats immersive. Weaker as a cold-reach hook.

**v3 full-bleed (real-time, 9:16 crop).**
- Pros: fills the screen, natural colour (saturation 24), strong hook motion (33.5), Bolt's broadcast audio in sync.
- Cons: the softest family (10.5). Bolt is SD stretched about 4x. Tennis is static mid-section (TI 9.8).
- Verdict: superseded by v4.

**v4 full-bleed + whips (current pick).**
- Pros: the highest hook motion (38.4). The whips lifted the flat tennis stretch (TI 9.8 to 16.1). The audio is compliant (-1.4 dBTP, -14 LUFS). The flash to paper replaces v3's snap.
- Cons: **crispness did not improve**. 10.63 vs v3's 10.55, so grain-off and CAS changed nothing measurable (R-01). The whip and punch frames are soft by design. Whether whips read premium or template-y next to the editorial reference is a taste call the numbers can't make.
- Verdict: post this one once the source is upgraded. The only lever left for sharpness is native HD/4K files, which would put full-bleed near framed's 6.1.

## What the layer learned (see LEDGER.md)

1. Sharpness comes from the source and the crop, not from filters or AI upscaling (R-01, R-02).
2. Grain and duotone are what Instagram's compression destroys (R-03).
3. Every SFX-only bake clips at 0.0 dBTP, so normalise before posting any of them (R-04).
4. Natural colour carries athlete recognition (R-05).
5. Hook motion ranking is measured. Whether it predicts the 3s hold is untested until two cuts are posted (R-06).

## Next measurement

Post v4 by hand, then log it with `/posted`. At 24h and 7d, pull reach, 3s hold, average watch time, saves and shares into `runs/2026-10-05-chasing-greatness/insights-<date>.json`. That is the first audience data point. With two posted cuts (for example v4 against framed), R-06 can be tested instead of assumed.
