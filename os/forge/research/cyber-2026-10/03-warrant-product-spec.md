---
owner: forge (ANVIL)
date: 2026-10-02
type: product spec v0 (pre-validation)
depends_on: 00-brief.md (thesis, bear case, kill condition 2026-12-01)
status: hypothesis. Zero customer or underwriter conversations. Pricing is a guess.
---

# WARRANT: what we'd actually build (v0)

## One line
WARRANT is a control point that sits between a business's AI agents and the tools they act through. Every action is checked against the owner's rules before it runs: allowed, held for a one-tap human approval, or denied. Every decision is written to a log that can't be quietly edited. That log becomes the evidence an insurer can price.

## The design principle that makes it AI-native (and defensible against prompt injection)
**An LLM writes the policy. It never enforces it.** Owners describe rules in plain English and the model compiles them into deterministic rules. Enforcement is plain code at the tool-call boundary, with no model in the decision path, so an injected agent can't talk its way past it. This is the same pattern JARVIS already runs: draft-only is enforced at the send verb, not in the prompt.

## What it is not
Not a detector, not an AI SOC (123 vendors), not an LLM firewall or prompt scanner (bundled free by the platforms), not an identity provider (it integrates with Entra and Okta). It doesn't try to tell whether a prompt is malicious. It decides whether an *action* is permitted, and proves what happened.

## v1 components
1. **Gateway (policy enforcement point).** Tool calls route through WARRANT:
   - **MCP proxy first**, because agents increasingly reach tools over MCP. It builds on the 2026-07-28 MCP Enterprise-Managed Authorization spec instead of competing with it.
   - **SDK wrappers** for the Claude Agent SDK, the OpenAI Agents SDK and LangGraph.
   - **A webhook gateway for n8n, Zapier and Make.** This is how SMBs actually run "agents" today.
2. **Per-action credentials.** The agent never holds a standing API key or bank credential. WARRANT issues a short-lived, single-use token scoped to the one approved call. This is the "intent-bound authorization" white space (item 4), and it's what makes a stolen agent key worthless.
3. **Policy engine.** Rules sound like the owner talking:
   - "Payments over $1,000 or to a new payee need my approval."
   - "No export of more than 500 customer records."
   - "Outbound email only to existing clients."

   It ships vertical policy packs (title & settlement, accounting/bookkeeping, RE brokerage) so day-one setup takes minutes.
4. **Out-of-band approval.** A held action goes to the owner's phone (push or SMS) with the plain-English action, the amount and the recipient, approved with one tap. This doubles as the deepfake and wire-fraud control (white space item 8): the approval happens on a channel the attacker on the call doesn't control.
5. **Evidence ledger.** Append-only and hash-chained: request, policy matched, decision, approver, result. It's periodically anchored externally so even the operator can't rewrite history (the same chain the concept video demos).
6. **Attestation report.** A monthly "AI controls report" written for underwriters:
   - which agents exist and which tools they can reach
   - the share of actions covered by a policy
   - held and denied counts
   - any incidents

   Controls map to NIST AI RMF, ISO 42001 and AIUC-1, so it slots into an insurance renewal questionnaire.

## Later (only if the insurer thesis validates)
7. **Risk score.** Built from the cross-customer action and loss dataset: which actions, under which controls, preceded incidents.
8. **Insurer integration.** A premium credit for WARRANT-attested agents, then possibly an MGA that carries the risk directly (the Coalition playbook).

## Customer, buyer, channel
- **Wedge customer:** 10–200 employees, in a money-moving or regulated vertical, running at least one agent with write access to money, email or customer data. First vertical candidates are NJ title & settlement (Keel research) and RE brokerage, which is 61% of the Auctus pipeline.
- **Buyer:** the owner or ops lead. The trigger is an insurance renewal questionnaire asking about AI, or a consultant installing an agent.
- **Channel:** AI consultants and MSPs bundle WARRANT on every agent deployment. Auctus is channel #1. Enterprise agent-security vendors (Zenity, Noma) sell top-down to CISOs and won't come down-market.
- **Pricing (pure hypothesis):** per agent per month, roughly $99–$299, with consultant margin built in. To be tested in the validation calls, not assumed.

## Stack (Kenneth's existing one)
TypeScript/Node gateway and MCP proxy; Next.js console; Postgres on Neon for policies and the ledger, with the hash chain in Postgres plus a periodic external anchor; push/SMS through a provider TBD. Every auth, credential-broker, ledger and approval surface goes through **Ultron's audit as the gate**; Stark never self-certifies.

## Build path
| Phase | When | What | Exit test |
|---|---|---|---|
| 0. Validate | now → 2026-12-01 | 10 underwriter/broker calls + 10 SMB calls, using the concept video. **No product code.** | Kill condition in 00-brief |
| 1. MVP | ~6–8 weeks after Phase 0 passes | MCP proxy + policy rules + SMS approval + hash-chained ledger + PDF evidence report, one vertical | 3 design partners through Auctus running real agents through it |
| 2. Insurer pilot | following quarter | SDK + n8n/Zapier coverage; one wholesale broker or MGA reviews real attestation reports | A written premium-credit offer, or a clear no |
| 3. Data | after that | risk score, insurer integrations, MGA decision | goes to /board |

## Where the moat is (honest)
Not in the code. The MCP authorization spec and platform bundling will commoditize basic per-action authorization within 12–24 months. The moat, if there is one, is three things together:
- **distribution** through consultants into SMBs the platforms don't serve directly
- **the cross-customer action and loss dataset**
- **insurer relationships** that turn the attestation into a premium credit

If Phase 2 doesn't produce an insurer offer, WARRANT is a decent SMB governance feature for Auctus, not a venture-scale company. That's an acceptable floor.
