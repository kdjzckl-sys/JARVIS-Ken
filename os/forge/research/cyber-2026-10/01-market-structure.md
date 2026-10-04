---
agent: vision (dispatched by ANVIL)
mode: dossier
date: 2026-10-02
topic: Cybersecurity market structure, Oct 2026, with AI in the picture
status: raw research — feeds os/forge/research/cyber-2026-10/00-brief.md
note: Vision proposed saving to JARVIS/wiki/raw/agents/vision/; that path is kernel and outside ANVIL's walls. Kept here; Kenneth can /ingest from this file.
---

# Cyber market structure (Vision, 2026-10-02)

**Open verifications:** Gartner 2Q26 figures ($248.9B; securing-AI passing EPP by 2029) come only via a blog reading a paywalled doc. Cisco–Astrix price reported $250–400M. Analysys Mason "SMB = 60% of spend in 2026" is an old forecast, definition-sensitive.

## Answer
Spend compounds ~12%/yr: Gartner $213B (2025) → $240B (2026) [verified, Jul 2025 PR]; 2Q26 revision $248.9B, $372.6B by 2030 [reported]. Value is concentrating: 426 M&A deals in 2025, $92.5B disclosed (+82%). Google–Wiz $32B (~32x rev) and PANW–CyberArk $25B (~20x ARR) closed Q1 2026. VC $18B in 2025 (fewest rounds in 10 yrs → fewer, bigger), $10.6B H1 2026. New in 2026: frontier labs entered directly — Claude Code Security (Feb), Project Glasswing/Mythos (Apr), OpenAI GPT-5.4-Cyber (Apr). Cyber stocks fell 4–9% the day Claude Code Security launched; platforms then printed record quarters (market read: threat to point products, not platforms). First-wave AI-security point products were already bought at $40M–$650M.

## Size
| Metric | Value | Status |
|---|---|---|
| 2024 / 2025 / 2026 spend | $193B / $213B / $240B | verified (Gartner) |
| 2026 revised | $248.9B (+12.7%) | reported |
| 2026 mix | Software $121.2B, Services $92.8B, Network $25.8B | verified |
| Fastest 2026 segments | CSPM +33.4%, Threat intel +27.3%, CASB +27.2% | reported |
| CISO budget growth | 8% (2024) → 4% (2025) → 5% (2026); 45% no increase in 2026 | 2025 verified, 2026 reported |
| "Securing AI" (inside Other Security Software) | $15.6B (2025) → $37.6B (2030); only segment with accelerating growth | reported; upper bound |

## Platforms
- Palo Alto FY26 rev $11.48B (+25%), NGS ARR $9.10B, RPO $21.2B [8-K, verified]
- CrowdStrike Q2 FY27 ARR $5.84B (+25%), Falcon Flex ARR $2.29B (+101%) [8-K, verified]
- ServiceNow–Armis $7.75B (~23x ARR), closed Apr 2026; Veza ~$1B
- Cisco–Astrix (agent/NHI identity) 2026, $250–400M reported
- Zscaler–Red Canary $651M, SPLX $40.6M
- Squeezed: Rapid7 (−~75% in a year, < $1B cap), Tenable (~10% growth, take-private candidate), SentinelOne (~60% below 2021)

## M&A 2024–26
Wiz $32B · CyberArk $25B · Armis $7.75B · SolarWinds $4.4B · Chronosphere $3.35B · BioCatch $2.4B (reported) · Jamf $2.2B · Hornetsecurity $1.8B · Securiti AI $1.725B · SGNL $740M. 2025: 11 deals > $1B; GRC led count (82), data protection 63, identity 43; 13 AI-security deals.

## Venture — notable AI-native
Cyera $600M @ $12B (Jun 2026) · 7AI $130M A @ $700M · Torq $140M D @ $1.2B · Exaforce $75M A · XBOW $120M C @ >$1B · Armadin (Mandia) $190M seed+A · Zenity $125M C · Noma $100M B. Agent-security Apr–Sep 2026 ~$435M/12 rounds [unverified].

## Already acquired (first wave)
Protect AI → PANW $634.5M (verified) · Prompt Security → SentinelOne ~$250M · Lakera → Check Point ~$300M · CalypsoAI → F5 $145–180M · SPLX → Zscaler $40.6M · Aim → Cato · Pangea → CrowdStrike ~$260M · Astrix → Cisco · Radiant (AI SOC) → Cribl · Virtue AI (agent red-team) → Fortinet.

## Demand side
- ISC2 2024 gap 4.8M (verified); 2025 study **dropped the gap number** — 95% report a skills gap, 41% name AI as top skill need.
- IBM 2025: avg breach $4.44M global, **$10.22M US** (record); heavy AI/automation saved $1.9M/breach; **97% of orgs with an AI-model incident lacked AI access controls; 63% have no AI governance policy**.
- Verizon DBIR 2026: **exploitation (31%) overtook credentials (13%)** as #1 initial access for the first time; ransomware in 48%; supply-chain breaches +60%; only 26% of KEV criticals fully remediated; median patch time 32 → 43 days [reported].
- SMB ~60% of business security spend (Analysys Mason forecast, dated; ≤1,000 employees), skewed to managed services.
- Budgets +4–5% vs market +12% → the difference is consolidation into platform bundles. 69% of CISOs name AI the top net-new priority.

## Crowded (be the 50th entrant)
1. AI SOC / autonomous triage — KuppingerCole counts **123 vendors**. Most crowded.
2. LLM firewall / guardrails / AI red-team — bought out in 2025; bundled free by platforms.
3. AI code scanning / AI SAST — labs compete directly.
4. AI pentesting — XBOW, Horizon3, Armadin; $100M+ round table stakes.
5. CSPM/CNAPP, AI-SPM/AI-BOM — absorbed into CNAPP.
6. NHI / agent identity — filling fast; platforms buying.
7. GRC automation — rolling up.
8. Vuln mgmt, email security, awareness — mature, squeezed.

**Less crowded (thin evidence):** AI-assisted managed security for SMBs below enterprise budgets; runtime authorization for MCP/agent tool calls; regulated-vertical compliance-plus-ops bundles.

## Sources (accessed 2026-10-02)
Gartner PR 2025-07-29; softwarestrategiesblog 2026-07-06 & 2026-03-24 (scraped); heise/Digitimes (Wiz close); WashingtonExec (CyberArk close); PANW FY26 Q4 8-K; CRWD Q2 FY27 8-K; SecurityWeek 2025 M&A report + $1B list + Aug 2026 roundup; Crunchbase 2025 & H1 2026; PANW FY25 10-K (Protect AI); CyberScoop (Lakera et al.); Zscaler 10-Q FY26; ServiceNow 8-K (Armis); Bloomberg/SiliconANGLE 2026-02-20; anthropic.com/glasswing; openai.com trusted-access-for-cyber; IANS 2025 benchmark; Start with Identity / PYMNTS (Astrix); multiples.vc (scraped); CyberArk Q2'25 PR; Security Boulevard (SGNL); SecurityWeek (7AI, Exaforce); torq.io; BusinessWire (XBOW); TechCrunch (Armadin); Dealroom (Zenity); ISC2 2024 & 2025 studies; CyberScoop (IBM 2025); TechRepublic (DBIR 2026); Analysys Mason via consultancy.uk; KuppingerCole "123 AI SOC vendors". Full URLs in the Vision hand-back for this session.
