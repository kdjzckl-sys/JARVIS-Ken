# Worker: reels-scripts (Alt. Ego 4K reel plan, reel templates, 20 marketing scripts PDF, mic + tripod)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\reels-scripts.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first).

## Your task spec

Read in full, this is your job: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\briefs\reels-templates-marketing-scripts.orig.md`
(the brief of the agent that died at 23:09; it had already stalled once).

## Overrides (these beat the original)

1. **Timing.** Ignore "away until 21:30". Kenneth is asleep; deliver by 07:30 ET 10-13.
2. **Why the last run stalled:** it scanned for 4K files and hit iCloud Photos (93 GB of cloud-only placeholders). Search ONLY:
   `C:\Users\lionelke\Downloads` (top two levels), `C:\Users\lionelke\Downloads\altego-post-pack\`, `C:\Users\lionelke\Desktop`,
   `C:\Users\lionelke\Videos`, `C:\Users\lionelke\Downloads\JARVIS\os\altego\`, and the Google Drive connector search. Skip any file
   with the offline/recall-on-access attribute. Give each search a 2-minute timeout. If nothing turns up, say where you looked and move on.
3. **Order:** scripts first (they're the deliverable Kenneth asked to "print out"), then templates, then the 4K plan, then gear.
   Checkpoint after each.
4. PDF render follows RULES.md section 3 (build lock, own `--user-data-dir`).

## What the dead run left

A scratch search script only (`...\1c3b253d-...\scratchpad\find4k.ps1`; don't reuse it as is). No deliverables.
