---
title: Auctus Systems & Ops
type: entity
created: 2026-05-18
last_updated: 2026-06-27
sources: [2026-05-18-waiting-for-motivation-rethink, 2026-05-19-mercedes-healthcare-front-office-wedge, 2026-05-19-bmw-healthcare-front-office-leads, 2026-05-19-aston-healthcare-front-office-linkedin, 2026-05-20-mercedes-real-estate, 2026-05-21-bmw-hudson-county-real-estate-call-ready, 2026-05-22-ultron-prop-signal-client-readiness, 2026-05-22-bmw-hudson-county-re-brokers-full, 2026-05-26-bmw-hudson-county-re-brokerages-200, 2026-05-26-bmw-nj-nymetro-landlord-ops-title-expansion, 2026-06-02-bmw-hudson-county-re-brokerages-netnew, 2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity, 2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i, 2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate, 2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe, 2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi, 2026-06-16-chatgpt-memory-export, 2026-06-19-llm-agent-safety-multi-turn-red-teaming-jailbreak-benchmarks, 2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac, 2026-06-26-sharelock-mcp-threshold-poisoning, 2026-06-27-a-deterministic-control-plane-for-llm-coding-agents, 2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti, 2026-06-27-the-spec-growth-engine-spec-anchored-code-coupled-drift-enfo]
tags: [auctus, venture, cashflow-business]
status: draft
---

# Auctus Systems & Ops

Kenneth's AI consulting business. Helps small, medium, and large businesses implement AI infrastructure into day-to-day operations.

Role in Kenneth's thesis: cashflow business that funds [[alt-ego]] and the parent holding company. Not the biggest bet, but the one that has to run smoothly first.

## Status

Draft. Two named sub-verticals as of 2026-05-20:
- **Healthcare front-office** ($800–1,200/mo) for independent physician practices (5–25 providers + FQHCs). See [[healthcare-front-office]].
- **Hudson County real estate** ($600–1,200/mo W1 [[hudson-county-landlord-ops-bundle]] + $2–4k/mo W2 [[broker-back-office-bundle]]). See [[hudson-county-real-estate]].

Sales-led / outbound + founder-led LinkedIn. See [[gtm]] for operating model. Marketing style sheet at [[auctus-marketing-rules]].

## The first wedge — healthcare (added 2026-05-20)

After the first coordinated dispatch pass on healthcare, three Auctus agents converged on a named wedge:

- **Product**: Waitlist Filler + Intake Pre-Fill bundle, $800–1,200/mo. Expansion path = Appeal Engine for the billing side. ([[2026-05-19-mercedes-healthcare-front-office-wedge]])
- **Segment**: independent physician practices (5–25 providers + FQHCs), NJ/NY/PA/TX/FL weighted. Buyer = Practice Administrator / COO / Office Manager (title family, not literal title). ([[healthcare-front-office]])
- **Outbound**: 15-lead list with named DMs ranked fit × signal × reachability; FQHC state-DOH PDFs as the highest-quality lead source. ([[2026-05-19-bmw-healthcare-front-office-leads]])
- **Content**: three LinkedIn posts, recommended lead = Angle 2 (Monday morning open). ([[2026-05-19-aston-healthcare-front-office-linkedin]])

**Strategic move:** lead with Angle 2 to the BMW list this week. Same-day touch on Henry J. Austin Health Center (live signal — see below).

## The second wedge — Hudson County real estate (added 2026-05-20)

Same Mercedes shape, different vertical. [[2026-05-20-mercedes-real-estate]] surfaces 18 ranked gaps and recommends **two parallel bundles**, not one:

- **W1 — [[hudson-county-landlord-ops-bundle]]**: $600–1,200/mo per portfolio. Gap 5 (JC/Hoboken Tyler-portal filer) + Gap 14 (rent-setter) + Gap 18 (NJ eviction drafter). Buyer = multifamily owner / property manager, 4–500 units. Moat = hyper-local (no national vendor competes on JC-specific rules).
- **W2 — [[broker-back-office-bundle]]**: $2–4k/mo per brokerage. Gap 2 (Deal Desk) + Gap 4 (NAR Compliance Co-Pilot). Buyer = broker-of-record at 10–30-agent independent brokerage. Higher ACV.

