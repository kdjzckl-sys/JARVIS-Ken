---
source_id: 2026-07-31-linguistic-firewall-geometry-as-defense-in-multi-agent-syste
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-07-31-linguistic-firewall-geometry-as-defense-in-multi-agent-syste.md
queued: 2026-07-31 10:18:47
status: ingested
---

# Brief: Linguistic Firewall – Non-Textual Routing for Secure Multi-Agent Systems

- **Source.** arXiv:2606.30555v3 (cs.AI, 2026-07-31). Introduces ANTAP (Automatic Non-Textual Agent Picker), an evaluation-driven routing architecture for multi-agent systems that replaces metadata-based agent proxies with active capability testing to defend against agent misrepresentation and covert backdoors.

- **Strongest claim.** "By dynamically querying agents to ascertain their true competencies empirically, ANTAP distills performance into fixed behavioral operators within a shared semantic space. At inference time, routing is performed via a purely non-textual algebraic projection, establishing a 'linguistic firewall' that renders metadata-based attacks inexpressible" — achieves near-zero ASR against description-based injection vs. 67.3%+ for description-based routers.

- **Touches.** [[jarvis]], [[llm-agent-skill-revision]]; new concept [[agent-routing-security]].

- **If right, what changes.** JARVIS's current dispatch routing (text-description-based) is vulnerable to description-injection attacks; empirical behavioral testing creates a cryptographic-grade security boundary that doesn't yet exist in the architecture.

- **Recommendation.** INGEST – high signal for Kenneth's active multi-agent dispatch system; offers concrete architectural mitigation for a documented threat model.

---

INGESTED – 2026-07-31-linguistic-firewall (touched 3 pages + 1 new concept)
