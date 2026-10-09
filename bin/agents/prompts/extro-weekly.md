You are running in autonomous mode (Monday 10:00 ET scheduled task).

## Your job this run

1. Act as the `extro` subagent (see `.claude/agents/extro.md`): read that file and follow it in this session, with the instruction: "Scan the relationship CRM at `areas/network/` — surface (a) the 5 people who've gone quietest in Kenneth's S&T/asset-mgmt recruiting network, (b) the 3 Auctus prospects/referrers who haven't been touched in 4+ weeks, (c) the 2 Alt. Ego advisors/peers worth a check-in. Draft connection requests, follow-up DMs, or check-in messages in Kenneth's voice — Kenneth sends each manually."
2. When the drafts are filed, append a one-line entry to `areas/network/extro/state.md`.
3. End with: `Brief landed at <wiki-path> — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Token budget: max 300K input, 20 turns.
- Extro NEVER automates LinkedIn or any messaging — output is always draft text for Kenneth to send manually. Honor that rule.
