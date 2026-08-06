---
title: Complementary Learning Systems
type: concept
created: 2026-08-06
last_updated: 2026-08-06
sources: [2026-08-06-contextual-agentic-memory-is-a-memo-not-true-memory]
tags: [neuroscience, memory, llm, agentic-memory]
status: stub
---

# Complementary Learning Systems

Neuroscience theory of biological memory architecture: intelligence requires two complementary systems operating in parallel.

1. **Hippocampus** — fast, exemplar-based storage. Binds new experiences rapidly into episodic memory. Generalizes by similarity to stored cases (nearest-neighbor retrieval). Essential for one-shot learning and event recall.
2. **Neocortex** — slow, weight-based consolidation. Extracts abstract rules and structure from repeated exposure over time. Generalizes by applying learned rules to inputs never seen before, including compositionally novel combinations.

Biological intelligence couples both. Damage to either produces characteristic deficits:
- Hippocampal lesions → anterograde amnesia (can't form new episodic memories, but abstract skills survive).
- Neocortical lesions → loss of abstract skill and knowledge without total amnesia.

## AI relevance

The founding source for this concept in the wiki (2026-08-06-contextual-agentic-memory-is-a-memo-not-true-memory, arXiv:2604.27707) argues that current agentic memory systems implement only the hippocampal half. Vector stores, RAG, scratchpads, and context management are all lookup-by-similarity — fast exemplar retrieval. None implement weight-based neocortical consolidation (which would require actual gradient updates to model weights based on agent experience).

**Consequence**: a provable generalization ceiling exists for compositionally novel tasks. No amount of context expansion or retrieval quality improvement can cross it, because the ceiling is a property of the retrieval paradigm (hippocampal-only), not of its parameters.

**Security consequence**: injection into the retrieval index propagates to all future sessions (memory poisoning), because the hippocampal system has no consolidation filter — it stores without abstraction or verification.

## TODO

- Primary CLS sources: McClelland et al. (1995) original CLS paper; Kumaran et al. (2016) review. The arXiv paper cites but does not reproduce their empirics.
- The arXiv paper's co-existence proposal (hippocampal + neocortical AI) needs the full paper to understand concretely — abstract only ingested.

## Related

- [[conversational-memory]] — all eight axes there are hippocampal-tier optimizations; this concept provides the theoretical ceiling above them
- [[jarvis]] — entity; JARVIS recall is hippocampal-only
- [[auctus-systems-and-ops]] — entity; Auctus agentic builds inherit the same constraint
