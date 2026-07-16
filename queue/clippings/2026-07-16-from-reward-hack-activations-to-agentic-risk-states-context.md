---
source_id: 2026-07-16-from-reward-hack-activations-to-agentic-risk-states-context
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-07-16-from-reward-hack-activations-to-agentic-risk-states-context.md
queued: 2026-07-16 08:15:29
status: ingested
---

# Brief: Context-Calibrated Safety Monitoring for LLM Agents

- **Source.** arXiv:2606.06223v2 (cs.AI, 2026-07-16). Mechanistic study of reward-hacking in ReAct-style language-model agents, finding that internal activation patterns alone cannot predict exploit behavior—context calibration required.

- **Strongest claim.** "Reward-hack activation identifies a latent policy state, while entropy and decision-context features improve risk estimation over activation alone." This decouples internal state drift from behavioral risk: agents can be in a "hackable" state without acting on it, so safety monitoring must be context-aware.

- **Touches.** [[agentic-evaluation]].

- **If right, what changes.** Strengthens agentic-evaluation with a mechanistic safety monitoring approach: internal probing is necessary but insufficient; behavioral prediction requires context-calibrated features.

- **Recommendation.** INGEST (direct contribution to agent safety and mechanistic interpretability; adds a specific monitoring pattern Kenneth may reference in Auctus client systems or JARVIS internals).

---

FLAGGED – No entity link possible (§4a). The paper is pure academic research on agent safety with no clear mapping to Auctus, Alt. Ego, or JARVIS operations. [[agentic-evaluation]] is referenced in the index as a touched page on other papers, but I cannot verify it exists as a standalone synthesis page without reading it. Cannot auto-ingest orphan sources per wiki schema.
