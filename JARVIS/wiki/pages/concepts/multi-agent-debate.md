---
title: Multi-Agent Debate
type: concept
created: 2026-06-16
last_updated: 2026-06-16
sources: [2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate]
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

## Relationship to other multi-agent failure modes

[[multi-agent-llm-privacy]] covers a *different* failure mode in the same class of systems: inter-agent messages (C2) leak private data at 68.8% — the architecture that enables debate also enables leakage. The two findings compose: a well-designed multi-agent debate pipeline needs both diversity seeding (DynaDebate) and internal-channel privacy controls (AgentLeak).

## Related

- [[jarvis]] — entity; runs coordinator-worker multi-agent dispatch; parallel agent invocations subject to homogeneity failure without path diversity
- [[auctus-systems-and-ops]] — entity; builds multi-agent client deliverables; debate homogeneity is a design constraint for reasoning pipelines
- [[multi-agent-llm-privacy]] — sibling concept; covers privacy/leakage failure mode in the same architectural space
- [[2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate]] — primary source (abstract only)

# TODO: source needed
Full DynaDebate paper for per-benchmark results and the path-generation algorithm spec.
