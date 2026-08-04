# Goal: 5 high-quality Auctus reels produced every day
owner: aston
verify: rolls
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/content-drop.ps1 -Brand auctus -Min 5 -WindowDays 1` exits 0
status: active
review: weekly

North-star this serves: **qualified Auctus calls/week.** Content is the top of
that funnel — reels that make ops-heavy small/mid-market execs self-identify and
reach out. Kenneth posts manually; the loop owns the supply side: 5 posting-ready
reels every day so there's always an oversupply to curate from.

**Source of truth: the Instagram @auctussystemsandops.** Auctus reels are mined
from the live account — its existing posts, captions, comments, and the angles
that already landed there. aston decodes what's working on @auctussystemsandops
(hook structure, format mix, which pains resonate) and ships the next batch in
that voice. Ground reels in the real Auctus offer (agentic ops automation for
small/mid-market businesses), not generic AI hype.

A "reel" = a valid render-queue entry: a `spec.json` (brand `"auctus"`, hook +
cards + outro + caption + hashtags) drafted and run through
`jarvis-reels/enqueue.mjs`, landing in `areas/reels/queue/<id>/` for the cockpit
review pane. On-brand = premium / cinematic / minimal, dark, finance-native, no
talking-head. The gate counts auctus queue entries created in the last day — 5 =
done for today, the window rolls tomorrow.

NEVER auto-posts and NEVER auto-DMs — drafting + queuing for Kenneth's review
only. Reel artwork uses the free, commercial-safe stack (FLUX.1-schnell stills,
license-clean animate); no watermarked / non-commercial free tiers on published
output.

## FORMAT PIVOT — interactive "type your workflow" hooks (2026-07-12, Kenneth directive)
Kenneth's call: Auctus reels shift from generic lead-bait to **interactive engagement reels
that invite the viewer to type their own problem/workflow** — e.g. "Comment your dream
workflow // the task you'd kill to automate (//workflow)" — so the audience self-identifies
its ops pain in the comments and Kenneth/lambo can respond with a tailored angle. The hook's
JOB is to pull a reply describing a real workflow, not just rack up passive reach. Still
grounded in the real Auctus offer (agentic ops automation for small/mid-market), dark/
cinematic/finance-native, faceless. NEVER auto-posts, NEVER auto-DMs — draft + queue only.

- [x] >= 5 auctus reels in today's render queue (gate; this is the daily bar)
- [x] Each mined from / consistent with @auctussystemsandops (real posts, real pains)
- [x] Each on-brand (dark / cinematic / finance-native, ops-exec audience)
- [x] Mix of formats + hooks, not 5 of the same template
- [x] Yesterday's review-pane feedback fed back into today's hooks
- [x] Reels lead with an **interactive CTA** that invites the viewer to type their workflow/
      problem (comment prompt), not a passive "learn more" — the reply is the conversion event.

## BLOCKER — 2026-08-04 (Kenneth action required)

Render toolchain: Remotion's Chrome headless shell times out at 25s (during bundling at 6%) in
the headless/scheduled agent context. Two retries, same result. Binary exists at:
`jarvis-reels\node_modules\.remotion\chrome-headless-shell\win64\chrome-headless-shell-win64\chrome-headless-shell.exe`
Chrome is running (10 system processes) but the headless shell can't open its debugging port
from a non-interactive session — likely Windows session sandbox or security policy.

**5 specs are drafted and ready** in `jarvis-reels/tmp-specs/`:
- `auctus-2026-08-04-a.json` — RE brokerage TC commission splits ($3,200/mo stat)
- `auctus-2026-08-04-b.json` — GC invoice reconciliation (17 hrs/mo stat)
- `auctus-2026-08-04-c.json` — Energy field service ticket handoff ($5,600/mo stat)
- `auctus-2026-08-04-d.json` — Property mgmt maintenance routing (9 hrs/wk stat)
- `auctus-2026-08-04-e.json` — Boutique advisory weekly client report (26 hrs/mo stat)

All specs: stat template, hard-number hook, concrete mechanism (no abstract nouns), false-diagnosis
reframe + interactive CTA (//workflow). Lessons applied: all 4 from aston-content.md.

**To unblock:** Run from an interactive desktop session (NOT a scheduled task):
```
cd jarvis-reels
node enqueue.mjs tmp-specs/auctus-2026-08-04-a.json
node enqueue.mjs tmp-specs/auctus-2026-08-04-b.json
node enqueue.mjs tmp-specs/auctus-2026-08-04-c.json
node enqueue.mjs tmp-specs/auctus-2026-08-04-d.json
node enqueue.mjs tmp-specs/auctus-2026-08-04-e.json
```
Then re-run the gate. Also: `npx remotion add zod` in `jarvis-reels/` to clear the zod version warning.
