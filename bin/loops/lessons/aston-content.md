# Lessons: aston Auctus content

The self-improvement ledger for the eval-driven aston content loop. aston reads
this before every draft and treats each lesson as a HARD CONSTRAINT. reflect.ps1
appends new lessons distilled from winning posts (newest first, capped at 12).

Every lesson must be concrete and falsifiable and carry its evidence (the score
delta that proves it). Vague lessons ("write better hooks") are worthless - they
don't constrain the next draft. Kenneth prunes anything that stops being true.

Ground truth: a [GT]-tagged lesson came from REAL outcomes (booked calls), not the
judge - it OVERRIDES any judge-taste lesson it conflicts with. [GT] lessons are
written by reflect-gt.ps1 from the performance log. To feed it: when you post a
draft, run `log-post.ps1 register`; a few days later `log-post.ps1 outcome -Id <id>
-Calls <n>`. The Sunday reflect pass turns those outcomes into [GT] lessons and
reminds you which posts still need an outcome logged. No [GT] lessons yet - the log
is empty until you post + log the first ones.

<!-- reflect-artifact: post.md|1526|20260906010102 -->
## Lessons (newest first)
- [les-00013] helpful=0 harmful=0 seen=2026-09-05 [2026-09-05] Name a repetition count (not just a dollar figure or duration) to convert a cost into a competence threat - e.g. "eight times running" makes the failure read as embarrassing, not just expensive, because it signals the same reviewer kept missing it, not that a single mistake occurred. Evidence: the artifact explicitly names this mechanism ("Someone approves that total eight times running before anyone catches it, which is what makes it embarrassing and not just expensive") - the repetition count carries a distinct psychological register (competence/shame) from the dollar figure or the elapsed-time frame already covered by existing lessons.
- [les-00012] helpful=0 harmful=0 seen=2026-09-04 [2026-09-04] You've hit your monthly spend limit raise it at claude.ai/settings/usage?from=cc_cli_limit_message your session limit resets 2:20pm (America/New_York).
- [les-00011] helpful=0 harmful=0 seen=2026-08-27 [2026-08-27] Pair the quantified before/after (e.g. "$27,800 to $1,900") with an explicit accounting of the residual number, not just a clean drop to zero - naming what the remainder is (one legitimate case a human correctly approved) makes the metric read as audited rather than cherry-picked. Evidence: "$1,900 was one legitimate re-bill a reviewer correctly approved, not a miss" - an artifact claiming 100% elimination would look scripted; explaining the leftover 7% builds more credibility than a bigger round number would.
- [les-00010] helpful=0 harmful=0 seen=2026-08-26 [2026-08-26] Reframe the buyer's problem by shifting agency from human judgment to timing - recast a "someone should catch this" failure as a "the check ran too late" failure (event-time vs. batch/reconciliation-time), which indicts the process instead of the people. Evidence: "not at month-end reconciliation" contrasts "at the moment the order is placed" against the batch-timing failure named in the setup (AR aging report), letting the copy stay blunt about the mechanism without blaming the sales reps who override holds.
- [les-00009] helpful=0 harmful=0 seen=2026-08-23 [2026-08-23] Reply-token specificity ("PO") that echoes the reframe's coined label doubles as a self-filter: only readers who bought the "approval routing problem" frame will type it, so the reply itself pre-qualifies engagement quality, not just lowering friction. Evidence: the artifact's CTA uses "PO" (tied to the piece's own vocabulary: "purchase order," "routing"), not a generic "reply YES," making the reply signal comprehension of the reframe, not just interest.
- [les-00008] helpful=0 harmful=0 seen=2026-08-21 [2026-08-21] Reply CTAs should itemize the exact contents of what gets sent, not just promise "more info" - e.g. "the three emails, the escalation trigger, and the routing check" - because naming the deliverable's parts lets a skeptical exec estimate the reply's cost before taking it, which is what makes a one-word reply feel low-friction rather than a bait-into-a-call. Evidence: the artifact's CTA lists three concrete spec components instead of "reply and I'll share details," directly reinforcing the specificity established in the body (three touches, five-day intervals, escalation trigger).
- [les-00001] helpful=0 harmful=0 seen=2026-08-14 [2026-08-14] Set `REMOTION_CHROME_EXECUTABLE_PATH=C:\Program Files\Google\Chrome\Application\chrome.exe` before every enqueue call, or Remotion's bundled Chromium times out at browser connection (25 s). Between sequential renders, kill the process holding port 3002 (`Get-NetTCPConnection -LocalPort 3002 | Stop-Process -Force`) before starting the next render, or the stale Remotion dev server from the prior render causes a 404 on the webpack bundle. Both steps required; missing either breaks the next render. Evidence: reel A succeeded after setting the env var; reel B failed (port 3002 stale) until port was cleared; reels C-E succeeded with both steps applied.
- [les-00002] helpful=0 harmful=0 seen=2026-08-09 [2026-08-09] Points-format reels (4 cards, 738 frames) hit a Chrome headless page-function timeout when enqueue.mjs runs in a non-interactive/dispatched agent session. Stat-format reels (1 card, 252 frames) render cleanly in both interactive and headless sessions. For any agent-dispatched batch, use stat only - save points for Kenneth's interactive runs. Evidence: 2 of 2 points reels (specs b, d) failed with "Timed out evaluating page function" at ~3/738 frames; all 3 stat reels (specs a, c, e) rendered successfully. Fix: rewrite as stat, re-run, confirmed rendered.
- [les-00003] helpful=0 harmful=0 seen=2026-07-29 [2026-07-29] Can you paste the artifact (the actual draft/copy that passed the bar)? Once I have it, I'll check it against the existing lessons and name at most one new one.
- [les-00004] helpful=0 harmful=0 seen=2026-07-05 [2026-07-05] Pair a false diagnosis against the real one in one contrastive beat ("They thought they had a staffing problem. They had a seam problem.") to relabel the reader's pain. It shifts blame from their people to the system, which lets the copy stay blunt (e.g. "$18-an-hour data entry") without insulting their team - a distinct lever from the quantified hook. Evidence: the winning post's line 3 + CTA echo the coined label ("Reply 'seam'").
- [les-00006] helpful=0 harmful=0 seen=2026-07-05 [2026-07-05] Ban abstraction nouns ("leverage", "synergies", "solutions", "cutting-edge"); name the concrete mechanism instead. Evidence: buzzword copy scored specificity=3 / voice=2; concrete-mechanism copy scored specificity=92 / voice=88.
- [les-00007] helpful=0 harmful=0 seen=2026-07-05 [2026-07-05] Reframe the buyer's problem by renaming it ("you have a seam problem, not a staffing problem") before pitching the fix - it lifts hook and psychology together. Evidence: the reframe post cleared the 82 bar on the first revision after the flat version fell short.

## Retired

Kept for audit and to stop the reflector re-deriving what was already ruled out.

- [les-00005] helpful=0 harmful=0 seen=2026-07-05 [2026-07-05] (retired: evicted at cap 12 (score 0)) Open line 1 with a hard number (a dollar figure or an hour count), not a benefit claim. Evidence: quantified hook scored hook=85; the vague-benefit "leverage AI to unlock synergies" opener scored hook=8.
