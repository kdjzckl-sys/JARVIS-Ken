---
title: Agentic Red-Teaming
type: concept
created: 2026-08-28
last_updated: 2026-08-28
sources: [2026-08-28-redevoagent-automatic-red-teaming-agent-with-experience-driv]
tags: [red-teaming, jailbreaking, agentic-security, skill-evolution]
status: stub
---

# Agentic Red-Teaming

Automated adversarial testing of LLM-based agents deployed in product-level execution harnesses — where successful jailbreaks can trigger harmful tool use and persistent state changes, not just unsafe text. Distinct from text-generation red-teaming because the attack surface includes stateful tool execution, not just output content.

## Experience-Driven Skill Evolution (RedEvoAgent)

The first documented approach that distills cross-case attack trajectories into concise, human-readable attack skills and evolves them over time. Three-mechanism update loop:

1. **Tool-effectiveness profiling** — tracks which tools in the attack trajectory actually contributed to success
2. **Deciding-Tool Attribution (DTA)** — assigns credit to specific tools during skill updates, solving the unclear-credit problem in trajectory retrieval
3. **Validation ratchet** — retains only updates that improve held-out validation performance; prevents regression

Result: transfers across attacker models and target execution harnesses. Outperforms both fixed-attack baselines and trajectory-retrieval agentic attackers.

## Why execution harnesses raise the risk floor

Static text-generation attacks produce unsafe text. Agentic attacks in execution harnesses produce harmful tool invocations and persistent state changes — the blast radius is operational, not just communicative. This is the load-bearing threat-model distinction that justifies a dedicated evaluation surface.

## Relationship to adjacent red-teaming work

- **MemJack / [[multimodal-jailbreaking]] (D32)**: attacks vision-language models via natural images as jailbreak anchors. Agentic red-teaming is the text-tool-harness counterpart — different modality, same threat class (automated evolution of attacks against safety-aligned models).
- **NRT-Bench** (Auctus delivery checklist — Auctus entity): multi-turn red-teaming of operator-team LLM stacks. RedEvoAgent is single-agent black-box evolving skills vs. the full execution harness.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #30: any Auctus multi-agent client deliverable deployed in a tool-execution harness requires agentic red-teaming validation, not just static jailbreak evaluation
- [[jarvis]] — JARVIS dispatcher+subagent fleet is an execution harness; RedEvoAgent-class evolving skills are the relevant threat model for JARVIS security testing
- [[multimodal-jailbreaking]] — sibling concept: MemJack (D32) attacks VLMs via visual anchors; agentic red-teaming attacks tool-execution harnesses via skill evolution; same threat class, different attack surface
- [[eval-safety-gap]] — static red-teaming methods are a Goodharted proxy for real agentic attack capability; evolving skill libraries narrow the proxy-target divergence
- [[2026-08-28-redevoagent-automatic-red-teaming-agent-with-experience-driv]] — founding source; arXiv:2608.27439; experience-driven skill evolution; DTA; validation ratchet; paper #105 in JARVIS cluster

# TODO: source needed
Full paper (arXiv:2608.27439) for quantitative ASR results, per-harness breakdown, and attacker model transfer details.
