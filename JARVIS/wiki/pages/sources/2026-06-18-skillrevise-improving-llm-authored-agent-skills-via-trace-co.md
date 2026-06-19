---
title: "SkillRevise: Improving LLM-Authored Agent Skills via Trace-Conditioned Skill Revision"
type: source
created: 2026-06-18
last_updated: 2026-06-18
sources: []
tags: [jarvis, agent-skills, skill-revision, llm-agents, arxiv]
status: draft
raw: raw/web/2026-06-18-skillrevise-improving-llm-authored-agent-skills-via-trace-co.md
source_id: 2026-06-18-skillrevise-improving-llm-authored-agent-skills-via-trace-co
author: unknown
published: 2026-06-18
url: https://arxiv.org/abs/2606.01139
---

# SkillRevise: Improving LLM-Authored Agent Skills via Trace-Conditioned Skill Revision

arXiv:2606.01139. cs.AI. Abstract only — full paper not clipped.

SkillRevise is an execution-grounded framework for iteratively refining LLM agent skills in cold-start settings — where only an initial, imperfect skill is available. The two dominant alternatives are expert authoring (costly, misaligned with how LLMs actually execute) and one-shot LLM generation (syntactically well-formed but behaviorally weak). SkillRevise bridges the gap: diagnose skill defects from execution evidence → retrieve repair principles from a general memory → apply execution-anchored edits → re-execute candidates → retain the first verifier-passing skill within the revision budget → fall back to empirical utility only when no candidate passes.

Evaluated across three benchmarks and five LLMs. On SkillsBench: base agent 36.05% → 61.63% success rate after SkillRevise revision. **Load-bearing**: revised skills transfer across both executors and task environments, suggesting the framework captures reusable procedural knowledge rather than executor-specific heuristics.

## Key claims

- **load-bearing**: SkillRevise improves SkillsBench success from 36.05% → 61.63% over one-shot baseline — a 25+ point absolute gain. One source, abstract only — treat as preliminary.
- **load-bearing**: Revised skills transfer across executors AND task environments. This is the stronger engineering claim: the skill improvement is portable, not locked to the training executor.
- Expert-authored skills are costly and may not align with LLM execution patterns — an argument for automated revision over manual authoring.
- One-shot LLM-generated skills are "syntactically well formed yet behaviorally weak" — the cold-start failure mode SkillRevise targets.
- The revision loop: diagnosis from execution traces → repair-principle retrieval from general memory → execution-anchored edits → verifier gate → empirical fallback.

## Connections

- [[jarvis]] — JARVIS's `.claude/agents/` skill files are exactly the artifact class SkillRevise revises. Cold-start skills (one-shot authored agent definitions) are the current JARVIS state; SkillRevise's execution-grounded revision loop is the design improvement path. Adds the 10th design axis to the JARVIS multi-agent architecture cluster: skill authoring and revision.
- [[llm-agent-skill-revision]] — concept stub for this pattern

## Related

- [[runtime-agent-adaptation]] — ToolSelf (paper #6 in cluster) treats config updates as tools; SkillRevise is complementary — it revises the skill artifact itself rather than adapting config at runtime
- [[agentic-evaluation]] — JADE's two-layer evaluation (stable skills + claim gating) is a peer system; JADE evaluates outputs, SkillRevise revises the skill that produces them
