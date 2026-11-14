# Watch: "How I Actually Edit Viral Videos" (Isaac, @isaacverse)

- **URL:** https://www.youtube.com/watch?v=ciAywjey0cY
- **Lane / kind:** craft / tutorial
- **Status: busy, not watched.** watch.py exited 4 (RAM guard) twice:
  - 22:08 ET: "468 MB free RAM"
  - 22:51 ET, the one allowed retry after the wait: "378 MB free RAM"
  - The box was running five or more other agents' watch jobs on the shared lock at the same time. Per the run rules, no third attempt. `os/auctus/content/reels-lab/watch/youtube-ciAywjey0cY/watch.json` holds only the busy record.
- **Numbers:** not read in this pass. watch.py stops before the metadata fetch when RAM is short. The figures in the run brief (799,354 views · 39,050 likes · 2,600 comments · 234K subscribers · 22:07 · uploaded 2025-07-13) come from the run's own logged-out yt-dlp read on 2026-11-13. This breakdown did not confirm them.

## What can and can't be said

Nothing below the title has been seen or heard. There is no first frame, beat map, pacing, text treatment, audio, CTA, technique list or taught rule, because inventing one would be a fabricated breakdown. The run brief says the video walks through a real Premiere timeline: rough cut, animations, zoom and VFX, typography presets, overlays, and a separate sound-design pass. That is the brief's summary, not something this pass verified.

## To finish it

Free RAM had recovered to 1,648 MB by about 23:00 ET, when the Nate Herk pacing recompute got the lock, so a rerun should clear the guard now. It wasn't run here because the run rules allow only one retry. When free RAM is above 600 MB and the watch queue is clear, run:

```
py -3.14 bin/auctus/reels/watch.py "https://www.youtube.com/watch?v=ciAywjey0cY"
```

The video is 22:07, under the 25-minute cap. On a long YouTube video, watch.py pulls captions first (whisper is the fallback), so the run is mostly the download plus the cut scan. Then rebuild this file from watch.json, transcript.txt, hook.png and shots.png. The two points the brief flagged are worth checking against the timeline:
- **A preset library,** so every reel shares one type, motion and overlay system. That maps to a fixed set of ffmpeg and ASS style presets for Auctus reels.
- **Sound design as its own pass** after the picture is locked.
