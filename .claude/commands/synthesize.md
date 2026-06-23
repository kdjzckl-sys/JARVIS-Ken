---
description: Run a cross-wiki synthesis pass on a question — pull every relevant page, resolve the tensions, write one thesis page to syntheses/.
---

# /synthesize [question]

The wiki has dozens of sources, entities, and concepts but almost no synthesis pages — the layer where the second brain actually earns its name. This takes a thesis-level question ("what's my real moat with Auctus," "how do mimetic theory and EDT nest for Alt. Ego," "does the biomechanics research support my training split") and walks every relevant page to build one cited answer that resolves the tensions instead of listing them. The output is a durable synthesis page Kenneth can walk to from an entity hub — so this answer never has to be re-derived.

## Read

1. `JARVIS/wiki/index.md` first — map every candidate page across Sources, Entities, Concepts, People (wiki §5.1).
2. Read every candidate page **fully** (wiki §5.2). At this scale full reads are cheap and correct.
3. `compass.md` and `memory.md` to anchor the question to Kenneth's real strategic context — but never edit them.

## Steps

1. Resolve `[question]`. If empty, ask once: "What's the question worth synthesizing?"
2. From `index.md`, list the 5-15 pages that bear on it. Show Kenneth the candidate set in one line each before reading deep, so he can add/cut.
3. Read them fully. Build the synthesis: the answer up front, then the supporting chain with inline `(source-id)` citations, then the **tensions** — where two sources disagree — resolved explicitly with a stated rationale, not averaged away (wiki §5.4).
4. If the synthesis exposes a load-bearing gap (a claim everything hinges on that no source actually backs), stop and flag it. Offer `/deep` (Ford) to close the gap before committing the page. Don't paper over it.
5. Deliver the synthesis in-thread. Offer once: "File this to syntheses/?"
6. On yes, write `pages/syntheses/<slug>.md` per §2 with `question:` and `filed_from: query`; link every entity it touches per §4a (a synthesis is the most cross-cutting page type — it should be richly linked); add the source-id of the synthesis to each touched entity; update `index.md` Syntheses section and `log.md`.

## Rules

- Synthesis is over EXISTING wiki content. If you find yourself web-searching to answer it, that's a signal the wiki has a gap — surface it and offer Ford, don't quietly fill it from model memory (wiki §11).
- Resolve contradictions; never average them or sand them off (§5.4, §8).
- LLM-only claims can't be load-bearing in a synthesis. If a chain depends on an unverified chat claim, the synthesis is speculative until a primary source confirms it (§10).
- Never create an orphan synthesis — link at least one entity in one hop (§4a).
- Don't auto-file. Synthesize in-thread first; write the page only on Kenneth's yes.
- Never modify `decisions/`, `compass.md`, or `memory.md` — a synthesis can link to a decision but never edits one (CLAUDE.md rules 2, 5).
