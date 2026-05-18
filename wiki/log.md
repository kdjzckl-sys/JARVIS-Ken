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

Next: first real ingest. Either drop a Web Clipper article into `raw/web/` or run `/dispatch` and route a brief into `raw/agents/`.
