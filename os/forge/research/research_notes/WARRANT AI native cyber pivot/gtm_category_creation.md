# GTM and category-creation mechanics of fast-scaling security startups (2018-2026), plus exit/valuation comps for a 2026 AI-security startup

Researcher: Vision (subagent), accessed 2026-10-04. Builds on `os/forge/research/cyber-2026-10/17-berkshire-diligence.md` section 1 (OT comps: Accenture/Dragos ~20.1x ARR, ServiceNow/Armis ~22.8x ARR, Nozomi undisclosed, Claroty ~$3B). Those are not re-derived here; they are reused as the scale-multiple anchors.

Tag key: **[primary]** = company PR/blog, SEC filing, acquirer PR. **[trade]** = established trade press (TechCrunch, SecurityWeek, Fortune, Calcalist, Globes, BankInfoSecurity, CRN). **[scraped]** = aggregator/blog/Sacra/multiples.vc/search-snippet-only. **[inference]** = my reasoning, not a sourced fact. An ARR figure tagged [scraped] is not load-bearing.

Method caveat: about 25 searches and fetches. Many figures were read from search-result snippets, not full-page fetches. I flag where I fetched the primary page myself (marked "fetched").

---

## Q1. Case studies: time to $10M / $100M ARR, wedge, first buyer, forcing function, channel, and why it became a category

### Takeaway
Every company that became a category paired three things: (1) a wedge that delivered value in minutes or days with almost no deployment friction (agentless scan, API connect, MSP-deployable agent, a free dev tool, a free personal tier); (2) an external forcing function that put a deadline or checkbox on someone else's desk (a SOC 2 request from a buyer, cloud migration, BEC losses, an insurer's application, a federal SBOM mandate); and (3) a distribution channel the incumbents didn't own (auditors, MSPs, brokers, the cloud marketplace, developers). Public time-to-$100M ARR ranges from ~18 months (Wiz) to ~9 years (Huntress). Fast and slow paths both work, but only the fast ones get the 20x+ scale multiples.

### Cited Findings

**Summary table** (ARR source quality in brackets; "n/d" = not disclosed)

| Company (founded) | $10M ARR | $100M ARR | Later ARR | Wedge | First buyer | Forcing function | Channel |
|---|---|---|---|---|---|---|---|
| Wiz (2020) | n/d | ~18 months after launch [trade] | $350M (May 2024), ~$500M (Jul 2024) [trade]; $1B was the stated target, not confirmed reached | Agentless cloud scan via read-only cloud permissions | Cloud-heavy enterprise CISO | Cloud migration plus alert overload from point tools | Enterprise direct sales plus the AWS Marketplace ($1B lifetime sales in ~4 years) [primary] |
| Vanta (2018) | n/d | FY ending 2024-01-31, "within 5 years of entering the market" [trade quoting PR] | ~$300M (Apr 2026) [scraped, Sacra] | SOC 2 evidence automation | Seed/Series A startup founder or eng lead | Enterprise customers asking for a SOC 2 report | PLG/founder-led, 100+ audit-firm partners, MSP/AWS partner programs [primary] |
| Drata (launched 2021) | n/d | Feb 2025; "$1M to $100M ARR in just 3½ years" [primary, fetched] | — | Same as Vanta | Same | Same | Auditors: "2,500+ auditors supported", "1,000+ strategic partnerships" [primary, fetched] |
| Huntress (2015) | n/d | Sept 2024 [trade]; ~9 yrs from founding (inference) | $250M ARR, +65% YoY, announced Jul 31 2026; $100M to $250M in 22.5 months [trade] | Managed EDR/persistence hunting, deployed by MSPs | MSP serving SMBs | SMB ransomware; cyber-insurance requirements for EDR (inference, not sourced) | MSP-only, then resellers and distributors from 2026 [scraped] |
| Abnormal (2018) | n/d | n/d | >$200M ARR at its Aug 2024 Series D ($5.1B valuation), "in only five years" [primary] | API-based behavioral email security (no MX change) | Enterprise CISO on Microsoft 365 | BEC losses that gateways missed | Enterprise direct; CrowdStrike Falcon Fund is an investor [primary] |
| Chainguard (2021) | ~$5M in FY2023 [scraped] | Projected before end of FY2026 [scraped, Sacra] | $40M ARR FY2025, ~7x YoY [trade, Fortune exclusive Apr 2025 via snippet] | Minimal, CVE-free container images | Platform/security eng at software and regulated orgs | CVE-count pressure, FedRAMP/SBOM/SLSA requirements [scraped] | Developer-led → enterprise; valued at $3.5B (Apr 2025) [trade] |
| Island (2020) | n/d | n/d | ARR "more than doubled each year" [primary PR, Mar 2025]; ~$200M ARR Sept 2026 [scraped, single source] | Enterprise browser replacing VDI/VPN for contractors and BYOD | Large enterprise CIO/CISO | VDI cost, contractor access | Enterprise direct; 450 customers by Mar 2025 [primary] |
| Coalition (2017) | n/a (insurer: GWP, not ARR) | n/a | $650M GWP run rate [trade]; "approaching $1B" GWP and ~110k policyholders [scraped] | Cyber insurance bundled with free external attack-surface scanning ("Active Insurance") | SMB through its insurance broker | The insurance application itself; claims frequency | Insurance brokers. Valued at $5B (Allianz X participating) [trade] |
| Snyk (2015) | n/d | ~Sept 2021 (at its $7.4B round) [trade, Globes]; ~6 yrs | Snyk Code alone >$100M ARR, ~1/3 of company ARR (Oct 2024) [primary] | Free open-source dependency scanner in the developer's workflow | Individual developer, then AppSec | Open-source vuln volume; shift-left | PLG/developer bottom-up → enterprise |
| 1Password (2005) | — | — | >$250M ARR (Sept 2023) [primary]; >$400M later [trade, BetaKit] | Consumer password manager → business | Individual users, then IT/SMB | Credential breaches; remote work | PLG: personal-to-business conversion |
| Tailscale (2019) | n/d | n/d | Revenue growth ">100%" YoY at its $160M Series C (Apr 2025) [trade] | WireGuard mesh VPN, free tier | Individual engineers | Remote work; VPN pain | Bottom-up PLG |
| XBOW (~2024) | n/d | n/d | ARR not disclosed; $120M Series C at >$1B valuation (Mar 2026) [primary, BusinessWire] | Autonomous AI pentester | AppSec/red-team leads | Pentest scarcity and cost; AI-speed attackers | Public proof: #1 US hacker on HackerOne [primary blog] |
| AIUC (2025) | n/d | n/d | Revenue "not disclosed" [trade, fetched]; $15M seed (Jul 2025), $40M Series A led by Ribbit (Sept 15 2026) [trade] | AIUC-1 certification (SOC 2-style for AI agents, ~5,000 adversarial tests) plus insurance up to $50M | AI-agent vendors selling to enterprises (Cursor, Lovable, Harvey, ElevenLabs; KPMG and Intercom Fin certified) [trade] | Enterprise buyers can't approve agent deployments without a trust artifact | Certification-as-channel + insurance |

