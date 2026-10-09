---
source_id: 2026-10-09-safety-sentry-context-aware-human-intervention-via-execute-a
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-09-safety-sentry-context-aware-human-intervention-via-execute-a.md
queued: 2026-10-09 10:44:32
status: ingested
---

# Brief: SAFETY SENTRY—Three-Way Agent Routing for Context-Aware Safeguarding

- **Source.** arXiv:2607.13594v2 (cs.AI), LLM agent safeguarding paper proposing Safety Sentry guard model with EXECUTE-ASK-REFUSE routing replacing binary safe/unsafe classification. Code and data available on GitHub.
- **Strongest claim.** Binary guard models conflate two distinct decisions—whether an action is harmful vs. whether it's appropriate given user context—and operate at action-category rather than per-instance granularity, producing routine false alerts that erode user autonomy. Three-way routing with a single trainable threshold outperforms open-weight and frontier baselines on accuracy and safety recall while controlling both directional errors.
- **Touches.** [[containment-verification]], [[agentic-evaluation]], [[eval-safety-gap]]; new stub [[agent-safety-routing]].
- **If right, what changes.** Strengthens the safety stack—offers a mechanism to reduce alert fatigue in multi-agent systems without sacrificing safety margin, operationally relevant to JARVIS's own agent orchestration and worker-agent chains.
- **Recommendation.** INGEST.

INGESTED — 2026-10-09-safety-sentry (touched 3 pages, created 1 stub).
