subagent_type: ferrari
description: Map 25-40 career-changer channels

# RESUME RUN -- read this block first

This task was started earlier on 2026-10-13 by an in-session agent. The machine REBOOTED at 16:17 ET and killed it mid-task.
JARVIS (session jarvis-1e) is restarting it at ~16:40 ET on Kenneth's instruction: "continue the thread of the overnight threads,
the threads we were working on today, the prism thread today, etc in parallel. You have permission to work on your own."
That instruction covers resuming this task. It grants nothing the original brief below did not already grant.

## Resume rules
1. FIRST inventory the partial work listed under "What survived" below. Continue from it. Do not redo finished steps.
   Do not delete or overwrite a partial file before reading it.
2. Keep a progress file at `runtime/resume-2026-10-13/progress/career-changers.md`. Line 1 is `STATUS: RUNNING`, `STATUS: DONE`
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
- Nothing reached disk. A research helper from the first run was mid-flight; its scratch dir is gone. Start fresh.
- A second ferrari lane (Kenneth's IG saves -> `os/altego/content/2026-10-13-reel-templates-v2.md`) runs alongside you. Don't write its files; one yt-dlp process at a time, each wrapped in a timeout.
- This was a PRISM (altego OS) dispatch. PRISM's seat died in the reboot, so report back to JARVIS, which relays to PRISM. 'Return to PRISM' below means 'return to JARVIS'.

---

# ORIGINAL BRIEF (verbatim from the run that died)

PRISM dispatch, 2026-10-13. Kenneth approved this. Research and drafts only. Skip the 90-day breakout-startup list this run.

## Decision you're working from
Kenneth decided today that the older-user target for Alt. Ego beta is people aged 25-40 who are changing careers (45+ is parked). Spec: JARVIS/Alt. Ego Notebook/02 Features.md, entries "Getting older users onto the web app" (Platform) and "Job + internship postings, tailored by archetype and stage" (Higher-Self). The planned hook is the job feed: work matched to who you are. It is NOT built yet, so no hook may claim it is live; draft copy for "coming soon" or for the archetype reveal leading into careers.

## Task
1. Channel map. Cover where 25-40 career changers spend time online: LinkedIn, Instagram, TikTok, YouTube Shorts, Reddit (e.g. r/careerguidance, r/findapath, r/careerchange), X, podcasts and newsletters. For each, give evidence the audience is there (published audience stats with source URL, or observed public engagement), the format that works, the self-promotion rules (read the subreddit rules), and organic cost. Rank them and name the top 3, with reasons.
2. Teardown. Pick 8-12 public accounts or creators in the career-change / career-pivot / "what do I do with my life" niche across IG, TikTok, YT and LinkedIn. Decode hook structure, format, cadence and comment ops from public metadata only. Wrap every yt-dlp call in a timeout: an unwrapped whole-disk find stalled an earlier run for 600s.
3. Check against our own lab. Read C:/Users/lionelke/Downloads/JARVIS/os/altego/startup-reels-lab/ (hypotheses.md or the ledger). Prior findings: identity hooks 7.88x, founder on camera 3.09x, original audio 2.99x, contrarian 0.29x. Say whether this niche confirms or breaks each one, with n.
4. Drafts. Write 10 hook drafts aimed at this audience, plus 3 test plays. For each play: channel, the one number it moves (the north star is Instagram reach; also intake completions from 25-40), and a kill line.

## Hard rules
Nothing posts, comments, DMs, follows or touches any account. Drafts only; Kenneth publishes by hand. Kenneth films the reels himself: no plan in which an agent, an AI avatar or a stock person replaces him on camera. The founder lane is Kenneth's PERSONAL Instagram; the brand account is @altdotego. Never fabricate a statistic or a quote: unsourced means UNVERIFIED.

## Output
Write C:/Users/lionelke/Downloads/JARVIS/os/altego/marketing/2026-10-13-career-changers-25-40.md. Return to PRISM: the top 3 channels, the single strongest hook pattern with its evidence, and any lab hypothesis this niche breaks.
