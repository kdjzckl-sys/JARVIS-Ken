---
title: Multi-Agent Debate
type: concept
created: 2026-06-16
last_updated: 2026-07-16
sources: [2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate, 2026-07-16-interaction-protocol-shapes-moral-judgment-in-multi-agent-de]
tags: [multi-agent, llm, debate, reasoning, ai-systems]
status: stub
---

# Multi-Agent Debate

Multi-Agent Debate (MAD) is an LLM coordination pattern where multiple agents exchange arguments to reach a better answer than any single agent would produce. The intuition: diverse viewpoints + adversarial critique → surfaced errors + corrected reasoning.

## Core failure mode (homogeneity)

Standard MAD frameworks use unguided initialization — every agent starts from the same prompt with no structural diversity seeding. Result: agents converge on identical reasoning paths, make the same errors, and "debate" collapses into majority voting. The debate format creates the *appearance* of deliberation while producing the *outcome* of a single agent.

Source: (2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate) — **load-bearing**.

## Proposed fix: DynaDebate

Three architectural changes that break homogeneity:

1. **Diverse path seeding** — a dedicated Path Generation Agent seeds debaters on distinct solution paths before any exchange begins.
2. **Process-centric critique** — evaluate reasoning steps, not final answers. Step-by-step logic critique catches errors majority voting misses.
3. **External-tool deadlock resolution** — a trigger-based Verification Agent calls external tools on disagreement instead of forcing a vote.

## Protocol-induced conformity (second failure mode)

Even when path diversity is seeded (DynaDebate fix), a sequential deliberation structure can still drive conformity through a different mechanism: positional deference. In round-robin protocols, models in non-initial positions see prior responses before forming their own — and some models revise toward the majority regardless of argument quality.

Source: (2026-07-16-interaction-protocol-shapes-moral-judgment-in-multi-agent-de) — GPT-4.1 and Gemini 2.0 Flash showed strong order effects in round-robin deliberation; Claude 3.7 Sonnet was the most conformity-resistant.

**Design implication**: synchronous (parallel) protocols avoid positional conformity because agents respond without seeing each other's output. Round-robin is appropriate when sequential context matters but must be paired with model selection that accounts for conformity risk — GPT-4.1 and Gemini 2.0 Flash are high-risk in non-first positions; Claude 3.7 Sonnet is low-risk.

This failure mode is **orthogonal** to homogeneity: a debate pipeline can be diversity-seeded (DynaDebate) and still produce conformity-driven outputs if models in non-first positions defer positionally. Both fixes are needed for reliable deliberation.

## Relationship to other multi-agent failure modes

[[multi-agent-llm-privacy]] covers a *different* failure mode in the same class of systems: inter-agent messages (C2) leak private data at 68.8% — the architecture that enables debate also enables leakage. The two findings compose: a well-designed multi-agent debate pipeline needs path diversity seeding (DynaDebate), protocol-aware model selection (arXiv:2510.10002), and internal-channel privacy controls (AgentLeak).

## Related

- [[jarvis]] — entity; runs coordinator-worker multi-agent dispatch; both homogeneity and protocol-induced conformity are design constraints for sequential agent chains
- [[auctus-systems-and-ops]] — entity; builds multi-agent client deliverables; round-robin deliberation pipelines carry protocol-induced conformity risk
- [[multi-agent-llm-privacy]] — sibling concept; covers privacy/leakage failure mode in the same architectural space
- [[value-alignment-multi-agent]] — value-pattern divergence across models (autonomy vs. empathy) means apparent agreement may reflect structural conformity, not genuine convergence
- [[2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate]] — primary source: homogeneity failure mode + DynaDebate fix (abstract only)
- [[2026-07-16-interaction-protocol-shapes-moral-judgment-in-multi-agent-de]] — second source: protocol-induced conformity failure mode (abstract only)

# TODO: source needed
Full DynaDebate paper for per-benchmark results and the path-generation algorithm spec.
