---
description: Walk Kenneth through the pending clipping briefs in queue/clippings/. On approval, run the full wiki §4 ingest workflow.
---

# /ingest [source-id]

The clipping watcher (bin/clipping-watcher.ps1) drops drafted briefs in `queue/clippings/<source-id>.md` whenever Obsidian Web Clipper drops a new article in `JARVIS/wiki/raw/web/`. This command is the approval gate.

## Mode 1 — no argument

1. List every pending brief in `queue/clippings/*.md` (skip dotfiles, skip anything with `status: skipped`, `status: ingested`, or `status: backfilled`). Backfilled entries are placeholders for clippings that existed before the watcher was installed — they have no drafted brief. If Kenneth wants one of those processed, he deletes the queue file and the watcher's next catch-up pass drafts it.
2. For each, print one line: `<source-id> — <title from frontmatter of raw clipping>`.
3. If the list is empty, say `Queue is clear.` and stop.
4. Ask Kenneth which to walk. Default to oldest first.

## Mode 2 — with `[source-id]`

1. Read `queue/clippings/<source-id>.md`.
2. Print the brief verbatim. No commentary.
3. Ask: `INGEST / SKIP / EDIT / DEFER`.

## After the response

- **INGEST** — Run the full wiki §4 workflow from `JARVIS/wiki/CLAUDE.md`:
  - Write `JARVIS/wiki/pages/sources/<source-id>.md` with frontmatter, summary, key claims, quotes, connections, Kenneth's reaction (if any).
  - Touch every page mentioned in the brief's "Touches" line: create stubs for new ones, update `last_updated` and `sources` on existing ones, add contradictions sections where warranted.
  - Update `JARVIS/wiki/index.md`.
  - Append to `JARVIS/wiki/log.md` with the standard `## [YYYY-MM-DD] ingest | <title>` prefix.
  - Set the queue file's frontmatter `status: ingested` and append a `## Ingested` section with the date. Leave the file in place for audit — do not delete.
  - Remove the corresponding inbox.md line.

- **SKIP** — Set the queue file's `status: skipped` and append a `## Skipped` section with one-line reason from Kenneth. Remove the inbox.md line. Do not write to wiki.

- **EDIT** — Open the brief for Kenneth to revise (in-conversation, not external editor). When he's done, re-ask INGEST / SKIP / DEFER.

- **DEFER** — Leave the queue file as-is. Add a note under `## Deferred` with the date and the trigger condition Kenneth gives ("after I read the related Loevinger paper", "after I talk to Marc"). Leave the inbox line.

## Rules

- Never write to `JARVIS/wiki/pages/` without an explicit INGEST from Kenneth on this turn.
- Never modify files in `JARVIS/wiki/raw/`. They are immutable.
- If the brief recommendation is SKIP and Kenneth says INGEST anyway, do it — but ask once: "Brief flagged this as low-signal. Sure?"
- If the touched-pages list includes pages that don't exist and Kenneth approves, create them as stubs (`status: stub`) before linking. Do not leave dangling `[[links]]`.
- One clipping per invocation. If Kenneth wants to batch, he'll say so — then loop, but still pause for INGEST/SKIP on each.