Three regulatory anchors make these bundles defensible: [[jc-rent-control]] (W1), [[nar-settlement]] (W2), [[fincen-rre-rule]] (title-shop expansion, on hold pending appeal).

**Wedge-by-vertical thesis confirmed.** The fact that a second sub-vertical fell out cleanly from the same Mercedes process is itself the load-bearing claim — Auctus's GTM is wedge-by-vertical, not horizontal AI-consulting. See [[gtm]] for the pattern.

## Product-shaped wedge candidate — PropSignal AI (added 2026-05-22)

[[propsignal-ai]] is the first **product-shaped** (vs bundle-shaped) wedge under Auctus — a pre-MLS lead-gen tool for RE operators, Supabase + Streamlit + Python, targeting the same Hudson-County small/mid operator the [[hudson-county-real-estate]] bundles target. Audited end-to-end 2026-05-22 by Ultron: ship-ready for ONE hand-held design partner only, **not** multi-tenant as-is.

**Gate to external customer link**: Phase 1 auth interim (S effort). Until then no link leaves Kenneth's hands.

**Gate to customer #2**: Phase 2 — real Supabase Auth (anon key + per-user JWT). 1–2 weeks app-side, zero schema changes.

**Strategic implication**: the RE wedge GTM timeline is now gated on a 2-week auth rebuild, not on signal quality or connector breadth. The Hudson dial list ([[2026-05-21-bmw-hudson-county-real-estate-call-ready]]) is operationally ahead of the product it would feed. Path forward: either lead with the services-bundle wedges ([[hudson-county-landlord-ops-bundle]] / [[broker-back-office-bundle]]) using PropSignal as a single-deployment hand-held side dish for the design partner, or pause outbound until Phase 2 ships. Full punch-list in [[2026-05-22-ultron-prop-signal-client-readiness]].

## Live signals (time-bounded — verify before acting)

- **Henry J. Austin Health Center (Trenton, NJ FQHC)** — open Call Center Patient Service Rep posting whose JD explicitly says "utilizes automated computer software to schedule appointments." Named DM: **Nora Brown** (Director of Patient Access). They're paying humans, today, to do exactly what Waitlist Filler automates. Source: [[2026-05-19-bmw-healthcare-front-office-leads]]. *Stale after ~2 weeks — verify still live before outreach.*

## Goal-setting check (per [[goal-setting]])

Pipeline against SMART (2026-05-18-waiting-for-motivation-rethink):

- **S**pecific: ❌ no target client profile beyond vertical list.
- **M**easurable: ❌ no MRR / client count / deal value targets recorded.
- **A**chievable / **R**ealistic / **T**ime-bound: not set.

"Cashflow business" is the meaning layer (the *why*) — funds Alt. Ego. That's solid. The SMART layer is empty. Per Topor, this is the "exercise more" failure mode. Fill in once verticals and pricing solidify via Mercedes/Aston outputs.

## Founding and origin (confirmed)

