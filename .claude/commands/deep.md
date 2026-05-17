---
description: Spawn the researcher subagent. Structured brief with citations.
---

# /deep [question]

The question is whatever Kenneth passed. If empty, ask once: "What's the question?"

## Steps

1. Spawn the `researcher` subagent with the question.
2. Output destination: `research/YYYY-MM-DD-slug/`. Slug from the question.
3. The researcher writes:
   - `brief.md` — answer up front, evidence below, citations inline.
   - `sources.md` — raw source list with URLs and one-line relevance notes.
4. Return only the brief to Kenneth, with a pointer to `research/YYYY-MM-DD-slug/` for the full bundle.

## Rules

- Never speculate without flagging it as speculation.
- If sources disagree, surface the disagreement — don't average it away.
- If the answer is "we don't have enough to know," say so.
