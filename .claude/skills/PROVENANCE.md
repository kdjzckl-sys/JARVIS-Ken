# Vendored skills — provenance

Project-scoped Claude skills live here so dispatched subagents (aston, midas,
pagani, stark) load them reliably, including headless `claude -p` / Task Scheduler
runs. Vendored = git-pinned by copy, matching the `.mcp.json` "localize, don't
float `@latest`" posture.

| Skill | Source | Pinned commit | Notes |
|---|---|---|---|
| `canvas-design` | [anthropics/skills](https://github.com/anthropics/skills) `skills/canvas-design` | `9d2f1ae187231d8199c64b5b762e1bdf2244733d` | `canvas-fonts/` (~5.6M) is gitignored — kept local, re-fetch from source if the folder is missing. |
| `theme-factory` | [anthropics/skills](https://github.com/anthropics/skills) `skills/theme-factory` | `9d2f1ae187231d8199c64b5b762e1bdf2244733d` | `theme-showcase.pdf` gitignored (showcase only, not needed at runtime). |

## Authored in-repo (not vendored)
| Skill | Origin | Notes |
|---|---|---|
| `ui-libraries` | Written 2026-10-16 from first-party docs, npm and repo sources (lane: `areas/learning/ui-libraries/`) | Contains no third-party skill code. Recipes are clean-room, and each reference records its library's license split. |

## Not vendored here (available another way)
- **frontend-design** — installed as a plugin, user scope (`frontend-design@claude-plugins-official`, SHA `6fbe3b0…`). Referencing it project-scoped too would create a duplicate/conflicting definition — deliberately left as the single installed copy.
- **dataviz**, **artifact-design** — harness built-in skills, available to every session and subagent; nothing to vendor.

## Supply-chain note
All items above are first-party Anthropic (`anthropics/*`), safe by provenance —
no Ultron gate required. Any **third-party** skill (UI-UX Pro Max, Taste,
Impeccable, marketing packs, etc.) must clear an Ultron `/audit` + SHA-pin before
landing here, same gate as a new MCP server (CLAUDE.md §6).

To refresh a vendored skill: re-clone `anthropics/skills`, copy the folder, update
the pinned commit above.
