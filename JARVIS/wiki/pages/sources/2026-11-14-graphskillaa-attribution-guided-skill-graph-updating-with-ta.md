---
title: "GraphSkillAA: Attribution-Guided Skill-Graph Updating with Targeted Validation and Rollback"
type: source
created: 2026-11-14
last_updated: 2026-11-14
sources: []
source_id: 2026-11-14-graphskillaa-attribution-guided-skill-graph-updating-with-ta
raw: raw/web/2026-11-14-graphskillaa-attribution-guided-skill-graph-updating-with-ta.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2609.20455
tags: [skill-graphs, agent-skills, skill-revision, abductive-attribution, rollback, llm-agents, jarvis]
status: draft
---

# GraphSkillAA: Attribution-Guided Skill-Graph Updating with Targeted Validation and Rollback

arXiv:2609.20455v3, cs.AI. Auto-clipped 2026-11-14. Abstract only.

## Summary

GraphSkillAA (Graph-Skill Abductive Attribution) connects rule use, error localization, and update validation through a shared skill graph. Nodes record applicability, procedures, and exclusion conditions; edges describe prerequisite and enhancement relations. The student records which nodes and edges it used during each execution. The teacher contrasts related successful and failed trajectories to identify the specific fields or relations that need repair, keeping changes as small as possible. Execution lapses or insufficient evidence leave the graph unchanged — a fail-closed conservatism policy. A Local Gate retests affected examples before committing; a Big Gate checks the merged graph on the complete update pool. Rejected edits are rolled back; model parameters remain frozen throughout.

Results (GPT-5.6-sol): 81.5% SearchQA, 66.7% LiveMath, 91.2% DocVQA — highest mean performance in every main setting.

## Key claims

- **load-bearing**: "Graph structure supports skill selection and composition while also providing explicit targets for repair, retesting, and rollback" — the same graph that organizes skills for retrieval also makes repair targets explicit, unifying selection and repair in a single structure.
- Abductive attribution (teacher contrasts successful vs. failed trajectories) localizes the specific graph fields to repair, minimizing change surface.
- Local Gate + Big Gate validation: rejected edits roll back — the graph is never corrupted by an unvalidated update.
- Model parameters frozen throughout — all learning is in the graph structure, not the backbone.
- Fail-closed conservatism: execution lapses or insufficient evidence leave the graph unchanged.

## JARVIS relevance

JARVIS `.claude/skills/` and `.claude/agents/` files are cold-start skill artifacts. GraphSkillAA's pattern — recording which nodes/edges were used per execution, teacher contrasting success/failure trajectories, Local/Big Gate validation before committing — is the graph-structured complement to SkillRevise. The rollback gate is directly applicable: any JARVIS skill update loop should validate on affected examples before committing to the active skill set. The fail-closed conservatism (no change on insufficient evidence) matches JARVIS's operational constraint that a broken agent skill is worse than a stale one.

Design rule: when extending JARVIS skill revision toward a graph representation, the Local Gate (retest affected examples) + Big Gate (check full update pool) + rollback pattern is the validated validation architecture from this paper.

## Connections

- [[jarvis]] — entity; direct application domain (.claude/skills/ artifact class)
- [[auctus-systems-and-ops]] — entity; agentic client delivery surface
- [[llm-agent-skill-revision]] — concept; this paper adds graph-structured attribution+rollback as a new mechanism in the skill lifecycle
- [[frozen-llm-skill-routing]] — concept; frozen-backbone constraint shared; routing (inference-time) vs. graph repair (post-execution) are complementary layers
- [[agentic-evaluation]] — concept; D140 (benchmark results on SearchQA, LiveMath, DocVQA with GPT-5.6-sol)
