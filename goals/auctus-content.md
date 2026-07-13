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
- [ ] Reels lead with an **interactive CTA** that invites the viewer to type their workflow/
      problem (comment prompt), not a passive "learn more" — the reply is the conversion event.
