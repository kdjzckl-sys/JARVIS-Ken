# Reel review queue

One folder per reel: `<id>/{spec.json, reel.mp4, status.json}`.
Written by `jarvis-reels/enqueue.mjs`, read by the cockpit `/reels` pane.
Rendered MP4s and in-flight reels are gitignored; the folder structure is kept.
