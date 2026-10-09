# Alt. Ego reels ledger

One row per finished reel. What it is, what it was built to test, and its verified specs. Nothing here has been posted by an agent; Kenneth posts by hand and logs it with `/posted`. Audience columns (reach, 3s hold, saves, shares) fill in only after that. Craft findings live in `reel-lab/LEDGER.md`.

Created 2026-10-08 by ferrari: this file did not exist when the 2026-10-08b batch was built, so it starts with that batch. The 10-08 batch (creator-unfinished, jester-quiet-car, receipts, shadow-pairs, sovereign-plan-changes) and launch-brag / gym-split are not backfilled here.

| # | Date | Reel (folder) | Hook (frame 1, native caption) | Hook type | World | Archetype(s) | Format | Length | LUFS / TP | Grade | Posted |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 08 | 2026-10-08 | `2026-10-08b-which-one` | four kinds of people who still haven't started. which one are you? pick before the last card. | identity (quiz) | Astra | Sage, Rebel, Explorer, Innocent | numbered list builds row by row, then all four + "comment your number. tag your 3." | 18.0s | -14.0 / -2.5 dBTP | light | no |
| 09 | 2026-10-08 | `2026-10-08b-sage-and-innocent` | every group chat has a Sage and an Innocent. one says it won't work. one says it can't fail. | identity (pair, tag-a-friend) | Brotherhood (Houses) | Sage vs Innocent | split screen, same beat top/bottom, ends on both Houses + mottos | 17.0s | -14.1 / -2.6 dBTP | light | no |
| 10 | 2026-10-08 | `2026-10-08b-explorer-stay` | you're an Explorer if you've moved to three cities in your head this month and unpacked in none. | identity | Higher-Self (pathway The Free) | Explorer | long: 3 cards, then a 7-phase pathway ladder, night sky to dawn | 22.0s | -13.9 / -2.5 dBTP | dark to dawn | no |
| 11 | 2026-10-08 | `2026-10-08b-rebel-texts` | you're a Rebel if "you should really start lifting" is the exact reason you never started lifting. | identity | Astra | Rebel | text thread types in bubble by bubble (pops in audio), then 2 cards | 17.0s | -13.8 / -2.5 dBTP | light | no |
| 12 | 2026-10-08 | `2026-10-08b-sage-research` | you're a Sage if you've watched more videos about starting than days you've actually started. | identity | Higher-Self (pathway The Seeker) | Sage | counter beat (hours researched 0 to 41, days started stuck at 0, then 0 to 1) | 16.8s | -14.0 / -2.5 dBTP | light | no |

**Batch rules applied (2026-10-08b):** identity hook 5/5 (H01 7.88x), contrarian 0/5 (H18 0.29x), original synthesized audio 5/5 (H14 2.99x), 15+ words on frame 1 5/5, light grade 4/5 (rule 4: dark 0.37x). All archetype names, shadows, pathways, Houses, mottos and reflection prompts are verbatim or close paraphrase from `ARCHETYPES` in `Alt.-Ego-/alt-ego-app.html`. The "41 hours" and "3 weeks later" are illustrative vignettes, not statistics.

**Verified per reel:** ffprobe 1080x1920, AAC audio stream present, duration matches the SEGS timeline, integrated loudness -14 +-0.2 LUFS, true peak <= -2.5 dBTP after AAC. Hook frame and at least one card rendered as stills and checked inside the IG safe area (y 330-1450, x 90-990); a contact sheet from the final MP4s was checked too.

**Build changes vs 10-08:** `common.mjs` takes a per-reel `SEGS` timeline (was a fixed hook + 4 cards + end); `render.mjs` writes `out/timeline.json` so `audio.py` puts kicks on the real cuts; `audio.py` loudness is now measure -> gain into a -3 dBFS limiter, iterated to within 0.3 LU -> loudnorm linear with the measured values (plain two-pass loudnorm fell back to dynamic mode and landed at -15.1, because the kick-heavy synth has ~18 dB crest); `build.sh` stops if C: has under 3 GB free.
