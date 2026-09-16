---
title: Frozen LLM Skill Routing
type: concept
created: 2026-09-15
last_updated: 2026-09-15
sources: [2026-09-15-the-router-within-eliciting-native-skill-routing-from-a-froz]
tags: [skill-routing, llm-agents, frozen-llm, activation-probing]
status: stub
---

# Frozen LLM Skill Routing

The practice of selecting skills for an LLM agent by reading the routing signal from the frozen model's own mid-layer activations, rather than preloading skill metadata into the context (progressive disclosure) or selecting via an external retrieval pipeline.

**Founding source**: arXiv:2609.15982 — Gavel (Glance And Verdict from a frozen LLM) (2026-09-15-the-router-within-eliciting-native-skill-routing-from-a-froz). Abstract only.

## The Gavel mechanism

Two linear maps are the only trained parameters. At installation time, one forward pass per skill builds a compact per-skill bank of mid-layer states. At inference time:

1. **Glance** — the task's mid-layer state is projected through the first linear map and scored against every skill's bank to produce a shortlist.
2. **Verdict** — shortlisted skills' forward passes are resumed; the model's own likelihood and yes/no judgment are read out, then fused with the glance score as a product of experts.

No skill text enters the context at any point. The only parameters are the two maps; the backbone is frozen.

## Why it matters

- **Capability preservation**: context-preloading disperses the agent's attention across skill metadata and caps library size. Gavel removes both constraints.
- **Retrieval-pipeline gap**: external retrieval moves selection *out of* the agent. Gavel keeps it inside — the agent's own representations do the routing.
- **Scaling behavior**: routing accuracy improves as the backbone improves. The routing signal is stronger in larger models.
- **Mid-rollout emergence**: Gavel's largest advantage (+21.9pp) appears when the need for a skill surfaces mid-trajectory, exactly the case where context preloading has the least time to prepare.

## JARVIS application

JARVIS `.claude/skills/` files are currently selected by context-preloading (every active skill's definition enters the system prompt). Gavel's result implies the Claude backbone already encodes a latent routing signal readable without context overhead. The practical path: treat Gavel as the motivation for a future skill-router that probes mid-layer states instead of preloading full skill metadata.

## Pairs with

- [[library-drift-governance]] — manages *which* skills stay in the active fleet; frozen-LLM routing determines *which* skill from that fleet is selected at runtime. The two layers compose.
- [[llm-agent-skill-revision]] — improves individual skill quality via trace-grounded revision. Routing + revision + governance form the complete skill lifecycle: select → execute → revise → govern fleet.

## Related

- [[jarvis]] — entity; direct application domain (`.claude/skills/` system)
- [[auctus-systems-and-ops]] — entity; multi-agent client builds with routed skill libraries
- [[agentic-evaluation]] — D63 (SkillTraj benchmark)