**Per-case detail and citations**

- **Wiz.** Hit $100M ARR within 18 months of launch, $200M by May 2023, $350M by Feb 2024, and over $500M by mid-2024 [trade/scraped] — [multiples.vc via search](https://multiples.vc/private-comps/wiz); [TechCrunch](https://techcrunch.com/2024/07/30/it-took-some-serious-nerve-for-wiz-to-walk-away-from-googles-23b-offer). Rappaport's employee email after rejecting Google's $23B (Jul 2024): "our next milestones are $1 billion in ARR and an IPO" [trade] — [TechCrunch](https://techcrunch.com/2024/07/15/googles-kurian-approached-wiz-23b-deal-could-take-a-week-to-close-source-says). Google closed the $32B deal on 2026-03-11 [scraped] — [tech-insider](https://tech-insider.org/google-wiz-acquisition-cloud-security-2026/).
  - Wedge: agentless. Customers grant cloud permissions and see their whole architecture "within minutes" [trade] — [Index Ventures](https://indexventures.com/perspectives/cloud-captains-how-assaf-rappaport-and-his-extraordinary-co-founders-built-the-worlds-fastest-growing-company).
  - The team talked to ~100 CISOs before writing code [trade] — [About Amazon](https://aboutamazon.com/news/aws/wiz-startup-assaf-rappaport-tips-for-founders).
  - Rappaport on GTM: "Bring all the signals into one place, reduce the noise, build trust with the developers and the DevOps teams" [trade] — [BankInfoSecurity](https://www.bankinfosecurity.com/wiz-ceo-on-need-to-consolidate-cloud-security-technology-a-21102).
  - Marketplace: "$1 billion in lifetime sales in AWS Marketplace… fastest security ISV in history… in just over 4 years" (blog dated 2025-12-02) [primary, fetched] — [Wiz blog](https://wiz.io/blog/1-billion-aws-marketplace-lifetime-sales).
  - Before Wiz, the founders sold Adallom to Microsoft (inference/common knowledge; not re-sourced here). Repeat founders shortened the CISO trust cycle.
- **Vanta.** Announced surpassing $100M ARR for FY ending 2024-01-31, "within 5 years of entering the market" [trade quoting PR] — [Vanta Series C PR via silicon.co.uk](https://www.silicon.co.uk/press-release/vanta-raises-150-million-series-c-funding-to-fuel-enterprise-expansion-and-ai-innovation). ~$300M ARR in Apr 2026 [scraped] — [Sacra](https://sacra.com/c/vanta/). Product started with SOC 2 and expanded into GRC, vendor risk, Trust Center, questionnaires and AI risk [scraped] — [Sacra](https://sacra.com/research/vanta-at-220m-year/). Over 100 audit firms partner with Vanta, and it runs MSP and AWS-reseller partner programs [primary] — [Vanta partners](https://www.vanta.com/partners/partner-program); [Vanta auditors](https://vanta.com/partners/auditors).
- **Drata.** "$1M to $100M ARR in just 3½ years"; 7,000+ customers; "10,000+ streamlined audits and 2,500+ auditors supported"; frameworks named: SOC 2, ISO 27001, then DORA, ISO 42001, EU AI Act (2025-02-19) [primary, fetched] — [Drata blog](https://drata.com/blog/fy25-momentum).
- **Huntress.** Passed $100M ARR in Sept 2024 [scraped] — [Built In](https://builtin.com/company/huntress/faq/stability-growth); [citybiz](https://www.citybiz.co/article/600898/huntress-hits-100m-in-annual-revenue-ahead-of-likely-ipo-in-2025/). Passed $250M ARR with 65% YoY growth, protecting 270,000+ businesses [trade] — [Pulse2](https://pulse2.com/huntress-surpasses-250-million-in-arr-now-protects-more-than-270000-businesses/). The date (2026-07-31) and the "22.5 months from $100M to $250M" figure come from an aggregator [scraped] — [arr.club](https://www.arr.club/huntress/huntress-surpasses-250m-arr-with-65-growth-year-over-year). It opened to resellers and distributors in 2026, beyond MSPs [scraped] — [Built In](https://builtin.com/company/huntress/faq/stability-growth). $150M Series D at >$1.5B valuation (Jun 2024) [scraped, same].
- **Abnormal.** $250M Series D at a $5.1B valuation; "surpassing $200M in ARR in only five years"; led by Wellington, with CrowdStrike Falcon Fund participating (2024-08-06) [primary] — [Abnormal PR / BusinessWire](https://www.businesswire.com/news/home/20240806031539/en/AI-Native-Human-Behavior-Security-Leader-Abnormal-Security-Announces-250-Million-Series-D-Financing-at-5.1-Billion-Valuation).
- **Chainguard.** $356M Series D at $3.5B (Apr 2025, Kleiner + IVP) [trade] — [Fortune](https://fortune.com/2025/04/23/exclusive-chainguard-secures-356-million-series-d-as-valuation-soars-to-3-5-billion); [GeekWire](https://www.geekwire.com/2025/cybersecurity-startup-chainguard-lands-356m-now-valued-at-3-5b/). ARR grew ~7x to $40M over FY2025, from ~$5M in FY2023; projects >$100M before end of FY2026; then a $280M General Catalyst CVF investment (Oct 2025) [scraped] — [Sacra](https://sacra.com/c/chainguard/).
- **Island.** $250M Series E at $4.8B (Mar 2025); 450 customers since emerging from stealth in Feb 2022; "annual recurring revenue has more than doubled each year" [primary] — [Island PR](https://island.io/press/island-secures-250-million-as-valuation-continues-to-soar-to-nearly-5-billion). ~$200M ARR and a $400M Series F at $6.4B [scraped, single source, unverified] — [cryptobriefing](https://cryptobriefing.com/island-400m-funding-ai-security/).
- **Coalition.** $650M GWP run rate, and "active insurance" (continuous external scanning plus incident response plus coverage) [trade] — [The Insurer](https://theinsurer.com/news/coalition-hits-650mn-gwp-run-rate-and-unveils-active-insurance-model). $250M at a $5B valuation with Allianz X [trade] — [Crunchbase News](https://news.crunchbase.com/cybersecurity/cyber-insurer-coalition-raise/). ~110k policyholders, approaching $1B GWP, and "~70% fewer claims" [scraped, vendor-claimed] — [getperspective.ai](https://getperspective.ai/blog/coalition-active-cyber-insurance-ai-risk-monitoring-conversational-security-assessment).
- **Snyk.** ARR was $100M at the time of its Sept 2021 round [trade] — [Globes](https://en.globes.co.il/en/article-snyk-raises-1965m-at-74b-valuation-1001432564). Snyk Code >$100M ARR, ~1/3 of total, 80% gross margin, 3,100+ customers (Oct 2024) [primary] — [Snyk news](https://snyk.io/de/news/snyks-ai-native-sast-product-passes-100m-in-arr/).
- **1Password.** >$250M ARR, "propelled by rapid B2B growth" (2023-09-19) [primary] — [BusinessWire](https://www.businesswire.com/news/home/20230919527858/en/1Password-Surpasses-250-Million-in-ARR-Propelled-by-Rapid-B2B-Growth). Later >$400M ARR [trade] — [BetaKit](https://betakit.com/we-could-be-public-today-1password-crosses-400-million-usd-arr-milestone/).
- **Tailscale.** $160M Series C led by Accel (2025-04-08); YoY revenue growth >100% [trade] — [The Logic](https://thelogic.co/briefing/tailscale-raises-us160m-series-c-for-workplace-vpn/); [UWaterloo](https://uwaterloo.ca/engineering/news/alumnis-vpn-startup-secures-230m-meet-ai-demands).
- **XBOW.** $75M Series B led by Altimeter, $117M total; "#1 hacker in the United States on HackerOne" [primary] — [XBOW blog](https://xbow.com/blog/series-b); [Help Net Security](https://www.helpnetsecurity.com/2025/06/25/xbow-ai-funding/). $120M Series C (DFJ Growth + Northzone), >$1B valuation (2026-03-18) [primary] — [BusinessWire](https://www.businesswire.com/news/home/20260318258057/en/XBOW-Raises-$120M-to-Scale-its-Autonomous-Hacker).
- **AIUC.** $15M seed led by Nat Friedman's NFDG, with Emergence, Terrain and Anthropic co-founder Ben Mann (Jul 2025) [trade] — [Fortune](https://www.fortune.com/2025/07/23/ai-agent-insurance-startup-aiuc-stealth-15-million-seed-nat-friedman); [Insurance Journal](https://amp.insurancejournal.com/news/national/2025/07/25/833169.htm). The $40M Series A (Ribbit, 2026-09-15), the "roughly 100-page" AIUC-1 reports, and limits "up to $50 million" come from one source, which itself notes the customer names "do not establish how much revenue AIUC generates" [trade, fetched] — [RuntimeWire](https://runtimewire.com/article/aiuc-raises-40m-ai-agent-certification-insurance).

### Inferences
- [inference] **What turns a product into a category:** each one renamed a budget line, not just a feature: CNAPP (Wiz), "trust management"/compliance automation (Vanta, Drata), managed SMB security (Huntress), behavioral email security (Abnormal), secure-by-default images (Chainguard), enterprise browser (Island), active insurance (Coalition). Each then expanded horizontally from the wedge within 2-3 years (Vanta SOC 2 → GRC/vendor risk/AI risk; Snyk SCA → Code SAST, now ~1/3 of ARR). A wedge that never expanded stayed a feature.
- [inference] **A forcing function works when someone other than the buyer sets the deadline:** an enterprise customer demanding a SOC 2 report (Vanta/Drata), an insurer's application (Coalition, and the EDR pull behind Huntress), federal SBOM/FedRAMP rules (Chainguard). For AI security in 2026-27 the analog is enterprise procurement asking "is your agent certified/insured?" That's exactly AIUC's bet, and it's untested at revenue level.
- [inference] **Time-to-value was always minutes, not months.** That's what let a 10-person sales team produce ~$100M ARR in 18 months at Wiz.

### Gaps
- No public time-to-$10M ARR for any case. Companies don't announce it.
- Wiz ARR at the Google close (Mar 2026) is unconfirmed. Whether it reached $1B is not sourced.
- XBOW, AIUC, Tailscale and Abnormal's $100M date: no ARR figures found.
- Huntress's insurer-driven demand is plausible but not sourced.
- Coalition GWP above $650M is scraped only.
- Island's ~$200M ARR is single-source.
- I did not get primary founder podcast quotes beyond the Rappaport material above.

---

## Q2. What separates category creators from features that got bundled (2024-2026 AI-security examples)

### Takeaway
Between 2024 and 2026, nearly every pure-play "LLM firewall / prompt-injection guardrail / model scanning" startup was bought as a feature for $50M-$650M, usually 2-3 years after founding: Robust Intelligence, Protect AI, Prompt Security, Lakera, CalypsoAI, Aim, Apex, Pangea, SPLX. The survivors either owned a data layer the incumbents lacked (Cyera, data security for AI, $12B), owned an autonomous labor substitute with public proof (XBOW, >$1B), or owned a trust artifact, i.e. certification plus insurance (AIUC).

### Cited Findings
- **Bundled (AI-security tuck-ins, 2024-2026):**
  - Cisco/Robust Intelligence ~$400M (Aug 2024) [trade] — [Calcalist](https://calcalistech.com/ctechnews/article/rjgsb5npa); [SiliconANGLE](https://siliconangle.com/2024/08/27/cisco-snaps-ai-model-data-security-startup-robust-intelligence/).
  - Palo Alto/Protect AI: total consideration **$634.5M** ($607.4M cash + $27.1M replacement awards), closed 2025-07-22 [primary, PANW 10-K via search snippet] — [PANW 10-K FY2025](https://www.sec.gov/Archives/edgar/data/1327567/000132756725000027/panw-20250731.htm); [PANW PR](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-completes-acquisition-protect-ai/). Protect AI was founded in 2022 and valued at ~$400M at its Aug 2024 Series B [trade] — [Bloomberg Law](https://news.bloomberglaw.com/private-equity/samsung-joins-funding-for-ai-startup-valued-at-400-million).
  - SentinelOne/Prompt Security ~$250M cash and stock (Aug 2025); Prompt was ~2 years old on a $5M seed [trade] — [Dark Reading](https://darkreading.com/endpoint-security/sentinelone-acquires-ai-startup-prompt-security); Globes reported $300M — [Globes](https://en.globes.co.il/en/article-1001518079). The sources conflict.
  - Check Point/Lakera: press reported ~$300M (Sept 2025) [trade] — [SecurityWeek](https://www.securityweek.com/check-point-to-acquire-ai-security-firm-lakera/); [Globes](https://en.globes.co.il/en/article-1001521951). A secondary site claims Check Point's FY2025 20-F shows total consideration of ~$201.8M ($150.1M goodwill, $44M core tech) [scraped, unverified; I did not read the 20-F] — [tech-insider](https://tech-insider.org/lakera-vs-prisma-airs-vs-cisco-ai-defense-2026/).
  - F5/CalypsoAI $180M (Sept 2025) [primary] — [F5 PR](https://f5.com/company/news/press-releases/f5-to-acquire-calypsoai-to-bring-advanced-ai-guardrails-to-large-enterprises); [CyberScoop](https://cyberscoop.com/f5-to-acquire-ai-security-firm-calypsoai-for-180-million/).
  - Cato/Aim Security ~$300-350M (PitchBook est. $375M) [trade] — [Globes](https://en.globes.co.il/en/article-1001520614); [Calcalist](https://www.calcalistech.com/ctechnews/article/7pzhe3mrd).
  - Tenable/Apex: $47.8M total consideration per Tenable SEC filing [primary via snippet], vs ~$100-105M in press [trade] — [Tenable 10-K FY2025](https://www.sec.gov/Archives/edgar/data/1660280/000166028026000005/tenb-20251231.htm); [Calcalist](https://www.calcalistech.com/ctechnews/article/6wcqhdv35). Press figures overstate filed consideration (inference: earnouts or retention excluded).
  - CrowdStrike/Pangea $260M (Sept 2025) → became its "AI Detection and Response" (Dec 2025) [trade] — [BankInfoSecurity](https://www.govinfosecurity.com/crowdstrike-buys-pangea-for-260m-to-guard-enterprise-ai-use-a-29480); [SecurityWeek](https://www.securityweek.com/crowdstrike-to-acquire-pangea-to-launch-ai-detection-and-response-aidr/).
  - Zscaler/SPLX (Nov 2025), undisclosed price [primary] — [Zscaler IR](https://ir.zscaler.com/node/15336).
- **Survivors (AI-native, independent):**
  - Cyera: $600M at a $12B valuation, led by Evolution Equity (2026-06-11); "tripled its ARR three years running"; valuation up 4x in 18 months; >$2B total raised [trade, fetched] — [FinTech Global](https://fintech.global/2026/06/11/600m-raise-propels-cyera-to-ai-security-leadership/). Earlier "grown revenue 26x" in 2 years, 2025-03-04 [primary, fetched] — [Cyera PR](https://www.cyera.com/press-releases/cyera-breaks-world-record-as-the-fastest-growing-data-security-company-in-history). $400M raise Jan 2026 framed as "AI security demand" [primary] — [Cyera PR](https://www.cyera.com/press-releases/cyera-raises-400m-to-meet-rapidly-growing-demand-for-ai-security-among-enterprises).
  - XBOW (>$1B, above).
  - AIUC (above).

### Inferences
- [inference] **Bundling pattern.** Guardrails, prompt-injection filters and model scanners sit *inline on a path someone else already owns*: the SASE proxy (Cato, Zscaler), the WAF/ADC (F5), the endpoint/browser agent (SentinelOne, CrowdStrike), the NGFW (Check Point, Palo Alto). The incumbent already has the traffic and the customer, so the startup's only asset is detection logic, and that's what gets bought, at roughly $50-650M. **Founded 2022-23, sold 2025: about 2-3 years to a feature exit.**
- [inference] **Survivor pattern.** The survivors own something the platform can't easily absorb: a system of record over data (Cyera), labor substitution measurable in public (XBOW's HackerOne rank), or a third-party trust artifact that only works if it's independent of the vendor being judged (AIUC's certification plus insurance; an incumbent can't certify itself). Independence is structurally un-bundleable. That is the strongest argument for an insurer/auditor-led wedge.
- [inference] **For a 2026-27 entrant, a prompt-injection firewall is now a bundled feature at every major platform** (PANW Prisma AIRS via Protect AI, CrowdStrike AIDR via Pangea, SentinelOne via Prompt, Check Point via Lakera, F5 via CalypsoAI, Cato via Aim, Zscaler via SPLX, Cisco AI Defense via Robust Intelligence). Entering that layer is entering a feature market.

### Gaps
- Revenue at exit for any of the AI-security tuck-ins wasn't found, so revenue multiples on them can't be computed. Price vs total raised is the only comparable.
- The Check Point 20-F figure is unverified (scraped).
- The Prompt Security price conflicts ($250M vs $300M).

---

## Q3. Role of insurers, auditors, MSPs and cloud marketplaces as distribution

### Takeaway
Each third-party channel compressed CAC by making someone else's mandate do the selling. Auditors turned a SOC 2 demand into referrals (Vanta: 100+ audit firms; Drata: 2,500+ auditors supported). MSPs aggregated SMBs that direct sales can't reach (Huntress: 270k businesses). Insurers made scanning the price of coverage (Coalition). Cloud marketplaces let enterprises spend pre-committed cloud budget (Wiz: $1B lifetime on AWS Marketplace).

### Cited Findings
- **Auditors.** Vanta lists 100+ partner audit firms and an auditor partner program [primary] — [Vanta](https://vanta.com/partners/auditors). Drata: "10,000+ streamlined audits and 2,500+ auditors supported" [primary, fetched] — [Drata](https://drata.com/blog/fy25-momentum).
- **MSPs.** Huntress built MSP-first, then added resellers and distributors in 2026 and claims "20,000+ sellers" [scraped] — [Built In](https://builtin.com/company/huntress/faq/stability-growth). 270,000+ businesses protected at $250M ARR [trade] — [Pulse2](https://pulse2.com/huntress-surpasses-250-million-in-arr-now-protects-more-than-270000-businesses/). Vanta also runs an MSP/service-partner program [primary] — [Vanta MSP](https://www.vanta.com/msp).
- **Insurers.** Coalition bundles continuous external scanning with the policy and alerts policyholders when exposure changes [trade] — [The Insurer](https://theinsurer.com/news/coalition-hits-650mn-gwp-run-rate-and-unveils-active-insurance-model). AIUC pairs certification with up to $50M in coverage [trade] — [RuntimeWire](https://runtimewire.com/article/aiuc-raises-40m-ai-agent-certification-insurance). Allianz X invested in Coalition [trade] — [Crunchbase News](https://news.crunchbase.com/cybersecurity/cyber-insurer-coalition-raise/).
- **Cloud marketplaces.** Wiz: "$1 billion in lifetime sales in AWS Marketplace… just over 4 years" [primary, fetched] — [Wiz](https://wiz.io/blog/1-billion-aws-marketplace-lifetime-sales).
- **Strategic investors as channel.** CrowdStrike Falcon Fund invested in Abnormal [primary] — [Abnormal PR](https://www.businesswire.com/news/home/20240806031539/en/AI-Native-Human-Behavior-Security-Leader-Abnormal-Security-Announces-250-Million-Series-D-Financing-at-5.1-Billion-Valuation).

### Inferences
- [inference] Auditor and insurer channels only work when there is a **recognized artifact** (a SOC 2 report, a policy). AIUC-1 is an attempt to create the artifact for AI agents. If an AIUC-1-style standard is adopted by procurement, the companies that automate evidence for it inherit the Vanta/Drata playbook (ISO 42001 and the EU AI Act already appear on Drata's framework list).
- [inference] Marketplaces don't create demand. They remove procurement friction once a CISO already wants the product. A late-stage accelerant, not a wedge.
- [inference] Connects to the WARRANT diligence (17-, sections 3 and 6): its conclusion that the insurer/underwriter channel is "the only plausible moat" matches the Coalition and AIUC pattern. Neither, though, has shown public evidence of premium credit tied to evidence quality.

### Gaps
- No public data on what share of Vanta/Drata new ARR is auditor-sourced.
- No public data on Coalition's premium differential for scanned vs unscanned clients.
- No sourced evidence that insurers mandated EDR and drove Huntress demand.

---

## Q4. 2025-2026 security M&A and funding multiples (scale vs tuck-in)

### Takeaway
Two distinct markets. **Scale platforms ($200M+ ARR, ~50% growth) fetch ~20-23x ARR** (Dragos, Armis), and Wiz implies far higher on a forward basis. **AI-security tuck-ins clear at $50M-$650M absolute prices** with no disclosed revenue, which looks like team-plus-tech pricing. 2025 was a record M&A year ($102B across 398 deals, per Momentum Cyber), and funding was the strongest since 2021 ($13.97B, per Pinpoint).

### Cited Findings

**Scale deals**

| Deal | Price | Revenue basis | Multiple | Tier |
|---|---|---|---|---|
| Google/Wiz (ann. Mar 2025, closed 2026-03-11) | $32B | ~$500M ARR mid-2024; $1B target | ~32x on the $1B target; ~64x on mid-2024 ARR [inference] | trade/scraped |
| Palo Alto/CyberArk (ann. Jul 2025, closed 2026-02-11) | ~$25B ($45 cash + 2.2005 PANW sh per share) | not gathered | not computed | primary (PANW 8-K/10-Q) + trade |
| ServiceNow/Armis (closed 2026-04-20) | $7.75B | ~$340M ARR | ~22.8x | trade (from 17-) |
| Accenture/Dragos + runZero + NetRise (ann. 2026-06-18) | $4.175B | ~$208M ARR | ~20.1x | primary (from 17-) |
| CrowdStrike/SGNL (Jan 2026) | ~$740M | n/d | n/d | trade |

**AI-security and small tuck-ins**

| Deal | Price | Tier |
|---|---|---|
| Palo Alto/Protect AI | $634.5M | primary (10-K) |
| Cisco/Robust Intelligence (2024) | ~$400M | trade |
| Cato/Aim | $300-375M | trade |
| Check Point/Lakera | ~$300M press; ~$201.8M per a second-hand report of the 20-F | trade / scraped |
| CrowdStrike/Onum | $290M | trade |
| CrowdStrike/Pangea | $260M | trade |
| SentinelOne/Prompt | $250M (Globes: $300M) | trade |
| F5/CalypsoAI | $180M | primary |
| Tenable/Apex | $47.8M filed (~$100M press) | primary snippet / trade |
| Zscaler/SPLX; CrowdStrike/Seraphic | undisclosed | primary |

- Wiz: [tech-insider](https://tech-insider.org/google-wiz-acquisition-cloud-security-2026/); [TechCrunch](https://techcrunch.com/2024/07/30/it-took-some-serious-nerve-for-wiz-to-walk-away-from-googles-23b-offer).
- CyberArk: terms and closing [primary] — [PANW 8-K exhibit](https://www.sec.gov/Archives/edgar/data/1327567/000119312526045600/d40626dex991.htm); [CRN Asia](https://www.crnasia.com/news-network/2026/palo-alto-networks-completes-25b-acquisition-of-cyberark-for-identity-security-push); [Times of Israel](https://www.timesofisrael.com/in-second-biggest-exit-in-israeli-history-palo-alto-buys-cyberark-for-25-billion/).
- SGNL ~$740M; Pangea and Onum in 2025; Seraphic agreement in 2026 [trade] — [RCP Mag](https://rcpmag.com/articles/2026/01/12/crowdstrikes-acquisition-of-sgnl.aspx); [privsource](https://www.privsource.com/acquisitions/deal/crowdstrike-to-acquire-seraphic-security-n8SNnD).
- Onum $290M [trade] — [Techleap](https://finder.techleap.nl/news/feed/crowdstrike-acquires-onum-for-290m-1).
- **Market totals:**
  - Momentum Cyber 2025: $102B disclosed M&A value across 398 transactions (+294% value, +21% volume YoY); 8 deals >$1B, 38 >$100M; strategics deployed 92% of capital [primary, via snippet] — [Momentum Cyber](https://momentumcyber.com/momentum-cyber-releases-2025-cybersecurity-almanac/).
  - Pinpoint Search Group 2025: $13.97B across 392 rounds vs $9.5B / 304 in 2024 (+47%); 2021 peak was $20.6B [trade] — [SecurityWeek](https://www.securityweek.com/cybersecurity-firms-secured-14-billion-in-funding-in-2025/); [MSSP Alert](https://www.msspalert.com/news/ai-identity-drive-surge-in-cybersecurity-investments-pinpoint).
  - "AI security startup ecosystem raised $8.5B across 175 companies" (Jan 2024-Dec 2025) [scraped, attribution unclear] — [softwarestrategiesblog](https://softwarestrategiesblog.com/tag/funding-trends/).
- Small-company SaaS M&A median EV/Rev ~3.1x (Mar 2026) is carried from Berkshire 2026-08-15 via 17- (not re-verified here).
- **Private valuations as funding comps:**
  - Cyera $12B (Jun 2026) [trade]
  - Island $4.8B (Mar 2025) [primary]; $6.4B [scraped]
  - Abnormal $5.1B at >$200M ARR (~25x ARR) [primary + inference]
  - Chainguard $3.5B at $40M ARR (~88x trailing ARR) [trade/scraped + inference]
  - Coalition $5B [trade]
  - XBOW >$1B [primary]

### Inferences
- [inference] **AI tuck-in price ≈ 3-10x total capital raised, not a revenue multiple.** Prompt: ~$250M on a ~$5M seed plus later rounds. Protect AI: $634.5M vs a ~$400M last-round valuation (~1.6x step-up). A 2026 AI-security startup headed for a tuck-in should model a $150-650M outcome, reached in 2-3 years.
- [inference] **The 20x+ multiple needs $200M+ ARR at ~50% growth.** Of the AI-native cohort, only Cyera is plausibly there publicly.
- [inference] **Acquirers are now saturated on guardrails.** PANW, CRWD, S, CHKP, FFIV, ZS, Cato and Cisco all own one. The next tuck-in wave (inference, unverified) is more likely in agent identity/authorization (SGNL-type; CyberArk's "human, machine, and agentic" framing), AI data security, and autonomous offense/validation.

### Gaps
- CyberArk revenue/ARR at signing wasn't gathered, so no multiple.
- Wiz ARR at close is unknown, so its true multiple is unknown.
- Cisco 2025-26 security deals beyond Robust Intelligence weren't found in this pass.
- ServiceNow security deals other than Armis weren't checked.
- Momentum Cyber EV/revenue multiples sit behind the full report (not extracted).
- The Software Analyst newsletter wasn't reached.
- The Accenture/Dragos close is unconfirmed (per 17-).

---

## Q5. How fast have AI-native security companies founded 2023-2025 reached ARR milestones?

### Takeaway
Publicly, almost none disclose absolute ARR. The disclosed signals are growth multiples (Dropzone 11x ARR in 2025; Cyera 3x/yr for three years) and valuations (XBOW >$1B within ~2 years). The fastest *disclosed absolute* AI-era security ramps belong to companies founded 2020-21 (Cyera, Chainguard), not 2023-25. For 2023-25 foundings, the dominant outcome so far is a feature exit in 2-3 years, not a public $100M ARR milestone.

### Cited Findings
- **Dropzone AI (AI SOC analyst):** "11x ARR growth" in 2025, ">370% net revenue retention", 35+ new customers, $37M Series B; absolute ARR not disclosed [primary] — [BusinessWire](https://www.businesswire.com/news/home/20260115943406/en/Dropzone-AI-Closes-2025-with-11x-ARR-Growth-Fortune-Cyber-60-Recognition-and-%2437M-Series-B).
- **Cyera (founded 2021):**
  - "grown revenue 26x" in 2 years (Mar 2025) [primary, fetched] — [Cyera](https://www.cyera.com/press-releases/cyera-breaks-world-record-as-the-fastest-growing-data-security-company-in-history)
  - "tripled its ARR three years running" (Jun 2026) [trade, fetched] — [FinTech Global](https://fintech.global/2026/06/11/600m-raise-propels-cyera-to-ai-security-leadership/)
  - $150M ARR as of May 2026 [scraped, search-summary only, unverified]
- **XBOW:** >$1B valuation by Mar 2026, ARR undisclosed [primary].
- **AIUC (2025):** $55M raised, revenue undisclosed [trade].
- **Chainguard (2021):** ~$5M → $40M ARR FY2023 → FY2025 [scraped/trade].
- **Prompt Security (~2023):** sold at ~2 years old for ~$250M [trade] — [Dark Reading](https://darkreading.com/endpoint-security/sentinelone-acquires-ai-startup-prompt-security).

### Inferences
- [inference] Absent ARR disclosure, the 2023-25 cohort's speed shows up in time-to-exit: ~2-3 years to a $180-650M tuck-in.
- [inference] Wiz's 18-month benchmark has not been publicly matched by any AI-security startup founded 2023-25.
- [inference] Growth multiples like "11x" from a small base are uninformative without the base. Treat them as marketing until an absolute figure appears.

### Gaps
- No primary absolute ARR found for 7AI, Noma, Aikido, Zenity, Torq or other 2023-25 AI-native security companies. These are named in searches but unsourced here.
- No Crunchbase/PitchBook ARR data accessible.
- The Software Analyst newsletter's AI-security ARR tracking was not reached.
