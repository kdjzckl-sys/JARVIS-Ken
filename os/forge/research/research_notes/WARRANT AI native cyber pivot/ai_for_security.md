# AI FOR security: where AI changes the cost structure of a security job enough to open a new company (as of 2026-10-04)

Researcher: Vision (dispatched for WARRANT / ANVIL). Builds on `os/forge/research/cyber-2026-10/02-ai-offense-defense-whitespace.md` (02) and `09-enterprise-pivot.md` (09). Facts already in 02 are not re-derived; they're cited back to 02 where used.
Tier tags on every claim: **[primary]** = company or government press release, official product or regulator page; **[trade]** = established security or business press; **[scraped]** = aggregator, blog, or vendor content marketing; **[inference]** = my reasoning, not a sourced fact.
Search budget note: about 22 tool calls. One fetch failed (SiliconANGLE, connection refused), so a few round details come from search-result summaries of the cited pages, not full-page reads. Those carry a lower confidence note.

---

## Key Question 1: Which gaps have the fastest path from zero to $10M ARR, and what's the evidence? (The full 12-gap map is here.)

### Takeaway
No AI-native entrant in these 12 gaps has publicly disclosed reaching $10M ARR in this window. The best evidence of speed is round size relative to company age: Cogent raised $53M within about 6 months of launch, Oak raised a $60M seed, and Adaptive has raised $136M in total. The two motions with proven revenue velocity at scale are both channel or self-serve platforms run by incumbents: Huntress went from $100M to $250M ARR in 22.5 months through MSPs, and Vanta reached $300M ARR in Apr 2026. On the evidence, the fastest zero-to-$10M paths are (1) remediation and backlog burn-down sold to enterprises that already own scanners, (2) deepfake and vishing defense at the help desk and wire moment, and (3) MSP-delivered SMB security. Questionnaires and trust automation is the fastest to *first* revenue, but the ceiling is weak because Vanta and Drata bundle it.

### Cited Findings

