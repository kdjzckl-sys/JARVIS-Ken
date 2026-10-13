# Worker: cd-reels (founder-page reels for the cyber and defense ventures: scripts, renders, captions)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\cd-reels.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first; §3 build lock is binding for every render).
Deadline: 05:15 ET 10-13.

## Kenneth's ask (10-12, ~23:50 ET)
"Build reels, market it, distribute it. I'm going to be posting the reels on my founder page, not on any other page."
Kenneth posts every reel himself. You never publish (no Instagram/LinkedIn MCP publish, no uploads).

## Read first
- `C:\Users\lionelke\.claude\projects\C--Users-lionelke-Downloads-JARVIS\memory\project_reels_video_content.md`,
  `...memory\feedback_content_visual_defaults.md` (dark/cinematic; founder lane = personal IG; cadence),
  `...memory\project_ugc_playbook_pattern_libraries.md`, `docs/ugc-content-playbook.md` (skim the hook patterns).
- `jarvis-reels/README.md` and `.claude/commands/reel.md`: the on-box Remotion pipeline.
- Venture positioning (sibling workers write these tonight; re-check before final captions):
  `os/forge/ventures/warrant/launch/POSITIONING.md`, `os/forge/ventures/defense-intel/POSITIONING.md` and `.../data/`.
  Until they exist, use `os/forge/research/cyber-2026-10/19-*.md` and the scout brief
  `JARVIS/wiki/raw/agents/berkshire/2026-10-09-ai-native-defense.md` (wedge 2).

## Build (outputs in `C:\Users\lionelke\Downloads\JARVIS\os\forge\distribution\2026-10-13\reels\`; checkpoint after each)
1. `PLAN.md`: 9 reels (3 days x 3). Mix them: 3 founder talking-head (Kenneth films; hook, 25-40s script, shot list,
   on-screen text); 3 faceless data/motion reels rendered on-box (e.g. the CRA reporting clock, the day's top DoD awards from
   the defense prototype's real data, "what a 24h early warning means"); 3 build-in-public screen recordings (Kenneth records;
   exact shot list of what to show). Each reel gets a hook in the first 1.5s, the source for every on-screen claim, the cover
   frame text, an Instagram caption + hashtags, and a LinkedIn-native variant caption.
2. Renders: at least 3 faceless reels as MP4, 1080x1920, ≤45s, in the jarvis-reels Remotion project (new compositions; don't
   break existing ones). Before each render: free disk ≥1.5 GB and commit headroom ≥1.5 GB (check with PowerShell), then take
   the build lock per RULES.md §3, render ONE at a time at low concurrency, and release the lock. If headroom never clears,
   render key frames as PNG storyboards instead and write `RENDER-QUEUE.md` with the exact one-line command per reel for the morning.
   Verify each MP4 you produce: read 3 extracted frames (start, middle, end) and check for no clipped or overflowing text.
3. `captions.md`: every caption and cover text in one copy-paste file, in posting order.
Run the slop scorer (`/slop`; script under `bin/`) on every script and caption.

## Hard limits
- No fabricated numbers: any data on screen comes from a sourced file or the defense prototype's `data/` (cite the award id/date).
- WARRANT copy obeys the banned-claims list in `os/forge/research/cyber-2026-10/19-landing-copy-deck-cra.md` (no SLA, no
  "we file for you", no fines figures, no competitor names).
- No Higgsfield or other paid generation. No stock footage you can't license. Never touch Alt. Ego or Auctus reel folders.
