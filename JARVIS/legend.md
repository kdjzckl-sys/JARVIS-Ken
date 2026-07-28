# Legend

Three primaries and a grey. The color tells you **where a note sits in the pipeline** — raw → page → synthesis — not which agent wrote it.

| | | |
|---|---|---|
| <span class="jc-sw jc-y"></span> | **Yellow** | Act from it |
| <span class="jc-sw jc-b"></span> | **Blue** | Know it |
| <span class="jc-sw jc-g"></span> | **Grey** | Not done yet |
| <span class="jc-sw jc-r"></span> | **Red** | Fix it |

---

**Yellow — act from it.** `index.md`, this file, `wiki/pages/syntheses/`, and `raw/agents/chairman/`. The top of the stack: the things you read to make a decision, not to learn a fact.

Syntheses is at **0 notes** against 215 pages. Nothing has been resolved into a thesis yet — that gap is meant to be visible. `/synthesize` closes it.

**Blue — know it.** Everything in `wiki/pages/`: sources (87), concepts (88), entities (34), people (6). Finished, cited, linked. The type is in the folder name; it doesn't need its own color too.

**Grey, italic — not done yet.** All of `wiki/raw/` (517): agent briefs, web clips, chats, manual notes. Input, not output. It should look unfinished, because it is.

**Red — fix it.** Loose `.md` files sitting at the vault root with no folder — right now `AI Therapy App.md`, `Chaos Tracker.md`, `today-workout.md`. Ingest them into `wiki/pages/` or move them to `wiki/raw/manual/` and the red goes away.

---

Tags render as blue outlined pills; `#superseded` goes grey with a strike-through. H1 yellow, H2 blue, everything below stays default.

## Changing it

Four hex values at the top of `.obsidian/snippets/jarvis-color-system.css` drive everything — change one and every rule using it follows. Graph groups: Settings → Graph view → Groups (three groups, same colors). Obsidian must be **closed** when editing `graph.json` directly, or it overwrites on exit.

## One vault

The vault root is `JARVIS/` — `wiki/` and this file. The rest of the repo (`areas/`, `journal/`, `goals/`, `decisions/`) is JARVIS attention state, handled in Claude Code, deliberately not in Obsidian. A `.obsidian/` appearing at the repo root means the whole repo got opened as a second vault by accident; it's gitignored, delete it.
