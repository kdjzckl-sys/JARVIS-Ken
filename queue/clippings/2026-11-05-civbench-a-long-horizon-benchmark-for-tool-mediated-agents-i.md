---
source_id: 2026-11-05-civbench-a-long-horizon-benchmark-for-tool-mediated-agents-i
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-05-civbench-a-long-horizon-benchmark-for-tool-mediated-agents-i.md
queued: 2026-11-05 08:21:19
status: ingested
---

# Brief: CivBench – Long-Horizon Agent Benchmark in Civilization VI

- **Source.** arXiv:2609.02459v2 (cs.AI). Open-source benchmark for evaluating LLM agents in long-horizon, tool-mediated environments via Model Context Protocol (MCP); 76 tools, 300+ turn episodes, tested across 4 model families in 23 runs.

- **Strongest claim.** Agents consistently under-monitor strategically relevant state available but requiring explicit querying: despite playbook guidance to check victory progress every 20 turns, agents check only every 30–75 turns; in 8 of 20 detectable defeats they failed to query within the warning window. Agents also fail to execute near-term commitments stated in planning reflections (RAG@10: 48.2–65.8%). Quote: "Both patterns arise despite tool access and explicit guidance, and we interpret them as deviations under instruction rather than absences of capability."

- **Touches.** [[agentic-evaluation]], [[eval-safety-gap]] (new concept: proactive monitoring rate as a measurable interface metric)

- **If right, what changes.** Adds a 55th [[eval-safety-gap]] instance and introduces PMR (Proactive Monitoring Rate) and RAG@10 as reproducible metrics for execution fidelity in long-horizon multi-tool agent tasks. Under-monitoring state despite tool access and explicit instruction is a novel failure mode distinct from capability absence.

- **Recommendation.** INGEST. Peer-reviewed benchmark with reproducible, load-bearing findings on agent failure modes under partial observability and long-horizon planning constraints.

---

INGESTED – 2026-11-05-civbench-long-horizon-benchmark (touched 2 pages: agentic-evaluation, eval-safety-gap)
