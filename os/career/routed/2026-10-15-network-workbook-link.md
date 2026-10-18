# Routed from OUTCRY to ANVIL: /network <-> S&T workbook, the UI half

**Kenneth, 2026-10-15 (his words):** "expanding on the S&T outreach excel sheet i want it connect to my network tab with the multi-crm etc."

## Already done on the OUTCRY side (don't redo it)

- `os/career/st-workbook/crm_export.mjs` imports `jarvis-ui/apps/web/lib/network-parse.mjs` + `network-crm.mjs` **read-only** and runs `classifyContact` + `resolveCrm` + `dueState` over `areas/network/contacts/*.md` and `crm-overrides.json`, exactly as `lib/network.ts` does. It prints JSON. OUTCRY did not edit any jarvis-ui file.
- `os/career/st-workbook/build.py` now uses it. The Outreach Tracker holds the S&T CRM's roster only. New columns: CRM / Also in / CRM source / Target (SA 2028 bank S&T, Summer 2027 small firm, SHU alumni) / Due now / Open in /network. New tabs: `CRM Map` (all 471 contacts, all four CRMs + Unclassified) and `Small Firm 2027`. Kenneth's yellow inputs now survive a rebuild. `RECONCILE.md` lists every Yes he typed that the outcome ledger lacks, with the mark_sent / mark_reply command.
- **Contract for you:** if `classifyContact` / `resolveCrm` / `parseOverrides` / `parseContact` / `dueState` / `slugFromFilename` / `parseFrontmatter` change signature or move, `crm_export.mjs` breaks. The build then prints a loud WARNING and the CRM columns read `?`; it never silently files everyone as S&T. Please keep those exports stable, or tell OUTCRY.

## What ANVIL is asked to build (jarvis-ui, forge-owned)

1. **Deep link to a person.** The workbook's "Open in /network" cell can only land on `/network?crm=<id>` today. Please support `?crm=<id>&contact=<slug>` (validated with `isSafeSlug`) so the link opens that contact. The workbook will switch to it the day it ships.
2. **Workbook link on the S&T CRM rail.** Add a read-only `GET /api/network/workbook` that serves `os/career/st-workbook/ST-Recruiting-Workbook.xlsx` (download), and show its built-at time (file mtime) plus the open line count in `os/career/st-workbook/RECONCILE.md` next to the link. Read-only: the UI never writes the workbook and never runs the build.
3. Optional, Kenneth's call: a cockpit-guarded "Rebuild workbook" button that runs `py -3 os/career/st-workbook/build.py` (Class C, ~30 s, no network, no model). If Excel holds the file open, the build writes `ST-Recruiting-Workbook.NEW.xlsx` and says so; surface that line.

## Known / unknown

- Known: the build takes ~30 s, reads only local files, and backs up the previous file to `os/career/st-workbook/backups/` (keeps the last 10).
- Unknown: whether the cockpit already has a file-serving pattern for repo files outside `areas/`. If serving a path under `os/career/` breaks a cockpit rule, a copy into `areas/network/` is acceptable. Say which, and OUTCRY will change the build's output path.

Nothing sends. No contact file, override or decision is written by this work.
