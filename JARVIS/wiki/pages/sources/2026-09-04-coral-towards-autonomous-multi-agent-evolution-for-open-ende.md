---
title: "CORAL: Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery"
type: source
created: 2026-09-04
last_updated: 2026-09-04
raw: raw/web/2026-09-04-coral-towards-autonomous-multi-agent-evolution-for-open-ende.md
source_id: 2026-09-04-coral-towards-autonomous-multi-agent-evolution-for-open-ende
author: unknown
published: unknown
url: https://arxiv.org/abs/2604.01658
sources: []
tags: [multi-agent, evolutionary-search, open-ended-discovery, agentic-rl-training]
status: draft
---

# CORAL: Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery

arXiv:2604.01658v3 (cs.AI). Auto-clipped 2026-09-04. Abstract only.

CORAL is the first framework for autonomous multi-agent evolution on open-ended problems. It replaces fixed heuristics and hard-coded exploration rules (the core bottleneck in prior LLM-based evolution) with long-running agents that explore, reflect, and collaborate through shared persistent memory. Key mechanisms: asynchronous multi-agent execution, heartbeat-based interventions, isolated workspaces, evaluator separation, resource management, and agent session/health management.

Evaluated on diverse mathematical, algorithmic, and systems optimization tasks. New SOTA on 10 tasks. On Anthropic's kernel engineering task, four co-evolving agents improve the best known score from 1363 to 1103 cycles. Mechanistic analyses attribute gains to knowledge reuse and multi-agent exploration and communication.

Code: https://github.com/Human-Agent-Society/CORAL.

## Key claims

- **load-bearing**: "four co-evolving agents improve the best known score from 1363 to 1103 cycles" on Anthropic's kernel engineering task — concrete engineering improvement, not just benchmark score.
- **load-bearing**: 3-10× higher improvement rates with far fewer evaluations than fixed evolutionary search baselines across 10 tasks (new SOTA on all 10).
- Fixed heuristics and hard-coded exploration rules in LLM-based evolution "limit the autonomy of LLM agents" — the autonomy bottleneck is the architectural constraint, not the model.
- Greater agent autonomy + multi-agent evolution = substantially improved open-ended discovery (mechanistically grounded via knowledge reuse + multi-agent communication analyses).
- Shared persistent memory + asynchronous execution + heartbeat interventions are the three structural enabling mechanisms.

## Relevance to JARVIS and Auctus

JARVIS is itself a long-running multi-agent system. CORAL's design pattern — replacing rigid orchestration with persistent shared memory and heartbeat-based health management — is directly applicable to JARVIS's dispatch architecture. The evaluator-separation safeguard (independent evaluator, not the evolving agents themselves) is the audit-gate pattern that Ultron already implements. Auctus delivery surface #52: any Auctus research-agent build deploying iterative discovery loops (Mercedes gap-scans, BMW enrichment passes) can adopt CORAL's knowledge-reuse pattern to avoid re-deriving the same findings across successive runs. Paper #126 in JARVIS multi-agent cluster.

## Connections

- [[auctus-systems-and-ops]] — delivery surface #52; shared-memory evolutionary search pattern for iterative research-agent builds
- [[jarvis]] — multi-agent architecture directly analogous; heartbeat health management relevant to fleet supervision
- [[autonomous-multi-agent-evolution]] — founding source for this concept
- [[open-ended-discovery]] — founding source for this concept
- [[agentic-evaluation]] — D55; new SOTA on 10 tasks, concrete Anthropic kernel engineering result
- [[agentic-rl-training]] — 8th axis; evolutionary multi-agent search as an alternative to RL (no gradient, no reward model — pure LLM-based evolution with shared persistent memory)
- [[conversational-memory]] — shared persistent memory as the coordination substrate; CORAL is the strongest empirical evidence in the cluster that persistent shared memory enables qualitatively better multi-agent outcomes
