# Legend

One color per lane. Four colors and a grey — nothing else is colored.

|                                  |            |                                           |
| -------------------------------- | ---------- | ----------------------------------------- |
| <span class="jc-sw jc-y"></span> | **Yellow** | Command — chairman, `index.md`, this file |
| <span class="jc-sw jc-b"></span> | **Blue**   | Auctus — the cashflow business            |
| <span class="jc-sw jc-r"></span> | **Red**    | Alt. Ego — the big bet                    |
| <span class="jc-sw jc-g"></span> | **Green**  | Personal — self, money, network, learning |
| <span class="jc-sw jc-n"></span> | **Grey**   | No lane — raw clips, plumbing, unfiled    |

---

## Where the lanes show up

**In the file explorer** — on the agent folders under `wiki/raw/agents/`, because the path is the only place the lane is written down:

- Blue: mercedes, bmw, aston, rolls, cruise, dyno, spotter
- Red: bugatti, ferrari, midas, pagani, maybach, and the `Alt. Ego Notebook/` folder at the vault root (its `_templates/` stay grey)
- Green: kenny, berkshire, bolt, ford, structuro, ultron, vision, extro, and the `Reading Notebook/` folder at the vault root
- Yellow: chairman
- Grey: hermes-mail, and all of `raw/web`, `raw/manual`, `raw/chats`

**In graph view** — on everything, including pages, because the graph can match on tags. A page tagged `#auctus` turns blue, `#alt-ego` turns red, `#training` / `#philosophy` / `#network` turn green. That's where you see the whole vault split by lane at once.

## Two deliberate gaps

**`wiki/pages/` is uncolored in the explorer.** A page's lane lives in its tags, not its path, so the file tree genuinely can't know it — coloring it would be guessing. Pages read as plain white: finished, lane-agnostic. Use the graph, or search `tag:#auctus`, when you want them split.

**A page tagged with two lanes gets one color.** Whichever group matches first wins. If that starts mattering, the fix is a `lane:` frontmatter field, not more colors.

## Unfiled

Loose `.md` files at the vault root — `AI Therapy App.md`, `Chaos Tracker.md`, `today-workout.md` — render grey with a dashed underline. No folder, no lane. Ingest them into `wiki/pages/` or move them to `wiki/raw/manual/`.

## Changing it

Five hex values at the top of `.obsidian/snippets/jarvis-color-system.css`. Change one and every rule using it follows. Graph groups: Settings → Graph view → Groups. Obsidian must be **closed** when editing `graph.json` directly, or it overwrites on exit.

## One vault

Vault root is `JARVIS/` — `wiki/` and this file. The rest of the repo (`areas/`, `journal/`, `goals/`, `decisions/`) is JARVIS attention state, handled in Claude Code, deliberately not in Obsidian. A `.obsidian/` at the repo root means the whole repo got opened as a second vault by accident; it's gitignored, delete it.
