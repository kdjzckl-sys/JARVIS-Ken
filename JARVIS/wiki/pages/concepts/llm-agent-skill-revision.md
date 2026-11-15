---
title: LLM Agent Skill Revision
type: concept
created: 2026-06-18
last_updated: 2026-11-14
sources: [2026-11-14-graphskillaa-attribution-guided-skill-graph-updating-with-ta, 2026-06-18-skillrevise-improving-llm-authored-agent-skills-via-trace-co, 2026-07-31-library-drift-diagnosing-and-fixing-a-silent-failure-mode-in, 2026-10-01-skillmaster-toward-autonomous-skill-mastery-in-llm-agents, 2026-10-19-r-2-flow-recursive-self-improvement-via-recursive-skill-evol]
tags: [jarvis, agent-skills, llm-agents, skill-revision, skill-lifecycle]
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

## Library Drift: the fleet-level companion failure mode

SkillRevise addresses per-skill quality. A separate, complementary failure mode operates at the fleet level: *library drift*.

**Founding source**: arXiv:2605.19576 (2026-07-31-library-drift-diagnosing-and-fixing-a-silent-failure-mode-in). See also [[library-drift-governance]].

When LLM agents accumulate skills without outcome-driven retirement or population bounds, retrieval quality degrades silently — false-positive skill injections crowd the retrieval window, and performance stagnates in a way that looks like a model-capability ceiling. The symptom: SkillsBench shows LLM-authored skills under undirected accumulation deliver **+0.0pp gain** vs. human-curated skills under lifecycle governance at **+16.2pp**. The gap is not authoring quality per skill; it is fleet-level lifecycle management.

**Verified fix**: outcome-driven retirement + bounded active-cap + meta-skill authoring prior → pass@1 from 0.258 → 0.584 (rolling gain +0.328, MBPP+ hard-100, 100 rounds).

The complete skill lifecycle is therefore: per-skill iterative revision (SkillRevise — this page) **+** fleet-level retirement + cap + authoring prior ([[library-drift-governance]]). Neither alone is sufficient at scale.

## SkillMaster: training-time complement (2026-10-01)

[[autonomous-skill-mastery]] (SkillMaster, arXiv:2605.08693) is a training-time complement to SkillRevise. The two are not the same approach:

- **SkillRevise** (this page): an *artifact-level* loop that runs outside the agent — diagnose defects from execution traces → retrieve repair principles → apply targeted edits to the skill file → verify. The agent is fixed; the skill artifact is improved post-hoc by a separate process.
- **SkillMaster**: a *training-time* internalization — the agent itself is trained (via DualAdv-GRPO + trajectory-informed review + counterfactual utility on probe tasks) to propose, update, and select skills during task solving. The agent becomes a skill manager; no external artifact-editing loop is needed.

Results: SkillMaster +8.8% ALFWorld / +9.3% WebShop vs. SOTA baselines.

The two compose: SkillRevise is still valuable for cold-start (an initial skill artifact gives the agent something to improve from), and for agent architectures where training-time skill internalization is not available. SkillMaster is the training-time upstream; SkillRevise is the deployment-time fallback.

The full skill lifecycle (three complementary layers):

| Layer | Mechanism | Timing |
|---|---|---|
| Create/Refine/Select (RL-based) | SkillMaster ([[autonomous-skill-mastery]]) | Training-time |
| Create/Refine/Select (flow-based) | R²Flow ([[flow-based-agent-training]]) | Training-time |
| Revise artifacts | SkillRevise (this concept) | Post-hoc |
| Route at inference | Gavel ([[frozen-llm-skill-routing]]) | Inference-time |
| Graph repair + rollback | GraphSkillAA ([[2026-11-14-graphskillaa-attribution-guided-skill-graph-updating-with-ta]]) | Post-hoc |
| Fleet governance | Library Drift ([[library-drift-governance]]) | Ongoing |

SkillMaster source: [[2026-10-01-skillmaster-toward-autonomous-skill-mastery-in-llm-agents]]. R²Flow source: [[2026-10-19-r-2-flow-recursive-self-improvement-via-recursive-skill-evol]].

## R²Flow: flow-based training-time alternative (2026-10-19)

[[flow-based-agent-training]] (R²Flow, arXiv:2609.33867) is a second training-time framework alongside SkillMaster. The two differ in mechanism:

- **SkillMaster** uses DualAdv-GRPO (RL-based) with counterfactual utility on probe tasks.
- **R²Flow** uses flow matching — samples procedures in proportion to reward — with three specific fixes for flow training failure modes: graph merge (collapses equivalent execution orderings to pool evidence), signed utility readout (replaces frequency-as-benefit bias), and verifier-gated edits with a residual-variance plateau trigger.

R²Flow's key architectural insight: a shared-state orchestration graph that merges histories differing only in independent-step order enables flow training to pool evidence across equivalent executions, preventing strategy collapse. Committed library edits reshape the graph the next policy learns on — the recursive skill evolution loop.

Results: R²Flow outperforms heuristic orchestration, RL, and skill-evolution baselines across QA, math reasoning, interactive decision-making, and code generation. Transfers across executors. Abstract only — treat as preliminary.

## GraphSkillAA: graph-structured attribution and rollback (2026-11-14)

[[2026-11-14-graphskillaa-attribution-guided-skill-graph-updating-with-ta]] (GraphSkillAA, arXiv:2609.20455v3) adds a graph-structured attribution+rollback mechanism to the skill lifecycle:

- Nodes record applicability, procedures, exclusion conditions; edges describe prerequisite and enhancement relations.
- Student records nodes+edges used during execution; teacher contrasts successful vs. failed trajectories to localize which fields need repair — abductive attribution that keeps changes minimal.
- Local Gate retests affected examples; Big Gate checks the merged graph on the complete update pool.
- Rejected edits roll back; model parameters remain frozen throughout.
- Fail-closed conservatism: execution lapses or insufficient evidence leave the graph unchanged.

**Key architectural insight:** the same graph that organizes skills for selection also makes repair targets explicit — unifying retrieval and repair in a single structure. This distinguishes GraphSkillAA from SkillRevise (which operates on flat skill text artifacts) and R²Flow (which uses a shared-state orchestration graph for training-time flow matching).

Results (GPT-5.6-sol): 81.5% SearchQA, 66.7% LiveMath, 91.2% DocVQA — highest mean performance in every main setting. Abstract only; treat as preliminary.

JARVIS application: `.claude/skills/` and `.claude/agents/` are flat text files, not graph-structured. GraphSkillAA's Local+Big Gate validation pattern is applicable even without the full graph architecture — validate any skill edit against affected examples before committing to the active file. The fail-closed rule (no change on insufficient evidence) is the design constraint for the JARVIS skill revision loop.

## Related

- [[jarvis]] — entity; JARVIS skill files are the artifact class
- [[auctus-systems-and-ops]] — entity; skill validation pattern applicable to Auctus agent builds
- [[library-drift-governance]] — concept; fleet-level skill lifecycle governance (retirement, active-cap, meta-skill prior)
- [[runtime-agent-adaptation]] — complementary: runtime config adaptation vs offline skill revision
- [[agentic-evaluation]] — complementary: output evaluation vs skill improvement; D140 (GraphSkillAA benchmark data)
- [[autonomous-skill-mastery]] — concept hub for SkillMaster (training-time complement)
- [[frozen-llm-skill-routing]] — concept; inference-time routing layer completing the skill lifecycle
