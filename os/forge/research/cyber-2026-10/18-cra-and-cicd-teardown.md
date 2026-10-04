---
owner: forge (ANVIL), evidence pass 2026-10-04T07, run by Vision
date: 2026-10-04
type: teardown
subject: falsification pass on the two "open field" claims in reports/WARRANT AI native cyber pivot.md (#1 CRA vulnerability handling, #2 AI coding agents in CI/CD)
hypotheses: H16 (CRA vulnerability handling for manufacturers has no AI-native leader), H17 (AI coding agents in CI/CD have no pure-play security vendor)
rows: learning/inbox-T07.jsonl (41 rows: H16 24 = 8+ / 12 zero / 4 minus; H17 17 = 0+ / 11 zero / 6 minus)
status: public vendor docs, press releases, pricing pages and funding news only. No demo, no sales call, no hands-on testing.
---

# CRA vulnerability handling and AI agents in CI/CD: are the fields open?

## What this could not resolve

- **Whether any CRA buyer pays today, and how much.** Only one vendor publishes a price (CVD Portal, EUR 99 to 299 a month). ArmorCode, Finite State, Cybellum, ONEKEY and Anchore are quote-only.
- **Whether "AI-native" matters to the buyer.** The best-placed CRA vendors are not AI-native. If buyers just want the workflow, being AI-native is not an edge.
- **What ArmorCode's CRA module does in practice.** I read the launch coverage and the solution page, not admin docs. "Notification status fields" and "deadline tracking" could be thin.
- **Whether Pillar's CI/CD runtime agent is GA.** The 2026-05-03 post does not say GA or preview.
- **Unread or blocked sources:**
  - Lineaje's July 2026 launch (BusinessWire 403, Las Vegas Sun 402).
  - JFrog's CRA brief (page came back empty).
  - Cybellum's CRA PDF (binary, unreadable).
  - Koi's product specifics after the Palo Alto close.
  - OneTrust and Vanta: no CRA page found. Absence is by search, not confirmed.
- **Doc depth.** Marketing silence is not absence. Admin guides I did not read may hold more.

## Answer

**Claim 1 (CRA): NARROW.** The literal claim survives: no AI-native company leads CRA vulnerability handling. But most of the pick's workflow already ships from vendors that aren't AI-native:
- **ArmorCode** (2026-06-17): CRA notification status fields, exploit-aware prioritisation, tracking of the 24h/72h/14d clocks, VEX, and its "Anya" agentic AI. Named buyer: Wabtec's Chief Product Security Officer.
- **CVD Portal** (Porta Regulus B.V., Amsterdam): an Article 14 workflow at **EUR 99/month**. It builds filing packages, enriches with CVE/EPSS/KEV, exports CSAF, and offers AI triage on the Enterprise tier.
- **Anchore Enterprise:** KEV policy gates plus VDR/VEX export "suitable for" the ENISA platform.
- **Finite State** (2026-09-10): a managed CRA service with reachability analysis, VEX, signed packages and disclosure drafts.
- **Drata** (2026-09-29): a CRA framework covering Annex I.
- **CRA-native startups:** CRACI (EUR 1.4M pre-seed, May 2026), Kunnus, CRA Evidence, Verimu, and the EU-funded Attestra project.

Two gaps are still open:
1. **Nobody can automate the filing.** ENISA's Single Reporting Platform has **no API**. Filing is a manual web form, done by named people using personal EU Login accounts with MFA: one primary and up to 20 secondary representatives per manufacturer. Every "ENISA integration" on the market is really drafting or export.
2. **No vendor documents fix plus proof of closure tied to the final report.** Aikido/Root ship free KEV backports, but that is a fix with no reporting tie.

So the open slice is smaller than the report says. It is the AI judgement of "is this actively exploited" and "is it in our build," plus a closure-evidence chain, sold to manufacturers with no PSIRT. The report's kill condition (c) is already half met: ArmorCode ships the reporting side as a standard feature.

**Claim 2 (CI/CD agents): CLOSED as an opportunity, even though the literal claim survives.** I found no company that *only* secures coding agents in pipelines. But the controls for every threat in scope already ship:
- **Pillar Security, "Pillar for Agentic CI/CD"** (2026-05-03). It finds AI agents in pipeline configs. It flags "AI Agent Triggered by Untrusted Input" and "Excessive Agency in CI/CD". It runs a runtime agent on CI runners that detects or blocks secret access, off-policy network calls, protected-branch pushes, unapproved shell commands and non-allow-listed MCP servers.
- **GitHub (platform owner):**
  - Agentic Workflows, technical preview since 2026-02-13. Agents get zero secrets, a firewall container, an MCP gateway, safe outputs and threat detection.
  - Copilot cloud agent. It answers only users with write access, filters hidden characters, gets no repo or org secrets, and its PR workflows need human approval.
- **Aikido:** a free scanner and open-source Opengrep rules for PromptPwnd (prompt injection into AI GitHub Actions).
- **StepSecurity Harden-Runner:** baselines model-API calls in CI and can enforce an egress block.
- **Partial coverage:**
  - Snyk: Agent Scan for MCP/skills and agent config; Agent Guard is in private preview.
  - Endpoint-only coverage of the same agents: Legit VibeGuard 2.0, Zenity, GitGuardian AI hooks, Koi (Palo Alto), Manifold.

A pure play would compete with a funded AI-security startup that already has a dedicated product, and with GitHub, which gives sandboxing away inside the platform.

## Claim 1 vendor table: CRA Article 14 vulnerability handling

Key: **Y** = documented. **P** = partial or adjacent. **N** = documented absence. **?** = not found or not readable. **M** = marketing claim only, no doc detail. "Art. 14 workflow" means tracking the 24h/72h/14d clocks or preparing the notifications. **No vendor can file to ENISA by machine, because the SRP has no API** [1][2].

| Vendor | Art. 14 workflow (date) | AI triage | VEX | Fix + proof of closure | Buyer | Public price |
|---|---|---|---|---|---|---|
| **ArmorCode** (ASPM, extra) | **Y**: notification status fields, deadline orchestration for the 24h/72h/14d clocks (2026-06-17) [3][4] | **Y** (M): Anya agentic AI, AI correlation/remediation [4] | **Y**: SBOM + VEX generation and sharing [4] | P: exception management, "audit-ready evidence" (M) [4] | Product security leader (Wabtec CPSO named) [3] | No |
| **CVD Portal** (Porta Regulus B.V., CRA-native, extra) | **Y**: Art. 14 workflow, filing packages; filing stays a human act [5][6] | P: "AI-assisted vulnerability triage", Enterprise tier only [6] | P: CSAF 2.0 advisory export; VEX not named [6] | P: remediation tracking [6] | Manufacturers, SME to enterprise | **Y**: Free; EUR 99/mo Reporting; EUR 299/mo Compliance; Enterprise quote [6] |
| **Finite State** | P: managed service keeps "disclosure drafts" and documentation package (2026-09-10) [7] | ? not claimed for CRA [7] | **Y** [7] | P: "signed compliance packages", reachability reasoning recorded [7] | Connected-device makers | No |
| **Cybellum** | ? (CRA PDF unreadable) | P: "Ask Roman" GenAI assistant (2024-07-28) [8] | ? | P: mitigation recommendations, ticketing [8] | Automotive / medical OEM | No |
| **NetRise** (Accenture, merging into Dragos) | ? | ? | ? | ? | OT/firmware; acquired 2026-06 [9] | No |
| **ONEKEY** | P: "CRA Fast Start" programme, Compliance Wizard (2026-06-02) [10] | ? | ? | ? | IoT/OT makers | No |
| **Exein** | N: generic CRA blog only [11] | M: "leveraging AI" for documentation [11] | ? | ? | IoT makers | No |
| **Sternum** | N: compliance page has no CRA reporting [12] | M: "AI-powered threat detection" (runtime) | ? | ? | IoT / medical | No |
| **Medcrypt Helm** | ? (FDA-focused) | ? | **Y**: CycloneDX VEX/VDR (snippet) [13] | ? | Medical device makers | No |
| **Anchore Enterprise** | P: VDR/VEX evidence export "suitable for" the SRP; KEV STOP gates; policy notifications [14] | N | **Y** [14] | P: "POA&M-as-code" (v6, May 2026) | Software makers, public sector | No |
| **Chainguard** | N | N | ? | P: zero-CVE images, signed SBOMs (prevention, not handling) [15] | Platform/eng teams | No |
| **Lineaje** | ? (launch page blocked) | M: BOMbots / SBOM360 agentic fix (snippet) [16] | ? | M: autonomous fix (unverified) | AppSec | No |
| **Manifest** | ? | P: "Manifest Insights Agent" blast-radius analysis (Black Hat 2026, snippet) [17] | ? | ? | Product security / defence | No |
| **Interlynk** | N: names CRA generally [18] | ? | **Y** (vendor claim) [18] | ? | Medical / regulated | AWS Marketplace listing (price not read) |
| **Vanta** | N: no CRA framework found; EU set is DORA, NIS2, AI Act (2024-10) [19] | n/a | n/a | n/a | GRC | n/a |
| **Drata** | P: CRA framework, 22 Annex I requirements, describes Art. 14 timelines; ENISA and VEX not mentioned (2026-09-29) [20] | P: agentic TPRM (third-party risk) only [20] | N | N | GRC / compliance | No |
| **Secureframe** | N: 40+ frameworks listed, no CRA [21] | n/a | n/a | n/a | GRC | n/a |
| **OneTrust** | ? none found | ? | ? | ? | Privacy / GRC | n/a |
| **Snyk** | M: "compliance reporting" on the CRA landing page [22] | ? | ? | ? | AppSec | n/a |
| **Aikido** (incl. Root) | **N, stated**: "does not submit reports to ENISA or your CSIRT" [23] | P: KEV / exploit-status filter [23] | ? | P: free KEV backports via Root (2026-06-30, $70M) [24] | Dev teams | Free tier exists |
| **Mend** | ? none found | ? | ? | ? | AppSec | n/a |
| **Black Duck** | N: "foundational practices"; SCA flags EUVD exploitability [25] | N | ? | ? | AppSec | n/a |
| **JFrog** | ? (brief unreadable) [26] | ? | ? | ? | DevOps | n/a |
| **CRACI** (CRA-native, Helsinki, extra) | P: "incident reporting" in workflow; EUR 1.4M pre-seed (2026-05) [27] | ? | ? | ? | Software makers via CI/CD | No |
| **Kunnus** (CRA-native, extra) | P: "supports ENISA's notification requirement" [28] | ? | ? | ? | Machinery / IoT / software | Free trial |
| **CRA Evidence** (extra) | P: "ENISA reporting workflows" (G2 listing) [29] | ? | P: "VEX automation" [29] | ? | Makers, importers, distributors | No |
| **Verimu** (extra) | P: KEV email alerts only [30] | ? | ? | ? | Developers | No |
| **Attestra** (EU-funded consortium, extra) | P: disclosure, triage and reporting module (project runs 2025-01 to ~2026-12) [31] | **Y** (M): "AI-powered CRA platform" [31] | ? | P: fix tracking [31] | SMEs | EU-funded (EUR 2.87M) |

**Reading the table.**
1. Four vendors ship most of the reporting workflow. ArmorCode is the closest to the full pick, and it is an ASPM incumbent with an AI layer, not an AI-native company.
2. VEX is commoditised: at least six vendors ship it.
3. No vendor documents a closure-evidence chain that ties the fix to the 14-day final report.
4. No vendor can auto-file.
5. The CRA-native startups are small and early. CRACI has EUR 1.4M. CVD Portal is self-funded as far as I can tell (no round found).

**What would flip Claim 1 to CLOSED:**
- ArmorCode or Finite State documenting fix verification attached to the final report.
- CVD Portal or CRACI raising a Series A with AI triage as the headline.
- Drata or Vanta adding an Art. 14 notification workflow, which is a one-release move for a GRC platform.
- ENISA shipping an SRP API, which would let any scanner file and erase the "workflow" edge.

**What would flip it to OPEN:** buyer calls showing ArmorCode-style status fields don't cut 24-hour filing time, because the real bottleneck is the exploited-and-in-my-build judgement.

## Claim 2 vendor table: controls specific to AI agents in CI/CD

Threats in scope:
- **T1:** prompt injection into AI GitHub Actions or review bots.
- **T2:** agent config persistence (MCP/skill/rules files).
- **T3:** AI CLIs abused as secret-hunters (the Nx "s1ngularity" pattern).

**Y** = a control specific to agents *in pipelines*. **P** = generic CI control, or agent control on endpoints only. **N** = none found.

| Vendor | AI-agent-in-pipeline controls (date) | T1 | T2 | T3 | Notes |
|---|---|---|---|---|---|
| **Pillar Security** | **Y**: "Pillar for Agentic CI/CD", posture scan + runtime agent on CI runners (2026-05-03) [32] | **Y**: flags SAIL 5.3 untrusted-trigger agents | **Y**: blocks non-allow-listed MCP ingestion | **Y**: detects/blocks unauthorized secret access, credential harvesting | Broad AI-security company, not a pure play. $9M seed (2025-04) [33]. GA/preview not stated |
| **GitHub (native)** | **Y**: Agentic Workflows technical preview (2026-02-13) [34]; architecture: zero secrets, firewall, MCP gateway, safe outputs, threat detection (2026-03-09) [35]. Copilot cloud agent mitigations [36] | **Y**: read-only agent, staged safe outputs; Copilot filters hidden characters and answers only write-access users | P: compile-time validation, SHA-pinned deps | **Y**: secrets unreachable from the agent container | Covers Claude, Codex and Copilot engines inside gh-aw. Doesn't cover third-party actions run outside gh-aw |
| **Aikido** | **Y**: free scanner + open-source Opengrep rules for PromptPwnd; SAST flags "risky AI prompt flows" [37] | **Y** (detection, not runtime) | ? | N | Static posture only |
| **StepSecurity** | P: Harden-Runner baselines show jobs calling api.anthropic.com / api.openai.com; egress block mode [38] | P: egress block contains injected shells | N | P: generic runtime detection | Generic CI EDR; agent visibility is a baseline feature |
| **Snyk** (Invariant) | P: Agent Scan (open preview), Agent Guard (private preview), Studio validation in CI (GA) (2026-03-23) [39] | P | **Y** (preview): MCP server / skill scanning | P | Agent runtime control not GA |
| **Cycode** | P: "agentic coding guardrails", AI visibility (2026-03-23); CI enforcement not specified [40] | ? | ? | ? | Marketing-level detail |
| **Legit Security** | P: VibeGuard 2.0 endpoint agent, blocks dangerous agent operations, MCP security, anti-tampering (2026-08-03) [41] | N (endpoint) | P | P | Not in CI |
| **Apiiro** | P: Guardian Agent rewrites prompts in IDE/CLI, private preview (2026-01-28, snippet) [42] | N | N | N | Code-quality focus |
| **Arnica** | P: Agentic Rules Enforcer at generation time; pipelineless (snippet) [43] | N | N | N | Code-quality focus |
| **Endor Labs** | N: AI agents *for* security review; MCP plugin for Cursor (snippet) [44] | N | N | N | AI-for-AppSec, not agent security |
| **Socket** | P: Socket Firewall blocks malicious installs on laptops and build systems; Socket MCP [45] | N | N | P: blocks malicious packages (the Nx entry point) | Not agent-specific |
| **GitGuardian** | P: AI hooks on prompt/pre-tool/post-tool for Claude Code, Cursor, Copilot CLI and others; **developer machines only** (2026-09-07) [46] | N | P: agent + MCP inventory per endpoint | P: secrets blocked at the hook | Not in CI |
| **Chainguard** | M: Chainguard Actions beta, hardened third-party actions "for developers and AI coding agents"; no agent-specific control (2026-03-17) [47] | N | N | N | Marketing link to agents only |
| **Palo Alto (Koi / Prisma AIRS)** | P: "Agentic Endpoint Security", closed 2026-04-14 [48] | N | P (endpoint) | P (endpoint) | Endpoint scope |
| **Zenity** | P: Cursor/Claude Code/Copilot in IDE, CLI, cloud; indirect prompt injection, MCP allowlists, secret redaction; CI not mentioned [49] | P | P | P | $125M Series C (2026-08) [50] |
| **Manifold** (extra) | P: endpoint AI detection and response; $8M seed (2026-03-18) [51] | N | ? | P | Endpoint |
| **Agence / ClawMoat / OpenAFW** (open source, extra) | P: agent command gating / local agent firewalls (snippets) [52] | ? | ? | ? | Not companies with funding found |

**Category signal.** Analysts have named this category:
- Gartner, "Best Practices to Mitigate Security Risks With Agentic Coding Tools" (2026-03-24) [53].
- Forrester, "Agentic Development Security Tools Landscape, Q2 2026" (Arnica included, 2026-06-02) [54].

Both cover agents broadly, mostly on endpoints. CI-specific controls are a sub-slice that Pillar and GitHub have already taken.

**What would flip Claim 2 back to NARROW or OPEN:**
- GitHub keeps gh-aw in preview and customers keep running raw `claude-code-action` / Gemini CLI actions outside it.
- Pillar's CI runtime proves shallow in a hands-on test.
- A buyer survey shows CI agents are governed separately from endpoint agents.

Even then, the strongest pure-play wedge is non-GitHub runners (GitLab, Jenkins, Buildkite). GitHub can't sandbox those for free. (inference)

## Implication for WARRANT (inference)

- **Keep #1, but restate the wedge.** "Owning CRA vulnerability handling" is taken at the workflow level. What's left is narrower:
  - the 24-hour exploited-and-reachable judgement on shipped firmware or builds;
  - a closure-evidence record that a market-surveillance authority accepts.

  Name ArmorCode, CVD Portal and Finite State as comparators in the discovery kit.
- **Ask first-call buyers one question:** "Would EUR 99 a month for CVD Portal, or your ASPM's CRA fields, already satisfy you?" A yes kills the workflow layer as a business.
- **Drop #2 as a standalone company.** Its live residue is non-GitHub CI runners, and that is a feature list, not a category.

## Sources (accessed 2026-10-04)

Tiers: primary = regulator, vendor docs, vendor press release or own pricing page. Trade = established trade press or research body. Scraped = aggregator, listing site or search snippet.

1. ENISA, SRP FAQ (no API at initial release; EU Login MFA; 1 primary + 20 secondary ARs). https://www.enisa.europa.eu/topics/product-security/single-reporting-platform-srp/frequently-asked-questions (primary)
2. Help Net Security, ENISA launched the CRA SRP, 2026-09-14. https://helpnetsecurity.com/2026/09/14/enisa-cra-single-reporting-platform (trade). Also CSA research note, 2026-09-16, "no application programming interface available". https://labs.cloudsecurityalliance.org/research/csa-research-note-cra-single-reporting-platform-20260916-csa/ (trade)
3. Help Net Security, ArmorCode CRA capabilities, 2026-06-17. https://www.helpnetsecurity.com/2026/06/17/armorcode-agentic-ai-platform-cra-capabilities/ (trade)
4. ArmorCode, EU CRA compliance page. https://www.armorcode.com/cyber-resilience-act-cra (primary, vendor marketing)
5. CVD Portal, home. https://cvdportal.com/ (primary)
6. CVD Portal, pricing. https://cvdportal.com/pricing (primary)
7. Finite State, "customers are ready for CRA's September 11 reporting deadline", 2026-09-10 (press release reprint). https://www.01net.it/finite-state-customers-are-ready-for-cras-september-11-reporting-deadline/ (trade, vendor PR)
8. Cybellum, Product Security AI Leader, 2024-07-28. https://cybellum.com/blog/why-cybellum-was-recognized-as-a-product-security-ai-leader/ (primary)
9. Nasdaq, Accenture to acquire runZero and NetRise, majority stake in Dragos, 2026-06. https://nasdaq.com/articles/accenture-acquire-100-runzero-and-netrise-majority-stake-dragos (trade)
10. ONEKEY via Presseportal, CRA Fast Start, 2026-06-02. https://www.presseportal.de/en/pm/151206/6286524 (primary, vendor PR)
11. Exein, Navigate the CRA. https://www.exein.io/blog/unlocking-compliance-navigate-the-cyber-resilience-act-with-confidence/ (primary)
12. Sternum, IoT Cybersecurity Compliance. https://sternumiot.com/solution/iot-cyber-compliance/ (primary)
13. Medcrypt Helm docs, VEX and VDR reports. https://helm.docs.medcrypt.com/ensure-fda-readiness/fda-ready-sbom-and-vulnerability-reports/vex-and-vdr-reports (primary; search snippet only)
14. Anchore docs, Prepare for the EU CRA. https://docs.anchore.com/current/docs/quickstarts/eucra/ (primary)
15. Chainguard, Building digital products for the CRA. https://www.chainguard.dev/unchained/building-digital-products-for-the-cyber-resilience-act (primary; snippet)
16. Lineaje launch, 2026-07-21 (blocked 402). https://lasvegassun.com/news/2026/jul/21/lineaje-launches-continuous-vulnerability-eliminat/ (scraped; unread)
17. TechIntelPro, Manifest Cyber AI exposure analysis (Black Hat 2026). https://techintelpro.com/news/ai/enterprise-ai/manifest-cyber-announces-ai-powered-exposure-analysis-product-level-risk-visibility-and-foreign-influence-detection (trade; snippet)
18. AWS Marketplace, Interlynk listing. https://aws.amazon.com/marketplace/pp/prodview-n6mc7symiq2rm (scraped; snippet)
19. Vanta, European momentum: new frameworks, 2024-10-24. https://www.vanta.com/resources/european-momentum-new-frameworks (primary)
20. Drata, Introducing EU Cyber Resilience Act support, 2026-09-29. https://drata.com/blog/introducing-eu-cyber-resilience-act-support (primary)
21. Secureframe, Frameworks. https://secureframe.com/frameworks (primary)
22. Snyk, What you need to know about CRA. https://snyk.io/lp/what-you-need-to-know-about-cra (primary, marketing)
23. Aikido help, CRA compliance. https://help.aikido.dev/compliance-and-reporting/cra-compliance (primary)
24. Help Net Security, Aikido acquires Root, 2026-06-30. https://www.helpnetsecurity.com/2026/06/30/aikido-security-root-acquisition/ (trade)
25. Black Duck, CRA compliance deadlines. https://www.blackduck.com/blog/eu-cyber-resilience-act-cra-compliance-deadlines.html (primary)
26. JFrog, CRA compliance brief. https://jfrog.com/solution-sheet/cyber-resilience-act-jfrog-platform-compliance-brief (primary; empty on fetch)
27. Tech Funding News, CRACI raises EUR 1.4M pre-seed. https://techfundingnews.com/craci-cyber-resilience-act-compliance/ (trade)
28. Capterra, Kunnus. https://www.capterra.com/p/10036889/Kunnus/ (scraped)
29. G2, CRA Evidence. https://www.g2.com/de/sellers/cra-evidence (scraped; snippet)
30. Verimu, 7 months until CRA. https://verimu.com/blog/7-months-until-cra-do-you-know-where-your-cves-are (primary; snippet)
31. CyberCert Labs, Attestra AI-powered CRA platform. https://www.cybercertlabs.com/cra-ai/ (primary)
32. Pillar Security, Introducing Pillar for Agentic CI/CD, 2026-05-03. https://www.pillar.security/blog/introducing-pillar-for-agentic-ci-cd (primary)
33. SecurityWeek, Pillar Security banks $9M. https://www.securityweek.com/pillar-security-banks-9m-for-ai-security-guardrails/amp/ (trade)
34. GitHub changelog, Agentic Workflows in technical preview, 2026-02-13. https://github.blog/changelog/2026-02-13-github-agentic-workflows-are-now-in-technical-preview/ (primary)
35. GitHub blog, Security architecture of GitHub Agentic Workflows, 2026-03-09. https://github.blog/2026/03/09/under-the-hood-security-architecture-of-github-agentic-workflows/ (primary)
36. GitHub Docs, Responsible use of Copilot cloud agent. https://docs.github.com/en/copilot/responsible-use/copilot-cloud-agent (primary)
37. Aikido, PromptPwnd: prompt injection inside GitHub Actions. https://www.aikido.dev/blog/promptpwnd-github-actions-ai-agents (primary)
38. StepSecurity, CI/CD Security. https://www.stepsecurity.io/cicd-security (primary)
39. Snyk, Snyk launches Agent Security solution, 2026-03-23. https://snyk.io/news/snyk-launches-agent-security-solution/ (primary)
40. Cycode, Agentic Development Security Platform, 2026-03-23. https://cycode.com/press/cycode-unveils-agentic-development-security-platform/ (primary)
41. Legit Security, VibeGuard 2.0, 2026-08-03. https://www.legitsecurity.com/press-releases/legit-security-launches-vibeguard-2.0 (primary)
42. Channel Insider, Apiiro Guardian Agent. https://www.channelinsider.com/ai/llms-chatbots-and-agents/apiiro-guardian-agent-appsec/ (trade; snippet)
43. Arnica, Agentic Rules Enforcer. https://www.arnica.io/solutions/agentic-rules-enforcer (primary; snippet)
44. DevOps.com, Endor Labs adds AI agents. https://devops.com/endor-labs-adds-ai-agents-to-automate-application-security-reviews/ (trade; snippet)
45. Socket, Introducing Socket Firewall. https://badge.socket.dev/blog/introducing-socket-firewall (primary; snippet)
46. GitGuardian changelog, 2026-09-07. https://docs.gitguardian.com/releases/saas/2026/09/07/changelog (primary)
47. PR Newswire, Introducing Chainguard Actions, 2026-03-17. https://www.prnewswire.com/news-releases/introducing-chainguard-actions-trusted-cicd-workflows-for-developers-and-ai-coding-agents-302715401.html (primary, vendor PR)
48. Palo Alto Networks, completes acquisition of Koi, 2026-04-14. https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-koi-to-secure-the-agentic-endpoint (primary)
49. Zenity, From IDE to CLI: securing agentic coding assistants. https://zenity.io/blog/product/from-ide-to-cli-securing-agentic-coding-assistants (primary; undated)
50. Intel Capital, Zenity raises $125M. https://www.intelcapital.com/zenity-raises-125-million-to-secure-the-era-of-1-billion-ai-agent/ (trade)
51. GlobeNewswire, Manifold $8M seed, 2026-03-18. https://www.globenewswire.com/news-release/2026/03/18/3258198/0/en/Manifold-Announces-8-Million-Seed-Funding-Round-to-Secure-Autonomous-Endpoint-AI-Agents-at-Runtime.html (primary; snippet)
52. Glama, Agence MCP server listing. https://glama.ai/mcp/servers/l-agence/agence (scraped)
53. Gartner abstract, Best Practices to Mitigate Security Risks With Agentic Coding Tools, 2026-03-24. https://www.gartner.com/en/documents/7633033 (primary abstract; vendor-hosted copies)
54. Arnica, included in Forrester Agentic Development Security Tools Landscape Q2 2026, 2026-06-02. https://www.arnica.io/blog/arnica-included-in-the-forrester-agentic-development-security-tools-landscape-q2-2026 (primary, vendor)
