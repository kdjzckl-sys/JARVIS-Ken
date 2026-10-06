# Reel lab ledger

The learning layer for Alt. Ego reels. `measure.py` does the deterministic measurement: ffmpeg only, no model, Class C. This file records what the numbers taught us. One finding per row, each dated and tied to the run it came from. A finding is replaced by a newer one, never edited away.

**What it can and can't learn today:** it measures craft (sharpness, compression loss, motion, colour, loudness). It has **no audience data**, because 0 reels have been posted. Reach, 3s hold, watch-through, saves and shares attach once a cut is posted and logged with `/posted`, then read from Instagram insights at 24h and 7d into `runs/<reel>/insights-<date>.json`. Until then, nothing here says what an audience prefers.

**How to read blur:** blurdetect, 0 = sharp. Compare cuts **within the same look**. Duotone, paper fill and grading change the score independently of real detail. "Loss" is blur on an x264 3.5 Mbps re-encode minus blur on the master. That re-encode is a stand-in for Instagram's transcode, not Instagram's actual encoder.

## Findings

| # | Date | Finding | Evidence (run 2026-10-06) | Use it |
|---|---|---|---|---|
| R-01 | 2026-10-06 | **Scale direction decides sharpness. Finishing filters barely register.** Shrinking footage (framed) beats enlarging it (full-bleed) by about 42%. | Footage blur: v3-framed 6.12 vs v3-fullbleed 10.55. v4 (grain off + CAS) 10.63, so no gain over v3. | Crispness = source resolution / crop factor. Don't spend time on sharpen or denoise. |
| R-02 | 2026-10-06 | **AI upscaling on a 1080p screen capture adds nothing visible.** | Real-ESRGAN x4plus (75 s/frame on the iGPU) and animevideov3 (~5 s/frame), side by side with lanczos on tennis + Bolt crops: no visible gain. | Skip upscalers. Get native HD/4K files. |
| R-03 | 2026-10-06 | **Grain + duotone is what compression destroys.** Natural grades survive. | Loss: v1 duotone 0.55, fallback duotone 0.30, v2 0.11, v3/v4 0.07-0.09, framed 0.04. | Keep grain off in anything headed to Instagram. |
| R-04 | 2026-10-06 | **SFX-only stems clip.** `sfx_stem_BAKE_12s.wav` peaks at 0.0 dBFS (sample and true peak), even with alimiter 0.89. Every cut that bakes it (fallback, v1, v2, v3 without Bolt audio) peaks at 0.0 dBTP. | ebur128 peak=true+sample on the stem. The Bolt-audio mixes are -1.4 dBTP. | Before posting any SFX-only cut: two-pass loudnorm to TP -1.5, like `bolt_audio.py`. |
| R-05 | 2026-10-06 | **Desaturation costs recognition.** The jersey colours (Bulls red, Jamaica yellow, Serbia red) carry who the athlete is. | Footage saturation: v2 4.2, framed 7.4, full-bleed 24.1. | Keep natural colour on athlete footage. |
| R-06 | 2026-10-06 | **Hook motion ranks: v4 > v3 full-bleed >> framed > stop-motion > stock.** | TI in the first 1.5s: v4 38.4, v3-fb 33.5, framed 16.5, v2 11.7, v1 11.1, fallback 6.2. Cuts in the first 3s: 16-17 vs 0-8. | Hypothesis, not yet a fact: more first-second motion holds the 3s view. Test it when two cuts are posted. |
| R-07 | 2026-10-06 | **Whips put energy into the static stretch.** Tennis was the low-motion section. | Tennis TI: v3-fb 9.8 -> v4 16.1. Sprint TI 9.5 -> 12.3. | Use transitions where TI drops, not everywhere. |
| R-08 | 2026-10-06 | **Measurement caveat.** scdet counts in-source camera edits and fast motion as cuts (full-bleed MJ shows 16 "cuts" in 2s). Whip and punch frames read as blur by design. | Cut lists in the run JSON. | Read the cut count as visual churn, not edit count. |

## Runs

- `runs/2026-10-05-chasing-greatness/2026-10-06.json`: 9 cuts, 6 sections each, plus contact sheets in `sheets/`. 33 min on-box.
