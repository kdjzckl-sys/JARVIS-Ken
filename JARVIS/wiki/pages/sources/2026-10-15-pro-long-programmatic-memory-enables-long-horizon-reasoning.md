---
title: "PRO-LONG: Programmatic Memory Enables Long-Horizon Reasoning"
type: source
created: 2026-10-15
last_updated: 2026-10-15
source_id: 2026-10-15-pro-long-programmatic-memory-enables-long-horizon-reasoning
raw: raw/web/2026-10-15-pro-long-programmatic-memory-enables-long-horizon-reasoning.md
author: unknown
published: 2026-07
url: https://arxiv.org/abs/2607.20064
sources: []
tags: [llm-agents, context-management, programmatic-memory, long-horizon, evaluation]
status: stub
---

# PRO-LONG: Programmatic Memory Enables Long-Horizon Reasoning

arXiv:2607.20064v3 (cs.AI). Abstract only.

## Summary

PRO-LONG (Programmatic Long-horizon memory) is a minimal context management framework for LLM agents in long-horizon, exploratory settings. It addresses the central tradeoff in context management — preserving more information makes relevant details harder to retrieve — by abandoning selective memory entirely: PRO-LONG keeps a complete, structured interaction log and uses programmatic tools to search this history efficiently. This is distinct from every prior axis in [[conversational-memory]]: it is not truncation, summarization, sliding window, RAG over a chunked store, or graph extraction — it is full-history retention with code-level search as the retrieval mechanism.

Evaluated on two long-horizon benchmarks: NetHack (cross-episodic memory) and the full ARC-AGI-3 public game set.

## Key claims

- **load-bearing**: "PRO-LONG addresses the tradeoff by keeping a complete, structured interaction log and using programmatic tools to search this history efficiently." This collapses the info-preservation vs. retrieval tradeoff by making retrieval a programmatic operation over a complete log rather than a similarity search over a compressed store.
- NetHack (cross-episodic memory): PRO-LONG scores reach up to 2.2x those of a base coding agent.
- ARC-AGI-3 public game set: +18.0 percentage-point average improvement over baseline agent across frontier models.
- Matches or exceeds state-of-the-art specialized harnesses (up to 97.4% best@2) while using 4.2–5.8x fewer tokens.
- Code and logs: https://github.com/alexisfox7/PRO-LONG

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #93: any Auctus client build deploying long-horizon agentic workflows (multi-step research, iterative compliance verification, overnight loops) should consider programmatic memory as the default context management strategy; PRO-LONG provides token efficiency at parity or better performance vs. specialized harnesses; complete-log + programmatic search avoids the selective-memory failure mode (decisions about what to keep) entirely; abstract only, paper #167 in JARVIS multi-agent cluster. D86 in [[agentic-evaluation]]. 44th instance of [[eval-safety-gap]]. See [[programmatic-memory-agents]], [[jarvis]].
- [[jarvis]] — JARVIS runs long-horizon sessions and faces the same context management tradeoff PRO-LONG targets; the programmatic memory approach (full structured log + programmatic search) is a direct candidate for JARVIS session continuity across context compaction.
- [[conversational-memory]] — 18th architecture axis: programmatic memory resolves the info-preservation/retrieval tradeoff that all prior 17 axes address by optimization (verbatim chunks, compression, embeddings, GraphRAG, etc.) rather than elimination.
- [[agentic-evaluation]] — D86; long-horizon exploratory task evaluation; evaluated on NetHack and ARC-AGI-3.
- [[eval-safety-gap]] — 44th instance: token-constrained selective memory = proxy; complete programmatic log + search = target for sustained long-horizon reasoning.
- [[programmatic-memory-agents]] — founding source (new concept stub).
