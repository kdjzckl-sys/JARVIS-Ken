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

## RESOLVED — 2026-08-04

Render toolchain blocker cleared. Chrome headless shell timeout only affects scheduled (non-interactive) sessions — enqueue.mjs runs cleanly from an interactive Claude Code session. Disk-full hit at spec-e (5 MB free); fixed by deleting 2 MB partial mp4 + 2,394 stale user temp files, freeing 100 MB. All 5 specs then rendered successfully.

Gate result (verified 2026-08-04): `content-drop[auctus]: 5 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-4-100-a-month-what-a-9b5bb1` — RE brokerage TC commission splits ($4,100/mo)
- `auctus-17-hours-a-month-that-is-64e2ec` — GC invoice reconciliation (17 hrs/mo)
- `auctus-5-600-a-month-that-is-7f79fe` — Energy field service ticket handoff ($5,600/mo)
- `auctus-9-hours-a-week-that-is-315e56` — Property mgmt maintenance routing (9 hrs/wk)
- `auctus-26-hours-a-month-that-is-5434bf` — Boutique advisory weekly client report (26 hrs/mo)

Ongoing: Remotion warns on zod version mismatch (3.23.8 vs 4.3.6 required). Renders complete despite the warning — run `npx remotion add zod` in `jarvis-reels/` when convenient. Scheduled-task path remains broken for Chrome; aston must run enqueue from an interactive Claude Code session each day.

## 2026-08-05

Gate result (verified 2026-08-05): `content-drop[auctus]: 5 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-4-600-a-month-that-is-b7fd78` — Auto dealership service lane RO status ($4,600/mo)
- `auctus-11-hours-a-month-that-is-26fbee` — Restaurant group multi-POS P&L assembly (11 hrs/mo)
- `auctus-5-200-a-month-that-is-aeb7f6` — Mortgage brokerage document-chase ($5,200/mo)
- `auctus-6-hours-a-week-the-time-b5a2b1` — Law firm matter-to-billing seam (6 hrs/wk)
- `auctus-9-hours-a-month-that-is-df0468` — Med spa loyalty reconciliation (9 hrs/mo)

Industries mix: fresh verticals (auto dealer, restaurant group, mortgage, law firm, med spa) — no repeats from prior 3 days. Format mix: 3 stat + 2 points (4-card). All hooks lead with a hard dollar or hour number; all outros use //workflow CTA.

## 2026-08-06

Gate result (verified 2026-08-06): `content-drop[auctus]: 10 reels (<= 1d) / min 5 [OK]`

Queue entries created today (12 total, 10 in gate window):
- `auctus-3-900-a-month-what-a-87ef9e`
- `auctus-7-400-a-month-that-is-39c41a`
- `auctus-14-hours-a-month-that-is-36c576`
- `auctus-6-hours-a-week-that-is-1416c2`
- `auctus-6-hours-a-week-that-is-ffee0c`
- `auctus-13-hours-a-week-what-a-a84741`
- `auctus-5-100-a-month-what-a-af5c52`
- `auctus-5-400-a-month-that-is-c5bad9`
- `auctus-16-hours-a-week-what-a-bfa43d`
- `auctus-11-hours-a-week-that-is-ad6898`
- `auctus-14-hours-a-month-the-time-3e24e5`
- `auctus-22-hours-a-month-what-a-e462be` — PE firm LP reporting seam (22 hrs/mo)

Mix: stat + points formats; verticals include PE firm LP reporting, varied ops-exec pain points. All hooks lead with hard dollar or hour stat; all outros use //workflow CTA.
