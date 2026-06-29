# Goal: 100 VERIFIED direct-dial leads, drafted and teed up (quality, not volume)
owner: dyno
verify: dyno
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/auctus-pipeline.ps1 -Target 100 -VerifiedOnly` exits 0
status: active
review: weekly

North-star this serves: **Auctus to $20k/mo.** Decision (2026-06-27): volume is NOT
the constraint — the pipeline already holds **309 distinct dialable leads** (gate
measured it). The bottleneck is (1) those numbers are mostly company main-lines +
guessed emails, not true direct-dial, and (2) nobody's worked them. So the loop's
job flips from *generate more* to *upgrade what's there*. Appointments + closes stay
Kenneth's scoreboard (see README).

Loop behavior: dyno walks the unverified workable leads, confirms a TRUE direct line
+ real contact (kills main-lines), drafts the first touch (draft-only, never sent),
and marks each `channels.phone_verified: true`. bmw is only pulled in to generate
NEW leads once verified-dialable drops below 100 — not before.

Gate counts leads with `channels.phone_verified == true` in early stages (the
`-VerifiedOnly` flag). Starts near 0 and climbs as dyno verifies — so the loop has
real work tonight instead of sitting green on raw volume.

- [ ] 100 leads marked phone_verified (true direct-dial, main-lines killed)
  <!-- progress 2026-06-29: 22/100 verified. Pass 1: parsed bmw notes for explicit "Direct"/"Direct dial" markers across 694 in-window leads. 22 confirmed direct-dial → phone_verified=true. 2 phones corrected to true direct (century-21-viewpoint-realty: 201-888-6632; vri-homes-bayonne-office: 800-531-2885). 1 killed (real-new-york: shared building line → phone_verified=false). Gate: 22/100 [SHORT]. Remaining: ~345 leads have phones but no direct-dial note — need enrichment/web lookup to verify.
       Pass 2 (2026-06-29): confirmed the-modlin-group (Adam Modlin, 212-586-3821 direct — main 212-974-0740 excluded). apex draft written to areas/auctus/apex/drafts/the-modlin-group.md. Gate still 22/100 [SHORT]. BLOCKER: no enrichment MCP (ZoomInfo/Hunter) wired — remaining ~345 phone-bearing leads can't be confirmed without either Kenneth manual lookup or enrichment tooling; dyno can only act on leads where bmw notes explicitly mark "Direct [number]" vs. main line. -->
- [ ] Each verified lead has a drafted first touch (draft-only)
- [ ] Each deduped + compliance/DNC clean
- [ ] Stale leads (>21d untouched) flagged for refresh, not recounted
- [ ] Only when verified-dialable < 100: bmw generates fresh leads to refill

