---
source_id: 2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret.md
queued: 2026-09-02 08:25:41
status: ingested
---

# Brief: Surface-form bias in embedding retrieval

- **Source.** arXiv:2609.01556v1 (2026-09-02, arXiv cs.AI). Benchmarks embedding retrieval across competition mathematics (500 queries, 117K corpus) and agent trajectories (118 queries, 336 trajectories) where surface form and semantic structure are deliberately misaligned.

- **Strongest claim.** "In mathematics the failure is complete: strict Hit@1 at the heaviest disguise tier is 0.0% for both production embedders (95% CI [0.0, 0.0]) while the correct item sits in the top 10 nearly always, and in 95.2–99.8% of misses the winner is more lexically similar to the query than the correct answer." Production embedders anchor on surface tokens, not structure.

- **Touches.** [[agentic-evaluation]], [[eval-safety-gap]], [[surface-form-bias-in-retrieval]] (new stub).

- **If right, what changes.** Strengthens [[eval-safety-gap]]: oracle retrieval indistinguishable from adversarially bad retrieval (McNemar p=0.678), undermining retrieval-based agent evaluation as a reliable signal. Identifies structural comprehension as the real bottleneck, not embedding quality.

- **Recommendation.** INGEST. Empirically grounded (replicable benchmarks), directly relevant to agent-system evaluation reliability, and actionable (LLM reranking recovers 5–76% of lost signal).

---

INGESTED – 2609-01556 (touched 2 existing pages, created 1 stub)
