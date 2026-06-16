---
title: "ToolSelf: Unifying Task Execution and Self-Reconfiguration via Tool-Driven Emergent Adaptation"
type: source
created: 2026-06-16
last_updated: 2026-06-16
sources: []
tags: [multi-agent, agentic-systems, runtime-adaptation, llm, arxiv]
status: draft
raw: raw/web/2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi.md
source_id: 2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi
author: unknown
published: 2026 (arXiv:2602.07883v4)
url: https://arxiv.org/abs/2602.07883
---

# ToolSelf: Unifying Task Execution and Self-Reconfiguration via Tool-Driven Emergent Adaptation

arXiv cs.AI preprint, abstract only. Proposes ToolSelf, a runtime self-reconfiguration paradigm for LLM-powered agentic systems. The core move: abstracting configuration updates (sub-goals, strategies, toolboxes, context, context-management modes) as a standardized tool in the agent's action space, so execution and adaptation share one policy. The agent updates its own configuration mid-run based on task progress and feedback, dissolving the pre-execution vs. runtime boundary. Training: Configuration-Aware Two-stage Training (CAT) = rejection-sampling fine-tuning + trajectory-level KTO reinforcement learning. Zero-shot ToolSelf rivals task-specialized agents; post-CAT ToolSelf gains 28.8 points over static-configuration baseline on average across diverse benchmarks.

## Key claims

- **`load-bearing`** "ToolSelf gains 28.8 points over the static-configuration baseline on average" after CAT training across diverse benchmarks.
- **`load-bearing`** Zero-shot ToolSelf "rivals task-specialized agents" — static-configuration priors are not the only path to specialization.
- LLM-powered agentic systems are "constrained by static configurations fixed before execution" — the specialization/generalization tension is the core design problem the paper formalizes.
- Existing solutions (pre-execution optimization, planner-worker orchestration, configuration patching) "decouple adaptation from execution, causing information loss, fragmented optimization, and ambiguous credit assignment."
- ToolSelf resolves this by unifying execution and adaptation within one policy's action space via a standardized tool interface.
- CAT training: (1) rejection-sampling fine-tuning teaches what reconfiguration looks like; (2) trajectory-level KTO RL rewards effective reconfiguration across the full execution arc.
- Code: https://github.com/lian-tian-mo-zun/ToolSelf

## Quotes worth preserving

> "LLM-powered agentic systems excel at complex long-horizon tasks, but remain constrained by static configurations fixed before execution." (Abstract)

> "strong priors and compact tool spaces aid specialization but weaken transfer, while task-agnostic workflows and broad action spaces expand coverage but dilute guidance." (Abstract — the core tension)

> "ToolSelf gains 28.8 points over the static-configuration baseline on average, illuminating a path toward emergent adaptivity that obviates manually injected guidance." (Abstract)

## JARVIS / Auctus relevance

JARVIS's subagent fleet (Mercedes, BMW, Aston, etc.) uses static configurations fixed in `.claude/agents/<agent>.md` — system prompts and tool sets locked before each dispatch. ToolSelf names this as the failure mode (specialization/generalization trade-off) and proposes runtime adaptation as the fix. Directly applicable when a JARVIS dispatch runs into a domain that its static config handles poorly — currently that forces re-dispatch with revised instructions; ToolSelf points toward mid-run reconfiguration instead.

Same design tension applies to any Auctus multi-agent client deliverable: a static multi-agent pipeline optimized for one task type degrades when the domain shifts mid-run.

## Cluster position

This is paper #6 in the JARVIS multi-agent architecture cluster, adding the **runtime adaptation** axis:

| Axis | Paper |
|---|---|
| Storage representation | [[2026-06-15-verbatim-chunks-beat-extracted-artifacts]] |
| Episodic memory at scale | [[2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for]] |
| Inter-agent privacy | [[2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i]] |
| Reasoning homogeneity | [[2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate]] |
| Output evaluation | [[2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe]] |
| **Runtime adaptation** | **this paper** |

## Connections

- [[jarvis]] — entity; JARVIS dispatch runs static configs — ToolSelf's core problem statement applies directly
- [[auctus-systems-and-ops]] — entity; multi-agent client deliverables face the same specialization/generalization tension
- [[runtime-agent-adaptation]] — concept hub for this axis

## Related sources (cluster)

- [[2026-06-15-verbatim-chunks-beat-extracted-artifacts]]
- [[2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for]]
- [[2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i]]
- [[2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate]]
- [[2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe]]
