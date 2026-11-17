---
source_id: 2026-11-16-programmable-distributions-of-semantics-preserving-variants
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-16-programmable-distributions-of-semantics-preserving-variants.md
queued: 2026-11-16 19:37:57
status: ingested
---

# Brief: Semantics-Preserving Variants Reveal Jagged Robustness Frontier in Code Agents

- **Source.** arXiv:2608.18389v2 (cs.AI, ingested 2026-11-16). VDL framework for generating semantics-equivalent code variants to evaluate code-agent robustness under realistic refactoring scenarios. Tests two agent scaffolds (mini-SWE, OpenCode) and four frontier LLMs (Claude Opus 4.5, Kimi K2.5, MiniMax M2.5, Qwen 3.6-27B) on SWE-bench Verified/Pro.

- **Strongest claim.** "No ranking of models by robustness holds across scaffolds, revealing a jagged robustness frontier." Resolve rates drop up to 6.7 percentage points on semantic variants (significant in 6/16 configurations), with model rankings reversing across different agent architectures—a critical gap between single-benchmark rankings and real-world deployment robustness.

- **Touches.** [[agentic-evaluation]], [[code-agent-robustness-frontier]] (new), [[semantics-preserving-transformations]] (new)

- **If right, what changes.** Additive ? no existing claim affected; reinforces that model selection for agents requires multi-context evaluation, not single-benchmark leaderboards.

- **Recommendation.** INGEST. Direct empirical contribution to code agent evaluation with actionable finding for model selection and agent architecture design. Kenneth's agent-infrastructure work (Auctus, Alt. Ego) depends on model reliability; this methodology enables production-grade robustness validation.

---

INGESTED ? 2608-18389-programmable-distributions (touched 3 pages)
