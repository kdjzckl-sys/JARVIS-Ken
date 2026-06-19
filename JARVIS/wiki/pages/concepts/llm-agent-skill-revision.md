---
title: LLM Agent Skill Revision
type: concept
created: 2026-06-18
last_updated: 2026-06-18
sources: [2026-06-18-skillrevise-improving-llm-authored-agent-skills-via-trace-co]
tags: [jarvis, agent-skills, llm-agents, skill-revision]
status: stub
---

# LLM Agent Skill Revision

The practice of iteratively improving LLM agent skill artifacts (procedural definitions that tell an agent how to execute a workflow, verify constraints, and recover from failures) using execution evidence rather than expert authoring or one-shot generation.

The cold-start problem: only an initial, imperfect skill is available — not a trajectory corpus to learn from. One-shot LLM generation produces syntactically correct but behaviorally weak skills; expert authoring is expensive and may not reflect how the LLM actually executes tasks.

**SkillRevise pattern** (founding source): diagnose defects from execution traces → retrieve repair principles from a general memory → apply execution-anchored edits → re-execute → retain first verifier-passing candidate within budget → fall back to empirical utility if none pass.

Key result: 36.05% → 61.63% on SkillsBench; revised skills transfer across executors and task environments.

## JARVIS relevance

JARVIS's `.claude/agents/` skill definitions (skill files like `clipper.md`, `jarvis-voice` orchestrator) are cold-start skills — authored once, never execution-tested against a revision loop. SkillRevise is the design pattern for closing that gap: run execution traces, collect failures, apply targeted edits, verify against a benchmark.

Pairs with [[runtime-agent-adaptation]] (ToolSelf — adapts config at runtime) and [[agentic-evaluation]] (JADE — evaluates outputs). Skill revision is upstream: it improves the skill artifact before execution, where runtime adaptation operates during execution and evaluation operates after.

## Related

- [[jarvis]] — entity; JARVIS skill files are the artifact class
- [[runtime-agent-adaptation]] — complementary: runtime config adaptation vs offline skill revision
- [[agentic-evaluation]] — complementary: output evaluation vs skill improvement
