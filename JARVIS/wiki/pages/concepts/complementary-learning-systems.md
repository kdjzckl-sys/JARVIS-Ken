---
title: Complementary Learning Systems
type: concept
created: 2026-08-06
last_updated: 2026-08-06

sources: [2026-08-06-contextual-agentic-memory-is-a-memo-not-true-memory, 2026-08-06-cognifold-always-on-proactive-memory-via-cognitive-folding]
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

## CogniFold: three-layer extension (2026-08-06-cognifold-always-on-proactive-memory-via-cognitive-folding)

CogniFold (arXiv:2605.13438) is the first paper in the wiki claiming to implement all three CLS layers. It extends the two-layer CLS theory (hippocampus + neocortex) by adding a **prefrontal intent layer**, emulating the prefrontal cortex as the locus of intentional control and decision-making.

The mechanism: graph-topology self-organization where cognitive structures proactively assemble from event streams, merge when semantically similar, decay when stale, relink through associative recall, and surface intents when concept-cluster density crosses a threshold.

**Relationship to the lookup ceiling**: the founding CLS paper in this wiki (arXiv:2604.27707) established a provable generalization ceiling for all retrieval-based AI memory — all current agentic memory is hippocampal-only (lookup). CogniFold's claim is to cross that ceiling by adding the neocortical consolidation layer (slow structure-extraction) and the prefrontal intent layer (proactive intent surfacing). If the claim holds under full-paper examination, it is the first architecture documented here that attempts to break the lookup tier.

**Caution**: abstract only. The claim that CogniFold "uniquely produces memory structures that match cognitive expectations" on CogEval-Bench requires the full paper. The three-layer extension is the framing; whether the implementation actually produces abstract rule generalization (neocortical) rather than a sophisticated retrieval variant is not adjudicable from the abstract.

## TODO

- Primary CLS sources: McClelland et al. (1995) original CLS paper; Kumaran et al. (2016) review. The arXiv paper cites but does not reproduce their empirics.
- The arXiv paper's co-existence proposal (hippocampal + neocortical AI) needs the full paper to understand concretely — abstract only ingested.
- CogniFold (arXiv:2605.13438) full paper — adjudicate whether the three-layer extension produces genuine abstract-rule generalization or a retrieval variant.

## Related

- [[conversational-memory]] — all eight axes there are hippocampal-tier optimizations; this concept provides the theoretical ceiling above them
- [[jarvis]] — entity; JARVIS recall is hippocampal-only
- [[auctus-systems-and-ops]] — entity; Auctus agentic builds inherit the same constraint
