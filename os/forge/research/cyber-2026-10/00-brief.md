---
owner: forge (ANVIL)
date: 2026-10-02
type: incubation brief (forge incubates homeless products; this is NOT a sixth OS)
inputs: 01-market-structure.md, 02-ai-offense-defense-whitespace.md (Vision x2)
status: thesis, unvalidated. Zero customer conversations. Nothing built.
---

# Cybersecurity + AI: is there a huge, unique startup? (ANVIL, 2026-10-02)

## What this could not resolve (read first)
1. **Will an insurer actually price off agent evidence?** The whole "huge" path below hangs on it. Zero underwriter conversations so far.
2. **Do SMBs deploy agents with *write* access at volume yet?** If agents at SMBs are still read-only chatbots, there's nothing to insure or authorize. Auctus is the only first-hand sample, and it's small.
3. Gartner's securing-AI split ($15.6B → $37.6B) is second-hand from a paywalled report. The Glasswing 8.4% patch rate is a live dashboard number and needs re-checking before any external use.

## The market in five lines
- Spend is ~$240–249B in 2026 and grows ~12%/yr, while CISO budgets grow 4–5%. The gap goes to **platform bundles** (Palo Alto, CrowdStrike, Google/Wiz, Microsoft). Exits are rich: Wiz ~32x, CyberArk ~20x, Armis ~23x.
- **The first wave of AI-security startups is already over.** LLM firewalls, guardrails and AI red-teaming were bought in 2025 for $40M–$650M each and now ship bundled.
- **Frontier labs entered the market directly** (Claude Code Security, Mythos/Glasswing, GPT-5.4-Cyber). AI code scanning and vulnerability discovery are being commoditized. Cyber stocks fell 4–9% the day Anthropic launched.
- **Crowded (you'd be the 50th to 120th entrant):** AI SOC (123 vendors), LLM firewall, AI SAST, AI pentesting, CSPM/AI-SPM, NHI identity, GRC automation.
- **Offense now moves in seconds** (22s hand-off, −7-day time-to-exploit). Defense finds bugs fine, but only 8.4% of AI-found OSS bugs are patched. **The bottleneck moved from detection to fixing, proving and authorizing.**

## Verdict
**Yes, there is white space, but not where most people building AI security startups are looking.** Another detector is a dead end; the labs and the platforms own it. The structural openings are the things AI broke that nobody sells a fix for:
- the fix (remediation)
- the proof (verification and audit)
- the permission (per-action agent authorization)
- the liability (insurance just excluded AI)

## The pick: "the insurability layer for AI agents" (working name: WARRANT)
**One line:** a control plane that authorizes each action an AI agent takes, records it in a tamper-evident log, and turns that record into the evidence insurers need to cover AI. It starts with SMBs, which the enterprise vendors ignore.

**Why now (all from this run):**
- ISO's CG 40 47/40 48 exclusions (effective 2026-01-01) end "silent" AI coverage. Affirmative coverage needs loss data and controls evidence that doesn't exist yet.
- No audit standard for agents exists (white-space item 10). Hugging Face had to reconstruct 17,600 agent actions by hand.
- IBM: 97% of orgs with an AI-model incident had no AI access controls, and 63% have no AI policy.
- Standards are only now landing (MCP Enterprise-Managed Authorization 2026-07-28, NCCoE agent-identity paper). Whoever builds the deployable layer on top of them is early, not late.

**Why it's unique:** Zenity, Noma and Lasso sell agent security top-down to enterprise CISOs. Keycard, Aembit and Astrix sell identity. AIUC and Armilla sell standards and insurance. **Nobody combines all three for the SMB, the company that deploys agents through a consultant or MSP and has no CISO.** That buyer is roughly half of security spend (Analysys Mason; dated, so treat it as directional), and it's the one insurers will exclude first.

**How it gets very huge (the moat is data, not code):**
1. **Wedge:** sold through consultants and MSPs, Auctus first, as the governance line item on every agent deployment.
2. **Every deployment adds to a shared loss and behavior dataset**: which agent actions, under which controls, led to incidents.
3. **That dataset becomes the underwriting standard.** Insurers offer a premium credit for "WARRANT-attested" agents. That makes it a requirement, the way UL listing or a SOC 2 report did, and a requirement sells itself.
4. **Endgame:** carry the risk directly (MGA model). This is the Coalition playbook for cyber insurance: scanning plus underwriting. It's the one path here to a multi-billion outcome that doesn't need to out-engineer CrowdStrike.

**Illustrative only, not a forecast:** 100k SMBs × $3k/yr = $300M ARR before any insurance revenue.

## Bear case (berkshire would say this; I agree with most of it)
- **Platforms bundle it.** Microsoft (Entra Agent ID, Purview) or CrowdStrike (SGNL) ship "good enough" agent governance for free inside E5 or Falcon. SMBs on M365 never buy a separate tool. *This is the most likely way it dies.*
- **Insurers build it themselves**, or use AIUC-1 as the standard, which turns WARRANT into a commodity attestation tool.
- **Chicken and egg.** No data means no insurer discount, and no discount means no SMB pull. The consultant channel has to carry adoption alone for 12–24 months.
- **A security product sells on trust.** A freshman founder with no breach-response history selling "insurability" faces a real credibility gap. That's fixable with a security co-founder, and not fixable without one.
- **Focus cost.** Alt. Ego is the biggest bet and Auctus is the cashflow business. A third company before either is running cuts all three.

**Kill condition:** by the check date, fewer than 3 of 10 cyber insurance underwriters or brokers say they'd price a premium credit off per-action agent logs, OR fewer than 3 of 10 Auctus-type SMBs run an agent with write access to money, email or customer data.
**Kill check:** 2026-12-01

## Runner-up ideas (worth knowing, not picked)
- **The fix layer** (items 1–2): validated, backported patches for AI-found bugs, plus CRA 24h reporting ops. Bigger near-term budget, but capital-heavy, and the labs (CodeMender, Codex Security) are already moving from finding to fixing. You'd be racing Google and OpenAI.
- **Agent-config integrity for dev endpoints** (item 6): nearly empty, and Shai-Hulud is already writing hooks into `.claude/settings.json`. It's a good feature and a weak company, likely acquired by Socket or Snyk or bundled into EDR. It's worth building for JARVIS itself (below).
- **Wire-moment verification for NJ title & settlement** (item 8): a deepfake/BEC control built into the closing workflow. Not huge alone, but it fits the Auctus/Keel vertical. It could be WARRANT's first concrete use case.

## Why Kenneth has a non-trivial edge here
JARVIS already runs most of WARRANT's core on itself: per-agent tool allowlists, draft-only send verbs, an approval queue, append-only ledgers, Ultron's MCP pin-and-audit gate, the revolver's egress guard. Auctus is a live distribution channel into SMBs deploying agents. That's a real prototype and a real channel. The missing parts are security credibility and insurer access.

## Cheapest next moves (in order; nothing ships, nothing sends)
1. **Validation, 0 build:** 10 underwriter/broker conversations plus 10 SMB conversations against the kill condition. Wholesale brokers and MGAs, not carriers' front desks. That outreach belongs to **TORQUE** (Auctus SMBs) and extro (brokers). I can route it on your word.
2. **Dogfood, forge-owned:** stark builds a Class C integrity alarm on `.claude/settings.json`, `.claude/agents/*` and `.mcp.json` that runs before the auto-commit Stop hook. It defends against the exact Shai-Hulud persistence path, and it's WARRANT's seed. ultron gates it.
3. **Optional:** Vision concept brief on MCP Enterprise-Managed Authorization (ID-JAG), the protocol WARRANT would sit on.

If validation passes on 2026-12-01, this goes to `/board`: a new company is a consequential, hard-to-reverse call. Until then it's an incubation thesis in forge, nothing more.

## Learning layer notes
- 2026-10-03 (pass T00): H1 NO EVIDENCE -> LEANING YES (+1.30). Armilla's Lloyd's-backed policy ships with certification and risk reporting, AIUC got Beazley capacity, and ElevenLabs holds an AIUC-1-backed policy. Insurers ARE conditioning AI coverage on controls evidence. Competitive read: AIUC and Armilla already occupy the standard/attestation slot, so WARRANT's angle has to be the SMB evidence feed into them, not a rival standard.
- 2026-10-03 (pass T00): H2 NO EVIDENCE -> CONTESTED (+0.30). Bluehost: 16% of 350 small businesses have deployed an agent, mostly SEO and ads, not money. Upwork: 34% of 10-99-staff SMBs are piloting. Write-access-to-money adoption at SMBs is still thin.
- 2026-10-03: H3 LEANING NO. Microsoft Agent 365 ($15/user/mo, Business Premium, sold through Pax8 to MSPs) gives SMBs agent registry, identity and policy controls, but no per-action approval. This is the bundling threat arriving early, and through WARRANT's own channel.
- 2026-10-03 (pass T01, 21 rows, ANVIL spot-checked 2): H3 -> CONTRADICTED (-2.20) and H4 -> CONTRADICTED (-2.30). The per-action approval gate is commoditizing:
  - Microsoft roadmap RM570434 puts a per-tool "require human approval" toggle into Copilot Studio (GA target Sept 2026, still "in development").
  - Auth0 sells CIBA approval at $35+/mo, and Google Gemini Enterprise has workflow approvals.
  - Vercel's AI SDK and Permit.io ship approval as open source, and Arcade raised a $60M Series A.

  **Implication:** the gate is a feature, not the product. Whatever remains of WARRANT for SMBs is the cross-vendor evidence ledger plus the insurer attestation (H1), sitting on top of everyone's gates. H6 -> SUPPORTED (+3.00): Nozomi, Dragos, Shift5 and Cydome are monitor-only, and Naval Dome blocks at the endpoint, not per command. The command-gating plus evidence gap in maritime OT is the cleaner white space.
