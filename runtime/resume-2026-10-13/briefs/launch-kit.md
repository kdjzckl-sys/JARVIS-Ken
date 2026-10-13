subagent_type: anvil
description: Founder launch kit for MUSTER + WARRANT

# RESUME RUN -- read this block first

This task was started earlier on 2026-10-13 by an in-session agent. The machine REBOOTED at 16:17 ET and killed it mid-task.
JARVIS (session jarvis-1e) is restarting it at ~16:40 ET on Kenneth's instruction: "continue the thread of the overnight threads,
the threads we were working on today, the prism thread today, etc in parallel. You have permission to work on your own."
That instruction covers resuming this task. It grants nothing the original brief below did not already grant.

## Resume rules
1. FIRST inventory the partial work listed under "What survived" below. Continue from it. Do not redo finished steps.
   Do not delete or overwrite a partial file before reading it.
2. Keep a progress file at `runtime/resume-2026-10-13/progress/launch-kit.md`. Line 1 is `STATUS: RUNNING`, `STATUS: DONE`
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
- Nothing from the first run reached disk (`os/forge/distribution/founder-launch/` does not exist). Start fresh.
- The decision you must read exists: `decisions/2026-10-13-warrant-muster-distribution-first.md`.
- berkshire's two backtest briefs are being re-run concurrently. If they're absent when you reach MEASURE.md, wire the decision's defaults and mark them for update.
- The reel-studio ANVIL build runs concurrently and may be rendering. Queue only; never start a render yourself.

---

# ORIGINAL BRIEF (verbatim from the run that died)

Routed by JARVIS on Kenneth's instruction: take MUSTER (AI-native defense) and WARRANT (AI-native cyber) from idea to distribution, demand-first, from ONE founder account. Read the decision first; it is your authority and your fence: `decisions/2026-10-13-warrant-muster-distribution-first.md`. It supersedes part of the 2026-10-04 WARRANT decision, and every hard stop listed in it binds you.

## What already exists (reuse it, don't redo it)
- `os/forge/distribution/2026-10-13/`: SEND-PACK.md, profile-kit.md (headline B keeps Kenneth's S&T recruiting story intact; his LinkedIn is also his recruiting surface), 40 targets, VERIFY.md (source checks: 8 confirmed, 1 corrected, 1 cut), and reels/ (PLAN.md with 9 reels, captions.md, out/cd-noapi.mp4 rendered, RENDER-QUEUE.md).
- `os/forge/ventures/defense-intel/` (MUSTER: brand, site, content with 10 LinkedIn and 6 IG posts tied to real award rows, prototype on real USAspending data, TEST-PLAN.md).
- `os/forge/ventures/warrant/launch/` (WARRANT: positioning, brand, site v4 (noindex, unpublished), 10 LinkedIn posts, 4 carousels).

## Build, under `os/forge/distribution/founder-launch/`
1. **X-ACCOUNT-KIT.md.** Kenneth creates the X account himself with **kenneth.lionel73@gmail.com**; give him the steps. Rank 3 handle candidates. Check availability only through a public, logged-out page, and mark anything you can't confirm UNVERIFIED. Also: display name, a bio of 160 characters or less, link (the capture page below), avatar guidance (his own headshot; founder account), a banner rendered as a 1500×500 PNG in a founder style that fits both ventures, and a pinned thread.
2. **Demand capture, no product code.** Write a spec for one no-code form per venture: a free form tool Kenneth creates under kenneth.lionel73@gmail.com, with exact fields kept to name, email, role, company and one qualifying question. Capture is "get notified" or "get the weekly tape", NEVER "request a readiness review". Also build a per-platform tagged link set (x / li / ig) so signups attribute to a channel. If a venture's existing static site should be the landing page, say so, and stage (don't run) its publish step with the contact email set to kenneth.lionel73@gmail.com.
3. **14-DAY-PLAN.md plus day-NN.md send packs.** One posting session a day, 20 minutes or less, across X, LinkedIn and Instagram, alternating MUSTER and WARRANT. Adapt the existing drafts to each platform's native form (X: short posts, threads, one chart). Every factual line traces to a source in VERIFY.md or a fresh first-party re-check. Run every piece through the slop scorer (`bin/slop` / `/slop`) and fix it to 0 before saving.
4. **Reels.** Re-point the 9 existing reel plans and `cd-noapi.mp4` at the founder account, plus one MUSTER data reel. Queue any render through the single reel renderer (`bin/reels/rerender-nightly.ps1`, global mutex). Don't start a render yourself while another ANVIL build is rendering, or while C: has less than 1.5 GB free. Note what's queued.
5. **MEASURE.md.** The daily numbers Kenneth logs (followers, impressions, link clicks, signups by tagged source, target-role signups), mapped to the GO/KILL thresholds in `JARVIS/wiki/raw/agents/berkshire/2026-10-13-muster-demand-backtest.md` and `…-warrant-demand-backtest.md`. Those are being written right now; if they're absent, wire the decision's default and mark it for update. Kill check: 2026-10-28.

## Hard rules
- Nothing posted, sent, signed up for, followed or DMed. No automation of X, LinkedIn or Instagram. Kenneth does every account action and every post.
- MUSTER: market commentary, never advice. No buy or sell calls, a "not investment advice" line on every post that names a stock, and a disclosure line template in case Kenneth holds a named ticker.
- WARRANT: every hard stop in the decision (no SLA, fines, "we file for you", certified or compliant claims, competitor names, invented customers or traction, no reviews offered).
- No product code. Static assets (banner PNG, charts from the existing prototype data) are fine.
- Use `py` (never `python`) and `-I` on anything reading downloaded data. Never `cd` in shell commands.

## Report back (under 250 words)
The handle candidates with their availability status, the capture spec, day 1's send pack (paths), reels queued or rendered, the measurement wiring, and anything Kenneth must do first, in order.