**Cross-cutting demand evidence (why labor-bound fixing is the gap)**
- Verizon DBIR 2026: median time to remediate a known-exploited vulnerability is **43 days, up from 32**. Edge and VPN devices went from 3% to 22% of exploitation-driven breaches, and exploitation is now the #1 initial vector. [trade] — [watchTowr summary](https://watchtowr.com/resources/verizon-dbir-2026-vulnerability-exploitation/); [Dark Reading](https://www.darkreading.com/threat-intelligence/verizon-dbir-enterprises-vulnerability-glut); [Zafran](https://www.zafran.io/resources/patches-take-weeks-exploits-take-hours-the-2026-dbir-makes-the-math-brutal) [scraped, vendor]
- A search summary attributed these figures to the DBIR: "only 26% of KEVs fully remediated, down from 38%", and "60–70% of KEVs still open at day 7 regardless of maturity". The 54% edge-KEV figure is explicitly from the **2025** DBIR. [trade, but I couldn't confirm whether the 26% is the 2025 or 2026 edition] — [watchTowr](https://watchtowr.com/resources/verizon-dbir-2026-vulnerability-exploitation/). Treat it as unverified until someone reads the DBIR PDF.
- From prior work (02): Anthropic's CVD dashboard shows 6,157 AI-found vulns disclosed and only **516 patched (8.4%)**. Mandiant M-Trends 2026 puts mean time-to-exploit at **−7 days**. [primary, via 02; 02 flags the 8.4% as still needing verification]

**Gap 1: Remediation, patch-at-scale, backporting**
- *Job and who does it:* app/infra engineers and AppSec teams in-house write and test the fixes. Backporting to pinned versions is done by distro vendors and internal platform teams. [inference]
- *Entrants:*
  - **Cogent Security**: $42M Series A (2026-02-18) led by Bain Capital Ventures, with Greylock and Definition. Total raised $53M "six months after its official launch". It claims production use in "large Fortune 500 enterprise environments" and a 97% average reduction in exposure windows (vendor claim). [primary] [Cogent newsroom](https://www.cogent.com/newsroom/cogent-security-raises-42m-series-a); [trade] [Fortune](https://fortune.com/2026/02/18/exclusive-bain-and-greylock-bet-42-million-that-ai-agents-can-finally-fix-cybersecuritys-messiest-bottleneck); [FinTech Global](https://fintech.global/2026/02/19/security-ai-platform-cogent-bags-42m-series-a/). **No ARR disclosed.**
  - **Reclaim Security**: $20M Series A led by Acrew Capital, for "automated cyber remediation". [trade] [Calcalist](https://www.calcalistech.com/ctechnews/article/skdbwnrfwl). Date not confirmed in what I read.
  - **Root.io**: acquired by **Aikido Security** (2026-06-30) for an estimated $70–100M. Root had raised $37.6M. It uses agent swarms to write tested, backported patches for pinned versions. Aikido says it will give backported fixes for critical, actively exploited OSS vulns **to the community** for free. [trade] [Help Net Security](https://www.helpnetsecurity.com/2026/06/30/aikido-security-root-acquisition/); [Dealroom](https://dealroom.co/news/136461-aikido-buys-root-to-patch-open-source-flaws-without-forced-upgrades/); [OpenSourceForU](https://www.opensourceforu.com/2026/07/aikido-security-acquires-root-to-enable-in-place-open-source-patching/)
- *Lab threat:*
  - **Anthropic Claude Code Security**: launched 2026-02-20 as a research preview that "suggests targeted patches for human review". Renamed **Claude Security** and moved to public beta for Claude Enterprise on 2026-04-30. A Claude Security plugin is in beta for all Claude Code users. [trade] [The Hacker News](https://thehackernews.com/2026/02/anthropic-launches-claude-code-security.html); [SiliconANGLE](https://siliconangle.com/2026/04/30/anthropic-announces-claude-security-public-beta-find-fix-software-vulnerabilities/)
  - **OpenAI Codex Security** (formerly Aardvark): a research preview to ChatGPT Enterprise, Business and Edu "with free usage for the next month". It finds, validates and proposes fixes. [trade] [Gigazine, 2026-03-09](https://www.gigazine.net/gsc_news/en/20260309-codex-security); [OpenAI Aardvark post](https://openai.com/index/introducing-aardvark) [primary]. **Date conflict:** CybersecurityNews frames the launch under a 2026-09-06 header and still calls it a "research preview" [trade] [CybersecurityNews](https://cybersecuritynews.com/openai-launches-codex-security/). Either way, I found no GA with public pricing as of 2026-10.
  - **Google CodeMender**: 72 upstream fixes (per 02). No standalone commercial product found. [primary, via 02]
- *Incumbent threat:* scanner and ASPM vendors are buying remediation (Aikido→Root). Hackuity raised a €16M (~$19M) Series B on 2026-09-16 (Forgepoint) for "vulnerability operations" pitched at the "AI-driven vulnerability explosion". [trade] [The AI Insider](https://theaiinsider.tech/2026/09/18/hackuity-announces-19m-in-funding-to-help-enterprises-prepare-for-the-ai-driven-vulnerability-explosion/)
- *3 people billing in 90 days:* yes, as a **service-shaped** product: "we close your N oldest criticals on pinned versions, with a regression-test proof per fix". It takes repo access and a fast security review. [inference]

**Gap 2: Vulnerability-management backlog burn-down (infra and endpoint, not code)**
- *Job and who does it:* IT ops and VM teams in-house, plus MSSPs for the mid-market. The work is ticket triage, owner-finding and change-window coordination, and this is where the DBIR's 43-day median lives. [inference from DBIR finding above]
- *Entrants:* Cogent (above) explicitly targets "manual coordination" after discovery. Hackuity (VOC) is in the same lane. Zafran publishes against the DBIR "patches take weeks" angle (vendor). [trade/scraped, links above]
- *Lab threat:* low. Labs ship code-level tools, while this job runs across ITSM, CMDB and change management. [inference]
- *Incumbent threat:* Tenable, Qualys and Rapid7 own the scanner data and can bolt on agents. [inference; not sourced in this pass]
- *90 days:* plausible as a fixed-fee "backlog sprint" for a mid-market company. [inference]

**Gap 3: Legacy and EOL software support**
- *Entrants:* **HeroDevs** raised a $125M growth round from PSG (2025-07-24), about $133M total, for "Never-Ending Support" of deprecated OSS. It also runs a $20M OSS sustainability fund. [primary] [PSG](https://psgequity.com/news/herodevs-announces-125-million-strategic-growth-investment-from-psg); [HeroDevs](https://www.herodevs.com/blog-posts/herodevs-launches-20-million-sustainability-fund-for-open-source-creators-to-secure-end-of-life-software). Root (above) did backports for pinned versions before Aikido bought it.
- *Lab threat:* moderate. Backport generation is exactly what CodeMender, Claude Security and Codex Security do, but labs won't sign an SLA on someone else's fork. [inference]
- *90 days:* yes, for a narrow stack (for example one EOL framework). Distribution against HeroDevs is the problem, not capability. [inference]

**Gap 4: EU CRA vulnerability-handling compliance for software makers**
- *Mandate:* from **2026-09-11**, manufacturers of products with digital elements must report actively exploited vulns and severe incidents through ENISA's Single Reporting Platform: early warning in 24h, notification in 72h, final report within 14 days of a fix. Fines go up to €15M or 2.5% of global turnover. [trade, law-firm analysis] [Jones Day](https://www.jonesday.com/en/insights/2026/07/eu-cyber-resilience-act-24hour-reporting-duties-start-september-11-2026); [primary, regulator] [Finnish NCSC](https://kyberturvallisuuskeskus.fi/en/news/manufacturers-prepare-advance-reporting-vulnerabilities-and-incidents-under-cyber-resilience-act); [Ireland NCSC](https://ncsc.gov.ie/cra/)
- *Entrants:* 02 lists Finite State and Cybellum. I found **no AI-native CRA-reporting-ops startup with a disclosed round** this pass. [gap]
- *Lab threat:* near zero. This is a workflow, evidence and regulatory-interface problem. [inference]
- *90 days:* yes, for EU-selling device or software makers. The obligation is live now, so the clock is creating demand. A GRC or PSIRT co-founder is needed. [inference]

**Gap 5: SMB security through MSPs (the Huntress motion)**
- *Spend pool:* Omdia/Canalys put global managed security at **$93B (2025) → $106B (2026), +14.4%**. Managed security is the largest MSP service segment (31%) and the fastest-growing (18%). [trade, via search summary of Omdia report] [Let's Data Science](https://letsdatascience.com/news/msps-face-consolidation-compliance-and-ai-pressures-643ddd76); a competing estimate is $41.3B [scraped] [Persistence MR](https://www.persistencemarketresearch.com/mediarelease/global-managed-security-services-market.asp). The definitions differ.
- *Evidence of velocity:* **Huntress passed $250M ARR on 2026-07-31**, with 65% YoY growth, 130% NRR, and 270k businesses protected. It went from **$100M to $250M in 22.5 months** and sells through more than 20,000 channel sellers. [trade] [Pulse 2.0](https://pulse2.com/huntress-surpasses-250-million-in-arr-now-protects-more-than-270000-businesses/); [scraped] [ARR Club](https://www.arr.club/huntress/huntress-surpasses-250m-arr-with-65-growth-year-over-year)
- *AI-native entrant signal:* Strand Intelligence raised a $1.3M seed for AI DFIR aimed at MSPs and mid-size organizations. [scraped] [Caplight](https://www.caplight.com/company/strandintelligence)
- *Threat:* Huntress itself, now an "Agentic Security Platform" with Managed SIEM, ITDR/ISPM and ESPM. [primary] [Huntress PR](https://www.huntress.com/press-release/huntress-expands-emea-channel-ecosystem-with-new-distribution-partnerships-in-the-uk-and-nordics)
- *90 days:* billing is easy because MSPs buy cheap per-seat tools. Getting to $10M is slow without a channel. [inference]

**Gap 6: Deepfake and voice social-engineering defense (finance, help desks)**
- *Loss pool:* FBI IC3 2025 recorded $20.877B in total losses (+26%) and about $3B in BEC. Its first-ever AI section counts 22,364 AI-related complaints and about **$893M** in losses, which the FBI says is an undercount. [trade summaries of a primary report] [McDonald Hopkins](https://www.mcdonaldhopkins.com/insights/news/the-sobering-truth-of-the-fbis-2025-internet-crime-complaint-center-report); [Alston & Bird](https://www.alstonprivacy.com/cybercrime-trends-to-watch-takeaways-from-the-fbis-2025-ic3-annual-report/); [scraped, vendor] [Abnormal](https://abnormal.ai/ja/blog/ai-cybercrime-ic3-report-2025). Mandiant M-Trends 2026 has vishing as the #2 vector (11%) (per 02).
- *Entrants:* **Adaptive Security** raised an $81M Series B (Bain Capital Ventures) for $136M total, after a $55M Series A in Apr 2025 (a16z + OpenAI Startup Fund). It does deepfake simulation and training across SMS, voice and video. [trade] [BankInfoSecurity](https://www.bankinfosecurity.com/adaptive-security-gets-81m-series-b-for-ai-deepfake-defense-a-30332). The Series B date isn't stated in what I read. **Reality Defender** has a $33M expanded Series A and $66M total (2024). [trade] [SecurityWeek](https://www.securityweek.com/reality-defender-banks-33m-to-tackle-ai-generated-deepfakes/amp/). 02 also lists Pindrop, GetReal, Nametag and Persona. No ARR disclosed for any of them.
- *Lab threat:* low for workflow (help-desk reset, wire release). Labs are the *attack* enablers here, not the defenders. [inference]
- *90 days:* yes, if it's a **workflow** product (out-of-band verification at reset or wire time) rather than detection. Title and settlement, treasury and IT help desks are concrete buyers (see 02, Keel). [inference]

**Gap 7: Identity hygiene and entitlement cleanup**
- *Entrants (all 2026, all early):* **Oak** raised a $60M seed (Accel, Greylock, CRV) for an "identity OS" that removes unused permissions [scraped] [Signalbase](https://www.trysignalbase.com/news/funding/oak-secures-600m-seed-for-ai-native-identity-os). The URL says "600m" but the summary says $60M, so verify. **Opti** raised a $20M seed, **Way Security** a $20M seed (identity implementation work) [trade] [Calcalist](https://www.calcalistech.com/tags/Way_Security), **Linx** $50M [primary] [Linx](https://www.linx.security/category/company-news), and **ConductorOne** a $79M Series B [primary] [C1](https://c1.ai/news).
- *Threat:* heavy. Okta, Microsoft, SailPoint, CrowdStrike (SGNL, per 02). The category is crowded. [inference + 02]
- *90 days:* billing as an "access review sprint" service is plausible, but differentiation is weak. [inference]

**Gap 8: Third-party / vendor risk assessment automation**
- *Entrants and incumbents:* **SafeBase** $33M Series B (AI questionnaire assistance) [trade] [SecurityWeek](https://www.securityweek.com/safebase-scores-33m-series-b-investment/). **Vanta** includes vendor risk inside a $300M-ARR platform (below). **Comp AI** raised a $34M Series A (Sep 2026) for agentic compliance [trade] [TechCrunch](https://techcrunch.com/2026/09/17/comp-ai-sets-eyes-on-a-continiously-agentic-future-for-security-and-complaince/).
- *Lab threat:* low directly. A model can read a SOC 2 report, but the bundle threat comes from GRC platforms. [inference]

**Gap 9: Security questionnaire and trust automation**
- *Evidence:* **Vanta hit $300M ARR in Apr 2026** (+69% YoY, up from $250M at end-2025), with 16k customers, and ships AI questionnaire automation, Trust Center and a "Vanta Agent". [primary] [Business Wire via StreetInsider](https://www.streetinsider.com/Business+Wire/Vanta+Crosses+%24300M+ARR+as+Growth+Accelerates+from+AI/26388379.html); [scraped] [Sacra](https://sacra.com/c/vanta/). **Conveyor** raised a $12.5M Series A in Oct 2023 ($32.5M total) for LLM security reviews. [trade] [TechCrunch](https://techcrunch.com/2023/10/11/conveyor-raises-12-5m-to-automate-security-reviews-using-llms)
- *90 days:* the easiest to bill, and the weakest moat. Already bundled. [inference]

**Gap 10: OT/ICS asset and remote-access security outside maritime**
- *Entrants:* **Frenos** (AI OT assessment) has raised $6.4M total. It reports 2026 bookings already 4x full-year 2025, pipeline up 2.7x and average deal size up 5x (vendor claims). [trade] [SecurityWeek](https://www.securityweek.com/ot-security-startup-frenos-raises-1-52-million/amp/); [Automation.com](https://www.automation.com/article/frenos-1.52-million-ot-security-first-ai-powered-simulated-penetration-testing-platform). Forescout joined **Project Watershed 250** (2026-09-04), a White House- and Texas-backed water-utility initiative. [trade] [Futurum](https://futurumgroup.com/insights/forescout-brings-national-scale-ot-security-to-water-utilities/)
- *Threat:* Dragos, Claroty, Nozomi (per 09). Labs: none. [via 09]
- *90 days:* unlikely. Utility procurement is slow. Fastest is a paid assessment. [inference]

**Gap 11: Detection engineering**
- *Entrants:* **Spectrum Security** $19M seed (TechOperators) for the full detection lifecycle across SIEM, EDR and data lake [scraped] [TAMradar](https://www.tamradar.com/funding-rounds/spectrum-security-seed-19m). **System Two Security** $7M (Dec 2024, Costanoa) [trade] [SiliconANGLE](https://siliconangle.com/2024/12/04/system-two-security-raises-7m-automate-detection-engineering-ai/). **detections.ai** got strategic funding (MTF, SentinelOne's S Ventures, Nov 2025) [scraped] [SalesTechStar](https://salestechstar.com/price-optimization-revenue-management/detections-ai-raises-strategic-funding-led-by-mtf-and-sentinelone-to-arm-security-teams-for-the-era-of-ai-driven-threats/)
- *Threat:* SIEM and EDR vendors (S Ventures is SentinelOne's arm, a sign of strategic interest), plus the AI SOC crowd (09: 123 vendors). [inference]

**Gap 12: Breach and IR retainers delivered by AI**
- *Entrants:* **Cydelphi** $3M seed (Glasswing Ventures) for AI DFIR and recovery "from months to days" [trade] [Pulse 2.0](https://pulse2.com/cydelphi-3-million-seed-funding/). **Asymmetric Security** $4.2M pre-seed (Susa, 2026-01) for autonomous artifact collection across email, identity and cloud [trade] [FinTech Global](https://fintech.global/2026/01/22/ai-cybersecurity-firm-asymmetric-security-secures-4-2m/). Strand ($1.3M, MSP-focused, above).
- *Incumbent/whale:* **Armadin** (Kevin Mandia) raised a $255.5M Series B at >$2.5B on 2026-10-01 (a16z, Accel) for "autonomous security". [primary] [PR Newswire](https://www.prnewswire.com/news-releases/armadin-raises-255-5-million-series-b-to-scale-effective-autonomous-security-302895278.html); [trade] [SecurityWeek](https://securityweek.com/kevin-mandias-armadin-raises-255-million-at-2-5-billion-valuation)
- *90 days:* a retainer is billable on day one if the founder has an IR reputation. Insurer panels gate the volume. [inference]

### Inferences
- **Ranking for zero→$10M speed (inference, low confidence because nobody discloses early ARR):**
  1. Remediation and backlog burn-down. It has the largest proven pain (43-day median, 8.4% patch rate), drew the largest early-stage checks (Cogent $53M in 6 months), and the buyer already pays for scanners whose output is the problem.
  2. Deepfake and help-desk/wire workflow. There's a dollar-denominated loss pool (IC3 $893M AI, about $3B BEC) and Adaptive's raise pace ($55M A to $81M B within roughly a year) signals revenue traction investors could see.
  3. CRA reporting ops. A dated, finable obligation went live 3 weeks ago and I found no AI-native leader.
  4. MSP-channel SMB. Huntress proves the motion, but it took Huntress about 9 years to reach $100M, so a new entrant needs a channel wedge.
- Questionnaire/trust and identity hygiene bill fastest but are the most bundled (Vanta $300M ARR, identity seeds of $20–60M each), so a 3-person team would be building a feature.
- Aikido giving backports away free is an **incumbent** commoditization signal for generic OSS backporting. The defensible slice is **proprietary/internal code and pinned enterprise forks plus proof of closure**, not public OSS patches.

### Gaps
- No ARR found for Cogent, Adaptive, Reality Defender, Spectrum, Oak or any AI-native entrant in these gaps. "Fastest to $10M" stays inferred from round sizes.
- Spend-pool sizes per gap (VM services, EOL support, CRA compliance, DFIR retainers) weren't found from credible sources in this pass. Only the managed-security total ($106B, Omdia) and the fraud loss pools are sourced.
- Cyentia/EPSS patch-latency data and CISA KEV remediation stats weren't retrieved. The DBIR 26%-remediated figure needs a check of the PDF for which edition it comes from.
- Adaptive Series B and Reclaim Series A dates are unconfirmed. The Oak seed amount has a URL/summary conflict ($60M vs "600m").
- I didn't independently confirm that Drata acquired SafeBase in this pass (09 implies Drata has moved into adjacent areas). Treat SafeBase's current independence as unverified.

---

## Key Question 2: Where are labs most likely to give the capability away free?

### Takeaway
Labs are giving away **code-level find-and-fix**: Claude Security as a plugin in beta for all Claude Code users, Codex Security with a free research-preview month, and CodeMender upstreaming fixes. Incumbents are giving away **public OSS backports** (Aikido after buying Root). Anything that lives in a customer's operational workflow (change windows, ITSM, regulator portals, help-desk resets, wire release, OT sessions, IR retainers with liability) is unlikely to be given away by labs.

### Cited Findings
- Anthropic's Claude Code Security plugin is in beta for **all Claude Code users**, and a security-guidance plugin is **free for all users on all plans**. Claude Security (full product) is in public beta for Enterprise from 2026-04-30. [trade] [CybersecurityNews](https://cybersecuritynews.com/free-security-plugin-for-claude-code/); [SiliconANGLE](https://siliconangle.com/2026/04/30/anthropic-announces-claude-security-public-beta-find-fix-software-vulnerabilities/); [Cyber Kendra](https://www.cyberkendra.com/2026/04/anthropics-claude-security-is-now-open.html)
- OpenAI Codex Security is a research preview with "free usage for the next month", bundled into ChatGPT Business, Enterprise and Edu. OpenAI reports an 84% reduction in alert noise and a >50% drop in false positives (vendor claims). [trade] [Gigazine](https://www.gigazine.net/gsc_news/en/20260309-codex-security); [CybersecurityNews](https://cybersecuritynews.com/openai-launches-codex-security/). A report of an open-source Codex Security CLI exists but I didn't verify it [scraped] [ThreatCluster](https://threatcluster.io/cluster/openai-open-sources-codex-security-cli-for-ai-9106c3a5).
- Aikido will give backported fixes for critical, actively exploited OSS vulns to the community free. [trade] [Help Net Security](https://www.helpnetsecurity.com/2026/06/30/aikido-security-root-acquisition/)
- From 02: CodeMender made 72 upstream fixes, and DARPA AIxCC patched 61% of synthetic vulns at about $152 per task. That's the cost floor a remediation startup is priced against. [primary, via 02]

### Inferences
- **Most at risk of being free:** AI SAST and code review, single-repo patch suggestions, OSS backports, and basic questionnaire drafting (any LLM can do the last one).
- **Least at risk:** Gap 2 (backlog coordination across ITSM), Gap 4 (CRA reporting ops and evidence), Gap 6 (help-desk and wire workflow), Gap 10 (OT remote access), and Gap 12 (IR, where someone signs and carries liability). Labs avoid liability-bearing, regulated or on-prem workflows.
- **Middle:** remediation for *proprietary enterprise code with proof of closure* (regression tests, deployment verification, SLA). The labs generate the patch. The startup owns verification, rollout and the auditable record. The moat is thin and depends on workflow depth.

### Gaps
- No public pricing for Claude Security or Codex Security GA was found, so I can't say whether the labs will price at a "free with seat" level permanently.
- I couldn't confirm the current commercial status of Google CodeMender beyond what 02 already has.

---

## Key Question 3: Which gaps need a co-founder from a specific domain?

### Takeaway
Every viable gap needs a domain co-founder. The mapping is fairly clean: AppSec for 1 and 3, VM/IT-ops for 2, GRC/PSIRT for 4 (and 8 and 9), identity for 7 (and the help-desk half of 6), OT/ICS for 10, detection or SOC for 11, and IR/DFIR for 12. Offense helps with verification in 1 and 2 but isn't the core. Gap 5 is mostly a channel/GTM founder problem, not a technical-domain one.

### Cited Findings
- Founders and teams in the funded entrants match this pattern. Armadin is led by Kevin Mandia, an IR founder (Mandiant), for autonomous security [primary] [PR Newswire](https://www.prnewswire.com/news-releases/armadin-raises-255-5-million-series-b-to-scale-effective-autonomous-security-302895278.html). Cogent hired from Google Gemini/DeepMind, Tesla and Stripe and has OpenAI, Abnormal and Datadog angels, which is AI/infra-heavy [trade] [FinTech Global](https://fintech.global/2026/02/19/security-ai-platform-cogent-bags-42m-series-a/). Way Security targets IAM *implementation* labor [trade] [Calcalist](https://www.calcalistech.com/tags/Way_Security).
- 09 already argues that CISOs buy from people who've "held the pager in that exact domain" and maps wedges to founder types. [internal, 09]

### Inferences
| Gap | Required co-founder | 3-person, billing in 90 days? | Lab give-away risk |
|---|---|---|---|
| 1 Remediation/backport (proprietary code) | AppSec + strong eng | Yes (service-shaped) | High at code level, lower on proof |
| 2 VM backlog burn-down | VM / IT-ops / MSSP | Yes (fixed-fee sprint) | Low |
| 3 EOL support | AppSec / maintainer | Yes (narrow stack) | Medium |
| 4 CRA reporting ops | GRC / PSIRT, EU-facing | Yes; obligation is live | Very low |
| 5 MSP-delivered SMB | Channel/MSP operator | Bills fast, scales slow | Low |
| 6 Deepfake help-desk/wire | Identity or fraud | Yes (workflow) | Low |
| 7 Identity hygiene | Identity/IAM | Yes, weak moat | Low (but crowded) |
| 8 Vendor risk | GRC | Yes, bundled | Low (bundle risk) |
| 9 Questionnaires/trust | GRC | Fastest, weakest | Medium |
| 10 OT/ICS outside maritime | OT/ICS | Unlikely (procurement) | None |
| 11 Detection engineering | Detection/SOC | Possible | Medium (SIEM vendors) |
| 12 AI-delivered IR retainer | IR/DFIR with a name | Yes if reputation; insurer panel gates scale | Low |

- Since both of Kenneth's prospective co-founders have unknown backgrounds (09 update 2026-10-03), the table works as a lookup: their answer to "what got you paged" picks the row.
- **Stack tie-in (Vision):** gap 1's "patch plus proof of closure" is the same discipline JARVIS lessons les-00004 and les-00009 encode (re-derive inherited counts; an exit-0 gate on a fully skipped suite is not a pass). A remediation product that reports "fixed" without regression proof reproduces the false-green failure JARVIS already hit (memory: false-green gate, stale .tsbuildinfo). That's a product requirement, not just a note.

### Gaps
- Founder backgrounds for Spectrum, Oak, Opti, Cydelphi, Asymmetric and Reclaim weren't checked, so the founder-type mapping is partly inferred from product scope.
- No data was found on how CRA compliance buyers source vendors (law firm, notified body, or tool), which matters for the GRC-founder call on gap 4.
