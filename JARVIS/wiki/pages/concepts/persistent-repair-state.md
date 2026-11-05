---
title: Persistent Repair State
type: concept
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-tracecad-trace-guided-repair-for-agentic-cad-generation]
tags: [agentic-repair, persistent-state, correction-loops, skill-memory]
status: stub
---

# Persistent Repair State

Architectural pattern for LLM-based agent correction loops: maintaining persistent state that links task requirements, execution steps, failure evidence, and prior repair outcomes across all correction attempts.

The core problem without it: correction loops lose evidence about which requirements were already satisfied, which operations were faulty, and what repairs were already attempted — causing each retry to re-examine the full program, repeat failed fixes, and multiply agent invocations.

**Founding instantiation**: TraceCAD (arXiv:2608.03062v2) for parametric CAD generation.

**Load-bearing ablation**: removing persistent state nearly halves recovery score; removing localized search (bounded edits in dependency regions of diagnosed faulty operations) more than doubles geometric regression and doubles code-agent invocations.

**Four components (TraceCAD)**:
1. Persistent trace linking feature requirements, execution steps, failure evidence, candidate outcomes
2. Faulty operation diagnosis from the trace (localized, not global)
3. Localized search in dependency regions of diagnosed faults
4. Skill memory — reusable successful and failed repair outcomes; transfers across model instances

**Relationship to adjacent concepts**: related to [[conversational-memory]] (session-level evidence persistence across turns) and [[llm-agent-skill-revision]] (reusable skill stores) — but specific to the *repair loop* context rather than general memory or skill composition. The localized-search component is also architecturally distinct: it restricts the search space to the fault's dependency region rather than operating globally.

Founding source: arXiv:2608.03062v2; paper #202 in JARVIS cluster; D117 in [[agentic-evaluation]]; Auctus delivery surface #128.

# TODO: source needed
Needs a second source confirming the generalizability of the persistent-repair-state pattern beyond CAD domains (e.g., code repair, document editing, structured-output correction).

## Sources

- (2026-11-05-tracecad-trace-guided-repair-for-agentic-cad-generation) — founding source; abstract only

## Connections

- [[tracecad]] — founding instantiation
- [[conversational-memory]] — related (session-level evidence persistence)
- [[agentic-evaluation]] — D117
- [[auctus-systems-and-ops]]
- [[jarvis]]
