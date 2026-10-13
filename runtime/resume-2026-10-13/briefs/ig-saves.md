subagent_type: ferrari
description: Reels from Kenneth's IG saves

# RESUME RUN -- read this block first

This task was started earlier on 2026-10-13 by an in-session agent. The machine REBOOTED at 16:17 ET and killed it mid-task.
JARVIS (session jarvis-1e) is restarting it at ~16:40 ET on Kenneth's instruction: "continue the thread of the overnight threads,
the threads we were working on today, the prism thread today, etc in parallel. You have permission to work on your own."
That instruction covers resuming this task. It grants nothing the original brief below did not already grant.

## Resume rules
1. FIRST inventory the partial work listed under "What survived" below. Continue from it. Do not redo finished steps.
   Do not delete or overwrite a partial file before reading it.
2. Keep a progress file at `runtime/resume-2026-10-13/progress/ig-saves.md`. Line 1 is `STATUS: RUNNING`, `STATUS: DONE`
   or `STATUS: BLOCKED - <reason>`. Below it, append one line per finished step (time, what, file). Create it before
   any other work and update it as you go, so a second restart can pick up from it.
3. Box state now: C: has ~11 GB free (the reboot reclaimed space; any "1.4 GB" figure in the brief below is stale,
   but still check before writes over 500 MB). RAM is the tight resource: about 2.5 GB free with up to 7 sibling
   agents running. Before any heavy process (Remotion render, faster-whisper, a browser, proxy.py, large pandas,
   parallel downloads), check free RAM with
   `powershell -NoProfile -Command "(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB"` and run it
   only at 1200 MB or more. If lower, wait 2 minutes and re-check, up to 3 times, then do the light work
   and note what was skipped. One heavy process at a time, and never leave one running when you finish.
4. Heavy siblings running right now: anvil reel-studio (Remotion renders), stark FRIDAY (faster-whisper),
   berkshire (price pulls), two ferrari lanes (yt-dlp, keep to one process each). Do not touch their files.
5. When finished, set line 1 of the progress file to `STATUS: DONE` (or BLOCKED with the reason), then report back
   to JARVIS as the brief below asks.

## What survived
- Nothing from the first run reached the repo (no brief, no v2 template). Start fresh.
- aston's Auctus study has LANDED since the brief was written: `os/auctus/content/2026-10-13-reel-templates-v2.md` and `os/auctus/reels-lab/FINDINGS.md` (379 posts, 11 accounts). Read them for cross-checks; never write there.
- A second ferrari lane (25-40 career changers, writing `os/altego/marketing/2026-10-13-career-changers-25-40.md`) runs alongside you. Don't write its file.

---

# ORIGINAL BRIEF (verbatim from the run that died)

Kenneth's instruction, verbatim (2026-10-13): "find the reels based on the ones i saved." Context: his reel templates were built 10-12 (`os/altego/content/2026-10-12-reel-templates.md`: 8 Alt. Ego templates AE*, plus 5 Auctus AU*). The Alt. Ego set rests on the startup reels lab (`os/altego/startup-reels-lab/FINDINGS.md`, 222 posts scored against each account's own median). One piece was never done: the breakdown of the reference reel(s) Kenneth pointed at. The worker's best guess was @buildingwithandy's "which one are you, based on how you're wired", but only captions were on disk. Kenneth's answer is that the reference set is the reels he SAVED on Instagram.

## Where his saves are
- PRISM's sweep of his IG saves: `os/altego/ig-saves-2026-10-12/` (README.md, SERIES-PICK.md, FRAMEWORKS.md, BRAND-STORY-kobe.md, READING-LIST.md), its routed brief `inbox/routed/2026-10-12-ig-saves-prism.md`, and the matching work in `os/altego/marketing/2026-10-12-matching-audit.md` and `2026-10-12-content-brief-matching.md`. Find the raw list of saved items, with handles, links and captions, wherever the sweep sourced it from.
- If the full saved-reels list isn't on disk, say exactly what's missing. Don't guess what he saved.

## Task
1. From his saves, separate the reels saved as FORMAT references (how a reel is built) from the ones saved for information (frameworks, events, competitors).
2. For each format reference, break it down from the actual public post where you can reach it: hook (first 1.5s, verbatim), beat structure with timestamps, pacing (cuts per 10s), on-screen text style, founder on camera or not, CTA, length. Where only the caption is reachable, say so and break down only what's evidenced.
3. Find 5-10 comparable public reels per distinct format, scored the lab's way (against each account's own median, n reported, n<5 flagged as not evidence). Reuse the lab's scripts; don't modify the lab.
4. Fold the results into the Alt. Ego templates as `os/altego/content/2026-10-13-reel-templates-v2.md`. Do NOT overwrite the 10-12 file. Keep the accepted SERIES-PICK amendments: declarative "you're a [type] if…" hooks, 15s or under, text over footage. Keep the matching-audit risk: Instagram demotes "majority text" reels.
5. aston is concurrently studying Auctus-niche reels and writing `os/auctus/content/2026-10-13-reel-templates-v2.md` and `os/auctus/reels-lab/`. Don't write there. If any saved reel is an Auctus-relevant format, list it in a short "for aston" section of your brief instead.
6. Write your one brief to `JARVIS/wiki/raw/agents/ferrari/2026-10-13-saved-reels-breakdown.md`.

## Rules
- Public data only. No logged-in Instagram scraping, no follows, likes, comments or DMs. Nothing gets posted. Kenneth builds the reels himself; you support.
- Never fabricate a view count, timestamp or hook line. Every metric traces to a source row.
- The box is short on memory. Run collection one process at a time and never launch a browser. Use `py -I` for scripts that read downloaded data.

## Report back (under 250 words)
How many saves you found, how many were format references, the reference reel(s) identified (handle plus link), the 3 biggest changes to the templates with their evidence, file paths, and what was unreachable.
