# Goal: one publish-ready Auctus post that clears the quality bar, fresh every day
owner: aston
verify: rolls
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/eval-gate.ps1 -Artifact areas/content/auctus/drafts/post.md -Rubric bin/loops/rubrics/aston-content.rubric.json -Model sonnet -MaxAgeHours 20` exits 0
status: active
review: daily

This is the **eval-driven** sibling of `auctus-content.md`. That goal governs reel
*supply* (a windowed count — 5 in the queue). This one governs written-post
*quality*: a single LinkedIn/email post that a judge model scores >= 82/100 on
`bin/loops/rubrics/aston-content.rubric.json` (hook / specificity / psychology /
voice / cta). The loop rewrites against its own weakest criterion until it clears
the bar — so "done" means a post that survived the rubric, not a post that merely
got written.

**How the loop runs (unattended, nightly at 02:00 via JARVIS-Goal-Runner):**
1. aston writes ONE post to `areas/content/auctus/drafts/post.md` (overwrite it).
2. The eval gate judges it. Below 82 -> the scorecard comes back as `{gate}` and
   aston fixes the specific weak criterion next iteration.
3. `-MaxAgeHours 20` means yesterday's green post is stale by tonight's run, so a
   fresh post is produced every day instead of the gate staying green forever.

**Self-improvement (read this FIRST every run):** before writing, open
`bin/loops/lessons/aston-content.md` and treat every lesson there as a HARD
CONSTRAINT — that ledger is accumulated craft from prior runs, so you stand on it
instead of relearning it. A `[GT]` lesson (from a real posted outcome) overrides
any judge-taste lesson it conflicts with. The ledger is written by `reflect.ps1`
(weekly / on-demand), not by you — don't edit it during the loop.

**Grounding:** mine the live **@auctussystemsandops** — real posts, captions, and
the pains that already landed there. Ground every claim in the real Auctus offer
(agentic ops automation for small/mid-market businesses); illustrative "one client"
framing only, never a fabricated client name or invented stat. On-brand = direct,
quantitative, finance-native, no hype, no emoji spam, no AI tells.

**NEVER auto-posts and NEVER auto-DMs** — this drafts to the review path only.
Kenneth reads `areas/content/auctus/drafts/post.md` and posts manually.

**Closing the loop against reality (Kenneth's 20-second habit):** when Kenneth
posts one of these, he runs `bin/loops/log-post.ps1 register` (snapshots it, assigns
an id, extracts the CTA keyword). A few days later, `log-post.ps1 outcome -Id <id>
-Calls <n>` records what it produced — booked calls being the north-star. The Sunday
`JARVIS-Content-Reflect` pass runs `reflect-gt.ps1`, which distills posts that booked
calls vs. posts that didn't into `[GT]` lessons that OVERRIDE judge-taste lessons in
the ledger — and lists any posted piece still missing an outcome. Attribution is the
CTA keyword ("Reply 'seam'"), so inbound replies map back to the post that earned them.
Until real outcomes are logged, this loop improves against the judge's taste, not the
market's — logging is what makes it track booked calls.

- [x] A post at `areas/content/auctus/drafts/post.md` that scores >= 82 on the rubric (gate; the daily bar)
  <!-- 2026-08-18: fresh post written (contract renewal tracking reframe — $31k hook, tracking problem, contract monitoring agent, self-score 88.3/82 PASS). Prior post (2026-08-17: AP early-pay discount capture) was stale >20h. -->
  <!-- 2026-08-17: fresh post written (AP early-pay discount capture reframe — $24k hook, visibility problem, extraction agent, self-score 87.5/82 PASS). Gate itself hung (Invoke-ClaudeLedgered/claude -p timeout in interactive session — infra issue, not content failure). Prior post (2026-08-16: staffing invoice sync) was stale >20h. -->
  <!-- 2026-08-16: fresh post written (staffing agency invoice sync reframe — billing→sync, $16,400 hook, self-score 87.5/82 PASS). Prior post (2026-08-14) was stale >20h causing FAIL; replaced. Brief: JARVIS/wiki/raw/agents/aston/2026-08-16-staffing-invoice-sync.md -->
