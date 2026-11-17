# clipper -- memory

Owned by KERNEL (kernel). Written by clipper only, under the close ritual in its agent file (.claude/agents/clipper.md, AGENT-HOME block). One dated fact per bullet. Superseded bullets are rewritten in place; dead ones move to MEMORY-archive.md, never deleted.

## Live

- 2026-11-16: `wiki/log.md` uses Windows-1252 encoding (not UTF-8). Use `Add-Content -Path $logPath -Value $entry -Encoding Default` for appends; pure ASCII content is safe in both encodings.
- 2026-11-16: `agentic-evaluation.md` frontmatter accumulates duplicate `last_updated` fields across ingests. When updating, use `replace_all: true` on the Edit tool so both instances are replaced.
- 2026-11-16: As of the ShopGym ingest, the agentic-evaluation cluster is at D148; Auctus delivery surface at #163; JARVIS cluster Paper at #238. These are code-state facts — verify by reading the most recent index.md entry before assigning the next number.

