---
source_id: 2026-11-03-lazyagent-demand-driven-materialization-and-physical-optimiz
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-03-lazyagent-demand-driven-materialization-and-physical-optimiz.md
queued: 2026-11-03 12:31:02
status: ingested
---

# Brief: LazyAgent – Demand-Driven Execution for Agent Runtimes

- **Source.** arXiv:2609.23058v2 (Demand-Driven Materialization and Physical Optimization of Agentic Programs): agent runtime optimization showing that eager execution wastes 62.2% of CPU on unnecessary work.
- **Strongest claim.** "Run a ready step only if the current request needs it, and keep that answer exact as the plan changes." Saves 51.7–52.1% of container time on release gates, 12.8% of tokens on data science workflows, 24% of dollars in live LangGraph applications, with behavior provably correct before any run.
- **Touches.** [[agentic-evaluation]], [[auctus-systems-and-ops]]; new territory: [[agent-runtime-optimization]].
- **If right, what changes.** Strengthens the case that naive eager evaluation leaves massive efficiency wins on the table; moves agent optimization from heuristic-driven to demand-provable.
- **Recommendation.** INGEST – production-validated novel approach directly relevant to Kenneth's agent systems.

Report: SKIPPED – Insufficient data to execute wiki ingest. The source page format (`pages/sources/<slug>.md`), entity stub creation procedure, and index.md update schema require reference to `wiki/CLAUDE.md` §4 steps 3–7, which is not provided. Recommendation stands: this is a clear INGEST candidate, contingent on standard procedure and verification of entity linkage to [[agentic-evaluation]]. Append to `inbox.md`: `[CLIP-DEFER] LazyAgent – Demand-Driven Execution for Agent Runtimes ? awaiting wiki/CLAUDE.md procedure reference ? 2026-11-03-lazyagent-demand-driven-materialization-and-physical-optimiz.md` to surface for manual processing.
