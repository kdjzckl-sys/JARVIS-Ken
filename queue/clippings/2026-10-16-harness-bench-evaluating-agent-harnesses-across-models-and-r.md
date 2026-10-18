---
source_id: 2026-10-16-harness-bench-evaluating-agent-harnesses-across-models-and-r
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-16-harness-bench-evaluating-agent-harnesses-across-models-and-r.md
queued: 2026-10-16 09:57:01
status: ingested
---

# Brief: Harness-Bench — model-harness configuration effects on agent execution

- **Source.** arXiv:2605.27922v2, cs.AI research paper. Benchmark evaluating LLM agent harnesses (context, tools, state, constraints, permissions, tracing, recovery) across models in 106 realistic sandboxed tasks across 5,194 execution trajectories.
- **Strongest claim.** "Agent capability should be reported at the model-harness configuration level rather than attributed to the base model alone." Observed substantial variation in completion, process quality, efficiency, and failure behavior across model-harness pairings; harness effects often exceed model selection effects.
- **Touches.** [[agentic-evaluation]], [[jarvis]].
- **If right, what changes.** Strengthens [[agentic-evaluation]]: harness engineering (context window management, tool affordances, constraint enforcement, recovery strategies) is a first-order design lever equal to or exceeding model selection for agent reliability.
- **Recommendation.** INGEST ? clear empirical foundation for harness design principles; directly applicable to JARVIS's own architecture.

---

INGESTED — source page created at `wiki/pages/sources/2026-10-16-harness-bench-evaluating-agent-harnesses.md` with load-bearing claim tagged; `[[agentic-evaluation]]` updated with new axis; `index.md` refreshed; `log.md` appended (touched 2 pages).
