---
title: "The Router Within: Eliciting Native Skill Routing from a Frozen LLM"
type: source
created: 2026-09-15
last_updated: 2026-09-15
sources: []
raw: raw/web/2026-09-15-the-router-within-eliciting-native-skill-routing-from-a-froz.md
source_id: 2026-09-15-the-router-within-eliciting-native-skill-routing-from-a-froz
author: unknown
published: 2026-09-15
url: https://arxiv.org/abs/2609.15982
tags: [skill-routing, llm-agents, frozen-llm, activation-probing, benchmarking]
status: draft
---

# The Router Within: Eliciting Native Skill Routing from a Frozen LLM

arXiv:2609.15982 (cs.AI). Abstract only. Paper #136 in JARVIS multi-agent cluster.

## Summary

Skills extend an LLM agent beyond its parametric knowledge. The bottleneck is picking the right skill at inference time. Two existing approaches both have structural problems: context preloading (load every skill's metadata into the context) disperses attention and caps library size; retrieval pipelines (select outside the agent) move selection out of the agent's capability. Gavel (Glance And Verdict from a frozen LLM) takes a third path: the frozen LLM already encodes the routing signal internally.

Gavel operates in two steps:
1. **Glance** — a linear map projects the task's and each skill's mid-layer hidden states; scores the full skill library against compact per-skill banks built by one forward pass at installation time. Only two learned parameters (the two linear maps).
2. **Verdict** — resumes the shortlisted skills' forward passes and reads the model's own likelihood + yes/no judgment, fused with the glance score as a product of experts.

Trained once, Gavel transfers zero-shot to three public benchmarks plus SkillTraj, a new benchmark of 372 simulated agent trajectories covering mid-rollout skill-need emergence. On Qwen3-32B it outperforms progressive disclosure and retrieve-and-rerank pipelines that add 1.2B–16B external parameters.

## Key claims

- **load-bearing**: "The frozen agent LLM already carries the routing signal in its own forward passes, and two linear maps suffice to read it out with no skill text in the context."
- Gavel outperforms context-preloading baselines by up to 13.4 points on written tasks.
- Gavel outperforms retrieval-pipeline baselines by up to 21.9 points when the skill need arises mid-rollout (the hardest regime for retrieval).
- Routing accuracy improves as the backbone model improves — larger models route better natively.
- A 32B agent running Gavel triggers the correct skill on Skill-Use more often than far larger frontier models running standard context-preloading in a bash-agent harness.

## Connections

- [[auctus-systems-and-ops]] — entity; Auctus delivery surface #62: any Auctus multi-agent build using a routed skill library should evaluate Gavel-style mid-layer routing before defaulting to context preloading; the 21.9pp mid-rollout advantage is the key case for agentic tasks where the skill need surfaces dynamically.
- [[jarvis]] — entity; JARVIS `.claude/skills/` system is the direct application domain — skill files are currently selected by context preloading; Gavel's result implies the agent backbone already carries a latent routing signal that two linear maps can read out.
- [[frozen-llm-skill-routing]] — concept (this paper is the founding source)
- [[library-drift-governance]] — concept; complementary layer — library drift governance manages *which* skills stay in the fleet; frozen-LLM routing determines *which* skill from that fleet the agent selects at inference time. The two layers compose: a well-governed library benefits most from accurate runtime routing.
- [[llm-agent-skill-revision]] — concept; routing and revision are sibling layers in the skill lifecycle: revision improves individual skill quality (trace-grounded), routing selects efficiently from the resulting library.
- [[agentic-evaluation]] — concept; D63 (SkillTraj benchmark — 372 simulated agent trajectories; first benchmark testing skill routing under mid-rollout emergence conditions).
