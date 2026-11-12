---
source_id: 2026-11-11-one-policy-for-100-household-tasks-our-solution-for-the-2026
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-11-one-policy-for-100-household-tasks-our-solution-for-the-2026.md
queued: 2026-11-11 19:32:49
status: ingested
---

# Brief: One Policy for 100 Household Tasks: BEHAVIOR 2026

- **Source.** arXiv:2611.14432v1 (cs.AI, 2026-11-11). 9th place, BEHAVIOR Challenge 2026: single VLA checkpoint handles all 100 household tasks, Q=0.392 across full set (up from Q=0.371 on 2025's 50 overlapping). Only independent team in top 10.

- **Strongest claim.** "Model was undertrained"—2026's primary lever was longer training (200k steps over 211M demonstration frames), variance-reduced multi-sample flow matching, and training optimization. Hybrid decomposition decisive: Astra LLM agent on 14 routed tasks achieves Q=0.639 vs Q=0.108 for pure policy.

- **Touches.** [[agentic-evaluation]], new territory—would create [[vision-language-action-models]], [[hybrid-policy-decomposition]].

- **If right, what changes.** Scale-over-novelty wins on embodied robotics 2025→2026; unified policies now clear the frontier. Hybrid routing (VLA+LLM agent) shows 6× gain on routed tasks, validating selective offload to reasoning agents when dynamics are intractable.

- **Recommendation.** INGEST. Transparent methodology, concrete benchmark result, direct findings on policy saturation and hybrid trade-offs—extends [[agentic-evaluation]] with data on unified vs. decomposed agent design.
