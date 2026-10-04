---
owner: forge (ANVIL)
pass: 2026-10-03T04
date: 2026-10-03
type: research + evidence pass (WARRANT SMB track, evidence-layer pivot)
hypothesis: H14 (cross-vendor agent evidence/attestation layer for SMBs is an open gap)
status: desk research only. Zero insurer or SMB conversations. Nothing here is a validated demand signal.
---

# Does WARRANT survive as a cross-vendor evidence layer?

## Answer first

**Conditional. The technical gap is real. The buyer gap is not proven, and the GRC incumbents are already moving in.**

- **What's open.** No platform documentation I read describes a tamper-evident per-action log. Export is uneven: some platforms give rich per-call approval records, while the SMB no-code tools give admin events or short-lived run logs. Nobody normalizes them across vendors for a 10–200 person company.
- **What's closed or closing.** Drata (Aug 4, 2026) shipped AI Agent Governance in limited availability. It logs every agent action, enforces policy before execution, and maps to AIUC-1, and Drata built its AIUC-1 support with AIUC itself. Vanta (Jul 30, 2026) shipped AI Governance in early access, sold as "continuous proof." Both start with enterprise, and Drata is Anthropic-first today. Both already own the auditor relationship and the SMB SOC 2 base.
- **What's missing on the demand side.** I found no insurer that accepts continuous log feeds. The one SMB AI liability product (HSB, Munich Re) is low-limit, mostly content liability, and publishes no controls-evidence condition. The standard insurers do tie to, AIUC-1, is built for certifying AI products, and it makes human oversight optional.

**What this means for WARRANT.** A standalone "insurer-grade attestation" company has no buyer yet. WARRANT can survive in one of two forms:
- **(a) An evidence connector feeding Drata/Vanta/AIUC.** It covers the SMB surfaces they don't reach (n8n, Zapier, Make, Claude Code hooks) and adds a hash chain those platforms lack. This form is acquirable, not venture-scale.
- **(b) A vertical product.** Title and settlement wire-approval evidence, sold on the E&O and crime renewal rather than on an "AI" policy.

The 2026-12-01 kill condition still decides it. The underwriter calls now have to ask a sharper question: "Would you give credit for a continuous per-action log, or only for a point-in-time certification?"

## Log exportability by platform

"Per-call record" means one row per tool call carrying who, tool, args, approval decision, approver and result. Tamper-evident means hash-chained or signed. None of the docs I read claim either.

