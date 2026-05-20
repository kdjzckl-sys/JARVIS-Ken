---
description: Spawn Ford (personal research agent). One Obsidian-visible brief with citations.
---

# /deep [question]

The question is whatever Kenneth passed. If empty, ask once: "What's the question?"

## Steps

1. Spawn the `ford` subagent with the question.
2. Ford picks a mode (pulse / litreview / dossier / concept) and states it at the top of the brief.
3. Ford writes one file to `JARVIS/wiki/raw/agents/ford/YYYY-MM-DD-<slug>.md` — answer up front, evidence below, sources inline at the bottom.
4. Return only the brief summary to Kenneth, with the wiki path so he can `/ingest` if he wants it processed into the knowledge graph.

## Rules

- Never speculate without flagging it as speculation.
- If sources disagree, surface the disagreement — don't average it away.
- If the answer is "we don't have enough to know," say so.
- Ford checks the wiki (`JARVIS/wiki/index.md` + candidate pages) BEFORE web searching — the second brain is the first stop.
