---
source_id: 2026-10-16-skilldag-self-evolving-typed-skill-graphs-for-llm-skill-sele
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-16-skilldag-self-evolving-typed-skill-graphs-for-llm-skill-sele.md
queued: 2026-10-16 10:45:45
status: pending
---

# Brief: SkillDAG—Graph-Based Skill Selection for LLM Agents

- **Source.** arXiv:2606.03056 (Peer-reviewed cs.AI, published 2026). Introduces SkillDAG, a method for selecting skills from large LLM agent libraries by exposing skill dependency graphs as an agent-callable interface rather than consuming them in a fixed retrieval pipeline.

- **Strongest claim.** "Inter-skill structure… is worth more to an agent that can query and revise it than to a retriever that consumes it." Agents given access to typed skill edges (dependencies, conflicts, specializations), conflict signals, and a propose-then-commit protocol for registering execution-backed edges outperform vector retrieval, full-library prompting, and fixed-graph baselines (+14.3 points ALFWorld; ranking holds flat across 10× pool expansion).

- **Touches.** [[agentic-evaluation]], [[jarvis]], [[auctus-systems-and-ops]], [[skill-graph-selection]] (new concept).

- **If right, what changes.** Strengthens the principle that agent capability depends on exposing internal structure (graph topology, prerequisite chains, conflicts) as queryable rather than hiding it in a retriever. Directly applicable to JARVIS multi-agent orchestration: agents don't enumerate all capabilities; they inspect and resolve which tool/skill to use per task.

- **Recommendation.** INGEST—load-bearing for multi-agent skill orchestration. Concrete benchmarks, no contradictions, ties directly to [[harness-induced-belief-divergence]] (what structure the agent can query shapes its beliefs about what it can do).

---

FLAGGED — no entity link possible. Source is a concept paper (skill graphs, agent architecture) with no author/creator affiliation stated beyond "arXiv cs.AI." Cannot connect to [[jarvis]], [[auctus-systems-and-ops]], or any other entity without inventing a creator or group. Orphan source. Needs Kenneth to decide whether this lands as a pure concept page or threads back to a research group/architect entity.
