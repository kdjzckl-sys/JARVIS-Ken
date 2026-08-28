---
title: "RedEvoAgent: Automatic Red-Teaming Agent with Experience-Driven Skill Evolution"
type: source
created: 2026-08-28
last_updated: 2026-08-28
sources: []
raw: raw/web/2026-08-28-redevoagent-automatic-red-teaming-agent-with-experience-driv.md
source_id: 2026-08-28-redevoagent-automatic-red-teaming-agent-with-experience-driv
author: unknown
published: 2026-08-28
url: https://arxiv.org/abs/2608.27439
tags: [agentic-red-teaming, jailbreaking, skill-evolution, security, ai-safety]
status: stub
---

# RedEvoAgent: Automatic Red-Teaming Agent with Experience-Driven Skill Evolution

arXiv:2608.27439v1 (cs.AI, cross-listed). Abstract only.

## Summary

RedEvoAgent is a black-box red-teaming agent that attacks LLM-based agents deployed in product-level execution harnesses. The core mechanism: distill cross-case attack trajectories into concise, human-readable attack skills, then evolve those skills via (1) tool-effectiveness profiling, (2) Deciding-Tool Attribution (DTA) for credit assignment during skill updates, and (3) a validation ratchet that retains only updates that improve validation performance. Evaluated across multiple benchmarks, target models, and target execution harnesses.

## Key claims

- **load-bearing**: "LLM-based agents are increasingly deployed in product-level execution harnesses, where jailbreaks can trigger harmful tool use and persistent state changes, creating greater risks than unsafe text generation alone."
- Existing automatic red-teaming methods rely on fixed attacks; trajectory-based retrieval (recent agentic attackers) has stronger potential but suffers from retrieval bias and unclear tool credit assignment.
- RedEvoAgent addresses these by distilling full trajectories into human-readable skill summaries — reducing context overhead while improving interpretability.
- Outperforms fixed and agentic baselines; improves tool efficiency; transfers across attacker models and target execution harnesses.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #30: agentic red-teaming methodology for testing LLM client deliverables deployed in execution harnesses; experience-driven skill evolution is the attack architecture Auctus should model in adversarial testing
- [[jarvis]] — JARVIS multi-agent fleet (dispatcher + subagents) is itself an execution harness; RedEvoAgent-class attacks are the threat model for JARVIS agent security
- [[agentic-red-teaming]] — concept hub; founding source for experience-driven skill evolution as a black-box attack paradigm
- [[agentic-evaluation]] — D43 in the evaluation hierarchy: experience-driven red-teaming as the evaluation methodology for agentic execution-harness security
- [[eval-safety-gap]] — D43 is a proxy-target divergence instance: static attack methods are the proxy, execution-harness tool-triggered harm is the target; RedEvoAgent's evolving skills narrow the proxy-target gap
- [[multimodal-jailbreaking]] — D32 sibling; MemJack attacks VLMs via natural images; RedEvoAgent attacks text-tool execution harnesses via evolving skill libraries — different modality, same threat class
