# WARRANT: fact pack (clerk, round 1, 2026-11-04)

Facts only: no opinion, no vote. Web sources were read on 2026-11-04. Repo sources are cited by path, and the bracketed numbers point to the Sources list at the end. Tiers: **primary** (a regulator, or a vendor's own page), **trade** (law-firm alerts, trade press), **scraped** (aggregators and search summaries), **internal** (repo desk research, which has had zero buyer contact). Lines marked `UNSOURCED` are assumptions or inferences with no primary source behind them.

---

## 1. Competitors and substitutes

### Products and services that sell to the same buyer

| Name | URL | What it does (CRA-relevant) | Price (public?) | Funding / scale | Source |
|---|---|---|---|---|---|
| **CVD Portal** (Porta Regulus B.V., Amsterdam) | https://cvdportal.com/pricing | Art. 14 24h/72h/14d workflow and an SRP-ready package. Submission is manual because ENISA has no API. AI-assisted triage on Enterprise only. **No tier offers human-run triage.** | Free €0. Reporting **€99/mo** (€1,188/yr). Compliance **€299/mo** (€3,588/yr; 3 products, then €99/mo each). Enterprise by quote (25 products, AI triage, account manager) | No round found (self-funded "as far as I can tell") | [23] primary, re-read 11-04; [7] |
| **Finite State** | https://www.finitestate.io/cra | Hybrid platform plus team. It "ranks findings by reachability and exploitability", "filters to weaponized vulnerabilities", "drafts the notifications against the reporting clocks" and produces "evidence packages for supplier remediation". The page lists the Article 14 determination under **"What stays yours"**. Remediation and SRP filing stay with the customer. Its press release says customers can establish "within minutes whether an actively exploited vulnerability is present and reachable in a product". One named customer: Quectel | Not public ("Contact Sales") | ~$69.5M over 6 rounds; latest $20M, 2024-03 | [24] primary; [25] trade (vendor PR); [51] scraped |
| **ArmorCode** (ASPM) | https://www.armorcode.com/cyber-resilience-act-cra | CRA notification status fields, deadline orchestration for 24h/72h/14d, exploit-aware prioritisation, SBOM and VEX, and "Anya" agentic AI (2026-06-17). Named buyer: Wabtec's CPSO | Not public | $40M Series B (2023-12). A further $16M round reported 2026-03-04. Totals of $81M or $83.5M depending on the source | [7]; [37] trade; [36] scraped |
| **Drata** (GRC) | https://drata.com/blog/introducing-eu-cyber-resilience-act-support | CRA framework covering 22 Annex I requirements and describing Art. 14 timelines (2026-09-29). Doesn't mention ENISA or VEX | Not public | Scale not looked up. Acquired SafeBase for $250M in 2025-02 (search summary) | [44] primary via [7]; [10] |
| **Anchore Enterprise** | https://docs.anchore.com/current/docs/quickstarts/eucra/ | KEV policy gates, plus a VDR/VEX evidence export "suitable for" the SRP | Not public | Not looked up | [45] primary via [7] |
| **Aikido** (incl. Root) | https://help.aikido.dev/compliance-and-reporting/cra-compliance | KEV/exploit filter and free KEV backports via Root. States that it "does not submit reports to ENISA or your CSIRT" | Free tier exists | Root deal 2026-06-30 ("$70M" in 18-'s table; the figure's meaning isn't stated) | [46] primary via [7] |
| **CRACI** (Helsinki) | https://techfundingnews.com/craci-cyber-resilience-act-compliance/ | Component tracking, vulnerability monitoring and CRA documentation. "Pre-launch" per one source | Not public | **€1.4M pre-seed**, led by Lifeline Ventures (reported 2026-05-19) | [30] trade |
| **Test of Things** (Finland) | https://www.pulse.bot/entrepreneurship/news/finnish-startup-test-of-things-lands-12-million-pre-seed-to-automate-connected-device-security-def275da-70d6-42b9-b708-7b667eb0d21d | AI-automated IoT security testing and compliance | Not public | **€1.2M pre-seed** (reported 2026-03-31) | [31] scraped |
| **Kunnus, CRA Evidence, Verimu, Attestra** | via 18- [27]–[31] | Partial CRA workflows: ENISA notification support, VEX automation, KEV email alerts. Attestra is an EU-funded consortium running 2025-01 to ~2026-12 | Kunnus: free trial. Others not public | Attestra €2.87M EU-funded | [7] (trade/scraped) |
| **Hitachi Systems Engineering Service + Covalent** (Japan) | https://prtimes.jp/main/html/rd/p/000000003.000171713.html | Joint offer to manufacturers, announced 2026-09-10: build and *operate* PSIRT systems, with "continuous operational support including vulnerability monitoring and incident response". Hitachi SES cites 24/7/365 managed-ops experience. Doesn't specifically describe Art. 14 triage or reporting | Not public | Not stated | [32] primary (vendor PR) |
| **CRA consultancies and test houses** (Yarix, TÜV NORD, Secure-IC PSIRT Service) | https://www.yarix.com/Consulting/Cyber-Resilience-Act/Cyber-Resiliece-Act-Services ; https://www.secure-ic.com/?p=12091 | CRA consulting covering vulnerability handling and incident reporting (Yarix). Vulnerability-management process assessments (TÜV NORD). A PSIRT service aligned to IEC 62443 / ISO 21434 (Secure-IC; the page doesn't mention the CRA) | Not public. 22- found "no public price" for TÜV, SGS, DEKRA or the Big 4 | Not looked up | [33] [34] search-result level; [52] via [10] |
| **VDP / bug-bounty platforms** (HackerOne, Bugcrowd) | https://www.vendr.com/marketplace/hackerone | Vulnerability intake and disclosure programmes (adjacent, not Art. 14) | HackerOne median **$41.5k/yr** (range $19.8k–$129.9k, 316 purchases). Bugcrowd VDP $10–30k/yr | Not looked up | [41] scraped via [10] |
| **Fractional CISO** | https://www.gofractional.com/insights/rates/ciso | Hourly or retainer security leadership | **$200/h median**; retainers $3k–25k/mo | n/a | [42] scraped via [10] |

### What makers do with no product at all
- **They file it themselves, by hand.** ENISA's SRP has "no Application Programming Interface (API) … at the initial release". Each manufacturer has one Primary Assigned Representative and up to 20 Secondary ARs, each with a personal EU Login account and MFA (FAQ 9 and 15, FAQ updated 2026-10-15) [22]. FAQ 30 says the platform "supports only mandatory notifications submitted by manufacturers". The FAQ doesn't address a third party or service provider submitting on a maker's behalf [22].
- **The regulator's own costing of doing it in-house:** EUR 4,410 one-off plus **EUR 630/yr per manufacturer** for reporting. That is about 22 hours a year at the IA's ~EUR 29/h staff rate [39] primary, via [10]. (The hours conversion is 22-'s arithmetic.)
- **EU-subsidised help:** the "SECURE" Digital Europe open call funds EU SMEs to build CRA capacity [38]. The clerk saw this as a search-result title only and didn't read it.

---

## 2. Market size

Bottom-up figures come from 22-cra-sizing-exit.md [10] (desk work, 2026-10-04, zero buyer contact) unless another source is tagged. The clerk did not re-derive them.

**Buyers (count)**
- Bound population: **615,272 manufacturers/products**, 99.58% SMEs, so ~2,584 large firms. The IA says the count "may be overestimated" [39] primary.
- EU makers by size band, from Eurostat SBS counts (primary) × a per-sector "digital share" that is an `UNSOURCED` assumption:
  - medium (50–249 staff): 6,100–10,700, base ~8,400;
  - large (250+): ~2,400 base [50], [10].
- No dedicated PSIRT: medium 70–90% (base 80%, **~6,700**) and large 30–60% (base 45%, **~1,070**). `UNSOURCED`: these are inferences on two proxies, ETSI 2022 (~20% had a public reporting channel) and the ENISA SME survey (n=194, which ENISA says is not representative) [49], [10].
- Non-EU makers selling into the EU: **no count exists**. 22- assumes 0.5–1.5x the EU count and calls it "invented scaffolding". `UNSOURCED`.
- Micro and small firms are exempt from fines for missing the 24h early warnings (Art. 64(10)). Medium firms get no relief [48] primary mirror, via [10].

**Spend per buyer**
- Public anchors:
  - CVD Portal: €1,188/yr and €3,588/yr [23] primary;
  - HackerOne: $41.5k/yr median [41] scraped;
  - Commission IA: EUR 630/yr reporting cost [39] primary.
- ACVs assumed for a done-for-you service: EU device maker (50–250 staff) **EUR 15–40k, base 25k**; non-EU software maker (250–1,000 staff) **$40–100k, base 60k**. `UNSOURCED` [10].

**Buyers × spend**
- SAM if every no-PSIRT target bought: **EUR ~130M / ~400M / ~1.4bn** (low / base / high), about **$150M / $460M / $1.6bn**. This is derived from the inputs above, so it inherits their `UNSOURCED` assumptions [10].
- The regulator cross-check: EUR 630 × 615,272 ≈ **EUR 0.39bn a year in total reporting cost, across every maker of every size** [39] primary. 22-'s base SAM equals about 100% of that.
- 22-'s "realistic" slice is **~$115–290M**. It assumes 5–15% of the IA's EUR 13.13bn secure-development cost recurs as vulnerability handling, and that an outsourced service captures 10–30% of that. `UNSOURCED` [10].
- Year-3 SOM for a founder-led service: ~EUR 0.65M revenue (~$0.75M), range EUR 0.15–1.3M. `UNSOURCED` [10].
- Exit comps:
  - services firms under $1M revenue sell at 0.7–1.2x revenue (CT Acquisitions broker report) [43] trade/scraped;
  - small SaaS sells at 3.3x;
  - 22-'s EV centre is **~$1.5M**. `UNSOURCED` [10].

**Event rate (how often the buyer needs it)**
- CISA KEV added **245 entries in 2025, across 99 vendors and 151 products** (Microsoft 39), and 249 in 2026 up to 10-02 [40] primary, counted in [10].
- VulnCheck counted 422 exploited CVEs in 2025 [10] trade.
- Per maker: ~0–5 Art. 14 filings a year and ~2–40 "is it in our build?" judgments a year. `UNSOURCED` [10].
- **Third-party components.** The Commission's final CRA guidance was published 2026-07-27. Hogan Lovells reads it as saying a report "is required only where the vulnerability is actively exploited in that manufacturer's product". If the code isn't reachable or exploited, no Art. 14 report is due, though handling and upstream-reporting duties still apply [26] trade. ENISA FAQ 14 defers to Commission FAQ §5.4 and to guidance C(2026) 5252 para 218 [22]. The clerk did not read the Commission text itself. 22- had listed confirmation of this strict reading as a "kills it faster" item, because it pushes filings toward zero [10].
- **Filings to date:** ENISA publishes no count of SRP notifications or registered manufacturers since launch [21], [22].

---

## 3. Closest failed attempt

- **No CRA-specific failure found.** The reporting duty is 54 days old (2026-09-11 to 11-04). No search turned up a shut-down CRA vendor.
- **Nearest external analogue: Deeplight Systems (Milwaukee).** It sold security services and a data-aggregation tool to IoT manufacturers, and announced its shutdown in September 2019. The stated reason was "a lack of early-stage funding". The CEO added: "We also didn't have the technical expertise due to a lack of funding." The article says its pricing "couldn't work for small and midsize businesses" (paraphrased by the fetcher) [35] trade (local business press, 2019-09-30).
- **WARRANT's own dead wedges (internal):**
  - It "moved from SMB to maritime, then to enterprise, then to CRA in 48 hours (MEMORY 10-02 to 10-04), on zero conversations" (chairman dissent, verbatim) [5].
  - Maritime was rejected 5–0 on four grounds: 3.8 vessels per owner, a ~$200M slice, ~3x tuck-in exits (~$2.2M EV), and the Das pending patent family [5].
  - AI coding-agent CI/CD security was dropped at H17 −5.60 (Pillar, GitHub Agentic Workflows, Aikido) [7].
  - Distribution-advantaged security in Auctus's segments read H19 CONTRADICTED [11].
- **The GDPR deadline as an analogue:** no sourced data found on post-deadline shutdowns of compliance vendors.

---

## 4. Timing: what changed in the last 24 months

- **The law.** The CRA is Regulation (EU) 2024/2847. Under Art. 71, "Article 14 shall apply from 11 September 2026", and the Regulation applies from 11 December 2027. POSITIONING.md read this on the SpringLex mirror on 2026-10-13; EUR-Lex returned an empty page to the fetcher [14], [47]. Law-firm alerts confirm reporting went live on 2026-09-11 [27]. The entry-into-force date (December 2024) is implied by "21 months" in search summaries; the clerk did not verify it. `UNSOURCED`.
- **The deadlines (Art. 14):** an early warning within 24h of awareness, a notification at 72h, and a final report within 14 days of a fix or mitigation being available [10], [14], [27].
- **The fine ceiling** for breaching Annex I, Art. 13 or Art. 14 is EUR 15M or 2.5% of worldwide turnover [48] primary mirror, via [10]. Enforcement actions to date were not searched.
- **The platform.**
  - ENISA's SRP launched on 2026-09-11 [28], [29].
  - It was upgraded to v1.2.1 on 2026-10-20, with a new process for inviting Secondary ARs [21] primary.
  - The FAQ was updated on 2026-10-15, still with no API at initial release [22].
- **The guidance.** The Commission's final guidance (2026-07-27) gives no retroactive duty for vulnerabilities known before 09-11 and takes the strict third-party-component reading [26] trade.
- **The supply side, in the same window:**
  - ArmorCode's CRA module (2026-06-17) and its $16M round (2026-03);
  - Test of Things pre-seed (2026-03) and CRACI pre-seed (2026-05);
  - Finite State's managed CRA service and Hitachi SES + Covalent's PSIRT operations offer (both 2026-09-10);
  - Drata's CRA framework (2026-09-29) [7], [30], [31], [32], [36].
- **AI triage is already shipping** at the incumbents: ArmorCode "Anya", CVD Portal Enterprise "AI-assisted triage", Finite State's reachability/exploitability ranking [7], [23], [24].

---

## 5. The founder (repo files only)

**Live bets and how compass.md ranks them**
- compass.md was refreshed 2026-06-20, with the next refresh due 2026-09-18 [3]. The chairman reads it as "46 days overdue since the Sep-18 due date" [17].
- Its bet: "Alt. Ego (the biggest bet), Auctus (the cashflow engine), a 4.0 sophomore year, and a high-performance body" [3].
- Its 90-day test: "Auctus is on its weekly ramp (toward 15 qualified calls/wk) AND Alt. Ego's Instagram reach is climbing" [3].
- **WARRANT does not appear in compass.md** [3].
- CLAUDE.md §1: "Alt. Ego is the biggest bet; Auctus Systems & Ops is the cashflow business". The career target is S&T. He is an Investment Banking Intern at Acquisition Network [4].
- **Auctus:**
  - "0 qualified calls/wk vs 15/wk target (Oct-15 expired)", the 13th consecutive weekly miss [17];
  - funnel "1,428 sourced / 250 contacted / 0 meeting / 0 won" [17];
  - registry (10-07): "Zero paying clients. Stanton lost" [2];
  - Auctus kill check 2026-12-01 [2].
- **Alt. Ego:**
  - registry (10-07): "Friends beta on Render. 7-day funnel: 42 views, 15 starts, 6 completes" [2];
  - Pitch Council KILL, 1–6, on 2026-10-08 [2];
  - "0 reach/wk, Day 96 halt" [17].
- **Other ventures on the same 2026-12-15 check date:** Holdfast (co-founder memo or IRB protocol) and defense-intel/MUSTER (which shares WARRANT's founder account and its NO-READ) [2]. The registry holds 25 venture entries [2].

**Time commitments**
- Five courses in Fall 2026 (ECON1403, BITM2701, Calculus with Kahl, PHIL1125, PHYS1001) [18]:
  - Thanksgiving recess 11-26/27;
  - last day of classes 2026-12-14;
  - **reading day 2026-12-15, the same date as WARRANT's kill check**;
  - finals 12-16 to 12-22.
- This conflicts with CLAUDE.md §1, "Currently on semester break, so no coursework load" [4].
- Auctus calls are Fri and Sat by policy; Mon–Thu is marketing [17].
- S&T deadlines this week: SIG 11-04 and State Street 11-05 [17].
- "The gym non-negotiable has been missed 11+ consecutive days" [17].
- "Kenneth's hours aren't logged" [5] (Unresolved #5), [10].

**Track record relevant to this venture**
- PITCH: "Not a security operator" [1]. The 22- bear case: "the CEO is a part-time freshman with two other ventures" [10].
- **WARRANT buyer conversations: 0** [1], [2].
- **The distribution channel he chose for WARRANT:** one founder account on X (new), LinkedIn and Instagram, window 10-14 to 10-27 [6].
  - All 5 launch logs hold 0 rows, and `posts.csv` has only its header [15].
  - score.py reads **NO-READ**: 0 impressions, 0 link clicks, 0 signups, 0 qualified signups, reason "validity floor not met" [15].
  - Posting "can't be verified from the box" (no Instagram token; the LinkedIn MCP has no read verb) [16].
  - "NO-READ is not a KILL; a second window needs a /decide entry naming what changes" [2].
- **Co-founder candidates:** two people. As of 10-03, "both co-founders' backgrounds are 'not too sure', and neither has been told yet" [12]. The talk sheet exists [13]. **No file in os/forge, decisions/ or journal/ records either talk taking place** (clerk grep, 11-04). The registry still reads "Still 0 conversations" [2]. The 11-15 tripwire is 11 days out.
- The Auctus channel as a security distribution route: "2 active clients (state file, as of 2026-06) and 0 won deals across 860" [11].

**Ratified kill checks on this venture**
- `decisions/2026-10-04-warrant-kill-condition.md`, ratified by Kenneth 2026-10-04 "as default-park with an escape hatch" [5]:
  - **Kill condition:** WARRANT dies unless os/forge/research/cyber-2026-10/ holds a dated note attaching BOTH (a) a signed full-time commitment from a co-founder with 5+ years in PSIRT, AppSec or vuln management, AND (b) signed LOIs naming a price and start date from ≥2 of 5 product-security leads at EU-selling manufacturers, each signed after being shown CVD Portal and Finite State.
  - **Kill check: 2026-12-15.**
  - **Tripwire 2026-11-15:** if no co-founder talk has happened, WARRANT PARKS.
  - **Hard stop, any date:** an R1/SLA commitment, or receipt of customer SBOM or vulnerability data, before co-founder + entity + E&O all exist, means KILL.
  - **Evidence bar:** a free acceptance counts as zero, and so does an unpriced LOI.
- `decisions/2026-10-13-warrant-muster-distribution-first.md` [6]:
  - It superseded the "no public page" bar and set "No product code … until its demand test passes".
  - Its copy rule: "the capture is 'get notified', not 'request a review'".
  - Distribution kill check 2026-10-28. Its read is NO-READ [2], [15].
  - The 11-15 and 12-15 dates are unchanged.
- The CRA sizing sheet (22-) was "not ratified and stays a recommendation" [5].
- MEMORY 11-04: tally.py refuses a stage change for a venture whose kill check cites decisions/, so this verdict is advisory [16].

---

## 6. The prototype

The path is `os/forge/warrant-site/`. It holds `index.html` (the CRA landing page), `console.html`, older versions `index.v1.html` and `index.v2-maritime.html`, and `serve.py`. A near-identical copy sits at `os/forge/ventures/warrant/launch/site/` (built by `build_v4.py`; same hero, CTA and status strings) [19]. It was published as a **private** claude.ai artifact. It has no fetch or XHR calls, and Google Fonts is its only external request [16].

**Landing page (index.html), top to bottom**
1. **Nav:** The clock · How it works · What we offer · **Console** (links to console.html) · "Request a readiness review".
2. **Hero:**
   - Eyebrow: "Vulnerability handling for the EU Cyber Resilience Act".
   - H1: "24 hours to warn. / 14 days to prove it's fixed. / We do the work in between."
   - Sub: since 11 Sept 2026 makers must report exploited vulnerabilities on a legal clock; WARRANT "is being built to" make the exploited-and-in-your-build call, ship the fix and hand over a final report with proof of closure.
   - Status line: "Concept stage. No customers yet. Design-partner reviews open once our team is in place."
3. **The clock:**
   - a 24h / 72h / 14-day rail citing Art. 14;
   - card "0 APIs" (ENISA SRP FAQ);
   - card "43 days", the median time to fix a known-exploited vulnerability (Verizon DBIR 2026 "as reported by Dark Reading", a secondary source).
4. **Gap table:** three unnamed categories (compliance platforms, product-security platforms, reporting portals), each set against "What WARRANT adds". Note: "built to work alongside these tools".
5. **Four steps:** Triage (AI drafts, a person confirms) → Warn (a drafted early warning within the first day) → Fix (built and tested, with a regression check) → Prove (final report pack with closure evidence). "WARRANT never files on your behalf."
6. **Offer ladder:** CRA Readiness Review is badged "Open to design partners". On-call Triage, Fix and Prove, and Report Pack are badged "In design". "We never take your files."
7. **Who:** device and industrial-equipment makers, and software makers with heavy OSS dependencies, selling into the EU with no dedicated team.
8. **The one action:**
   - The form asks for name, role and company, "What you make" (connected devices / industrial equipment / software / other), and "The last time a vulnerability report landed on your desk, what happened next?"
   - The button reads **"Request a readiness review"**.
   - **The result:** "Thanks. This concept page doesn't send yet. Nothing you typed has left your browser." Nothing is captured or sent.
9. **Footer:** concept stage, no certification, not legal advice.

**Console (console.html)**
- **Header:** "WARRANT · CONSOLE · PROTOTYPE", with KPI counters (actions, allowed, held, denied, policy coverage).
- **Buttons:** "Run vessel remote session", "Run enterprise agent", "Send next request", "Reset".
- **Panels:**
  - Incoming requests, plus a composer (surface: OT remote session or AI agent);
  - Awaiting approval ("out-of-band", named approvers such as Chief Engineer or CFO);
  - Rules in force: 12 defaults, first match wins. Examples: "Remote sessions can never silence a safety alarm"; "Any payment to a new payee needs CFO approval on a separate device";
  - Evidence ledger: a real SHA-256 hash chain, with "Verify chain" and "Tamper with an entry";
  - Evidence report: JSON "for auditors & underwriters", with a copy button.
- **Scenarios:**
  - a vessel, "MV Sample Trader": telemetry read, governor setpoint, ballast pump, disable bilge alarm, PLC firmware upload, fuel changeover;
  - finance and IT agents: payments, an IAM grant, a 12,000-record customer export, external email [19].
- **Plain description:** the console demonstrates per-action approval and an evidence ledger for OT remote sessions and AI agents. That is the action-approval wedge from before 10-04. Maritime was rejected 5–0 [5], and agent approval was dropped on the Das collision [16].
- **It contains no CRA function:** no CVE or KEV intake, no EPSS, no SBOM component matching, no Art. 14 draft, no fix-closure evidence.

**Related non-HTML artifact:** the R0 drill script and review template live in `21-readiness-review-kit.md`, status "DRAFT, DO NOT RUN" [9].

---

## 7. Open unknowns

**Marked UNKNOWN in the pitch**
1. **Prices.** The pitch says they are in 20-. 20- §5 says: "None set. Comparables found: CVD Portal at €99/mo … ArmorCode … price unpublished" [8].
2. **Exact articles and dates.** Verified above via the SpringLex mirror, ENISA and law firms. EUR-Lex itself wasn't readable by the fetcher [14], [47].

**Not found by the clerk**
3. **SRP volume.** Notifications filed since 2026-09-11: not published [21], [22].
4. **Third-party submitters.** Whether a vendor may act or submit inside the SRP for a maker: the FAQ is silent, and FAQ 30 says manufacturers only [22]. Counsel was deferred by the 10-04 decision [5].
5. **The Commission's own FAQ.** The text of Commission FAQ §5.4 / C(2026) 5252 para 218 was not read. The strict third-party reading comes from Hogan Lovells (trade) only [26].
6. **Finite State.** Its managed CRA price, and whether its staff make the 24h call (its CRA page lists the Art. 14 determination as "What stays yours") [24].
7. **Other incumbents.** CVD Portal's funding and customer count; ArmorCode's and Drata's CRA prices; Hitachi SES + Covalent's price, customers and geography.
8. **Market inputs.** Count of bound non-EU makers; share of makers with no PSIRT; per-maker judgment and filing rates. All flagged as assumptions in section 2 [10].
9. **Willingness to pay.** Zero buyer conversations, so no stated price [1], [2].
10. **The co-founder talks.** Whether either has happened, and the two candidates' domains [2], [12].
11. **The distribution window.** Whether Kenneth posted anything from 10-14 to 10-27. The logs are empty and posting can't be verified from the box [15], [16].
12. **Liability.** Reliance liability and E&O cost for a 24h judgment service. No entity or E&O exists [5], [10].
13. **Enforcement.** CRA enforcement actions or fines to date: not searched.
14. **Failed attempts.** No CRA-specific failed attempt found (section 3).

---

## Sources

**Internal (repo)**
1. `os/forge/ventures/warrant/council/2026-11-04/PITCH.md`
2. `os/forge/ventures/registry.json` (warrant, alt-ego, auctus, holdfast, defense-intel entries)
3. `compass.md`
4. `CLAUDE.md` (repo root), §1
5. `decisions/2026-10-04-warrant-kill-condition.md`
6. `decisions/2026-10-13-warrant-muster-distribution-first.md`
7. `os/forge/research/cyber-2026-10/18-cra-and-cicd-teardown.md`
8. `os/forge/research/cyber-2026-10/20-products-and-services-cra.md`
9. `os/forge/research/cyber-2026-10/21-readiness-review-kit.md`
10. `os/forge/research/cyber-2026-10/22-cra-sizing-exit.md`
11. `os/forge/research/cyber-2026-10/23-distribution-first-scan.md`
12. `os/forge/research/cyber-2026-10/09-enterprise-pivot.md` (Update 2026-10-03)
13. `os/forge/research/cyber-2026-10/13-cofounder-talk-sheet.md`
14. `os/forge/ventures/warrant/launch/POSITIONING.md`
15. `os/forge/distribution/founder-launch/log/scorecard.md`, `log/posts.csv`, `log/signups.csv`
16. `os/forge/MEMORY.md` (2026-10-03, 10-04, 10-26, 11-04 entries)
17. `JARVIS/wiki/raw/agents/chairman/2026-11-03-executive-brief.md`
18. `areas/school/fall-2026/README.md`
19. `os/forge/warrant-site/index.html`, `os/forge/warrant-site/console.html`, `os/forge/ventures/warrant/launch/site/index.html`

**External, read 2026-11-04**
21. ENISA, CRA Single Reporting Platform page. https://www.enisa.europa.eu/cra-srp/ (primary)
22. ENISA, SRP FAQ (updated 2026-10-15). https://www.enisa.europa.eu/topics/product-security/single-reporting-platform-srp/frequently-asked-questions (primary)
23. CVD Portal, pricing. https://cvdportal.com/pricing (primary)
24. Finite State, CRA page. https://www.finitestate.io/cra (primary, vendor)
25. 01net, Finite State press release reprint (2026-09-10). https://www.01net.it/finite-state-customers-are-ready-for-cras-september-11-reporting-deadline/ (trade, vendor PR)
26. Hogan Lovells, Commission publishes final CRA guidance (2026-07-31). https://www.hlc.com/en/publications/eu-cyber-resilience-act-european-commission-publishes-final-cra-guidance (trade)
27. Crowell, "It's LIVE: CRA reporting is mandatory as of today" (2026-09-11). https://www.crowell.com/en/insights/client-alerts/its-live-the-cyber-resilience-act-reporting-is-mandatory-as-of-today-11-september-2026 (trade)
28. Help Net Security, ENISA launched the CRA SRP (2026-09-14). https://helpnetsecurity.com/2026/09/14/enisa-cra-single-reporting-platform (trade)
29. ENISA news, "The CRA Single Reporting Platform is launched". https://www.enisa.europa.eu/news/the-cra-single-reporting-platform-is-launched (primary)
30. Tech Funding News, CRACI €1.4M pre-seed. https://techfundingnews.com/craci-cyber-resilience-act-compliance/ (trade)
31. Pulse.bot, Test of Things €1.2M pre-seed. https://www.pulse.bot/entrepreneurship/news/finnish-startup-test-of-things-lands-12-million-pre-seed-to-automate-connected-device-security-def275da-70d6-42b9-b708-7b667eb0d21d (scraped)
32. PR Times, Hitachi Systems Engineering Service × Covalent PSIRT/CRA support (2026-09-10). https://prtimes.jp/main/html/rd/p/000000003.000171713.html (primary, vendor PR)
33. Yarix, CRA services. https://www.yarix.com/Consulting/Cyber-Resilience-Act/Cyber-Resiliece-Act-Services (search-result level)
34. Secure-IC, PSIRT Service. https://www.secure-ic.com/?p=12091 (search-result level)
35. BizTimes, Deeplight Systems shutting down (2019-09-30). https://biztimes.com/?p=488655 (trade)
36. Pulse.bot, ArmorCode $16M (2026-03); CB Insights, ArmorCode financials. https://www.pulse.bot/ai/news/armorcode-raises-16-million-to-expand-agentic-ai-platform-44d3fc26-e0d6-41d8-8dd5-172139bd4237 ; https://www.cbinsights.com/company/armorcode/financials (scraped)
37. Help Net Security, ArmorCode raises $40M (2023-12-04). https://www.helpnetsecurity.com/2023/12/04/armorcode-funding-40-million/ (trade)
38. RVO, SECURE Digital Europe open call (title only, not read). https://english.rvo.nl/funding-portal/secure-digital-europe-programme-cybersecurity

**External, carried from repo research (URLs as cited there, not re-read by the clerk)**
39. European Commission, Impact Assessment SWD(2022) 282, via 22- [1]. https://eur-lex.europa.eu/resource.html?uri=cellar:af2401a4-34e9-11ed-9c68-01aa75ed71a1.0001.02/DOC_1&format=PDF (primary)
40. CISA KEV JSON feed, via 22- [8]. https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json (primary)
41. Vendr, HackerOne pricing, via 22- [13]. https://www.vendr.com/marketplace/hackerone (scraped)
42. GoFractional, fractional CISO rates, via 22- [15]. https://www.gofractional.com/insights/rates/ciso (scraped)
43. CT Acquisitions, cyber services M&A multiples, via 22- [19]. https://ctacquisitions.com/?p=45100 (trade/scraped)
44. Drata, CRA support (2026-09-29), via 18- [20]. https://drata.com/blog/introducing-eu-cyber-resilience-act-support (primary)
45. Anchore docs, EU CRA, via 18- [14]. https://docs.anchore.com/current/docs/quickstarts/eucra/ (primary)
46. Aikido help, CRA compliance, via 18- [23]. https://help.aikido.dev/compliance-and-reporting/cra-compliance (primary)
47. SpringLex, CRA Art. 71, via POSITIONING.md. https://www.springlex.eu/en/packages/cra/cra-regulation/article-71/ (primary mirror)
48. SpringLex, CRA Art. 64, via 22- [4]. https://www.springlex.eu/en/packages/cra/cra-regulation/article-64/ (primary mirror)
49. ENISA, SME CRA Survey Report (2026-06), via 22- [3]. https://www.enisa.europa.eu/sites/default/files/2026-06/SME%20CRA%20survey%20report.pdf (primary)
50. Eurostat SBS `sbs_sc_ovw`, via 22- [2]. https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sbs_sc_ovw?format=JSON&lang=EN&geo=EU27_2020&nace_r2=C28&indic_sbs=ENT_NR&time=2022 (primary)
51. CB Insights, Finite State financials, via 22- [23]. https://www.cbinsights.com/company/finite-state/financials (scraped)
52. TÜV NORD, vulnerability management under the CRA, via 22- [17]. https://www.tuev-nord.de/en/knowledge/explore/vulnerability-management-under-the-cyber-resilience-act-what-manufacturers-need-to-know-and-implement-now/ (trade)

(Number 20 is unused.)

Sources: 51 cited, 10 UNSOURCED.
