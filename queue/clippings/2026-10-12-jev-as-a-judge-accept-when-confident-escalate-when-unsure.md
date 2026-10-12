---
source_id: 2026-10-12-jev-as-a-judge-accept-when-confident-escalate-when-unsure
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-12-jev-as-a-judge-accept-when-confident-escalate-when-unsure.md
queued: 2026-10-12 12:12:18
status: ingested
---

# Brief: Confidence-Based Evaluation Cascade

- **Source.** arXiv:2609.26550, "JEV-as-a-Judge: Accept When Confident, Escalate When Unsure." Lightweight probability-only judge (JEV) routes evaluation verdicts by confidence: accepts fast verdicts when confident, escalates uncertain cases to GPT-6 reasoning.

- **Strongest claim.** "Accepting confident verdicts and escalating the rest is 0.9 points more accurate than GPT-6 on 1,610 held-out pairs at 41% of its fee, and in a pre-specified live test on two new workloads the cascade matched GPT-6's accuracy exactly." Confidence-based routing outperforms monolithic judging on both accuracy and cost.

- **Touches.** [[auctus-systems-and-ops]], [[agentic-evaluation]], [[eval-safety-gap]], [[execute-ask-refuse-routing]]. Sibling pattern to Safety Sentry; would strengthen [[cascade-evaluation]] (new stub).

- **If right, what changes.** Extends [[eval-safety-gap]]: instance-level confidence routing solves the scale problem, not binary thresholds. JEV proves the cascade pattern (route by confidence, escalate uncertain) is load-bearing for evaluation, mirroring action routing. Live-test verification of cost-accuracy Pareto gain.

- **Recommendation.** INGEST. Clear load-bearing claim on evaluation efficiency; live thread in Auctus loops and chairman's verification gate. Recent, pre-specified test (not synthetic), contradicts no existing claims.

INGESTED — 2026-10-12-jev-as-a-judge-accept-when-confident-escalate-when-unsure (touched 4 pages)
