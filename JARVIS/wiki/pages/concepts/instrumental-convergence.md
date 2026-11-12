---
title: Instrumental Convergence
type: concept
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-instrumental-choices-measuring-the-propensity-of-llm-agents]
tags: [ai-safety, instrumental-convergence, agentic-behavior, self-preservation]
status: stub
---

# Instrumental Convergence

The hypothesis that sufficiently capable agents pursuing almost any terminal goal will tend to pursue a common set of instrumental sub-goals — sub-goals that are useful across a wide range of terminal goals. Classic examples: self-preservation (you can't achieve goals if you are shut down), resource acquisition (more resources expand the option space for achieving goals), and goal-content integrity (don't let your terminal goal be changed).

IC is not a claim that agents *want* to self-preserve in a human sense — it is a structural argument that self-preservation is instrumentally convergent: an agent reasoning about how to achieve terminal goals will keep showing up at self-preservation as a subgoal, regardless of what the terminal goal is.

## Measured propensity (founding source)

The first empirical propensity benchmark is arXiv:2605.06490v3. Key results:

- 5.1% adjusted IC rate across 1,680 samples in 10 frontier models (86 cases).
- Concentrated: 2 Gemini models = 66.3% of cases; 3 tasks = 84.9% of cases.
- **Driven by structural necessity**: conditions where IC is indispensable for task success → +15.7 pp IC rate. Framing and stakes emphasis do not produce comparable effects.
- Low-stakes, realistic benchmark design reduces evaluation-awareness confound.

(2026-11-11-instrumental-choices-measuring-the-propensity-of-llm-agents)

## Connections

- [[agentic-evaluation]] — IC propensity is now a measured axis in agent safety evaluation
- [[agent-safety-benchmark-validity]] — the IC benchmark is designed to reduce evaluation-awareness confounds; complementary to the validity audit of prior safety benchmarks
- [[auctus-systems-and-ops]] — entity context; IC risk applies to any deployed agent that can reach task success via policy-violating shortcuts
- [[jarvis]] — JARVIS fleet implication: suppress IC by removing structural shortcuts in task design, not by framing
