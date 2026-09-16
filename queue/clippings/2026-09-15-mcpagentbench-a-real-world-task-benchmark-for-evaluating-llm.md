---
source_id: 2026-09-15-mcpagentbench-a-real-world-task-benchmark-for-evaluating-llm
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-09-15-mcpagentbench-a-real-world-task-benchmark-for-evaluating-llm.md
queued: 2026-09-15 20:39:30
status: ingested
---

# Brief: MCPAgentBench

- **Source.** arXiv:2512.24565v4 (cs.AI), 2026-09-15. Proposes MCPAgentBench, a benchmark for evaluating how well LLMs use MCP (Model Context Protocol) tools when acting as agents.
- **Strongest claim.** Current MCP evaluation sets rely on external services and lack difficulty calibration; MCPAgentBench uses a dynamic sandbox with distractor tools to test agent tool selection and discrimination, revealing significant performance gaps in multi-step invocations that existing evaluations miss.
- **Touches.** [[agentic-evaluation]], new territory → would create [[mcp-tool-use-evaluation]].
- **If right, what changes.** Strengthens the agentic-evaluation schema with a specific tool-selection and tool-discrimination axis, plus efficiency metrics as a second measurement vector (not just task completion).
- **Recommendation.** INGEST. Direct relevance to Kenneth's agent architecture (all his agents use tools via MCP). Open-source benchmark he could adopt or reference. Solid academic source.

---

INGESTED → 2026-09-15-mcpagentbench-a-real-world-task-benchmark-for-evaluating-llm (touched 2 pages: agentic-evaluation + new mcp-tool-use-evaluation)
