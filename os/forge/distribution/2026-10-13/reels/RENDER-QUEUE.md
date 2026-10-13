# Render queue (morning, once the fleet is done and C: free >= 1.5 GB)
Take the build lock first (runtime/overnight/2026-10-12/locks/build.lock), render ONE at a time, release it after each.
Run from any directory (no cd needed). Each is a single line:

1. R1 clock (not rendered; the one early render had a CTA line that was removed, so it was deleted):
   npx --prefix C:/Users/lionelke/Downloads/JARVIS/jarvis-reels remotion render C:/Users/lionelke/Downloads/JARVIS/jarvis-reels/src/index.ts CdClock C:/Users/lionelke/Downloads/JARVIS/os/forge/distribution/2026-10-13/reels/out/cd-clock.mp4 --concurrency=1 --x264-preset=veryfast
2. R2 no API: ALREADY RENDERED and frame-checked: out/cd-noapi.mp4 (1080x1920, 23.85s, 3 frames read, no clipping, no CTA). Re-render only if you edit src/cdReels.ts: same command with CdNoApi / cd-noapi.mp4.
3. R3 early warning (not rendered):
   npx --prefix C:/Users/lionelke/Downloads/JARVIS/jarvis-reels remotion render C:/Users/lionelke/Downloads/JARVIS/jarvis-reels/src/index.ts CdEarlyWarning C:/Users/lionelke/Downloads/JARVIS/os/forge/distribution/2026-10-13/reels/out/cd-earlywarning.mp4 --concurrency=1 --x264-preset=veryfast
4. R4 defense data reel: WAITING on os/forge/ventures/defense-intel/prototype/data (empty at 00:10; cd-defense worker is on it). When it has real award rows: add a CD_DEFENSE props object to jarvis-reels/src/cdReels.ts (stat scenes, each with the award id + date in `source`), register it in Root.tsx next to the other Cd compositions, then render with composition id CdDefense. No CTAs, no offer.

After rendering: extract frames at start, middle, end (ffmpeg -ss N -i file -frames:v 1 out.png) and look for clipped text. Text falls back to Arial if the local Space Grotesk/Inter faces do not load; layout was clean in that case.
