# Breakdown: Nick Saraev, "AI automation is just like any other business" (consultancy / example)

- **URL:** https://www.youtube.com/watch?v=On_DVAjnkRY
- **Creator:** Nick Saraev (@nicksaraev)
- **Status:** busy. Not watched this run, so nothing below describes its content.

## What happened

1. **First attempt:** watch.py exited 4. The box was below its RAM floor (483 MB free against 600 MB needed).
2. **One retry, about 60 s later:** it got past the RAM check, then waited the full 25 minutes for another job's watch lock and gave up ("waited 25 min for another watch job").

Per the run rules there was no third try. No transcript, hook frames or shots exist for this video, so no techniques, eye-pop score or replicability call are given. The numbers in the study brief weren't re-read this run.

## To finish it

When the box has more than 600 MB free and no other watch job holds the lock, run:

`py -3.14 bin/auctus/reels/watch.py "https://www.youtube.com/watch?v=On_DVAjnkRY"`

The busy stub at `os/auctus/content/reels-lab/watch/youtube-On_DVAjnkRY/watch.json` doesn't block a rerun, because the script only skips folders marked `status: ok`.
