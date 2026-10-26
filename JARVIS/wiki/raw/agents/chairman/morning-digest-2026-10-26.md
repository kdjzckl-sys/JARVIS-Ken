---
date: 2026-10-26
type: morning-digest
partial: false
briefs_scanned: [ferrari, ford, spotter, vision, structuro]
briefs_skipped: [kenny/2026-10-23 — outside 18h window]
note: "chairman/2026-10-26-executive-brief.md is the 05:00 daily steer; this digest surfaces agent brief content only"
---

# Morning digest — 2026-10-26

## Auctus

**Spotter (FDE wave):** $9B in FDE capital committed in 60 days by Anthropic/OpenAI/AWS/Microsoft validates the DFY AI-ops thesis at industry scale — but every named client is large enterprise; Auctus's SMB ICP is structurally unserved by all four programs, confirming the gap rather than threatening it.
**Spotter (tactics to steal):** Three concrete copy/delivery lifts: (1) rename first engagement "30-Day AI Operations Sprint" (AWS's 45-day sprint framing productizes it); (2) add "No Pilots — we scope and build in 30 days, that IS the proof" to intake funnel (Microsoft Frontier's positioning); (3) add an "Operations Handoff Package" (one-page runbook + 60-min walkthrough per agent deployed) to every proposal — eliminates vendor-dependency objection, costs 2-3 hours (AWS's knowledge-left-behind model). Queue steers to aston.
**Spotter (Sureflow watch):** "Sureflow Systems" rebrand confirmed by two independent sources; AttentionOS pricing unchanged ($1,950/$4,850); 10-day posting gap (likely Oct 28 training prep); 600 new followers this week (+2.3%). AttentionOS Oct 28 free training — check for cohort case studies in 30 days.

## Alt.Ego

**Ferrari (wk44 scripts):** 10 scripts (43-52) ready for personal IG founder lane; time-pinned: script 43 (Fed hold, ~91% odds) must post before Wed 10-28 14:00 ET, script 48 (Paris Masters) before Sat 10-31. Zero wk43 posts registered — no winning hook style to promote yet; hook mix defaults to the two active [MKT] lessons (identity hooks 7.88x vs 2.12x median). Four wk43 scripts need fixes before filming (30 stale odds, 31 unverified oil, 36 result now known, 38 date/venue wrong). Script 52 (scoreboard numbers) gated — may include test sessions.
**Ferrari (kenny tape warning):** Three claims from Kenny's 10-25 tape did not survive verification: TSLA "$20B capex CUT" (sources show Tesla raising capex), "WTI $103" (no settle found; crude falling 10-26), "META Q3 FCF negative first since 2012" (single crypto-news source; Q3 release unconfirmed). Any draft built off that tape needs re-check. Flagged to kenny lane.
**Ferrari (box health):** RAM 0.5 GB free and C: 3.9 GB — both below scoreboard's own restart thresholds (2 GB / 5 GB). Disk-full root cause ongoing.
**Structuro (self OS):** Gym-frequency habit dead for 7 consecutive weeks (bolt program expired Sep 6, intent-line cue never fired in two full weeks of architecture). Proposed fix that avoids the broken cue: add gym-intent checkbox to `os/career/connect/daily.py` output — this is the one morning artifact that fired 5 of 6 days this week, anchoring the cue to a mechanism that already works. Does not solve the bolt program renewal; that's still unscheduled.

## Personal + Markets

**Ford (Tetlock/superforecasting):** Credentials buy almost nothing — PhD experts barely outperform a uniform baseline and lose to simple extrapolation. The top 2% of GJP volunteers (888K forecasts) held their edge year-over-year (not luck); the mechanism is noise reduction, not hidden information. Rounding superforecasters' forecasts to 2 bins worsened Brier scores >500%. LLM parity with superforecasters projected November 2026 (ForecastBench). S&T-relevant split: calibration/precision is trainable (the GJP lesson); expectancy is hit-rate × payoff asymmetry (the Taleb-Tetlock lesson) — interviewers test the first, desks pay for the second. Five new wiki pages warranted: [[philip-tetlock]], [[superforecasting]], [[brier-score]], [[forecastbench]], [[good-judgment-project]].
**Vision (compass guard P1):** `compass-protect.ps1` has never blocked since 2026-05-20 — the deny branch calls `Write-Error` under `ErrorActionPreference = "Stop"`, which throws before `exit 2` runs, producing exit 1 (non-blocking). Compass.md has been structurally unguarded for 5 months. Fix is XS: replace `Write-Error` with `[Console]::Error.WriteLine` on both deny branches, add `"onFailure": "block"` to the Write/Edit entry in `.claude/settings.json`. Patched copy verified: deny gives exit 2. `vercel-write-gate` fix 1 (onFailure:"block") has landed; fix 2 (`requiresUserInteraction` server-side flag) has not. General audit checklist for every JARVIS guard now documented in the brief.

## What needs Kenneth today

1. **Alt. Ego MONDAY-CHECKLIST** — push `e5e2b25`, set 5 env vars (`DATABASE_URL`, `AUTH_SESSION_SECRET`, `RESEND_API_KEY`, `AUTH_MAIL_FROM`, `APP_BASE_URL`), Render manual deploy. Raise window closes Nov 1 (6 days). YC closes Oct 31 (5 days). Every investor application depends on a live product.
2. **Post ferrari script 43 (Fed hold) today or tomorrow** — gated by Wed 10-28 14:00 ET; also answer Maybach kill question (`runtime/agent-replies/20261025-190602-maybach-0.md`) — yes/no on founder-lane restart unblocks the entire content chain before deadlines.
3. **Fix compass-protect.ps1 (XS, 2-line patch)** — compass.md has been unguarded since May 2026; fix is `[Console]::Error.WriteLine` + `"onFailure":"block"` in settings.json.
