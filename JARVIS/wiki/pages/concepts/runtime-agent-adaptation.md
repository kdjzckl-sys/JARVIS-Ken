---
title: Runtime Agent Adaptation
type: concept
created: 2026-06-16
last_updated: 2026-06-16
sources: [2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi, 2026-11-03-lazyagent-demand-driven-materialization-and-physical-optimiz, 2026-11-05-agent-gym-a-framework-for-continuous-evaluation-and-evolutio]
tags: [multi-agent, llm, agentic-systems, runtime-adaptation, post-deployment]
status: draft
last_updated: 2026-11-05
---

# Runtime Agent Adaptation

The capacity of an LLM-powered agent to modify its own configuration — sub-goals, strategies, tool set, context, context-management modes — at runtime in response to task progress and feedback, rather than operating under a configuration fixed before execution begins.

Named and formalized by [[2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi]] (ToolSelf). One source only; treat as preliminary until a second source confirms.

## Core tension (per ToolSelf)

Static pre-execution configuration forces a binary choice:
- **Narrow config** (strong priors, compact tool space): good specialization, weak transfer.
- **Broad config** (task-agnostic workflow, wide action space): good coverage, diluted guidance.

Runtime adaptation is the third option — the agent starts with a reasonable config and updates it mid-run as it learns what the task actually requires.

## ToolSelf's mechanism

Abstracts configuration updates as a standardized tool in the agent's action space. Execution and adaptation share one policy; the executing agent calls "update-config" tools the same way it calls task tools. No separate planner-worker decoupling — that's what causes "information loss, fragmented optimization, and ambiguous credit assignment" in prior approaches.

Training: Configuration-Aware Two-stage Training (CAT):
1. Rejection-sampling fine-tuning to teach what reconfiguration looks like.
2. Trajectory-level KTO RL to reward effective reconfiguration across the full execution arc.

Result: 28.8-point average gain over static-configuration baseline after CAT; zero-shot ToolSelf rivals task-specialized agents.

## JARVIS relevance

JARVIS's subagent fleet uses static configurations fixed in `.claude/agents/<agent>.md`. When a dispatch runs into a domain the static config handles poorly, the current recovery is re-dispatch with revised instructions. Runtime adaptation points toward mid-run reconfiguration — the agent updates its own strategy rather than being torn down and rebuilt. Not a near-term JARVIS roadmap item (abstract only, no implementation tested in the JARVIS context), but the design direction is clear.

## Adjacent: post-deployment correction (Agent Gym, arXiv:2608.15591v3)

ToolSelf handles *what an agent does during a task* (reconfiguring its own strategy mid-run). Agent Gym handles *what an agent does across deployments* — correcting behavior post-launch without modifying source code. The two are orthogonal adaptation levers.

Agent Gym wraps any existing LLM-based agent in a continuous evaluation-and-evolution loop using six composable capabilities (Act, Evaluate, Investigate, Correct, Learn, Observe) across three zones: a constitution layer (codifies domain knowledge as config artifacts), a runtime inference pipeline (acts, investigates, applies adaptive corrections), and a learning loop (subject matter experts discover and validate correction rules via natural language). The correction engine is hybrid: deterministic rules (21 condition operators, three-tier actions) combined with LLM judgment — the design that keeps rule correctness checkable before human approval.

The **Spec-to-Note Gap** (introduced here, autoencoder-inspired) names the gap between what a specification says the agent should do and what the agent's execution trace records. Sibling of [[spec-code-drift]] (which is about implementation diverging from spec rather than execution diverging from specification intent).

For JARVIS: ToolSelf points toward mid-run reconfiguration; Agent Gym points toward post-deployment correction without file edits. Neither is on the near-term JARVIS roadmap (abstract only), but together they define the two adaptation axes above static configs. D118 in [[agentic-evaluation]]. Second source: (2026-11-05-agent-gym-a-framework-for-continuous-evaluation-and-evolutio).

## Adjacent: demand-driven execution (LazyAgent, arXiv:2609.23058)

ToolSelf addresses *what an agent does during execution* (reconfiguring its own strategy mid-run). LazyAgent addresses *what gets executed at all* — run a step only if the current request demands it, not whenever it becomes ready. The two are orthogonal cost levers: ToolSelf optimizes agent behavior quality; LazyAgent optimizes the execution graph. Second source: (2026-11-03-lazyagent-demand-driven-materialization-and-physical-optimiz). See [[demand-driven-agent-execution]] for the full concept page.

## Related

- [[jarvis]] — entity running static agent configs across its fleet
- [[auctus-systems-and-ops]] — multi-agent deliverables face the specialization/generalization tension
- [[demand-driven-agent-execution]] — adjacent concept (execution scope axis)
- [[spec-code-drift]] — adjacent concept (Spec-to-Note Gap is execution-divergence-from-spec, sibling of spec-code drift)
- [[multi-agent-debate]] — sister concept (reasoning homogeneity axis)
- [[multi-agent-llm-privacy]] — sister concept (inter-agent privacy axis)
- [[agentic-evaluation]] — sister concept (output evaluation axis)
- [[conversational-memory]] — sister concept (storage/memory axis)
