---
description: Break down a book, paper, or chapter Kenneth is reading into a structured wiki source page — argument, claims, what changes if it's right.
---

# /breakdown [title or citation]

Kenneth read something off-screen — a philosophy book, an EDT paper, a finance chapter — and wants it compiled into the second brain so he never re-derives it. This is the on-ramp for texts that never passed through the Web Clipper, so they skip the `/ingest` queue. Ford reads or reconstructs the text, breaks down the actual argument (not a vibes summary), and the result lands as a wiki source page wired to the graph. The point is leverage: read once, keep forever, walk to it from an entity hub later.

## Read

1. `JARVIS/wiki/index.md` — does a source page already exist for this text? If yes, this is an update, not a new ingest. Say so and stop unless Kenneth wants it re-run.
2. `JARVIS/wiki/CLAUDE.md` §2 (frontmatter), §4 (ingest), §4a (no-orphan rule). The output obeys these.
3. `compass.md` and `memory.md` only to know which venture/domain the text serves, so the entity link is right.

## Steps

1. Resolve the target. If `[title or citation]` is empty, ask once: "Which text, and do you have it in hand or should Ford pull it?"
2. Dispatch the `ford` subagent in **dossier-of-a-text** mode with a fixed structure: (a) one-line thesis of the text, (b) the load-bearing argument in 3-6 steps, (c) key claims bulleted with the strongest tagged `**load-bearing**`, (d) 2-4 verbatim quotes worth preserving with section anchors, (e) what it contradicts or strengthens in Kenneth's existing wiki, (f) "what changes if it's right." Ford checks `index.md` + candidate pages before any web search — wiki is the first stop.
3. Ford writes the raw brief to `JARVIS/wiki/raw/agents/ford/YYYY-MM-DD-<slug>.md`.
4. Return the thesis + load-bearing claims to Kenneth in-thread. Ask: `INGEST / SKIP / EDIT`.
5. On **INGEST**, run the wiki §4 workflow: write `pages/sources/<source-id>.md` from the brief (book/paper gets `type: source`, `author`, `published`, `url` if any); create concept stubs for every framework the text names so links resolve; link the venture/domain entity first per §4a; add the source-id to each touched page's `sources` and update `last_updated`; update `index.md`; append to `log.md`.
6. Run the §4a completion test on three touched pages — each must reach an entity in one hop. If any is an orphan, fix before logging done.

## Rules

- Never fabricate quotes. If Ford doesn't have the actual text, the brief says "reconstructed from secondary sources" and quotes are omitted, not invented (§8).
- LLM-only reconstructions are `status: speculative` and never tagged load-bearing (§10).
- Do not write to `pages/` without an explicit INGEST on this turn.
- This is not coursework. /breakdown explains and compiles a text; it never writes anything Kenneth submits as his own work. If the text is an assigned reading he's trying to avoid doing, break it down for understanding — do not produce his deliverable.
- One text per invocation. Batch only if Kenneth says so.
- If a contradiction with an existing page surfaces, add a Contradictions section noting both sources — never overwrite (§4 step 4).
