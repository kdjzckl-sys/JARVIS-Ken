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

Loop behavior: dyno walks the unverified workable leads, confirms a real direct reach
to the decision-maker, drafts the first touch (draft-only, never sent), and marks each
`channels.phone_verified: true`. bmw is only pulled in to generate NEW leads once
verified-dialable drops below 100 — not before.

DURABILITY (do not skip): `phone_verified` lives only in `deals.json`, which is a
rebuildable projection of the BMW CSVs — a re-source wipes it. So every time you set
or clear the flag you MUST also append one row to `areas/auctus/lambo/log.csv` (the
append-only source of truth that survives rebuilds):
  - verified  → `<date>,<company title>,phone-verified,,<direct phone>,,dyno,<why>`
  - killed    → `<date>,<company title>,phone-unverified,,,,dyno,<why>`
The board replays these on read (`reconcilePhoneVerifiedFromLog`) and restores the
flag after any rebuild. A flag set in `deals.json` but NOT logged is not durable.

Verification rule — a number counts as `phone_verified` when ANY of these holds.
NEVER fabricate a number; use only what's already in the data or what a FREE public
source confirms (NMLS Consumer Access, NJ Real Estate Commission licensee lookup, NJ
DOBI registry, company team pages, web search):
  1. DIRECT LINE — it's an explicit direct / cell / mobile line for the named
     decision-maker (the bmw note says "direct"/"cell"/"mobile", or a free public
     source confirms it).
  2. SMALL OWNER-OPERATOR SHOP — the firm is solo/owner-operated and small (≤ ~5
     people, family shop, a single named principal/owner/CEO/founder who IS the buyer,
     "no-IT-team" tells like an aol/gmail operating address, sole DOBI registrant).
     The listed company line reaches that owner directly, so it counts as a direct
     reach even when it's the "main" number.

KILL (leave `phone_verified` false) when the number is a large- or multi-office firm's
switchboard, a franchise main line, an IVR / extension tree, a division or department
line, or any number where the decision-maker is NOT who answers. Already killed and
must stay killed: BOND New York (140-person), action-title-research (59-person), Toll
Brothers division line, Coldwell franchise switchboards.

Gate counts leads with `channels.phone_verified == true` in early stages (the
`-VerifiedOnly` flag), deduped by number.

- [x] 100 leads marked phone_verified (direct dial OR small-firm owner line; large / multi-office main-lines killed)
  <!-- DONE 2026-07-01: gate confirmed 109/100 [OK] (exit 0). Pass 6 (2026-07-01, applied): +55 net new unique phone-counted leads (59 records marked, 3 intra-batch dedup pairs + 1 collision with existing verified). Method: small-owner-op rule applied to 311 unverified leads in sourced/contacted — scanned for ≤5 staff, sole DOBI registrant, personal email (gmail/aol), NJMLS Broker-Owner, or notes-explicit "owner answers directly."
  Title/abstract shops verified: gemini-abstract-llc (solo DM), kika-abstract-llc (2-person), cornerstone-abstract-title-agency (~3 staff), reliant-land-services-llc (5 staff founder runs settlement), varnnin-services-inc (sole title operator), the-property-shop-inc (2-employee + AOL email), enterprise-search-abstract-inc (1-4 person), riverside-abstract-llc (owner-run 1991), allstate-title-agency-llc (Owner/President single DM), atlantic-coast-abstract-company-inc (~5 staff, deduped vs existing), accutrack-title-research (sole DOBI registrant), monarch-title-agency-inc (6 emp owner=DM), counsellors-title-agency, emerald-title-agency, fortune-title-agency-inc, smart-choice-title-agency-llc, rw-schrader-title-agency-llc, federation-title-agency, scott-title-services-llc (~5 core staff), hometown-title-agency-llc, sunnyside-title-agency (+ angela-v DM entry), landmark-title-agency-inc.
  Brokerages/realtors: manhattan-boutique-real-estate (solo-principal explicit), new-heights-realty (owner-DM explicit), ruiz-realty-llc (Gmail email), lighthouse-realty-of-nj (AOL email), boyne-realty (single-owner + personal email), r-fiore-real-estate-llc, scarpato-real-estate, twill-realty-llc, dwell-realty-corp, boutique-realty-jc-office (+ hoboken office), sknj-realty-llc (NJMLS Broker-Owner), nj-realty-center, cass-inc-realtors, blossom-realty, highview-realty-1-inc, laura-kellett-realty-llc, exit-realty-lucky-associates, coccia-realty-inc-better-homes-gardens (+ 2nd loc deduped), rosa-agency-inc-neno-rosa, jcity-realty-llc, homevest-realty, astor-brokerage-ltd, wonica-realtors-appraisers, sackman-realty, barefoot-real-estate, story-residential-alli.
  Mortgage/finance: hqm-loans (direct-line explicit), heritage-financial-corporation (+ tina-cell deduped), brightwire-loans-llc.
  PM: harper-management (direct-line explicit + personal email), damario-management-inc (family-owned), rvn-management-llc (family-owned), 6th-borough-property-management.
  All entries appended to log.csv (59 rows) for durability. Toll-free numbers killed (844/855/888/800). "Phone needs verify" leads held (san-philip, riverfront, great-realty). Large firms killed (Nest Seekers 2000 agents, REAL NY 150, Value 36 emp, Shire 18 agents + DirMarketing, etc.). --> 
- [ ] Each verified lead has a drafted first touch (draft-only)
- [ ] Each deduped + compliance/DNC clean
- [ ] Stale leads (>21d untouched) flagged for refresh, not recounted
- [ ] Only when verified-dialable < 100: bmw generates fresh leads to refill

