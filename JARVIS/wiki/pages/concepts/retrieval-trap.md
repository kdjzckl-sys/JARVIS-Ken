---
title: Retrieval Trap
type: concept
created: 2026-08-13
last_updated: 2026-08-13
sources: [2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera]
tags: [retrieval, memory, failure-mode, reinforcement-learning]
status: stub
---

# Retrieval Trap

A failure mode in similarity-based memory retrieval: a retrieved example is semantically similar (high embedding cosine) to the query but is *infeasible* or *incorrect* under the task's hard domain constraints. Named in arXiv:2605.19748 (CAD generation agents), where geometric constraints are the hard gate — an assembly sequence may look similar in embedding space but violate the geometric kernel, causing the agent to generate a physically impossible design.

## Mechanism

Standard retrieval ranks candidates by embedding similarity (or BM25 lexical overlap). These signals capture semantic relatedness but not constraint-feasibility. In domains with hard constraints (geometric, logical, regulatory, type-system), high-similarity candidates can be the most dangerous: they pass retrieval but fail at execution, and they do so quietly — the similarity score is high, so no retrieval-layer alarm fires. The trap worsens as the case/skill library grows: more candidates with high surface-level similarity, more chances for a geometrically or logically infeasible item to rank first.

## RL as the fix

arXiv:2605.19748 introduces a dynamic utility retrieval algorithm: instead of ranking purely on embedding distance, RL trains a retrieval policy optimized on *downstream task utility* — whether the retrieved example actually helped the agent succeed. The RL feedback signal penalizes retrievals that cause downstream failures even when the similarity score is high. This replaces the assumed correlation between similarity and utility with a learned proxy that tracks actual feasibility under the domain's hard constraints.

## Relationship to related concepts

- [[library-drift-governance]] — library-drift addresses *what stays* in the skill library (accumulation without lifecycle management → stale/harmful items). Retrieval-trap addresses *what gets fetched* from a library that may otherwise be well-curated. Both problems compound as the library grows; governing each independently is insufficient.
- [[adaptive-kg-retrieval]] — TraceBound (arXiv:2607.24800) identifies three adaptive retrieval failure modes (repeated calls, zero-result calls, misallocated exploration budget). Retrieval-trap is a fourth, orthogonal failure mode: the retrieved item *exists*, is *returned*, and ranks *first* — but is infeasible. Not a control-policy failure; a similarity-feasibility mismatch.
- [[conversational-memory]] — axes 1–11 in that concept do not address retrieval-trap. They govern what to store (verbatim vs compressed), how to maintain context fidelity, and how to organize retrieval structure. None ensure the retrieved item is task-feasible under hard domain constraints.

## Application to JARVIS

JARVIS's hybrid recall (ripgrep + fastembed + RRF) retrieves wiki source pages and agent briefs by textual similarity. For knowledge lookup, similarity ≈ utility — retrieval-trap is low-risk. For tool or skill retrieval in a constraint-heavy agent (code generation retrieving past patterns that must type-check, constraint-satisfaction workflows retrieving procedure templates that must satisfy logical preconditions), retrieval-trap is active. RL-based utility retrieval is the structural fix — not yet in the JARVIS stack. Document this as a design risk to revisit if JARVIS ever adds a skill-retrieval layer over `.claude/agents/` files or a procedural memory store.

## Connections

- [[jarvis]] — retrieval-trap is a design risk for any JARVIS agent retrieving past patterns for reuse in constraint-heavy tasks
- [[auctus-systems-and-ops]] — Auctus client builds accumulating skill libraries are in scope; as library size grows, trap probability grows
- [[2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera]] — founding source
