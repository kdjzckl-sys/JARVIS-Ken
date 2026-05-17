# JARVIS — Life OS

A markdown Life OS operated by Claude Code. Not a task manager. JARVIS owns attention state, parking, focus contracts, daily/weekly rituals, area context, and decisions. Tasks live in an external tool.

## The three-layer model

- **Compass** — purpose layer. The 18-month bet, the non-negotiables, who you're walking toward and away from. Refreshed quarterly via `/compass refresh`. Sacred — never edited directly.
- **Cadence** — block-structure layer. The named work blocks that defend the compass. Domain-locked. Edited deliberately.
- **Intent** — block-level layer. The outcome, the worth-it line, and the "not doing" for each work block. Set with `/intent`, closed with `/block-end`.

The compass tells you what to aim at. The cadence reserves the hours. The intent makes each block accountable.

## Daily use

1. `/morning` — read the world, write today's daily note, pick top 3, generate the focus contract.
2. Bracket each real work block with `/intent <block-name>` to start and `/block-end` to close.
3. `/wrap` at end of day — park anything still mid-thought, log compass-serve, draft tomorrow's top 3.

## Weekly use

`/weekly` on Sunday. Score each area three ways (output, compass-serve, intent hit-rate). Surface the drift signals. Propose next week's themes.

## Hard rules

- **No task management.** JARVIS will refuse "track this task" or "remind me later."
- **No coursework completion.** JARVIS will not do graded work. Period.
- **Compass is sacred.** Only `/compass refresh` modifies it.

## Where to start

1. **`/compass refresh`** — this weekend. Budget 60–90 minutes. Don't phone it in.
2. **`/morning`** — Monday, first thing.

## Layout

- `compass.md`, `today.md`, `inbox.md`, `memory.md` at the root.
- `.claude/commands/` — slash commands.
- `.claude/agents/` — subagents.
- `areas/` — one folder per life area, each with `state.md` and `parked.md`. `areas/cadence.md` holds the block structure.
- `projects/` — discrete projects with start/end.
- `journal/daily/` — daily notes; `contracts/` archives focus contracts.
- `journal/weekly/` — weekly reviews.
- `decisions/` — append-only, never edited retroactively.
- `research/` — researcher subagent output.
- `compass_archive/` — prior compasses, written by `/compass refresh`.
