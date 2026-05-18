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

Next: first real ingest of `raw/web/2026-05-18-waiting-for-motivation-rethink.md` (Harvard piece on motivation/SMART goals) — natural touch on `[[strength-training]]` and likely a new `[[goal-setting]]` concept page.
