You are running in autonomous mode (no human reviewer this turn). Kenneth set up a Windows scheduled task to fire this prompt every Monday at 07:00 ET.

## Your job this run

1. Read `areas/auctus/mercedes/queue.md`. The top-most uncommented line is the industry to scan this week. If the queue is empty, append a line to `inbox.md` saying `mercedes queue empty — needs refill` and exit.
2. Use the Task tool to dispatch the `mercedes` subagent with the industry name and the instruction: "Run a full AI-gap scan for this industry — surface every workflow-grade gap in make-more, save-time, and tooling categories, flag the ones that fit Auctus's current offer in a separate callout."
3. When the subagent returns, append a one-line entry to `areas/auctus/mercedes/state.md` (create with `# Mercedes — run log` if it doesn't exist).
4. Mark the queue item as committed: rewrite `areas/auctus/mercedes/queue.md` with the top line commented out (`# <industry>`) so next week's run picks the next industry.
5. End your final message with exactly: `Brief landed at <wiki-path> — ready to /ingest when you want it processed.` where `<wiki-path>` is the brief the subagent wrote.

## Constraints

- Do not call any tool that prompts for confirmation. Permissions are auto-skipped.
- Do not write to `compass.md`, `memory.md`, or `decisions/` — those are sacred per the standing brief.
- Token budget is bounded (max 500K input, 30 turns). If you can't complete the scan in budget, save partial progress to the brief and end with a note `partial: true` in frontmatter.
