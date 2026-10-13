subagent_type: berkshire
description: Scout demand backtest for MUSTER and WARRANT

# RESUME RUN -- read this block first

This task was started earlier on 2026-10-13 by an in-session agent. The machine REBOOTED at 16:17 ET and killed it mid-task.
JARVIS (session jarvis-1e) is restarting it at ~16:40 ET on Kenneth's instruction: "continue the thread of the overnight threads,
the threads we were working on today, the prism thread today, etc in parallel. You have permission to work on your own."
That instruction covers resuming this task. It grants nothing the original brief below did not already grant.

## Resume rules
1. FIRST inventory the partial work listed under "What survived" below. Continue from it. Do not redo finished steps.
   Do not delete or overwrite a partial file before reading it.
2. Keep a progress file at `runtime/resume-2026-10-13/progress/berkshire-backtest.md`. Line 1 is `STATUS: RUNNING`, `STATUS: DONE`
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
- Partial work in `os/forge/ventures/defense-intel/research/`: event_study.py (14 KB, last written 16:14), pull_actions.py, raw_prices/ (22 files), raw_usasp/ (actions_ext.json, pull.log). Read the scripts and pull.log, reuse the cached data, and finish the event study rather than re-pulling.
- Neither brief was written. WARRANT's analog work left nothing on disk; start it fresh.
- proxy.py: siblings are running, so the 'nothing else heavy' condition fails. Default to the event study on the cached tickers, and say so.
- The founder launch kit (anvil) is being rebuilt concurrently and reads your two briefs for its GO/KILL thresholds. Write the thresholds section early, so it can pick them up.

---

# ORIGINAL BRIEF (verbatim from the run that died)

Kenneth, 2026-10-13, on his two AI-native ventures: "first of all, I want you to do some backtesting on it. see what the demand is in the market using Scout agent … not to source any line of code yet because we want to build demand and then when there is demand … only then will make the actual product." This is a demand-validation and backtest pass on two ventures. Nobody gets contacted, and no product code is written. Analysis scripts are fine.

## The two ventures (read these first)
- **MUSTER (AI-native defense):** a "contract tape" mapping DoD obligations to the public stocks they move. Files: `os/forge/ventures/defense-intel/`. Read POSITIONING.md, TEST-PLAN.md (a pre-registered kill test), channels.md, and the prototype on real USAspending data: 20 tickers, $58.0B of $137.4B mapped. Known: USAspending runs about 90 days late, defense.gov 403s automated fetches, ForcedAlpha already ships a ticker-mapped DoD tape, and HighGround raised a $6.5M seed in June 2026. The earlier drone-compliance idea died 0-7 at the Pitch Council (Altana's moat): `os/forge/ventures/drone-compliance/`, `os/forge/ventures/council/`.
- **WARRANT (AI-native cyber):** vulnerability handling for the EU Cyber Resilience Act. Reporting obligations started 2026-09-11, and full application is 2027-12-11. Files: `os/forge/ventures/warrant/` (launch/POSITIONING says sizing is still LEANING NO, 0 conversations, no team). Note the 10-04 decision gating its public launch on a co-founder conversation: grep `decisions/` for warrant.

## Task, per venture
1. **Buyer and job:** who pays, for what job, out of whose budget. Be specific: role, firm type, count of firms.
2. **Demand evidence, bottom-up:** the number of obligated or interested buyers, live spend on substitutes, competitor pricing and traction (funding, headcount, customers they name), job postings that name the problem, search interest, RFPs. Every figure needs a source and date; UNSOURCED if not.
3. **Backtest:**
   - MUSTER: an event study. Do DoD contract-award announcements produce abnormal returns in the mapped tickers, and over what window? Use the prototype's award data and free daily prices. The free-data lead-lag proxy (`prototype/proxy.py`) stopped at 14 of 20 tickers when RAM ran out. Resume it only if C: has at least 2 GB free and you run nothing else heavy. Otherwise do the event study on the 14 already done and say so. Report n, mean abnormal return, t-stat, and whether the edge survives the 90-day data lag. A product whose data arrives after the move is worth less, so quantify that.
   - WARRANT: a historical analog. Take the GDPR compliance-tooling market between adoption (2016) and enforcement (May 2018) and after: funding, revenue and buyer adoption of the tools that won (OneTrust and others). Map it onto CRA's 2024 adoption → 2026 reporting → 2027 full-application timeline. Also give one counter-analog where a regulation did NOT create a tooling market, so the backtest isn't cherry-picked.
4. **Verdict:** demand strong / moderate / weak / none, with the 3 strongest signals for, the bear case, and what would break the thesis.
5. **The distribution test gate.** Kenneth's plan is idea → distribution → demand → only then build. Define the demand metric and threshold that should trigger "build" for each venture, measurable from public posting with no product. Examples: waitlist signups from target-role people, qualified inbound DMs, saves/shares per 1k views against a stated baseline. Give a 14-day window, the number that means GO, and the number that means KILL. Ground the thresholds in published benchmarks where they exist; say UNSOURCED where they don't.

## Rules
- Never contact anyone, sign up for anything, or post anything.
- No product code. Analysis scripts go in your own scratch or under each venture's `research/` folder.
- Use `py` (never `python`), with `-I` on anything reading downloaded data. Never `cd` in shell commands.
- Keep downloads under 300 MB total, and check C: free space before big ones (it's at about 1.4 GB).

Write one brief per venture to `JARVIS/wiki/raw/agents/berkshire/2026-10-13-muster-demand-backtest.md` and `…-warrant-demand-backtest.md`, and add both to your watchlist.

## Report back (under 300 words)
Per venture: the verdict, the backtest result with its numbers, the top signal, the bear case, and the GO/KILL thresholds for the 14-day distribution test.
