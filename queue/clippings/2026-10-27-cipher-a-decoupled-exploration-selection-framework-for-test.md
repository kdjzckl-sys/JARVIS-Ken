---
source_id: 2026-10-27-cipher-a-decoupled-exploration-selection-framework-for-test
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-27-cipher-a-decoupled-exploration-selection-framework-for-test.md
queued: 2026-10-27 12:27:04
status: ingested
---

# Brief: CIPHER—Decoupled Exploration-Selection for Data Science Agent Planning

- **Source.** arXiv:2607.14386v2; "CIPHER: A Decoupled Exploration-Selection Framework for Test-Time Scaling of Data Science Agents"; academic paper, auto-clipped 2026-10-27 from cs.AI feed.

- **Strongest claim.** Test-time scaling at the plan level—generating N candidate analysis plans, selecting M<N for parallel execution, aggregating results—on 357 tasks across closed-ended (Infi-DA-Bench) and open-ended (InsightBench) discovery: "generation and aggregation are the most influential performance levers, while random selection—the only strategy with zero overhead—matches its tuned alternatives."

- **Touches.** [[agentic-evaluation]], [[auctus-systems-and-ops]].

- **If right, what changes.** Strengthens [[agentic-evaluation]]: single agent architecture handles both closed and open-ended discovery; budget-allocation rules (prioritize generation/aggregation over selection) generalize across 357 tasks on proprietary and open-weights models.

- **Recommendation.** INGEST (empirically validated architecture for agents; cost-aware budget allocation directly applicable to Auctus-delivered agent systems).

INGESTED › 2026-10-27-cipher-exploration-selection (touched 2 pages)
