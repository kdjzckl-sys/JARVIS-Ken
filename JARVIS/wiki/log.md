# Log

Chronological, append-only. Ingests, syntheses-filed-back-from-query, and lint passes. Loose Q&A does not appear here.

Entry format — keep the `## [YYYY-MM-DD] <action> | <subject>` prefix consistent so the log stays grep-able: `grep "^## \[" log.md | tail -10`.

Actions: `ingest`, `synthesis`, `lint`, `rename`, `schema-update`.

---

## [2026-05-18] schema-update | initial wiki bootstrap

- Created `wiki/` skeleton: `raw/{web,agents,assets,manual}`, `pages/{entities,people,concepts,sources,syntheses}`.
- Wrote `CLAUDE.md` schema (ingest, query, lint workflows; frontmatter; linking; voice).
- Wrote `Home.md`, `index.md`, `log.md`.
- Seeded stub pages: `auctus-systems-and-ops`, `alt-ego`, `kenneth`, plus concept hubs `gtm`, `sales-and-trading`, `strength-training`, `philosophy`, `psychology`.
- Connected the wiki to JARVIS via a new section in the root `CLAUDE.md`. Subagent research outputs route to `raw/agents/<agent>/`.

## [2026-05-18] schema-update | setup doc + migrate orphan clipping

- Wrote `wiki/SETUP.md` — Obsidian vault root, Web Clipper destination (`wiki/raw/web`, filename `{{date}}-{{title|slug}}`), `Ctrl+Shift+D` attachment hotkey, agent and manual flows, end-to-end verification.
- Moved orphan clipping out of inner starter vault (`JARVIS/JARVIS/Clippings/`) into `raw/web/2026-05-18-waiting-for-motivation-rethink.md`. Not yet ingested.
- Flagged inner `JARVIS/JARVIS/` folder as a leftover starter vault — Kenneth to decide whether to delete or ignore.

## [2026-05-18] schema-update | wiki relocated under JARVIS/

- Moved `wiki/` from JARVIS repo root → `JARVIS/wiki/` (now lives inside the Obsidian vault root, not as a sibling of it).
- Updated path references: root `CLAUDE.md` §4a (all `wiki/...` → `JARVIS/wiki/...`), `SETUP.md` (vault root + Web Clipper destination clarified), `kenneth.md` cross-links to compass/memory (depth bumped to four `..`), `wiki/CLAUDE.md` decisions-link example (depth bumped).
- Obsidian config followed the move: `.obsidian/` now lives at the inner JARVIS vault root with `attachmentFolderPath: wiki/raw/assets` resolving correctly.
- Outer `C:\Users\lionelke\Downloads\JARVIS` is repo root only; vault root is `C:\Users\lionelke\Downloads\JARVIS\JARVIS`.

## [2026-05-18] ingest | Waiting for motivation to strike? Try rethinking that (Topor, Harvard Health, 2022)

- Wrote source page `pages/sources/2026-05-18-waiting-for-motivation-rethink.md` — meaning + SMART; load-bearing claims tagged; scaffolding source, replace when Locke & Latham / Duckworth / Wood-Neal land.
- Created new concept hub `pages/concepts/goal-setting.md` — meaning layer + SMART + mechanics (to-do, accountability, single-task, temptation bundling); notes how JARVIS already implements it (compass → meaning, top-3/focus contracts → SMART).
- Updated `[[strength-training]]` — SMART check: passes S/M/A/R, missing T (no explicit deadline on BF target).
- Updated `[[alt-ego]]` — SMART check: only T partially set ("summer or fall 2026"). S and M empty. Flagged as **highest-leverage gap** the ingest surfaced.
- Updated `[[auctus-systems-and-ops]]` — SMART check: meaning layer solid ("cashflow funds Alt. Ego"), SMART layer empty (no MRR / client count / deal targets).
- Updated `index.md` — added source row, added `goal-setting`, marked source counts on touched pages, sorted concepts alphabetically.

Touched: 7 pages (1 new source, 1 new concept, 3 updated, index, log).

Decision: leave the alt-ego SMART gap as a wiki-only flag. No promotion to `decisions/`.

## [2026-05-18] schema-update | add raw/chats/ + LLM trust rules

- Created `raw/chats/` for exported ChatGPT (and other LLM) conversations.
- Wrote `wiki/CLAUDE.md` §10 — LLM-sourced material. Default trust = speculative; never load-bearing; LLM-only claims live under `## LLM-sourced (unverified)` headings on touched pages, not the main body. Frontmatter spec extended with `llm`, `participants`, `verified` fields.
- Added a "laundering LLM claims as facts" entry to §11 failure modes.
- Updated `raw/README.md` to document the chats bucket.
- Added §4b to `SETUP.md` — extension recommendation (pionxzh/chatgpt-exporter via Tampermonkey), filename convention, triage rule, verify-before-install caveat.