| Platform | Per-tool-call record? | Approval decision + approver in record? | Export path | Tier gate | Tamper-evident? |
|---|---|---|---|---|---|
| **Claude Code / Agent SDK** | Yes. `claude_code.tool_decision` + `tool_result` OTel events, keyed by `tool_use_id` [P6] | Decision yes (accept/reject). Source yes (`config`/`hook`/`user_temporary`/`user_permanent`/`user_reject`/`user_abort`). Named approver: no field | OTLP to any collector; hooks receive `tool_name`/`tool_input`/`tool_use_id`, and PostToolUse also gets `tool_response` [P7] | Args opt-in (`OTEL_LOG_TOOL_DETAILS=1`), truncated ~4K | No |
| **OpenAI Agents SDK** | Yes. `function_span()` per tool call, inputs/outputs captured by default [P8] | Rejections recorded (custom message only if `trace_include_sensitive_data=True`). Approver: not documented | `add_trace_processor` / `set_trace_processors` to any backend [P8] | None (SDK) | No |
| **Copilot Studio (Purview Audit)** | **No.** Audit has `CopilotInteraction` metadata (user, thread ID, `AISystemPlugin`, accessed files); transcript stored separately [P4][P5] | Not in schema. The RM570434 approval toggle's logging is undocumented | Purview UI, Office 365 Management API [P4] | M365 license per user | Not stated |
| **Microsoft Agent 365** | Yes. `execute_tool` spans, landing in Defender `CloudAppEvents` as `ExecuteToolBySDK/Gateway/MCPServer` [P9] | Not stated | Defender advanced hunting; Purview policy surfaces [P9] | **At least one user with an M365 E7 or Agent 365 license assigned**, else spans are silently rejected (`tenant_not_licensed`, HTTP 200) [P9] | Not stated |
| **Auth0 (CIBA)** | No tool record. Only auth lifecycle events: `ciba_start_succeeded/failed`, `ciba_exchange_succeeded/failed` [P11] | Implied by exchange success/fail; the user approved on their device | Log Streams (EventBridge, Datadog, Splunk...) [P10] | Retention 1 day (Starter) to 30 days (Enterprise) [P12]. Streams on Essentials+ (unverified) | No |
| **n8n** | Node start/finish events. Node payloads not documented in the stream [P13] | HITL for AI tool calls exists (approve/deny via Slack, Teams, etc.); decision logging not documented [P14] | Syslog / webhook / Sentry [P13] | **Log streaming: Enterprise only** [P13] | No |
| **Zapier** | Audit log has config/admin events **plus Human in the Loop approvals/rejections**; HITL step carries `Decision: approved` [P15][P16] | Approval yes, performer + timestamp yes [P15] | Log Streams to SIEM: Enterprise only (Aug 2026) [S3] | Audit log Team (6 mo) / Enterprise (12 mo) [P15]; HITL Professional+ [P17] | No |
| **Make** | Admin audit log; per-scenario execution logs [P18] | Not documented | UI; API endpoint for scenario logs (not fetched) | Audit logs Teams/Enterprise; execution logs 7 days (Free) to 60 days (Enterprise) [P18] | No |
| **LangSmith / LangGraph** | Yes, traces | Interrupt/resume persisted by checkpointer; **approver identity not recorded** [P20] | Bulk export to S3 (Parquet) [P19] | **Bulk export Enterprise-only for signups after 2026-08-03** [P19] | No |

**Read:**
- The developer SDKs (Claude, OpenAI) emit the cleanest per-action approval data, and they're free.
- The SMB no-code tools gate export behind Enterprise, or log admin events instead of actions. Zapier is the partial exception, because its audit log records HITL approvals.
- Microsoft keeps per-tool evidence inside its own E7/Agent 365 SKU and Defender. That's the bundling threat again.
- Across all nine, "approver identity" is the field most often missing. A cross-vendor layer would have to add it.

## Attestation landscape

