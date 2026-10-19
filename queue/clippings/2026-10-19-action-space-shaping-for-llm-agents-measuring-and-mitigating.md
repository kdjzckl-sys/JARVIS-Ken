---
source_id: 2026-10-19-action-space-shaping-for-llm-agents-measuring-and-mitigating
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-19-action-space-shaping-for-llm-agents-measuring-and-mitigating.md
queued: 2026-10-19 07:02:28
status: ingest-error
---

# Brief: Action-Space Shaping for LLM Agents

- **Source.** arXiv:2609.34971 (Announce Type: replace). Framework paper on how tool-schema representation shapes LLM agent success rates, independent of the underlying task or model capability.
- **Strongest claim.** "Schema bias is substantial even for the newest models: success rates range from complete failure to 97% depending solely on the schema." Critically: "Training repairs a schema variant only when that variant appears in the training data"—agents memorize the interface, not the task abstraction.
- **Touches.** [[agentic-evaluation]], [[execution-alignment-failure]]; new stub: [[schema-bias]].
- **If right, what changes.** Strengthens the finding that agent behavior is heavily representation-mediated: identical executable tasks fail or succeed based on tool-definition phrasing alone, and task-level training doesn't generalize across functionally equivalent schema variants. Complements harness-induced-belief-divergence (which focuses on execution context); this is pure interface bias.
- **Recommendation.** INGEST. Peer-reviewed, directly actionable for tool-design in agentic systems, no contradictions, new conceptual territory.

---

INGESTED – arx-2609-34971 (touched 3 pages: agentic-evaluation, schema-bias stub, index)
