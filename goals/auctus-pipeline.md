# Goal: 100 VERIFIED direct-dial leads, each with a drafted first touch, teed up (quality, not volume)
owner: dyno
verify: dyno
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/auctus-pipeline-full.ps1` exits 0
status: active
review: weekly

<!-- MERGED 2026-07-14 (usage control): this goal absorbs the former `auctus-drafts`
     goal. The two were an explicit upstream→downstream chain (verify who's reachable →
     draft each), so they run as ONE loop now. The combined gate
     (auctus-pipeline-full.ps1) requires BOTH the verified-100 check AND full draft
     coverage to be green — no deterministic rigor lost. The cold-call queue (former
     `auctus-boutique` goal) is retired as an LLM loop: it's maintained deterministically
     by JARVIS-Auctus-Boutique-Filter @ 01:15 (boutique-queue.ps1 -Apply), no model needed.
     Full draft history + archived goals: goals/done/auctus-drafts.md, goals/done/auctus-boutique.md,
     and the append-only areas/auctus/lambo/log.csv. -->

North-star this serves: **Auctus to $20k/mo.** Volume is NOT the constraint — the pipeline
holds 300+ dialable leads. The bottleneck is two-fold and this loop owns both: (1) most
numbers are main-lines/guessed emails, not true direct-dial → **verify** who is actually
reachable; (2) verified leads sit unworked → **draft** an approval-ready first touch for each.
The moment Kenneth sits down, every verified lead has a message waiting, not a blank field.
Appointments + closes stay Kenneth's scoreboard. Nothing is ever sent by an agent — the send
verb is Kenneth's.

## Loop behavior (one increment per run, toward the first unmet stage)
- **Stage 1 — verify.** Walk unverified workable leads; confirm a real direct reach to the
  decision-maker; set `channels.phone_verified: true`. bmw generates NEW leads only when
  verified-dialable drops below 100 — not before.
- **Stage 2 — draft.** For each verified lead (`phone_verified: true`, stage sourced/contacted),
  write a per-lead routing record to `JARVIS/wiki/raw/agents/dyno/routing-<date>.md` and dispatch
  to its first-touch channel — email→cruise, social→apex, referral→paddock. Each channel drafter
  writes a per-lead draft to `areas/auctus/<channel>/` in Kenneth's voice. spark is follow-up
  only — it never satisfies this goal.

## Verification rule (Stage 1) — NEVER fabricate a number
A number counts as `phone_verified` when ANY holds (use only data already present or a FREE public
source — NMLS Consumer Access, NJ Real Estate Commission / DOBI lookup, company team pages, web search):
  1. **DIRECT LINE** — explicit direct/cell/mobile line for the named decision-maker (bmw note says
     "direct"/"cell"/"mobile", or a free public source confirms it).
  2. **SMALL OWNER-OPERATOR SHOP** — solo/owner-operated, ≤ ~5 people, a single named principal who
     IS the buyer (family shop, aol/gmail operating email, sole DOBI registrant). The listed company
     line reaches that owner directly, so it counts.
**KILL** (leave false): large/multi-office switchboards, franchise main lines, IVR/extension trees,
division/department lines — any number where the decision-maker is NOT who answers. Stay-killed:
BOND New York (140-person), action-title-research (59), Toll Brothers division line, Coldwell franchise switchboards.

## Durability — do not skip (both stages)
`phone_verified` and `drafted` live only in `deals.json`, a rebuildable projection — a re-source wipes
them. Every time you set either, append one row to the append-only `areas/auctus/lambo/log.csv` (the
source of truth that survives rebuilds; the board replays it on read):
  - verified → `<date>,<company title>,phone-verified,,<direct phone>,,dyno,<why>`
  - killed   → `<date>,<company title>,phone-unverified,,,,dyno,<why>`
  - drafted  → `<date>,<company title>,drafted,,<channel>,,<agent>,<draft path or one-line why>`
A flag/draft in `deals.json` but NOT logged is not durable and is invisible to the gate.

## Gate
`bin/loops/gates/auctus-pipeline-full.ps1` — exits 0 only when verified ≥100 (deduped, `-VerifiedOnly`)
AND every verified workable lead carries a logged first-touch draft. Draft coverage can never get ahead
of verification (drafts run downstream).

## Checklist
- [x] 100 leads marked phone_verified (direct dial OR small-firm owner line; large/multi-office killed)
      <!-- gate confirmed 109/100 → 110 workable (2026-07). Full per-lead verify history in log.csv + goals/done/auctus-drafts.md -->
- [ ] Every verified lead has a first-touch draft logged (`drafted` event, channel cruise/apex/paddock)
      <!-- current 96/107 (2026-08-07). Gate-confirmed: verified=107, drafted=96, missing=11 (gate exit 1). This run: Union Title Company LLC (Michael Dineen, Principal/DOBI registrant, Pennsville NJ, Salem County) — no email found; confirmed active Instagram @uniontitle (2-person family shop, company account IS owner channel); apex draft at areas/auctus/apex/drafts/union-title-company-llc-michael-dineen.md; routing record at JARVIS/wiki/raw/agents/dyno/routing-2026-08-07-union-title-company-llc.md; log.csv + deals.json channels.drafted both written. Signal: family title shop since 1997 running residential+commercial on one desk. Prior run: Cass Inc. Realtors (Tekeste Ghebremicael, cruise, 95). 11 still undrafted (gate-confirmed first 8): Riverside Abstract LLC, Century 21 Venture Real Estate, Astor Brokerage Ltd, SKNJ Realty LLC (noted "not interested"), Sackman Realty, Barefoot Real Estate, Home Sweet Home Properties Inc., Corcoran Legends Realty + 3 more. NOTE: Riverside Abstract has no email or LinkedIn — skip until enriched with direct contact. NOTE: Most undrafted have phone-only channels — need web search for email/LinkedIn each run. NOTE: guard.ps1 blocks writes to paths containing "compass.md" — use contact-name or slug filenames for Compass-franchise leads. Full draft log: goals/done/auctus-drafts.md -->
- [ ] Each draft in Kenneth's voice, approval-ready, names the real decision-maker, nothing auto-sent
- [ ] Each lead deduped + compliance/DNC clean; stale leads (>21d untouched) flagged for refresh, not recounted
- [ ] Only when verified-dialable < 100: bmw generates fresh leads to refill
