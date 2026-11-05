---
title: Programmatic Memory Agents
type: concept
created: 2026-10-15
last_updated: 2026-11-05
sources: [2026-11-05-learning-to-learn-from-multimodal-experience, 2026-10-15-pro-long-programmatic-memory-enables-long-horizon-reasoning]
tags: [llm-agents, context-management, memory, long-horizon]
status: stub
---

# Programmatic Memory Agents

A context management paradigm for LLM agents in long-horizon settings that resolves the core retrieval-versus-preservation tradeoff by abandoning selective memory entirely. Instead of deciding what to keep (truncation, summarization, sliding window) or how to index it (RAG, GraphRAG, compression), programmatic memory keeps a complete, structured interaction log and exposes programmatic search tools over that log at query time.

Founding source: arXiv:2607.20064 (PRO-LONG).

## The tradeoff it eliminates

All prior context management strategies must choose a position on a tradeoff axis: preserve more information → harder retrieval (signal dilution, latency, token cost); easier retrieval → information loss (selective compression). Programmatic memory is not a better position on this axis — it exits the tradeoff by making retrieval a code execution operation (grep, filter, aggregate) over a complete log rather than a similarity search over a compressed representation.

## PRO-LONG evidence

- NetHack (cross-episodic memory): up to 2.2x score over base coding agent.
- ARC-AGI-3 public game set: +18.0pp average over baseline across frontier models.
- Matches or exceeds specialized harnesses (up to 97.4% best@2) at 4.2–5.8x lower token cost.

## Relationship to [[conversational-memory]] axes

The 18 axes in [[conversational-memory]] address different layers of the retrieval stack. Programmatic memory sits outside all of them: it does not optimize what to store (axis 1), how to segment (axis 8), how to compress (axes 10–11), how to arbitrate trust at decode time (axis 13), or how to survive session compaction (axis 16). It replaces the retrieval problem with a search-over-complete-log problem, which is a qualitatively different computational structure.

## Relationship to [[jarvis]]

JARVIS faces context compaction at long sessions. Programmatic memory is a candidate design for JARVIS session continuity: instead of relying on compaction to preserve the most relevant prior state, a complete structured interaction log with programmatic tools would allow any prior event to be retrieved deterministically. The token cost tradeoff (full log is large) is balanced against PRO-LONG's finding that specialized harnesses use 4.2–5.8x more tokens anyway.

## Multimodal extension: AutoMMemo (2026-11-05-learning-to-learn-from-multimodal-experience)

PRO-LONG fixes the memory design as a complete structured log with programmatic search tools. AutoMMemo (arXiv:2605.16857) addresses the upstream question: *which* memo program is correct for a multimodal setting? It represents each memory mechanism as an executable memo program and searches the program space iteratively (update-then-retrieve evaluation → reflection-guided mutation → budget-aware tree search). The two are complementary: a PRO-LONG-style complete log could be one candidate memo program in AutoMMemo's search space. AutoMMemo is the meta-layer for cases where the multimodal context makes manual schema design unreliable. See [[autommemo]], [[conversational-memory]] (21st axis).

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #93 (PRO-LONG) / #131 (AutoMMemo multimodal extension)
- [[jarvis]] — primary architectural relevance
- [[autommemo]] — multimodal extension of this paradigm
- [[conversational-memory]] — 18th axis (PRO-LONG) / 21st axis (AutoMMemo adaptive design)
- [[agentic-evaluation]] — D86 (NetHack + ARC-AGI-3 evaluation)
- [[eval-safety-gap]] — 44th instance
