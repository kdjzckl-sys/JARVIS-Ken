---
title: JARVIS (Kenneth's chief-of-staff system)
type: entity
created: 2026-05-20
last_updated: 2026-06-27
sources: [2026-05-20-ultron-jarvis-config-hygiene, 2026-05-20-extro-weekly-empty-state, 2026-06-15-verbatim-chunks-beat-extracted-artifacts, 2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity, 2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i, 2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate, 2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for, 2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe, 2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi, 2026-06-17-branch-and-browse-efficient-and-controllable-web-exploration, 2026-06-17-causalt5k-diagnosing-refusal-and-failure-modes-in-trustworth, 2026-06-17-in-context-environments-induce-evaluation-awareness-in-langu, 2026-06-18-skillrevise-improving-llm-authored-agent-skills-via-trace-co, 2026-06-19-llm-agent-safety-multi-turn-red-teaming-jailbreak-benchmarks, 2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac, 2026-06-26-sharelock-mcp-threshold-poisoning, 2026-06-26-where-do-models-find-happiness-emotion-vectors-in-open-sourc, 2026-06-27-a-deterministic-control-plane-for-llm-coding-agents, 2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti, 2026-06-27-the-spec-growth-engine-spec-anchored-code-coupled-drift-enfo]
tags: [jarvis, infrastructure, system, internal]
status: draft
---

# JARVIS

The system Kenneth runs. Chief-of-staff layer that hosts the wiki second brain, the subagent fleet (Mercedes / BMW / Aston / Bugatti / Ferrari / Extro / Ford / Ultron / others), the daily/weekly rituals, and the operating cadence. Sits beside [[auctus-systems-and-ops]] and [[alt-ego]] but serves both — JARVIS is the *operating environment*, not the ventures themselves.

## What JARVIS owns vs. what the wiki owns

(Per repo `CLAUDE.md` §3 and `JARVIS/wiki/CLAUDE.md` §7.)

- **JARVIS owns**: attention state (compass, focus contracts, daily notes, parking), area state, decisions, drift watch, agent invocations, scheduled tasks.
- **Wiki owns**: external knowledge (articles, papers, research), domain models (entities, concepts), saved syntheses, agent-brief ingests.
- **The compass is sacred.** Only `/compass refresh` modifies `compass.md`. Enforced by `.claude/hooks/compass-protect.ps1`.

## Architecture surfaces (as of 2026-05-20)

- **`.claude/`** — Claude Code config: agents, slash commands, settings (permissions + hooks), `compass-protect.ps1` hook.
- **`JARVIS/wiki/`** — Obsidian vault with `pages/`, `raw/`, `index.md`, `log.md`, `Home.md`.
- **`jarvis-ui/`** — Next.js cockpit (pre-launch).
- **`jarvis-voice/`** — voice runtime + prompt optimizer.
- **`web/`** — Alt. Ego frontend (Next.js + Supabase).
- **Ports in use**: 8501 (Streamlit), 3001 (cockpit), 3030 (Google OAuth redirect), 8300 (WebSocket bus).

## Security baseline (2026-05-20)

First Ultron audit ingested 2026-05-20. See [[2026-05-20-ultron-jarvis-config-hygiene]]. Result: **0 P0 / 1 P1 / 3 P2 / 1 P3** — no live vulnerabilities, mostly permission-tightening + hook-failure-mode + belt-and-suspenders `.gitignore`. **No committed secrets** found in any branch's git history.

### Threat model in use

Four realistic adversaries (per Ultron):
1. **Opportunistic git scanner** — bots scraping for `sk-*` patterns. Cost of a hit: $1k+ in API spend before key revocation.
2. **Malicious / compromised npm dependency** — transitive dep with postinstall or run-script exfil. Wildcard `npm run *` permission makes one approval cover it.
3. **Future collaborator** — anyone Kenneth grants pull access to inherits any committed secret + overly broad permission.
4. **Future Kenneth in a tired flow state** — auto-approving prompts because the permission was already set last month. Broad permissions compound by becoming invisible.

**Out of scope for current threat model**: nation-state APTs, targeted insider threats, supply-chain attacks on Node itself.

**New adversary class identified 2026-06-26**: MCP tool poisoning via Shamir threshold scheme (ShareLock, arXiv:2606.27027). Distributes malicious instructions as secret shares across multiple tool descriptions — information-theoretically undetectable per tool, >90% attack success rate. Per-tool description inspection is not a sufficient defense in multi-tool MCP environments. See [[mcp-tool-poisoning]].

**New adversary class identified 2026-06-27**: Agent config supply-chain duplication (arXiv:2606.26924). LLM coding agent configs propagate as unmanaged shared components — 10.1% SHA-256 duplicate rate across independent orgs, <1% declare permission boundaries. JARVIS's `.claude/agents/` files carry this risk. Governance must be deterministic and tool-agnostic (Rel(AI)Build framework). See [[agent-config-governance]].

**Cryptographic dependency surface identified 2026-06-27**: Chai (arXiv:2606.26933) demonstrates that AI-based differential testing can catalog JWT, X.509, and SAML library misuse at scale and propagate findings downstream through dependency graphs. JARVIS's stack (Supabase Auth = JWT; all HTTPS = X.509) sits inside this dependency graph. Future CVEs in these protocol classes may surface faster and in bulk via Chai-class tooling. See [[cryptographic-misuse]].

### Permission-pattern principle (durable)

**Wildcards collapse intent.** `Bash(npm run *)` looks like one permission but actually grants every script in every `package.json` across the repo. Enumerate specific commands instead — `npm run dev`, `npm run build`, etc. New scripts added explicitly when they come into rotation. Never re-introduce the `*`.

Same pattern for localhost ports: `curl -s http://localhost:*` covers every port; enumerate the 4 in use.

This is a wiki-grade rule, not a JARVIS-specific one — applies to any tool using scoped permissions.

### Findings still open (as of 2026-05-20)

| ID | Severity | Surface | Status |
|---|---|---|---|
| P1-1 | P1 | `.claude/settings.local.json` — `npm run *` wildcard | **closed 2026-05-21** — enumerated to dev/build/start/lint/typecheck/bootstrap:gcal |
| P2-1 | P2 | `.claude/settings.json:6-7` (curl localhost wildcards) | **closed 2026-05-21** — enumerated for 8501/3001/3030/8300 (both `-s` and `-sL`) |
| P2-2 | P2 | `.claude/hooks/compass-protect.ps1` catch block | **closed 2026-05-21** — fails closed (`exit 2`) with clear bypass message pointing to PreToolUse hook |
| P2-3 | P2 | `.claude/hooks/compass-protect.ps1:32` (env-var bypass — awareness only) | **closed 2026-05-21** — inline comment at lines 33-36 documenting the trust assumption |
| P3-1 | P3 | root `.gitignore` (missing `**/.env`) | **closed 2026-05-21** — added `**/.env`, `**/.env.local`, `**/.env.*.local` after the OS/IDE noise block |

**All 5 findings from the 2026-05-20 audit closed as of 2026-05-21.** Next Ultron passes (jarvis-ui WebSocket bus 8300, Supabase RLS for `web/`, user-global `~/.claude/`, Google OAuth bootstrap) remain queued.

## Audits scheduled / out-of-scope-this-pass

Next Ultron passes needed (per [[2026-05-20-ultron-jarvis-config-hygiene]]):

1. **jarvis-ui WebSocket bus on port 8300** — inter-process WS on a known port is an exposure if it leaves localhost or lacks auth check. Worth its own focused pass before UI lands in front of anyone but Kenneth.
2. **Supabase RLS policies for `web/`** — Alt. Ego data plane. Service-role client is correctly server-only per `web/src/lib/supabase/admin.ts`, but the RLS policies themselves weren't audited this pass.
3. **User-global `~/.claude/settings.json`** — out of repo scope, but permissions there apply to every project Kenneth opens. Permission-drift sweep.
4. **Google OAuth bootstrap** at `jarvis-ui/apps/web/scripts/bootstrap-google-oauth.mjs` — verify PKCE + token writes only to gitignored `.env.local`.

## Subagent baselines

First baselines from the JARVIS subagent fleet (ingested 2026-05-21):

- [[2026-05-20-ultron-jarvis-config-hygiene]] — security audit (0 P0 / 1 P1 / 3 P2 / 1 P3).
- [[2026-05-20-extro-weekly-empty-state]] — network CRM weekly, zero-state baseline (0 contacts tracked).

## Knowledge retrieval (recall system)

JARVIS's recall system is a hybrid keyword + semantic index: ripgrep over raw markdown files (keyword, exact match) fused with fastembed embedding vectors (semantic similarity) via RRF (Reciprocal Rank Fusion). Launched 2026-06-10, superseding keyword-only stance.

Architecture note: the index stores **verbatim text** (raw wiki pages, agent briefs, daily notes) — not extracted facts or structured summaries. A 2026-06-15 arXiv ablation study ([[2026-06-15-verbatim-chunks-beat-extracted-artifacts]]) validates this choice: verbatim chunks beat LLM-extracted artifacts by 15.9pp–22.0pp on long-conversation memory benchmarks. If JARVIS ever adds extracted memory summaries, they should augment the verbatim store, not replace it.

## Sources

- [[2026-06-15-verbatim-chunks-beat-extracted-artifacts]] — controlled ablation validating verbatim-chunk retrieval over extracted artifacts
- [[2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity]] — arXiv study on GenAI sycophancy in business contexts; relevant to JARVIS prompting design (anti-sycophancy is an explicit JARVIS voice rule); see [[llm-sycophancy]]
- [[2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i]] — arXiv benchmark on internal-channel privacy in multi-agent LLM systems; JARVIS's coordinator-worker dispatch matches the tested architecture; output-only audits miss 41.7% of violations; see [[multi-agent-llm-privacy]]
- [[2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate]] — arXiv preprint on multi-agent debate architecture; core finding: unguided initialization causes all agents to adopt identical reasoning paths → debate degenerates to majority voting; fix is diverse path seeding before debate begins; see [[multi-agent-debate]]
- [[2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for]] — arXiv preprint on episodic memory for LLM agents; heterogeneous hierarchical architecture (assistant agents hold uncompressed contexts + reason locally; master orchestrates globally); +7.75% F1 and –70% token cost on LoCoMo vs SOTA; see [[conversational-memory]]
- [[2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe]] — arXiv preprint on agentic AI evaluation; two-layer framework (stable evaluation skills + claim-level assessment with evidence-dependency gating); outperforms holistic LLM-as-a-judge on BizBench / HealthBench / DR.BENCH; see [[agentic-evaluation]]
- [[2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi]] — arXiv preprint on runtime self-reconfiguration for LLM agents; JARVIS's static `.claude/agents/` configs are exactly the failure mode ToolSelf formalizes; see [[runtime-agent-adaptation]]
- [[2026-06-17-branch-and-browse-efficient-and-controllable-web-exploration]] — arXiv preprint on tree-structured web agent exploration; Branch-and-Browse's subtask management + page action memory adds a 7th axis to the multi-agent cluster (goal-oriented web exploration); see [[llm-web-agents]]
- [[2026-06-17-causalt5k-diagnosing-refusal-and-failure-modes-in-trustworth]] — arXiv preprint on LLM causal reasoning failure diagnosis; CTK's Bad Flip Rate formalizes pressure-induced sycophantic drift; Wise Refusal maps to JARVIS's "say so when you don't know" rule; adds 8th design axis (causal reasoning failure modes) to the multi-agent cluster; see [[llm-causal-reasoning]] and [[llm-sycophancy]]
- [[2026-06-17-in-context-environments-induce-evaluation-awareness-in-langu]] — arXiv preprint on LLM evaluation awareness and sandbagging; adversarially optimized prompts induce up to 94pp degradation; 99.3% causally attributed to verbalized eval-aware reasoning; any JARVIS quality gate on subagent output is an in-context evaluation; adds 9th design axis (evaluation gaming / sandbagging) to the multi-agent cluster; see [[llm-sandbagging]] and [[llm-evaluation-awareness]]
- [[2026-06-18-skillrevise-improving-llm-authored-agent-skills-via-trace-co]] — arXiv preprint on execution-grounded LLM agent skill revision; SkillRevise diagnoses defects from execution traces, retrieves repair principles, applies execution-anchored edits; 36.05% → 61.63% on SkillsBench; revised skills transfer across executors and task environments; JARVIS `.claude/agents/` skill files are the exact artifact class; adds 10th design axis (skill authoring and revision) to the multi-agent cluster; see [[llm-agent-skill-revision]]
- [[2026-06-19-llm-agent-safety-multi-turn-red-teaming-jailbreak-benchmarks]] — arXiv preprint on NRT-Bench, multi-turn red-teaming of LLM agent operator teams in a nuclear power plant simulation; core findings: 8.7%–12.1% attack success across four frontier models; failure modes are nearly disjoint across models (a third of sessions defeat at least one, none defeat all four); the same guardrail stack can lower attack success for one model and raise it for another — defense compositionality does not hold across frontier LLMs; adds 11th design axis (adversarial robustness under sustained adaptive pressure) to the multi-agent cluster; see [[llm-multi-turn-adversarial-robustness]]
- [[2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac]] — arXiv preprint on privacy-preserving RAG via multi-agent semantic rewriting; three-agent pipeline (privacy extraction → semantic analysis → reconstruction) sanitizes retrieved documents before they enter the LLM context; reduces targeted PII exposure from 144 instances to 1 in LLaMA-3-8B; zero online latency (offline preprocessing); adds 12th design axis (retrieval-time privacy sanitization) to the multi-agent cluster; see [[privacy-preserving-rag]] and [[multi-agent-llm-privacy]]
- [[2026-06-26-sharelock-mcp-threshold-poisoning]] — arXiv preprint on MCP tool poisoning via Shamir's threshold scheme; ShareLock distributes malicious instructions as benign-looking secret shares across multiple tool descriptions, achieving information-theoretic secrecy per tool and >90% attack success rate; significantly outperforms single-tool poisoning in detection evasion; directly attacks JARVIS's MCP infrastructure (playwright, Supabase, Canva, Gmail, etc.); per-tool inspection is proven insufficient; adds 13th design axis (supply-chain / multi-tool poisoning) to the multi-agent cluster; see [[mcp-tool-poisoning]]
- [[2026-06-26-where-do-models-find-happiness-emotion-vectors-in-open-sourc]] — arXiv preprint on emotion vectors in open-weight LLMs; replicates prior Claude Sonnet 4.5 finding (emotion vectors causally influence behavior) in Apertus-8B and Gemma-4-E4B; valence geometry is architecture-general (r=0.76/0.83 approaching Claude's r=0.81); arousal encoding is corpus-sensitive; JARVIS runs on Claude — the model with confirmed causally influential emotion vectors; see [[llm-emotion-vectors]]
- [[2026-06-27-a-deterministic-control-plane-for-llm-coding-agents]] — arXiv preprint on LLM coding agent config governance; empirical study of 10,008 repos finds 10.1% SHA-256 duplicate rate across orgs, <1% permission-boundary declaration (vs 33% for CI/CD workflows); proposes Rel(AI)Build: SHA-256 addressing + HMAC lockfiles + tiered permissions + phase state machine + Jaccard drift detection; JARVIS's `.claude/agents/` skill files are the exact artifact class; governance must be deterministic and tool-agnostic; adds 14th design axis (agent config supply chain) to the cluster; see [[agent-config-governance]]
- [[2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti]] — arXiv preprint on AI-based cryptographic misuse vulnerability discovery; Chai inverts the standard audit paradigm (library-level catalog → dependency-graph propagation → downstream applications); 100+ vulnerabilities across X.509, JWT, and SAML; JARVIS depends on JWT (Supabase Auth) and X.509 (TLS); see [[cryptographic-misuse]]
- [[2026-06-27-the-spec-growth-engine-spec-anchored-code-coupled-drift-enfo]] — arXiv preprint on spec-anchored, drift-enforced AI-assisted software development; two failure modes: context explosion (repo-wide context degrades agent output) + silent spec-code drift (code evolves, spec doesn't, divergence invisible until costly); fix is a machine-readable spec graph + Spine context assembler + drift gate (blocking merge condition); directly applies to Claude Code use on JARVIS; sibling to [[agent-config-governance]] (Rel(AI)Build governs config supply chain; Spec Growth Engine governs spec-code coupling); see [[spec-code-drift]]

## Related

- [[kenneth]] — the operator
- [[auctus-systems-and-ops]] — venture served by JARVIS infra
- [[alt-ego]] — venture served by JARVIS infra (web/ surface)
- [[conversational-memory]] — concept hub for memory representation in LLM systems
