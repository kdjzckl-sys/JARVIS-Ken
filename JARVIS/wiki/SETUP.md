---
title: Wiki setup — Obsidian + Web Clipper
type: reference
created: 2026-05-18
last_updated: 2026-05-18
---

# Setup

One-time configuration so sources land in the right place automatically. Keep this short — if a step breaks, update it.

## 1. Obsidian vault root

Open Obsidian on `C:\Users\lionelke\Downloads\JARVIS\JARVIS`. The wiki lives at `wiki/` inside that vault. The outer `C:\Users\lionelke\Downloads\JARVIS` is the git repo root but is **not** the Obsidian vault.

Already configured in `JARVIS\.obsidian\app.json`:

- `attachmentFolderPath: wiki/raw/assets` — downloaded images land here (path is vault-relative, so it resolves to `JARVIS/wiki/raw/assets` on disk).
- Hotkey `Ctrl+Shift+D` runs "Download attachments for current file" — hit it after clipping a web article and all referenced images get pulled local.

## 2. Obsidian Web Clipper (browser extension)

This is browser-side config — has to be done manually in the extension, not in the repo.

In the Web Clipper settings:

- **Vault:** whatever Obsidian shows as the vault name when opened on `C:\Users\lionelke\Downloads\JARVIS\JARVIS`.
- **Note location / folder:** `wiki/raw/web` (vault-relative).
- **Filename template:** `{{date}}-{{title|slug}}` — produces files like `2026-05-18-some-article.md`. Matches the convention in `raw/README.md`.
- **Tags:** at minimum `clippings`. Optional: per-template tags by domain.

After clipping, the article lands in `wiki/raw/web/`. Hit `Ctrl+Shift+D` to pull images into `wiki/raw/assets/`. Then tell me "ingest `raw/web/<filename>`" and the §4 workflow in `CLAUDE.md` runs.

## 3. Agent research outputs

Subagent briefs (`/dispatch` → Mercedes / Aston / Bugatti / Ferrari, `/deep` → researcher) write straight to `wiki/raw/agents/<agent>/YYYY-MM-DD-<slug>.md`. No browser step. After the agent finishes, say "ingest the last <agent> brief" or "ingest `raw/agents/<agent>/<file>`".

## 4. Manual notes

Hand-saved notes, transcripts, podcast notes, screenshots — write or paste them into `wiki/raw/manual/YYYY-MM-DD-<slug>.md` directly, then ingest.

## 4b. ChatGPT / LLM chats

ChatGPT chats land in `wiki/raw/chats/YYYY-MM-DD-<slug>.md`. They are **low-trust by default** — see `CLAUDE.md` §10 for the full rules. Short version: chats are good for generating questions and brainstorming; bad for citable facts. Every claim from a chat is `speculative` and never load-bearing.

**Recommended tool:** [pionxzh/chatgpt-exporter](https://github.com/pionxzh/chatgpt-exporter) — open-source userscript (install via Tampermonkey or Violentmonkey). Adds an Export button to ChatGPT's UI; one click gives you clean Markdown for the current chat. Works on chat.openai.com and chatgpt.com. Maintained, widely used, no API key needed.

Filename convention: `YYYY-MM-DD-<short-topic>.md` where the topic is what you'd remember the chat by (e.g. `2026-05-18-alt-ego-persona-naming.md`).

**Verify before you install** — extension/userscript ecosystems shift fast. If pionxzh's exporter looks abandoned when you check, fallback to plain copy-paste into a markdown file. The wiki doesn't care how the chat got into `raw/chats/`, only that it's there.

**Triage rule** — most chats don't belong in the wiki. Only export and ingest the ones where the conversation produced a durable framework, decision, or question worth revisiting. Everything else lives in ChatGPT's history.

## 5. Optional: search

At small scale (~100 sources, ~hundreds of pages) `index.md` is enough — I read it first on every query. If/when the wiki grows past that, add `qmd` (local BM25 + vector search over markdown) or a vibe-coded search script. Update the query workflow in `CLAUDE.md` when that happens.

## 6. Verifying the loop end-to-end

After setup, drop one article in and run the full ingest. If a source page, an updated entity page, an index entry, and a log line all appear cleanly, the loop works.
