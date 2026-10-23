# Founder-reel B-roll: starting the test on the live site (2026-10-22)

`broll-start-test_1080x1920.mp4`: 1080x1920, 30fps, H.264, no audio, ~24s usable. Recorded from www.alt-ego.org/?h=quit as an iPhone-sized browser (events answered locally, so it never touched the funnel).

| Time | What's on screen | Use it for |
|---|---|---|
| 0-6s | Landing: "Take the test. Tell me where you'd quit." + gold "Start free" | ep24 shot 3 opener, ep41 hook C |
| 6-10s | Tap -> "Next: your questions" interstitial (light rain) | transition |
| 10-17s | Prompt 1 "I feel most like myself when I'm ___", answer typed live | ep24 shot 3 ("Building Alt. Ego"), ep41 "easiest question first" line |
| 17-24s | Prompt 2 appears | ep41 body |

Trim in CapCut. Your voice goes over it; this is B-roll, not the reel. Kenneth builds and posts the reel.

Re-record (the site changes, the footage should follow): `node os/altego/reels/2026-10-22-founder-broll/record.mjs [hook]`, with ffmpeg on PATH. Frames come from CDP screencast at device pixels, because Playwright's recordVideo draws a 432x768 page into the corner of a 1080x1920 frame.
