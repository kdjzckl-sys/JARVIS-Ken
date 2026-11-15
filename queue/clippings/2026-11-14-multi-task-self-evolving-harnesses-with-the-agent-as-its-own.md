---
source_id: 2026-11-14-multi-task-self-evolving-harnesses-with-the-agent-as-its-own
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-14-multi-task-self-evolving-harnesses-with-the-agent-as-its-own.md
queued: 2026-11-14 23:05:43
status: ingested
---

# Brief: Self-Evolving Harnesses with Model-Driven Optimization

- **Source.** arXiv:2609.38372v2 (2026). Proposes recursive self-improvement for agent harnesses: single frozen LLM solves tasks, then reads complete run records and directly edits the harness that executes it; tested across five in-distribution and five out-of-distribution benchmarks.

- **Strongest claim.** "The same frozen model, on the same version of the harness, first solves tasks as the solver and then, as the proposer, reads the complete run records and directly edits the harness that runs it." Evolved harnesses match or exceed Claude Code and Codex performance on in- and out-of-distribution tasks; mechanisms include output truncation, history compaction, completion checks, independent review.

- **Touches.** [[jarvis]], [[multi-agent-engineering-design]], new territory ? [[self-evolving-harnesses]].

- **If right, what changes.** Additive ? validates that agent harness architecture can be recursively optimized by the model itself and generalizes across problem domains. Strengthens claim that agent execution environments are tunable by the agent.

- **Recommendation.** INGEST ? strong research on agent architecture patterns directly relevant to Kenneth's ongoing harness hardening and multi-agent system work; clear experimental methodology and frontier-level results; provides reference understanding of recursive improvement patterns.

---

INGESTED ? 2609-38372 (touches [[jarvis]], [[multi-agent-engineering-design]]; creates [[self-evolving-harnesses]])
