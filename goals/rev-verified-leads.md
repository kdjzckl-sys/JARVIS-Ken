# Goal: Rev Engine produces receipted verified leads from government records (FMCSA first), per the 11-02 plan
owner: stark
verify: ultron
gate: checklist
require_checklist: true
status: paused
review: once

**PAUSED 2026-11-03 12:55 by JARVIS:** Kenneth said "implement the plan", so a stark agent is building it NOW from
session 8887c8b5, in the MAIN checkout on `feat/verified-leads` (C: had 0.6 GB free: the pagefile grew to 22.3 GB,
so no worktree and no npm install). Do not run this goal until that session sets it back to `active` with a status note.

Opened 2026-11-02 by JARVIS to execute the build half of "Rev Engine: the verified-leads plan" (workflow
wf_8adf1eee-3a8, 31 agents). Kenneth: "ok continue". The plan, the engineering fix plan and the playbook are in the
Rev repo, `docs/goal-2026-10-28/`: VERIFIED-LEADS-PLAN.md (read §3 first), ENGINEERING-FIX-PLAN.md (file:line for
every fix), VERIFIED-LEADS-PLAYBOOK.md (sources and measured counts), RELIP-WEDGES.md, DECISIONS.md.

## Where to work
- Repo `C:\Users\lionelke\Downloads\saas-lead-gen-enterprise`. Do NOT touch the main checkout's branch. Create a worktree
  `C:\Users\lionelke\Downloads\rev-worktree-verified` on a new branch `feat/verified-leads` from
  `goal/2026-10-28-masterpiece` (d62cace or later). Check `Get-PSDrive C` first: under 3 GB free, stop and note it here.
- Commit each verified increment locally on `feat/verified-leads`. Never push, merge, deploy or send anything.

## Hard rules (Ultron gates these)
- No database connection of any kind (live or branch) until Kenneth gives the Neon BRANCH string (hands item 3).
  Never the live database. No migrations.
- No third-party LLM call, ever (Class A). No paid API, no vendor enrichment (Apollo/Clay/Enigma terms bar resale).
- Every fix lands with a check that FAILS on d62cace and passes on the branch; run checks one at a time, each after
  `py -3 -I C:/Users/lionelke/Downloads/JARVIS/bin/agents/ram-floor.py --check`. Never `tsc` on the whole repo, `next
  build` or the full suite. `CHECK_OFFLINE=1 npx tsx --conditions=react-server scripts/<one-check>.ts`.
- No person data in any URL or search. FMCSA/CT queries carry registry ids, states and dates only.
- New behaviour ships behind a flag that is OFF by default until Kenneth rules (D1-D3).

## Checklist (plan §3, days 1-7; file:line in ENGINEERING-FIX-PLAN.md)
- [ ] **Hard-rule fixes** (plan item 2, no ruling needed): third-party LLM calls only behind an explicit ratified flag
      and never in the cloud; a missing provider key throws (the mock generator leaves production); exports drop
      rejected rows and blank any size without a receipt; crawl and opt-out key on the business website, never a
      free-mail domain (today 267 yahoo.com rows = 7.1% of the cohort are dropped at Stage 2 and gmail.com is crawled);
      private-address blocks raise `SsrfBlockedError`; delete the lookup that sends owner names to a search engine.
- [ ] **`registry_record` contact receipt behind a flag, OFF by default** (plan item 3): dataset id + the record's own
      natural key; a re-query URL carrying registry ids only; field + verbatim value; `fetched_at` + dataset as-of
      date; sha256 of the raw row; scope `business_of_record`; `match_basis`. `receipts.ts`, `leadStatus.ts` and the
      export gate accept it only when complete. `phone_type` and `dnc_scrub_required` filled; trigger types beyond
      sba_7a/504. Check: an incomplete registry receipt does not verify, a complete one does (flag on).
- [ ] **CT receipts off Socrata `:id`** (plan item 3): the 11-02 wholesale reload of all 1,800,682 ka36-64k6 rows
      killed every `:id`-keyed receipt (`ct-principals-parse.ts:172,199-200`). Key on natural ids.
- [ ] **FMCSA leg behind a flag** (plan item 5, ~4 days): census `az4n-8mr2`; shared-contact guard over the WHOLE
      census (2.1% of Tri-State carriers share an email with 2+ others; a cohort-only check sees 0.4%); `cell_phone`
      exported as mobile, manual-dial only; the owner label waits on D2 ("Company Officer (MCS-150)", never "Owner");
      natural-person hold per D3 (no LLC/INC/CORP in the legal name -> held); `add_date` and authority-grant triggers;
      never ingest the AuthHist `reason` column (filer emails on Withdrawn rows). Fixture check drops a Withdrawn
      `reason` row.
- [ ] **Gate B dry run, counts only** (prep for plan item 7): the Aug-Oct 2026 Tri-State cohort (3,736 rows measured
      11-02) through the new leg OFFLINE, held rows counted by reason, no DB writes. The real Gate B (`--once` on the
      Neon branch + 50-row owner audit, 11-13/14) waits on K1 and hands item 3.
- [ ] **Ultron audit of `feat/verified-leads`** (Class A egress, flags default off, every new check fails on HEAD).

## Kill checks (plan §3)
K1 Thu 11-05: D1 not ratified or no owner label -> switch to CT Lane A (plan §3), no volume claims.
K2 Sat 11-14: under 1,000 verified from the 3,736-row cohort -> stop the volume build and diagnose.
K3 Wed 12-02: lot 1 lower bound under 90% (F2+F3) or under 85% (F5), or counsel bars registry mobiles.

## Kenneth's hands (the loop builds around these)
1. Rulings D1-D4 into DECISIONS.md by Thu 11-05 (plan §2).
2. D8 today, Rev `.env.local`: `REV_FUNNEL_PERSIST_DISQUALIFIED=0`; delete the NVIDIA, Cerebras and Mistral keys.
3. The Neon BRANCH connection string for `migrate-test-20261030` by 11-12 (D9). Hold the live migration until Gate B passes.
4. Counsel booked by 11-06 (D6); entity formed by 11-27 (D7).
5. The lender questions (draft: `inbox/routed/2026-11-02-lender-questions-and-pilot.md`), sent by Tue 11-03.
6. Read and record the data.transportation.gov terms in a browser by 11-09 (WebFetch got 403).
