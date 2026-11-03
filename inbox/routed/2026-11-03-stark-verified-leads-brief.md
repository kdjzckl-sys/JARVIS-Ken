# Brief for stark: build the Rev verified-leads plan (Kenneth 11-03: "implement the plan")

Launch this as a stark agent from JARVIS window 8887c8b5 (or any JARVIS window) once free RAM >= 2,200 MB, commit
< 90% and C: has > 2 GB free (it hit 22 MB on 11-03 13:05: the pagefile grew to 23.4 GB; a reboot shrinks it).
The nightly goal goals/rev-verified-leads.md is PAUSED until this run reports.

---

Kenneth said "implement the plan" (2026-11-03). The plan is "Rev Engine: the verified-leads plan", produced 11-02 by a 31-agent review of the Rev Engine repo. You are building its engineering half. Kenneth owns the rulings, money, counsel, .env.local, the live database and anything sent; you own code + checks.

REPO: C:\Users\lionelke\Downloads\saas-lead-gen-enterprise (Next.js + TS, Neon). It is on branch goal/2026-10-28-masterpiece at d62cace, with Kenneth's uncommitted docs (docs/goal-2026-10-28/DECISIONS.md modified; ENGINEERING-FIX-PLAN.md, VERIFIED-LEADS-PLAN.md, VERIFIED-LEADS-PLAYBOOK.md, RELIP-WEDGES.md untracked; data/audit/ untracked). Run `git switch -c feat/verified-leads` in THIS checkout (no worktree, no npm install: disk is tight). Never commit those docs or data/audit/; commit only your code and checks. Commit each verified increment locally on feat/verified-leads. Never push, merge, deploy, or switch branches with your changes uncommitted.

READ FIRST, in this order:
1. docs/goal-2026-10-28/VERIFIED-LEADS-PLAN.md: §1, §2 (D1-D4, D8), §3 "Days 1-7" items 2, 3 and 5.
2. docs/goal-2026-10-28/ENGINEERING-FIX-PLAN.md: §2 (confirmed defects 1-8, each with file:line, fix and the check that proves it), §4b, §6 (this week's sequence).
3. docs/goal-2026-10-28/DECISIONS.md (ratified #1-#5 and R1-R4) and RELIP-WEDGES.md.

SCOPE, in order. Each fix lands with a check (scripts/check-*.ts, matching the repo's existing style) that you RUN BEFORE the fix and see FAIL, then run after and see PASS. Record both outputs.
A. The confirmed defects in ENGINEERING-FIX-PLAN §2 (#1-#8) plus plan §3 item 2: third-party LLM calls only behind an explicit ratified flag and never in the cloud; a missing provider key throws and the mock generator cannot run in production; exports drop rejected rows and blank any size without a receipt; crawl and opt-out key on the business website, never a free-mail domain (today yahoo.com rows are dropped at Stage 2 by config/aggregators.ts before the registry fast path, and gmail.com gets crawled); private-address blocks raise SsrfBlockedError; delete the lookup that sends owner names to a search engine; the owner-title run-on and page-identity defects (#5, #6) as the fix plan specifies.
B. Plan item 3: a `registry_record` contact receipt behind a flag that is OFF by default (D1 is not ruled yet). Fields: dataset id + the record's natural key; a re-query URL carrying registry ids only; the field + verbatim value; fetched_at + the dataset's as-of date; sha256 of the raw row; scope `business_of_record`; match_basis. receipts.ts, leadStatus.ts and the export gate accept it only when complete AND the flag is on. Fill phone_type and dnc_scrub_required; widen trigger types beyond sba_7a/sba_504. Also move CT principals receipts off the Socrata `:id` (lib/providers/sources/ct-principals-parse.ts ~172,199-200) onto natural keys: CT reloaded all 1,800,682 ka36-64k6 rows on 11-02, killing every :id receipt.
C. If A and B are done and verified: plan item 5, the FMCSA census leg (dataset az4n-8mr2 on data.transportation.gov) behind a flag OFF by default, per the plan's bullet list (whole-census shared-contact guard; cell_phone as mobile, manual-dial only; owner label held for D2, never "Owner"; natural-person hold per D3; add_date and authority-grant triggers; never ingest the AuthHist `reason` column). Use SYNTHETIC fixtures only (field names from the dataset's metadata); do not put real carrier rows in the repo.

HARD RULES:
- Class A: no lead/owner/person data into any URL, web search or non-Anthropic service. No third-party LLM calls at all. No paid APIs, no vendor enrichment.
- No database connection of any kind (live or Neon branch). No migrations. Don't read or print .env.local values (names-only greps are fine); don't edit .env.local (that's Kenneth's D8).
- RAM: before every node/tsx/npx/python process run `py -3 -I C:/Users/lionelke/Downloads/JARVIS/bin/agents/ram-floor.py --check`; if it prints BELOW, wait and retry, don't run. Never run tsc on the whole repo, next build, eslint on the repo, or the full check suite. Single checks only: `CHECK_OFFLINE=1 npx tsx --conditions=react-server scripts/<one-check>.ts` from the repo root (if npx hits the 8K command-line limit, use `node node_modules/tsx/dist/cli.mjs`).
- Disk: run `powershell -NoProfile -c "[math]::Round((Get-PSDrive C).Free/1MB)"` before each commit; under 300 MB, stop and report.
- Anything touching auth, secrets, egress, SSRF or the export gate: build it secure, but do NOT self-certify; list it for Ultron's audit.
- If a fix needs a Kenneth ruling (D1-D4), build it behind a default-off flag and say which ruling turns it on.
- Progress: every ~20 minutes append 2-3 lines to C:/Users/lionelke/Downloads/JARVIS/runtime/handoff/stark-verified-leads-progress.md (what landed, what's next) so the work survives a crash. If that file already exists, read it first and continue from it.

FINAL REPORT (your last message): every commit (hash + one line); for each fix the check name with its FAIL-before and PASS-after evidence; what you deferred and why; the flags you added and which ruling turns each on; the exact list of surfaces Ultron must audit; disk and RAM at the end.
