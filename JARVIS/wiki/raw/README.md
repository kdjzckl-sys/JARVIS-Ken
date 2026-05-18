# raw/

Immutable sources. JARVIS reads from here; never modifies.

- `web/` — Obsidian Web Clipper drops. Filename pattern: `YYYY-MM-DD-slug.md`. Images downloaded via the "Download attachments for current file" hotkey land in `assets/`.
- `agents/` — research outputs from JARVIS subagents. One subfolder per agent: `mercedes/`, `aston/`, `bugatti/`, `ferrari/`, `deep/`, `researcher/`. Filename pattern: `YYYY-MM-DD-slug.md`.
- `chats/` — exported ChatGPT (or other LLM) conversations. Filename pattern: `YYYY-MM-DD-slug.md`. **Low-trust by default** — see `wiki/CLAUDE.md` §10 before ingesting. Only ingest chats that produced a durable framework, decision, or question worth revisiting.
- `manual/` — hand-saved notes, transcripts, podcast notes, screenshots described in text. Filename pattern: `YYYY-MM-DD-slug.md`.
- `assets/` — images and binary files referenced from raw markdown.

Per-source frontmatter is optional in `raw/` — write what you have, don't fabricate. The processed source page in `pages/sources/` carries the canonical metadata.

After dropping a source here, tell JARVIS "ingest `raw/<bucket>/<filename>`" and the standard ingest workflow runs (see `wiki/CLAUDE.md` §4). For `raw/chats/`, the §10 LLM trust rules also apply.
