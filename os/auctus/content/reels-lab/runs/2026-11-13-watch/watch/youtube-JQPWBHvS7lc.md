# Watch: youtube-JQPWBHvS7lc, "FREE Zoom + Highlight Preset for Screen Recordings in Premiere Pro" (KYLER HOLLAND)

- **URL:** https://www.youtube.com/watch?v=JQPWBHvS7lc
- **Kind / lane:** craft/tutorial · screen-recording zoom and highlight
- **Status: busy.** It wasn't watched, so this file has no breakdown.

## What happened

1. **First run, 2026-11-13 22:08 ET:** `watch.py` exited 4 with `"530 MB free RAM"`, below the 600 MB floor.
2. **One retry about 60 s later, 22:09 ET:** it queued on the shared watch lock behind other agents' watch jobs. Other folders were being written to `watch/` at the same time. At about 22:34 ET it gave up with `watch: waited 25 min for another watch job; giving up (rerun later)` (exit 1).
3. The rule allows one retry, so it's recorded as busy. It wasn't run a third time, and no cookies or login were used.

The `watch/youtube-JQPWBHvS7lc/` folder has only the busy `watch.json` and an empty `_tmp/`. There's no transcript, hook.png or shots.png.

## Numbers

These come **from the workflow brief** (yt-dlp, logged out, 2026-11-13) and weren't re-read in this run: 13,576 views · 576 likes · 29 comments · channel 301K subscribers · 9:54 · uploaded 2024-03-14. Per the brief, it links to the creator's preset store.

## What's still open

The brief says what the video covers: changing the keyframes and animation speed, feather and drop shadow, highlighting several boxes at once, and saving the preset. **None of that is verified here.** No techniques, timestamps or taught rules are recorded, because they couldn't be seen or heard.

To finish it, rerun when the box is quiet:

`py -3.14 bin/auctus/reels/watch.py "https://www.youtube.com/watch?v=JQPWBHvS7lc"`

It's 9:54, under the 25-minute cap. Its transcript will carry the taught rules, and the ffmpeg equivalents of each Premiere step (`zoompan`/`crop` keyframes, `boxblur` feather, `drawbox` plus a shadow layer for the highlight) can be written from that.