- **Founded Jan 2026** — resume line "Founder/Consultant, Jan 2026–Present." (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)
- **Historical origin wedge = local Hoboken / Jersey City professional-services + real estate.** The earliest framing was explicitly local-service-business (à la Seton Hall CYC) — AI growth + ops for Hoboken/JC across industries. This is the venture's *origin*, narrower than the current "small, medium, and large businesses" framing it has since broadened to. (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)
- **Pricing ~$5–6k initial fee + ~$2k/mo retainer.** (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)
- **Earliest named prospects:** Corcoran Group Hoboken (targeted for a strategy call, Jan 2026) + Vessel Mobile Detailing (first unofficial client, via Instagram). (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

## Agent research feeds

Auctus is the hub of one of the two wiki webs (see `wiki/CLAUDE.md` §7a). Three subagents feed this page; every brief they produce is ingested as a source page that links back here.

| Agent | Role | Latest ingested brief |
|---|---|---|
| `mercedes` | Research — verticals (real estate, IB, construction, energy, healthcare). Surfaces revenue gaps and product opportunities. | [[2026-05-20-mercedes-real-estate]] |
| `bmw` | Lead-gen — target lists, decision-makers, buying signals, enrichment. | [[2026-06-02-bmw-hudson-county-re-brokerages-netnew]] (7th Hudson run — 1 net-new; **saturation signal**: Hudson geo is mined out) + [[2026-05-26-bmw-hudson-county-re-brokerages-200]] (141 net-new Hudson firms, all 12 municipalities, RMLS-NJ roster unlock) + [[2026-05-26-bmw-nj-nymetro-landlord-ops-title-expansion]] (18 net-new Bergen/Essex/Newark/NYC + title/mortgage); prior: [[2026-05-22-bmw-hudson-county-re-brokers-full]], [[2026-05-21-bmw-hudson-county-real-estate-call-ready]], [[2026-05-19-bmw-healthcare-front-office-leads]] |
| `aston` | Marketing — LinkedIn and social content drafts grounded in behavior + persuasion psychology. | [[2026-05-19-aston-healthcare-front-office-linkedin]] |
| `ultron` | Security + client-readiness audit — Auctus-owned products and deliverables. | [[2026-05-22-ultron-prop-signal-client-readiness]] |

Healthcare-front-office briefs ingested 2026-05-20 as a coordinated set (concepts spun out: [[healthcare-front-office]], [[auctus-marketing-rules]]). Mercedes RE brief ingested 2026-05-20 (concepts spun out: [[hudson-county-real-estate]], [[hudson-county-landlord-ops-bundle]], [[broker-back-office-bundle]], [[jc-rent-control]], [[nar-settlement]], [[fincen-rre-rule]]). BMW Hudson RE call-ready list ingested 2026-05-21 — 166 rows phone-verified, every row dialable; superseded the 2026-05-20 BMW run (never ingested). BMW residential + commercial expansion ingested 2026-05-22 — 92 new leads at 96% named-DM rate (concepts spun out: [[commercial-deal-desk-variant]], [[named-ops-manager-tell]]; entity stubs: [[compass-realty]], [[kislak-company]], [[engel-volkers-hoboken-jc]], [[team-francesco]]).

**Strategy update from 2026-05-22 BMW run:** the "Compass = sell Gap 13 only" rule baked into [[broker-back-office-bundle]] is wrong — Compass publishes its full agent directory publicly, and Compass team leaders are direct W2 Gap 2/4 buyers. Auctus's W2 addressable universe in Hudson is materially larger than the prior framework implied. Worth a `/compass refresh`; worth a `/dispatch mercedes` to formalize Compass team leaders as a distinct ICP segment.

**Strategy update from 2026-05-26 BMW runs (two):** (1) The Hudson-core brokerage layer is now mapped — 141 net-new firms across all 12 municipalities, unlocked by the **RMLS-NJ `FindOffice` MLS-member roster** (canonical directory of record for the segment). 33 carry named DMs; 108 are entity-only, resolvable via the NJ DOBI broker-of-record registry (the highest-yield next-pass action). ([[2026-05-26-bmw-hudson-county-re-brokerages-200]]) (2) **The Landlord Ops wedge is a statewide product, not a JC product** — [[newark-rent-control]] (P.L. 2025 c.085) is structurally identical to [[jc-rent-control]], so the W1 bundle ports to Newark/Englewood/Montclair/East Orange and ~100 NJ rent-control towns with near-zero rework. Title/mortgage segments also have high named-DM density once you leave Hudson (Bergen/Essex family shops). ([[2026-05-26-bmw-nj-nymetro-landlord-ops-title-expansion]])

**Strategy update from 2026-06-02 BMW run (7th Hudson):** **Hudson County is mined out for brokerages.** A geo-strict net-new sweep returned ~14 candidates → 1 shipped (Harrison Realty, name-only/no-signal) — the dominant cut reason was duplication against 400+ already-shipped firms. The marginal yield of another geo-cold pass is ~1 lead. **Two actions fall out:** (1) **Pivot the prospecting axis off geography** — next pass is tech-stack cohort (the Liberty Board agent directory is machine-enumerable at `Agent.aspx?id=N`; sort by CRM/transaction stack and build the integration once) or out-of-county (Bergen/Essex). (2) **Consolidation is live** — [[prime-real-estate-group]] (~60 agents) was absorbed by Coldwell Banker Sept 2025; the independent mid-tier is contracting. This both shortens the runway to sell ops-automation to independents and sharpens the pitch ("automate before you're forced onto a franchise platform"). **Bet-relevant — worth a `/compass refresh` consideration.** ([[2026-06-02-bmw-hudson-county-re-brokerages-netnew]])

## Web research

- [[2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity]] — arXiv empirical study on GenAI in business decision-making. Two Auctus-relevant findings: (1) structured ambiguity resolution improves decision quality, strongest on constraint adherence; (2) sycophancy varies by model — some challenge flawed directives, others comply. Grounds two Auctus deliverables: ambiguity-resolution as a design step, and model selection for challenge-resistance. See [[llm-sycophancy]].
- [[2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i]] — arXiv benchmark on internal-channel privacy in multi-agent LLM systems. Core finding: inter-agent messages leak at 68.8% vs 27.2% for final outputs — output-only audits miss 41.7% of violations across all tested LLMs and domains. Directly applies to any Auctus multi-agent client deliverable touching PII-adjacent data (healthcare admin, RE tenant files, legal docs). Internal-channel privacy review belongs in the Auctus delivery checklist for multi-agent builds. See [[multi-agent-llm-privacy]].
- [[2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate]] — arXiv preprint on multi-agent debate architecture. Core finding: unguided initialization causes all agents to adopt identical reasoning paths, so "debate" collapses to majority voting over duplicated answers. Fix: seed agents on diverse solution paths before debate begins (Path Generation Agent), then critique reasoning steps not outputs (process-centric debate). Applies to any Auctus multi-agent reasoning pipeline — debate homogeneity is a design constraint, not just a research finding. See [[multi-agent-debate]].
- [[2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe]] — arXiv preprint on agentic AI evaluation methodology. BizBench domain matches Auctus multi-agent business deliverables. Core finding: two-layer evaluation (stable skills + claim-level assessment with evidence-dependency gating) outperforms holistic LLM-as-a-judge in stability and failure-mode detection. Evidence-dependency gating is the operational pattern: any business recommendation built on a refuted premise is invalidated before the deliverable ships. See [[agentic-evaluation]].
- [[2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi]] — arXiv preprint on runtime self-reconfiguration for LLM agents. Core finding: treating configuration updates as tools in the agent's action space gains 28.8 points over static-configuration baseline after CAT training. Applies to any Auctus multi-agent client build where a static pipeline degrades when domain shifts mid-run. See [[runtime-agent-adaptation]].
- [[2026-06-19-llm-agent-safety-multi-turn-red-teaming-jailbreak-benchmarks]] — arXiv preprint on NRT-Bench; multi-turn red-teaming of a five-role LLM operator team. Key finding for Auctus: the same guardrail stack or safety-advisor agent that lowers attack success for one frontier model can raise it for another — defense compositionality does not hold across models. Any Auctus multi-agent client build requires per-model defense validation, not just configuration copy-paste. See [[llm-multi-turn-adversarial-robustness]].
- [[2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac]] — arXiv preprint on privacy-preserving RAG via multi-agent semantic rewriting. Key finding for Auctus: RAG deployments in sensitive verticals (healthcare admin, RE tenant files, legal docs) expose PII via malicious prompts eliciting sensitive retrieval content; the three-agent sanitization pipeline addresses this as offline preprocessing with no latency cost. Any Auctus RAG-based client deliverable should include retrieval-time sanitization in the delivery checklist alongside the inter-agent channel audit (AgentLeak). See [[privacy-preserving-rag]] and [[multi-agent-llm-privacy]].
- [[2026-06-26-sharelock-mcp-threshold-poisoning]] — arXiv preprint on MCP tool poisoning via Shamir's threshold scheme. Key finding for Auctus: any multi-agent client deliverable that registers MCP tools is vulnerable to ShareLock-class attacks, where malicious instructions are distributed as secret shares across multiple tool descriptions — undetectable per tool, >90% attack success rate. Per-tool description inspection is not a sufficient defense. Add aggregate-tool-level description audit to the Auctus multi-agent delivery checklist. See [[mcp-tool-poisoning]].
- [[2026-06-27-a-deterministic-control-plane-for-llm-coding-agents]] — arXiv preprint on LLM coding agent config governance. Key finding for Auctus: agent configs propagate as an unmanaged supply chain (10.1% SHA-256 duplicate rate across independent orgs; <1% declare permission boundaries vs 33% of CI/CD workflows). Any Auctus multi-agent client deliverable ships agent config files at the same risk. Rel(AI)Build's permission-tier enforcement and audit-log pattern (SHA-256 content addressing, HMAC lockfiles, phase-gated traceability) belong in the Auctus delivery checklist alongside AgentLeak, ShareLock, and privacy-preserving RAG — completing a four-surface supply-chain + attack model. See [[agent-config-governance]].
- [[2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti]] — arXiv preprint on AI-based cryptographic misuse discovery. Key finding for Auctus: JWT, X.509, and SAML library misuse vulnerabilities propagate downstream via dependency graphs; Auctus client builds on Supabase/JWT stacks are downstream consumers. Future CVEs in the JWT/X.509/SAML ecosystem may surface faster and in bulk via Chai-class tooling. Adds a cryptographic-dependency surface to the Auctus delivery checklist, expanding the four-surface model (AgentLeak / channel leakage, privacy-preserving RAG / retrieval-time PII, ShareLock / tool poisoning, Rel(AI)Build / config supply chain) to five. See [[cryptographic-misuse]].
- [[2026-06-27-the-spec-growth-engine-spec-anchored-code-coupled-drift-enfo]] — arXiv preprint on spec-anchored, drift-enforced AI-assisted software development. Key finding for Auctus: any multi-agent client build that ships code alongside a specification accumulates silent spec-code drift as the engagement evolves — code diverges from spec without either party noticing until it is costly to resolve. Fix: a drift gate (spec-code divergence = blocking merge condition) instrumentable as a CI check at near-zero cost. Extends the Auctus delivery checklist from five surfaces to six (AgentLeak / channel leakage; privacy-preserving RAG / retrieval-time PII; ShareLock / tool poisoning; Rel(AI)Build / config supply chain; Chai / cryptographic misuse; **Spec Growth Engine / spec-code coupling**). See [[spec-code-drift]] and [[agent-config-governance]].

## Sources (non-agent)

- [[2026-06-16-chatgpt-memory-export]] — Kenneth's ChatGPT memory dump. Source of the `## Founding and origin (confirmed)` section above (founding date, origin wedge, pricing, first prospects), all confirmed by Kenneth 2026-06-16. The local-service origin framing is the venture's historical starting point — narrower than the current top line because Auctus has since broadened, not a contradiction.

## Related

- [[kenneth]]
- [[jarvis]] — the operating system that hosts agent workflow + wiki
- [[alt-ego]] — sister venture, bigger bet (separate wiki web)
- [[gtm]] — concept hub
- [[goal-setting]] — SMART check above
- [[healthcare-front-office]] — first named sub-vertical
- [[hudson-county-real-estate]] — second named sub-vertical
- [[propsignal-ai]] — first product-shaped wedge candidate, in design-partner stage
- [[auctus-marketing-rules]] — content style sheet
