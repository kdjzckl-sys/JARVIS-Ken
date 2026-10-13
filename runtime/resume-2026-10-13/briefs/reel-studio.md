subagent_type: anvil
description: Build reel marketing setup on learning layer

# RESUME RUN -- read this block first

This task was started earlier on 2026-10-13 by an in-session agent. The machine REBOOTED at 16:17 ET and killed it mid-task.
JARVIS (session jarvis-1e) is restarting it at ~16:40 ET on Kenneth's instruction: "continue the thread of the overnight threads,
the threads we were working on today, the prism thread today, etc in parallel. You have permission to work on your own."
That instruction covers resuming this task. It grants nothing the original brief below did not already grant.

## Resume rules
1. FIRST inventory the partial work listed under "What survived" below. Continue from it. Do not redo finished steps.
   Do not delete or overwrite a partial file before reading it.
2. Keep a progress file at `runtime/resume-2026-10-13/progress/reel-studio.md`. Line 1 is `STATUS: RUNNING`, `STATUS: DONE`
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
- A partial build exists in `os/forge/reel-studio/`, written 14:47-16:15: concept.py, gates.py, keywords.py, studio_lib.py, studio.json, state/quarantine-altego.txt, state/quarantine-auctus.txt, state/survey.json. Read all of it and continue; don't rebuild it.
- Relay JARVIS sent the first run at 16:12 (still true): aston's Auctus reel study landed: `os/auctus/content/2026-10-13-reel-templates-v2.md` (AU1-AU5 verdicts) and `os/auctus/reels-lab/FINDINGS.md`. (1) Question hooks run 1.15x the account median (n=28, 10 accounts). (2) A number in the hook does nothing for reach (0.98x vs 1.00x, n=84); stat-only hooks broke out 0/5. (3) A comment-keyword CTA gets 1.76% saves vs 0.66% (4/4 accounts); this fits the unique-CTA-keyword fix, and aston used 'Comment LEAK' on AU4. (4) Founder on camera ran 1.04x vs 0.64x faceless in real-estate coach feeds (n=158 vs 17). That conflicts with Kenneth's faceless default, so it stays HELD in mkt-bridge.json and is not written as a rule.
- ferrari's Alt. Ego v2 (`os/altego/content/2026-10-13-reel-templates-v2.md`) is being re-run right now and is not on disk yet. If it is still absent at your concept stage, make the pipeline read it on its next run.
- Another ANVIL build (founder launch kit) may queue reels concurrently through `bin/reels/rerender-nightly.ps1`. Respect its global mutex.

---

# ORIGINAL BRIEF (verbatim from the run that died)

Routed by JARVIS on Kenneth's instruction: build a brand-new reel-production marketing setup for both brands, run by the marketing agents and their siblings, and driven by the agent learning layer.

Your brief is on disk: `inbox/routed/2026-10-13-reel-marketing-setup.md`. Read it in full first; it carries Kenneth's exact words, the six-stage loop, the facts the build must respect, and what's unknown.

## How to work
- Build it. Don't just write a plan. Kenneth prefers one-pass deliverables: no placeholders, no mid-build questions. Verify every stage end to end on ONE real reel per brand: spec → render → all four gates → publish packet → a dry-run `/posted` row that resolves through the [GT] adapter without writing a fake outcome. Mark the dry-run row as a test and remove it after.
- New work lands inside `os/forge/` (an incubated shared product). The manifest points at it. Register it in `os/registry.py` per the OS constitution, and run `python os/registry.py check --strict` before you finish. On drift, routing wins; never edit `routing/policy.json`.
- Agent-file edits (ferrari, midas, pagani, aston, spotter, bugatti): Kenneth's instruction covers changing these agents for this setup. Change only what the setup needs, keep their guardrail clauses (never auto-post, never auto-send, no fabrication) verbatim, and never touch YAML frontmatter, because an HTML comment or an unquoted `: ` in `description:` silently unregisters an agent. If your walls refuse a file, write the exact change as a routed brief in `os/forge/routed/` for the owning OS and list it in your report. Never route around a wall.
- Ledgers: `curate.ps1` is the ONLY writer. [MKT] rules that conflict with Kenneth's content defaults stay held in `mkt-bridge.json`; you don't clear them.
- Scheduling: don't install new scheduled tasks or raise any loop's volume or cadence. Stage the exact install command and its per-day token estimate (check `docs/jarvis-usage-control.md`). Production stays capped at what can be posted.
- Concurrency: aston is writing `os/auctus/reels-lab/` and `os/auctus/content/2026-10-13-reel-templates-v2.md`, and ferrari is writing `os/altego/content/2026-10-13-reel-templates-v2.md` and its saved-reels brief, right now. Don't write those files. Read them if present when you reach the concept stage; if absent, make the pipeline read them on its next run.
- Box limits: C: has about 1.4 GB free. Before any render, check free disk is at least 1.5 GB and stop if not. Run one Remotion render at a time. After any render, verify by command-line match that no node, remotion or chrome-headless-shell process survives. Use `py`, never `python` for new scripts (the registry check above is an existing command). Never `cd` in shell commands. Judge every checker by its exit code, never by empty output.
- Security: any new code path that fetches remote assets or executes agent-authored specs goes to ultron's audit before it's scheduled. You may build it, but leave it unscheduled until audited.

## Report back (under 300 words)
What the setup is (stages → owning agent → file), what was verified end to end and how, the [MKT] lessons now readable by each agent (count per ledger, held count), the fixes to the open breaks (unique CTA keyword, fabricated-figure regeneration), the staged install command with its token estimate, any routed briefs for walled files, and what's still blocked on Kenneth (posting is expected to be one).
