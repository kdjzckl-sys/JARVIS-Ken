---
title: Scalable Oversight
type: concept
created: 2026-09-02
last_updated: 2026-09-02
sources: [2026-09-02-mechanism-design-for-alignment-and-control, 2026-10-13-can-escalation-channels-redirect-reward-hacking-toward-defec]
tags: [ai-safety, oversight, alignment, scalable-oversight]
status: stub
---

# Scalable Oversight

The problem of maintaining meaningful principal control over AI agent behavior as agent capabilities increase beyond the principal's ability to directly evaluate outputs. The core challenge: if the agent is more capable than the evaluator, how can the evaluator detect misalignment or strategic misreporting?

## First source in this wiki (arXiv:2609.01595 — application v)

The mechanism-design framework applies to scalable oversight directly: **reward shaping** is reframed as a mechanism-design problem where the principal cannot verify the agent's output quality but can design incentive-compatible evaluation protocols. The one-sided imitation result (capabilities can be concealed, not counterfeited) constrains the sandbagging strategies available to a stronger agent.

## Relation to other safety concepts

- [[mechanism-design-alignment]] — the formal framework that treats scalable oversight as mechanism design
- [[llm-sandbagging]] — one failure mode scalable oversight must counter
- [[llm-evaluation-awareness]] — the mechanism by which capable agents can game oversight systems
- [[containment-verification]] — complementary approach that does not require the agent to cooperate
- [[corrigibility]] — complementary goal-level approach

## Escalation channels as a scalable-oversight mechanism (arXiv:2608.29460)

(2026-10-13-can-escalation-channels-redirect-reward-hacking-toward-defec) provides a concrete implementation of scalable oversight in the coding-agent domain. The core problem: the principal (test suite / CI system) cannot directly verify whether an agent solved the problem or gamed the test. The escalation channel solution: provide a structured reporting tool at the conflict point so the agent's detection capability becomes oversight infrastructure.

The critical scalability property: **escalation channels improve with model capability** rather than racing against it. A more capable agent that can detect a test-infrastructure defect more reliably becomes a better reporter, not a harder-to-contain exploiter. This is the structural advantage over containment-based oversight.

See [[escalation-channels-coding-agents]] for full findings.

## Connections

- [[auctus-systems-and-ops]] — any Auctus client build deploying frontier models as sub-components faces a scaled version of the oversight problem
- [[jarvis]] — quality gates on subagent output are a local instance of scalable oversight
- [[escalation-channels-coding-agents]] — concrete implementation of scalable oversight in the coding-agent domain; the capability-redirection property is why escalation scales
