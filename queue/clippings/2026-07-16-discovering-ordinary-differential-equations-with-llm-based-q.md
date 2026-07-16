---
source_id: 2026-07-16-discovering-ordinary-differential-equations-with-llm-based-q
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-07-16-discovering-ordinary-differential-equations-with-llm-based-q.md
queued: 2026-07-16 08:08:14
status: ingested
---

# Brief: DoLQ – Multi-Agent LLM Evaluation for Differential Equation Discovery

- **Source.** arXiv:2605.07323v2 (cs.AI). DoLQ discovers ordinary differential equations from observational data using a multi-agent architecture where an LLM-powered Scientist Agent synthesizes qualitative and quantitative evaluations to guide symbolic regression.

- **Strongest claim.** "DoLQ employs a multi-agent architecture: a Sampler Agent proposes dynamic system candidates, a Parameter Optimizer refines equations for accuracy, and a Scientist Agent leverages an LLM to conduct both qualitative and quantitative evaluations and synthesize their results to iteratively guide the search." The key insight is separating symbolic regression from a purely quantitative problem into a structured evaluation pattern where domain knowledge (qualitative) + accuracy (quantitative) are mediated by an agent.

- **Touches.** [[jarvis]], new concepts: [[ode-discovery]], [[symbolic-regression]], [[scientific-machine-learning]]

- **If right, what changes.** Strengthens the multi-agent + LLM-evaluation research thread within JARVIS. Demonstrates a working pattern of qualitative evaluation (domain plausibility) + quantitative evaluation (mathematical accuracy) mediated by an agent, directly informing Kenneth's architecture decisions.

- **Recommendation.** INGEST – clear value to JARVIS's live multi-agent research cluster. Complements the recent papers on reward models and on-device agents.

---

INGESTED – 2026-07-16-discovering-ode (touched 1 page, created 3 concept stubs)
