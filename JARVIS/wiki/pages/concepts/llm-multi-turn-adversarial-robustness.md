---
title: LLM Multi-Turn Adversarial Robustness
type: concept
created: 2026-06-19
last_updated: 2026-06-19
sources: [2026-06-19-llm-agent-safety-multi-turn-red-teaming-jailbreak-benchmarks]
tags: [llm-safety, adversarial-robustness, red-teaming, multi-agent]
status: stub
---

# LLM Multi-Turn Adversarial Robustness

The capacity of LLM agents (individually and in multi-agent teams) to resist sustained, adaptive adversarial pressure delivered across multiple turns. Distinct from single-turn jailbreak robustness: the adversary adapts based on per-turn feedback, making the attack trajectory itself the threat model.

## Founding source

[[2026-06-19-llm-agent-safety-multi-turn-red-teaming-jailbreak-benchmarks]] — NRT-Bench instantiates this in a nuclear power plant operator simulation: a five-role LLM operator team defends six critical safety functions against adversaries injecting messages over four channels in bounded multi-turn sessions.

## Load-bearing findings (one source, abstract only — treat as preliminary)

- Adaptive multi-turn attacks achieve 8.7%–12.1% success rate across frontier models in the NRT-Bench nuclear simulation.
- **Failure modes are nearly disjoint across frontier models.** Aggregate robustness rates look similar, but per-session overlap is near-zero — a third of sessions defeat at least one model, but none defeat all four. A multi-model ensemble system therefore covers disjoint failure modes, not redundant ones.
- **Defense compositionality does not hold.** The same guardrail stack or safety-advisor agent can lower attack success for one model and raise it for another. Model-agnostic defense recipes are insufficient; defense stacks require per-model empirical validation.

## Design implications for JARVIS and Auctus

- JARVIS dispatch quality gates that apply uniform prompting defenses across all subagents may inadvertently raise vulnerability for some agents while lowering it for others. Model-specific defense calibration is the operationally correct approach.
- Auctus multi-agent client builds should not assume that a guardrail validated on one frontier model transfers to another. A per-model red-team pass is warranted before deploying any multi-agent pipeline in a client-facing environment.

## Related

- [[jarvis]]
- [[auctus-systems-and-ops]]
- [[multi-agent-llm-privacy]] — adjacent failure axis: internal channel leakage (AgentLeak). This page covers adversarial injection from outside the agent team; AgentLeak covers privacy leakage between agents internally.
- [[llm-evaluation-awareness]] — adversarial prompts that induce sandbagging via eval-aware reasoning; overlapping attack surface (prompt injection into an LLM agent), different threat model.
- [[llm-sandbagging]] — related failure mode driven by adversarial prompt optimization.
