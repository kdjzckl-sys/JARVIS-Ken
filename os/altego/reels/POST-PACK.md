# @altdotego post pack (v1 2026-10-08, v2 2026-10-09)

**v2, 2026-10-09: the posting order, captions and tags now live in one place.** The plan of record is `os/altego/marketing/2026-10-09-to-15-slate.md`. Its data is `os/altego/marketing/plan-14d.json`.

- **The files are in `Downloads/altego-post-pack/`** (it exists now), named `dNN-<lane>-<slug>.mp4` in posting order. Each one is a COPY: the originals below stay put. `README.txt` there has each reel's caption, cover, `?via=` tag and register line.
- **To rebuild it:** `python -I os/altego/marketing/postpack.py [--day1 YYYY-MM-DD]`.

What changed from v1:
- **Cadence:** 3 reels a day, one per lane. D2C and meme go on @altdotego. The founder lane goes on Kenneth's personal IG (his call, 10-09).
- **Tags:** @altdotego tags now follow posting order (`daily.py`), not the file numbers below.
- **Registering:** each reel goes through `daily.py post`, which replaces `/posted`.
- **Captions:** rewritten in the unflinching register.

**The gate is unchanged: post after the web deploy is live** (integ/gtm @ 3225d8d). It was still not live when checked on 10-09.

## Inventory (finished cuts)

| v1 # | File (original) | Lane | Grade | Length |
|---|---|---|---|---|
| 1 | `2026-10-07-launch-interactive/altego-launch-interactive_1080x1920.mp4` | D2C (pinned anchor) | dark | 39.6s |
| 2 | `2026-10-08b-which-one/which-one_1080x1920.mp4` | meme | light | 18.0s |
| 3 | `2026-10-08b-sage-and-innocent/sage-and-innocent_1080x1920.mp4` | meme | light | 17.0s |
| 4 | `2026-10-08-receipts/receipts_1080x1920.mp4` | D2C | light | 15.0s |
| 5 | `2026-10-08b-rebel-texts/rebel-texts_1080x1920.mp4` | meme | light | 17.0s |
| 6 | `2026-10-08-creator-unfinished/creator-unfinished_1080x1920.mp4` | meme | dark | 15.0s |
| 7 | `2026-10-08b-sage-research/sage-research_1080x1920.mp4` | meme | light | 16.8s |
| 8 | `2026-10-05-chasing-greatness/pagani/preview/REAL-athlete_cut_v5-fullbleed_pop_1080x1920_30fps.mp4` | held (L3; rights) | n/a | 12.0s |
| 9 | `2026-10-08-shadow-pairs/shadow-pairs_1080x1920.mp4` | D2C | dark | 15.0s |
| 10 | `2026-10-08-jester-quiet-car/jester-quiet-car_1080x1920.mp4` | meme | dark | 15.0s |
| 11 | `2026-10-08-sovereign-plan-changes/sovereign-plan-changes_1080x1920.mp4` | meme | dark | 15.0s |
| 12 | `2026-10-08b-explorer-stay/explorer-stay_1080x1920.mp4` | meme | dark | 22.0s |
| 13 | `2026-10-07-gym-split/out/altego-gym-split_1080x1920.mp4` | meme | dark | 15.0s |

Not in the pack: **launch-brag**. Do not post it. Its end card shows the URL, and it says "about 10 minutes".

## Changes made 2026-10-08 (PRISM, v1)

- **Claims fixed** (re-rendered; the old cuts are in each reel's `old/`):
  - jester: "reads how you behave, not how you describe yourself" was false, because Astra scores written answers and dilemma choices. Now "reads the pattern, not the label you'd pick."
  - creator: "a plan with dates" became "as a week-by-week plan", which is what Higher-Self builds.
  - sovereign: "placed in a House with people built like you" became "Your archetype has a House. Standing there is earned." The old line leaned on the app's fake "47 active members" (see the app bug below).
- **Loudness:** the 10-08 batch played at -16.0 to -16.7 LUFS. All five are now -14.1 to -14.2 LUFS, with true peak -2.8 to -3.0 dBTP, matching the 08b batch. The video stream was copied untouched.
- **App bug found (not fixed here):** every Brotherhood House card in the app tells real users "47 active members. House standing: rising." (alt-ego-app.html ~6190 and ~12111). That's fabricated social proof. It needs its own fix and its own gate. It now also gates receipts (Day 3) and the Day 14 Brotherhood D2C slot.
