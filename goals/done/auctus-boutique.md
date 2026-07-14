# Goal: Keep a clean, ranked cold-call queue of INDEPENDENT (non-franchise) shops
owner: dyno
verify: dyno
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/boutique-queue.ps1 -Apply -Target 200 -VerifiedTarget 100` exits 0
status: retired
review: weekly

<!-- RETIRED 2026-07-14 as an LLM loop (usage control). The cold-call queue is maintained
     DETERMINISTICALLY (no model) by JARVIS-Auctus-Boutique-Filter @ 01:15, which runs the
     same gate (boutique-queue.ps1 -Apply) nightly. Running it as a goal-runner LLM loop on
     top was pure double-work. The queue keeps updating; only the redundant model loop is gone. -->


North-star this serves: **Auctus to $20k/mo.** V2 refinement (2026-07-08): Auctus
sells to INDEPENDENTLY-OWNED real estate shops. Exclusion rule is OWNERSHIP, not
brand (Kenneth, 2026-07-08):
  - CORPORATE-OWNED (company runs the office, central ops/procurement) -> DROP.
    In this data: Compass, Corcoran Group, Howard Hanna/Rand, Nest Seekers,
    Douglas Elliman.
  - FRANCHISEE-OWNED (independent local owner who bought a brand license -- own
    P&L + tech/ops decisions) -> KEEP, tagged `franchisee` so the sheet flags the
    brand. In this data: RE/MAX, Century 21, Keller Williams, Coldwell Banker,
    Sotheby's, Berkshire Hathaway, Weichert, Christie's, Better Homes, Realty
    Executives, Realty ONE.
  - UNBRANDED -> `independent` -> KEEP.
The engine (`bin/loops/gates/boutique-filter.py`) tags each lead `segment`
corporate|franchisee|independent and emits a ranked cold-call queue of the two
kept segments.

Baseline at build (2026-07-08): 720 leads -> 30 corporate (dropped) / 43 franchisee
(kept, flagged) / 647 independent -> 300 dialable in the queue, 107 true direct-dial.

Loop behavior: the gate runs the engine (`-Apply`), which is idempotent + fail-closed
(deals.json only ever replaced atomically -> a crash leaves the OLD store intact, the
loop can retry forever without corrupting the pipeline). Green when the queue holds
>= 200 dialable independents incl. >= 100 verified. When it falls short, dyno verifies
more independents (small owner-op rule) and/or bmw sources fresh independent shops --
NEVER franchises.

DURABILITY: the `segment` tag lives in deals.json (a rebuildable projection), so every
change is also appended to `areas/auctus/lambo/log.csv` (`segment-independent` /
`segment-franchise` rows) -- survives a rebuild, same contract as `phone_verified`.

Output Kenneth dials from: `areas/auctus/lambo/cold-call-queue.csv` -- verified
direct-dials ranked first, then by qual score. Manual dial (JARVIS never auto-calls).

Ownership call resolved (2026-07-08): franchisee-owned offices are KEPT (Kenneth's
call -- independent owners are real buyers). To move a brand between buckets, edit
CORPORATE_OWNED / FRANCHISEE_OWNED in boutique-filter.py. Nothing is ever deleted;
reclassifying just re-tags `segment` and re-emits the queue.

- [x] Ownership classifier: corporate|franchisee|independent (word-boundary, 0 false positives)
- [x] Ranked cold-call queue CSV (300 dialable, verified-first, franchisee-flagged)
- [x] Fail-closed atomic write + durable log rows (idempotent, re-run = 0 changes)
- [x] Loop gate green (boutique-queue.ps1 exits 0 at 300/200, 107/100 verified)
- [x] Ownership rule decided: drop corporate-owned only, keep franchisee-owned
- [x] Nightly refresh wired: JARVIS-Goal-Runner (02:00) evaluates this gate, which
      runs boutique-queue.ps1 -Apply -> regenerates the CSV. No separate cron.
- [x] Cockpit wired: segment derived on read (lib/segment.ts, TS twin of the Python
      engine, parity-verified 30/43/647), served on every deal via /api/lambo/deals;
      /pipeline shows brand badges + a "dial view" toggle that hides corporate-owned.
- [x] Multi-channel outreach engine (V2.1): /api/lambo/script now takes channel=
      call|email|sms. Segment-aware angle (independent vs franchisee) + a DETERMINISTIC
      quantified value estimate (lib/valueModel.ts, grounded in vertical+headcount,
      stated assumptions) fed to the model. Email=subject+body personal to DM, who-
      Auctus-is, quantified, one CTA. SMS=<320c + fixed consent banner (spark rule,
      deterministic not model-dependent). ScriptPanel got Call/Email/SMS tabs. ALL
      channels on 8B (llama-3.1-8b) — measured 70B (llama-3.3-70b) returns 0 tokens /
      hangs 5 min on this NVIDIA key; 8B streams good copy in ~2s. Format handled by
      prompt (banned-openers list) + the deterministic guards. Verified live: franchisee
      email opens on-target, quantified, no banned opener. Draft-only, Kenneth sends.

Next builds (V2.2, not yet done): (1) Work Session cockpit — walk the queue one lead
at a time, show the message, log the call outcome, auto-advance/reschedule (stateful
queue via log.csv outcome events). (2) Enrichment — bmw pull for the 354 no-phone
leads so the dial pool grows past 300.