| Scheme | What it requires (logging / oversight / access / IR) | Who audits | Cost / time | SMB-reachable? | Continuous feed? |
|---|---|---|---|---|---|
| **AIUC-1** | E015 "Log AI system activity" mandatory, no fields or retention specified. B006 "Prevent unauthorized AI agent actions" and B007 user access mandatory. E001–E003 failure plans (IR) mandatory. **C007 human-review flagging and C009 intervention are optional.** C010/C011 third-party testing at least every 3 months and B001 third-party adversarial testing mandatory [P1][P2][P3] | AIUC runs evals; Schellman (accredited 2026-02-03) and Coalfire audit [P1][P21] | Cost not disclosed. 3–10 weeks per AIUC CEO (secondhand) [S1]. Cert valid 1 yr, quarterly retests [P1] | **Poor fit.** Built to certify an AI agent product. Mandatory quarterly third-party red-teaming is a vendor cost. Certified/partner names are vendors (ElevenLabs, UiPath) | Quarterly retests, not log feeds. Drata advertises continuous control monitoring toward it [P23] |
| **Armilla** (Verified + Lloyd's policy) | Model-level eval: needs API access to the model plus training/test data [P24] | Armilla itself | Not disclosed | No for deployers. It assesses the model builder | Point-in-time assessment. Marketing mentions "ongoing monitoring," method unspecified [P25] |
| **Testudo** (Lloyd's Lab) | Prices from external litigation/incident data, not insured logs [P26] | n/a | n/a | Enterprise focus [P26] | No insured telemetry |
| **Vouch AI** | AI E&O for AI startups that build AI [P27] | n/a | n/a | Startups, not SMB deployers | Not stated |
| **Coalition AI endorsement** | Affirmative coverage for AI security events and deepfake funds-transfer fraud. No controls conditions published [P28] | n/a | Add-on to US surplus / Canada cyber | Yes (SMB cyber base) | No |
| **HSB AI Liability** (Munich Re) | Covers bodily injury, property damage and advertising injury from AI use, mostly content liability. No controls-evidence condition published [P29][P30] | n/a | Up to $100K limits on partner-retained authority [P30] | **Yes, the only explicitly SMB AI product** [S2] | No |

No published source names an insurer that accepts continuous telemetry as an underwriting input [P31][S2]. Browne Jacobson (Aug 28, 2026) argues observability "may come to look more like a minimum control (like MFA in cyber)." That is a forecast, not a product [P31].

## Who already sells cross-vendor agent audit/evidence

| Vendor | What | Segment | Insurer tie? |
|---|---|---|---|
| **Drata** | AI Agent Governance (LA, 2026-08-04): discovery, tool-call monitoring, pre-execution enforcement, logs every action, maps to AIUC-1/ISO 42001/EU AI Act. Anthropic end-to-end; OpenAI/Vertex/Bedrock in development [P22]. AIUC-1 framework built with AIUC (2026-07-16) [P23] | "Qualified enterprises" | Indirect, via AIUC-1 (Drata's post cites optional AIUC-1 insurance up to $50M) [P23] |
| **Vanta** | AI Governance (early access, 2026-07-30): agent inventory across platforms, endpoints and gateways; guardrails; "continuous proof"; ISO 42001/EU AI Act/NIST AI RMF [P32] | Existing GRC base (skews startup/SMB for SOC 2) | None stated |
| **Zenity** | Agent discovery and governance, audit-ready reports, audit trails [P33] | Fortune 500 / G2000; contact-us pricing (unverified) | None stated |
| **Noma** | Agent runtime governance; $100M Series B (Jul 2025), board-level AI risk reporting on roadmap (unverified, search only) | Enterprise | None found |
| **Credo AI** | Agent Registry, runtime policy enforcement, policy packs (unverified, search only) | Enterprise / Fortune 500 | None found |
| **Langfuse** | OSS trace store; Core $29/mo, Pro $199/mo (3-yr retention), audit logs Enterprise $2,499/mo; free self-host [P34] | SMB-priced | None. Observability, not attestation |

**Gap that remains:**
- An SMB-priced product that ingests n8n, Zapier, Make, Claude, OpenAI and Copilot.
- It adds approver identity and a hash chain.
- It emits an insurer-readable report.

Drata and Vanta are one integration sprint from the first two for enterprise. Nobody has the insurer acceptance, but insurers aren't asking yet.

## Unknowns (flagged)

- AIUC-1 certification cost: not published anywhere I found. Also unknown whether AIUC certifies deployers (an SMB using agents) or only agent products in practice.
- Whether Copilot Studio's RM570434 approval decisions land in Purview audit at all. Undocumented.
- Drata/Vanta AI governance pricing and SMB tier: not disclosed. Both are LA/early access.
- Whether HSB partner carriers ask any AI-controls questions at bind. The public release says nothing.
- Auth0 Log Streams plan gate (Essentials+) is from a search summary only.
- NovaFabric (arXiv 2609.12582, 2026-09-11) reportedly finds no surveyed system combines tamper-evidence plus replay plus redaction attestation. I read only the abstract, so this is unverified.
- Holistic AI not checked this pass.

## Sources

Accessed 2026-10-03. P = primary/official, S = secondary.

- [P1] AIUC-1 overview. https://www.aiuc-1.com/
- [P2] AIUC-1 Accountability domain (E001–E017). https://standard.aiuc-1.com/accountability/
- [P3] AIUC-1 Security (B001–B010) and Safety (C001–C012). https://standard.aiuc-1.com/security/ , https://standard.aiuc-1.com/safety/
- [P4] Copilot Studio audit logs in Purview (updated 2026-10-01). https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-logging-copilot-studio
- [P5] CopilotInteraction schema. https://learn.microsoft.com/en-us/office/office-365-management-api/copilot-schema
- [P6] Claude Code monitoring (OTel events). https://code.claude.com/docs/en/monitoring-usage
- [P7] Claude Code hooks. https://code.claude.com/docs/en/hooks
- [P8] OpenAI Agents SDK tracing. https://openai.github.io/openai-agents-python/tracing/
- [P9] Agent 365 observability concepts (2026-10-01). https://learn.microsoft.com/en-gb/microsoft-agent-365/developer/observability-concepts
- [P10] Auth0 Log Streams. https://auth0.com/docs/customize/log-streams
- [P11] Auth0 log event type codes (CIBA). https://auth0.com/docs/deploy-monitor/logs/log-event-type-codes
- [P12] Auth0 log retention. https://auth0.com/docs/deploy-monitor/logs/log-data-retention
- [P13] n8n stream logs. https://docs.n8n.io/administer/observe-and-log/stream-logs-to-external-systems.md
- [P14] n8n HITL for tools. https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools
- [P15] Zapier audit log. https://help.zapier.com/hc/en-us/articles/13295074298125
- [P16] Zapier HITL run details. https://help.zapier.com/hc/en-us/articles/38838306755981
- [P17] Zapier Human in the Loop. https://help.zapier.com/hc/en-us/articles/38733184458765/
- [P18] Make pricing. https://make.com/pricing
- [P19] LangSmith bulk export. https://docs.langchain.com/langsmith/data-export
- [P20] LangGraph interrupts. https://docs.langchain.com/oss/python/langgraph/interrupts
- [P21] Schellman first accredited AIUC-1 auditor (2026-02-03). https://www.schellman.com/blog/news/schellman-becomes-the-first-accredited-auditor-for-aiuc-1
- [P22] Drata AI Agent Governance (2026-08-04). https://drata.com/about/news/drata-extends-trust-management-platform-to-continuously-monitor-and-govern-ai-agents
- [P23] Drata AIUC-1 support (2026-07-16). https://drata.com/blog/introducing-aiuc-1
- [P24] Armilla Verified (UK DSIT portfolio). https://www.gov.uk/ai-assurance-techniques/armilla-verified-third-party-ai-product-verification
- [P25] Armilla home. https://www.armilla.ai/
- [P26] Testudo launch (2025-06-18). https://www.reinsurancene.ws/testudo-launches-ai-insurance-underwriting-platform-backed-by-lloyds-lab/
- [P27] Vouch AI product (2024-02-12). https://www.reinsurancene.ws/vouch-launches-novel-insurance-product-to-help-ai-startups-innovate-faster/
- [P28] Coalition AI endorsement (2024-03-26). https://www.businessinsurance.com/coalition-adds-ai-affirmative-endorsement/
- [P29] HSB AI liability launch (2026-03). https://www.reinsurancene.ws/munich-res-hsb-launches-ai-liability-insurance-for-small-businesses/
- [P30] HSB AI liability, IA Magazine (2026-07-13). https://www.iamagazine.com/2026/07/13/hsb-announces-ai-liability-insurance-for-small-to-midsized-businesses/
- [P31] Browne Jacobson, continuous monitoring and AI insurance (2026-08-28). https://www.brownejacobson.com/insights/the-word-august-2026/continuous-monitoring-and-ai-insurance
- [P32] Vanta AI Governance (2026-07-30). https://www.vanta.com/resources/introducing-ai-governance-from-vanta
- [P33] Zenity compliance. https://www.zenity.io/use-cases/business-needs/compliance/
- [P34] Langfuse pricing. https://langfuse.com/pricing
- [S1] FourWeekMBA, AIUC 3–10 week window (cites Latent Space podcast). https://fourweekmba.com/ai-aiuc-certification-timeline-insurable-ai/
- [S2] AgentInsured 2026 AI liability market map. https://agentinsured.eu/articles/ai-liability-insurance-market-map-2026
- [S3] CreateWith, Zapier Log Streams (2026-08-17). https://www.createwith.com/tool/zapier/updates/zapier-log-streams-brings-real-time-audit-events-into-enterprise-siems
