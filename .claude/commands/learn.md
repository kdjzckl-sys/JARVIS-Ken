---
description: Spawn Vision for a security/CS learning brief that ties one topic back to Kenneth's actual stack.
---

# /learn [topic]

The knowledge side of the security gate. Ultron is reactive — it audits a surface when you ask. Vision is upstream: it builds the depth you reason from, so the next audit cites a brief you already have instead of re-deriving it cold. Point it at one coding/security/CS topic and get back a structured brief that ends where every Vision brief ends — on how this bites *your* stack: Next.js, Supabase, Python, JARVIS. This is the lane for "teach me X," not personal research (that's `/deep` → Ford).

## Read

- The topic is whatever Kenneth passed. If empty, ask once: "What's the topic?"
- `areas/learning/security-ledger.md` — recurring weak spots in Kenneth's stack, so Vision biases the brief toward what actually keeps breaking over abstract theory.
- `JARVIS/wiki/index.md` and candidate `pages/concepts/` pages — the second brain is the first stop; Vision builds on what's there rather than re-deriving.

## Steps

1. Confirm the topic is in Vision's lane — secure coding, stack internals, system design, CS fundamentals, DevSecOps, applied crypto, networking/protocols, or AI/LLM security. If it's philosophy/finance/biography with no engineering angle, route to `/deep` (Ford) and say so.
2. Spawn the `vision` subagent with the topic and the ledger context. Vision picks a mode and states it at the top: **pulse** (quick read, ≤5 sources), **litreview** (survey a landscape, 8–15 sources), **dossier** (deep file on one CVE/tool/RFC/library), or **concept** (explain for retention, shaped to the stack).
3. Vision goes to primary technical sources — official docs, specs/RFCs, source, NIST/OWASP, CVE/NVD, papers — three independent sources per non-trivial claim, and verifies against the *current* version (security advice rots; it cites the date).
4. Vision ends every brief by tying the topic to something Kenneth actually runs, and names existing wiki entities with `[[links]]` plus new pages worth writing.
5. Vision writes one file to `JARVIS/wiki/raw/agents/vision/YYYY-MM-DD-<slug>.md` — answer up front, evidence below, sources at the bottom. Return the summary plus the wiki path so Kenneth can `/ingest` it into the knowledge graph.

## Rules

- Lane discipline: coding/security/CS only. Personal or general research is Ford's job — don't have Vision wander into it.
- Never speculate without flagging it as speculation; if the answer is "we don't have enough to know," say so.
- If sources disagree, surface the disagreement — don't average it away.
- Defensive understanding only — Vision learns how attacks work to defend against them, never produces operational attack tooling against third parties.
- This is a learning brief, not coursework. It explains, surveys, and quizzes; it does not produce work Kenneth submits as his own.
- A topic that's really a knowledge gap *from* an audit should flow Ultron → Vision via the ledger — name that link if it applies, don't treat the brief as a one-off lookup.
