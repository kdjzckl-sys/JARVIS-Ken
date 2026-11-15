---
source_id: 2026-11-14-graphskillaa-attribution-guided-skill-graph-updating-with-ta
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-14-graphskillaa-attribution-guided-skill-graph-updating-with-ta.md
queued: 2026-11-14 19:32:05
status: ingested
---

# Brief: GraphSkillAA - Graph-Based Skill Updating with Error Attribution and Rollback

- **Source.** "GraphSkillAA: Attribution-Guided Skill-Graph Updating with Targeted Validation and Rollback" (arXiv:2609.20455v3, cs.AI). Proposes a graph-based framework for identifying and repairing failures in external skill modules for LLM agents, with built-in validation and rollback—no model retraining.

- **Strongest claim.** "Graph structure supports skill selection and composition while also providing explicit targets for repair, retesting, and rollback." The system contrasts successful/failed execution traces on the skill graph to pinpoint exact repair targets; validates changes via Local Gate (affected examples) and Big Gate (full pool); rolls back rejected edits. Model parameters stay frozen.

- **Touches.** [[agentic-evaluation]], [[skill-graphs]] (new stub), [[agent-error-correction]] (new stub).

- **If right, what changes.** Introduces a concrete repair mechanism for agent robustness: skill failures become deterministic, localized edits rather than broad retraining. Complements [[agent-trace-fsm]] (tracing execution) and [[world-models]] (detecting collapse) by adding explicit fix semantics.

- **Recommendation.** INGEST. Experimental validation solid (81.5% SearchQA, 66.7% LiveMath, 91.2% DocVQA). Fits the emerging agent-robustness research cluster. Directly actionable for Auctus if advising clients on skill-based agent architectures.

INGESTED – 2026-11-14-graphskillaa (touched 3 pages)
