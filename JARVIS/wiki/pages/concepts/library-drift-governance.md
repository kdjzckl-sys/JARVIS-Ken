---
title: Library Drift Governance
type: concept
created: 2026-07-31
last_updated: 2026-07-31
sources: [2026-07-31-library-drift-diagnosing-and-fixing-a-silent-failure-mode-in]
tags: [jarvis, agent-skills, skill-lifecycle, llm-agents]
status: stub
---

# Library Drift Governance

Fleet-level lifecycle management for self-evolving LLM skill libraries. The founding failure mode — *library drift* — occurs when LLM agents accumulate skills without outcome-driven retirement or population bounds: retrieval quality degrades (false-positive skill injections, crowded retrieval window), and performance stagnates without any visible error signal.

**Founding source**: arXiv:2605.19576 (2026-07-31-library-drift-diagnosing-and-fixing-a-silent-failure-mode-in). Abstract only.

## Why it is silent

The failure looks like a model-capability ceiling, not a governance problem. SkillsBench quantifies the symptom: LLM-authored skills under undirected accumulation deliver +0.0pp gain while human-curated skills under governance deliver +16.2pp. The gap is not a difference in authoring quality per skill; it is a difference in fleet-level management.

## Verified governance recipe

Three mechanisms together lift pass@1 from 0.258 → 0.584 (rolling gain +0.328, MBPP+ hard-100, 100 rounds):

1. **Outcome-driven retirement** — retire skills based on measured contribution scores, not age or manual review. The contribution score is task-outcome-anchored, not retrieval-frequency-anchored.
2. **Bounded active-cap** — enforce an explicit population ceiling on the active skill library. Uncapped libraries drift regardless of per-skill quality.
3. **Meta-skill authoring prior** — guide new skill creation with a meta-level prior (encoding authoring norms) to reduce low-quality additions at the source.

**Critical ablation**: disabling retirement entirely → flat floor (+0.002). Premature retirement → active harm (−0.019). Both timing and selection criterion are load-bearing. Eight full ablations decompose which mechanisms are individually necessary vs. subsumed.

## Diagnostic layer

An append-only evidence log with per-skill contribution scores, attribution verdicts, and router engagement metrics makes library drift visible *before* it reaches end-task performance degradation. This is the early-warning layer — governance without diagnostics cannot detect drift onset until the cost is already high.

## JARVIS application

JARVIS `.claude/agents/` skill files are static, never-retired, and grow monotonically as new agents are added. Library drift is the expected failure mode at fleet scale. The governance recipe maps directly:

1. Define an outcome-driven contribution metric per agent (e.g., dispatch routing success, task completion rate, brief-quality signal from Kenneth).
2. Enforce an explicit active-roster ceiling — not every agent that was ever authored should be in the active dispatch window.
3. Adopt a formalized agent spec template (meta-skill authoring prior) when writing new `.claude/agents/` definitions.

The trace-level diagnostic corresponds to the agent-usage log + dispatch routing records — these need to be indexed per agent to compute contribution scores.

## Pairs with

- [[llm-agent-skill-revision]] (per-skill iterative revision via execution traces) — the micro-level complement. SkillRevise improves individual skill quality; library drift governance manages the fleet population. Together they define the complete skill lifecycle: per-skill revision → fleet retirement + cap + meta-skill prior.
- [[frozen-llm-skill-routing]] (arXiv:2609.15982, Gavel) — runtime routing complement. Library drift governance manages *which* skills stay in the active fleet; frozen-LLM routing determines *which* skill from that fleet gets selected at inference time using the agent's own mid-layer activations. The two layers compose: a well-governed library benefits most from accurate runtime routing.

## Related

- [[jarvis]] — entity; direct application domain (`.claude/agents/` files)
- [[auctus-systems-and-ops]] — entity; multi-agent client builds with self-evolving skill libraries; governance recipe is a delivery design input
- [[llm-agent-skill-revision]] — concept; per-skill revision (micro-level complement)
- [[agentic-evaluation]] — concept; trace-level diagnostics share the evidence-grounding and attribution pattern
