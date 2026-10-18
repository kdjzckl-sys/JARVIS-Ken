---
title: Tree of Thoughts
type: concept
created: 2026-08-06
last_updated: 2026-10-16
sources: [2026-08-06-tree-of-thoughts-as-a-classical-heuristic-search-problem-for, 2026-10-16-llm-as-an-investigator-evidence-first-agentic-reasoning-for]
tags: [llm-reasoning, heuristic-search, agentic-ai]
status: stub
---

# Tree of Thoughts

Framework that extends LLM generation from a linear chain of tokens to a **search space over intermediate reasoning steps**, enabling exploration, lookahead, and backtracking. Addresses the core failure mode of auto-regressive generation: each token decision is myopic and cascading errors compound.

## Unified taxonomy (founding source: arXiv:2605.28566)

Three classical search primitives map directly onto ToT components:

| Classical search | ToT equivalent |
|---|---|
| State representation | Granularity of thoughts (how coarse/fine each tree node is) |
| Successor generation | Prompting operators (how new reasoning branches are produced) |
| Heuristic evaluation | LLM self-assessment of progress toward the goal |

## Design patterns by task type

**load-bearing**: task depth determines the right search paradigm — this is a design choice, not a model-capability ceiling.

- **Shallow / deterministic tasks** → Best-First Search (BFS): systematic, low overhead, exploits the heuristic reliably when the search space is bounded
- **Deep multi-step reasoning** → DFS or MCTS: lookahead-heavy, tolerates uncertainty at each step, capable of long-horizon backtracking

## Application to JARVIS dispatch

JARVIS reasoning dispatches are instances of this taxonomy:
- Short evaluation tasks (classify a source, extract a claim) → BFS-style evaluation: one or two branches, heuristic-evaluated immediately
- Deep research tasks (synthesize across 10 sources, answer a multi-hop question) → DFS/MCTS-style: branch-and-backtrack, lookahead before committing to a direction

## TODO

Full-paper verification required for:
- Specific algorithmic challenges cited at the heuristic search / LLM intersection
- Empirical comparisons across BFS vs DFS vs MCTS on benchmark tasks
- Whether self-assessment quality (the heuristic) varies predictably with model scale

## Connections

- [[jarvis]] — JARVIS dispatch is a ToT instance; the BFS-vs-DFS/MCTS depth heuristic applies to dispatch strategy selection
- [[auctus-systems-and-ops]] — Auctus multi-agent deliverables use reasoning chains; this taxonomy provides a principled search-strategy design axis
- [[llm-reasoning-quality]] — orthogonal complement: reasoning quality evaluates *outputs*; ToT concerns the *search architecture* that produces them
- [[chain-of-thought-compression]] — CoT-X compresses traces; ToT generates the trace trees those compressors act on
- [[evidence-first-agentic-diagnosis]] — SIA (arXiv:2606.13220) compared ToT as a baseline; counterfactual investigation is a diagnosis-specific complement to ToT's general solution-path search; where ToT asks "best next reasoning step?", counterfactual investigation asks "what question most reduces hypothesis uncertainty?"
