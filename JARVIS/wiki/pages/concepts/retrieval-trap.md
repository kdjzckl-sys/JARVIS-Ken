---
title: Retrieval Trap
type: concept
created: 2026-08-13
last_updated: 2026-08-13
sources: [2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera, 2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret]
tags: [retrieval, memory, failure-mode, reinforcement-learning, embedding]
status: stub
last_updated: 2026-09-02
---

# Retrieval Trap

A failure mode in similarity-based memory retrieval: a retrieved example is semantically similar (high embedding cosine) to the query but is *infeasible* or *incorrect* under the task's hard domain constraints. Named in arXiv:2605.19748 (CAD generation agents), where geometric constraints are the hard gate — an assembly sequence may look similar in embedding space but violate the geometric kernel, causing the agent to generate a physically impossible design.

## Mechanism

Standard retrieval ranks candidates by embedding similarity (or BM25 lexical overlap). These signals capture semantic relatedness but not constraint-feasibility. In domains with hard constraints (geometric, logical, regulatory, type-system), high-similarity candidates can be the most dangerous: they pass retrieval but fail at execution, and they do so quietly — the similarity score is high, so no retrieval-layer alarm fires. The trap worsens as the case/skill library grows: more candidates with high surface-level similarity, more chances for a geometrically or logically infeasible item to rank first.

## RL as the fix

arXiv:2605.19748 introduces a dynamic utility retrieval algorithm: instead of ranking purely on embedding distance, RL trains a retrieval policy optimized on *downstream task utility* — whether the retrieved example actually helped the agent succeed. The RL feedback signal penalizes retrievals that cause downstream failures even when the similarity score is high. This replaces the assumed correlation between similarity and utility with a learned proxy that tracks actual feasibility under the domain's hard constraints.

## Second mechanism: surface-form bias (2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret)

arXiv:2609.01556 identifies a second, **orthogonal** retrieval-trap mechanism: **surface-form anchoring**. Where the original CAD trap is a *feasibility-constraint mismatch* (retrieved item passes ranking but fails execution), surface-form bias is a *ranking failure* — the correct item is retrieved into the candidate set but cannot be ranked first because a lexically similar but structurally wrong item outranks it.

Key evidence: at the heaviest disguise tier in competition mathematics (MathNet-Retrieve, 500 queries, 117K corpus), strict Hit@1 = 0.0% for both production embedders (95% CI [0.0, 0.0]), while the correct item sits in the top 10 nearly always. In 95.2–99.8% of misses, the winning item is more lexically similar to the query than the correct answer. In embodied-agent trajectories, all three embedders fall *below hypergeometric chance* when gold must differ in both object and receptacle — the bias actively suppresses correct retrieval. See [[surface-form-bias]].

**Relationship between the two mechanisms:** they are independent and can co-occur. The CAD trap arises in domains with hard execution constraints (geometric, logical, regulatory) regardless of surface-form similarity. Surface-form bias arises in any embedding-based system where queries and correct items differ in wording, regardless of execution feasibility. A retrieved item can fail by both simultaneously (lexically similar, structurally wrong, and infeasible) or by either alone.

**Fix**: LLM reranker recovers 5–63% of the surface-form gap across two domains. The RL utility retrieval fix for the original trap and the LLM reranker fix for surface-form bias operate at different layers — RL at retrieval policy training, LLM reranker at query-time candidate reordering — and are complementary.

## Relationship to related concepts

- [[library-drift-governance]] — library-drift addresses *what stays* in the skill library (accumulation without lifecycle management → stale/harmful items). Retrieval-trap addresses *what gets fetched* from a library that may otherwise be well-curated. Both problems compound as the library grows; governing each independently is insufficient.
- [[adaptive-kg-retrieval]] — TraceBound (arXiv:2607.24800) identifies three adaptive retrieval failure modes (repeated calls, zero-result calls, misallocated exploration budget). Retrieval-trap is a fourth, orthogonal failure mode: the retrieved item *exists*, is *returned*, and ranks *first* — but is infeasible. Not a control-policy failure; a similarity-feasibility mismatch.
- [[surface-form-bias]] — second retrieval-trap mechanism; orthogonal to feasibility-constraint mismatch; operates at the ranking layer rather than the execution layer.
- [[conversational-memory]] — axes 1–14 in that concept do not address retrieval-trap. They govern what to store (verbatim vs compressed), how to maintain context fidelity, and how to organize retrieval structure. None ensure the retrieved item is task-feasible under hard domain constraints or correctly ranked when surface form diverges from structure.

## Application to JARVIS

JARVIS's hybrid recall (ripgrep + fastembed + RRF) retrieves wiki source pages and agent briefs by textual similarity. For knowledge lookup, similarity ≈ utility — retrieval-trap is low-risk. For tool or skill retrieval in a constraint-heavy agent (code generation retrieving past patterns that must type-check, constraint-satisfaction workflows retrieving procedure templates that must satisfy logical preconditions), retrieval-trap is active. RL-based utility retrieval is the structural fix — not yet in the JARVIS stack. Document this as a design risk to revisit if JARVIS ever adds a skill-retrieval layer over `.claude/agents/` files or a procedural memory store.

## Connections

- [[jarvis]] — retrieval-trap is a design risk for any JARVIS agent retrieving past patterns for reuse in constraint-heavy tasks; surface-form bias is a live risk in the current fastembed hybrid recall
- [[auctus-systems-and-ops]] — Auctus client builds accumulating skill libraries are in scope; as library size grows, trap probability grows; surface-form bias applies to any RAG pipeline
- [[surface-form-bias]] — second mechanism; see that page for the full empirical evidence and fix diagnostics
- [[2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera]] — founding source (feasibility-constraint mismatch mechanism)
- [[2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret]] — second source (surface-form anchoring mechanism)
