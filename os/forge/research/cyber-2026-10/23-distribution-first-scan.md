---
owner: forge (ANVIL)
date: 2026-10-04
type: distribution-first scan
hypothesis: H19 (new) "A distribution-advantaged security business exists in Auctus's SMB segments that beats CRA and maritime on size, payback and exit"
status: desk research only. Zero buyer, carrier or vendor conversations. Nothing sends. Evidence for the 2026-10-04 WARRANT decision, not a plan to execute.
top_find: The coverage-plus-verification business this scan went looking for already exists and is consolidating. CertifID includes up to $5M of first-party Lloyd's cover per file, sells through a licensed producer affiliate and the big title underwriters, and announced its acquisition of Closinglock on 2026-10-01. A new company in Auctus's segments fails all three maritime/CRA tests. Reselling an incumbent is also a weak use of the channel. The real asset is a compliance-ready AI-ops offer for title agents, and that belongs to TORQUE's decision, not WARRANT's.
VERIFY: (1) CertifID acquired Closinglock (CertifID press page dated 2026-10-01; Closinglock homepage "Closinglock acquired by CertifID"; terms undisclosed). (2) CertifID's per-file insurance is up to $5M, first-party, Casper Specialty Lloyd's Syndicate 7935, included at no extra cost, distributed by CertifID Insurance Services LLC. (3) The IC3 2025 AI-tagged real-estate loss is only $1.64M across 115 complaints (vs $275.1M total real-estate loss).
---

# Distribution-first scan: is there a security business only Kenneth could distribute?

## What this could not resolve (read first)

1. **No incumbent publishes a price.** CertifID, Closinglock and Qualia Shield all quote per file, on request. CertifID's own comparison article (2026-09-08) says so for all three [primary, vendor]. The only public number in the space is Earnnest's flat $18 buyer fee for earnest-money transfers, which is free to agents [primary, vendor]. Every revenue pool below therefore rests on an **assumed** per-file or per-firm price. The assumptions are labelled. A single quote from CertifID or Qualia would replace them.
2. **No public premium credit for wire-fraud controls was found** at any title E&O, cyber or crime carrier. TitlePac (a title-agent E&O writer) sells E&O, cyber and crime on application, and its public page says nothing about wire tools or credits [primary, carrier page]. Coalition publishes no control-tied discounts [primary, carrier page]. Absence on a website is not absence in an underwriting guide. One broker call would settle it.
3. **NJ regulator guidance was not retrieved.** NJ DOBI bulletin URLs returned 404, and the web-search budget for this session ran out before a targeted search could run. NY is covered from primary DFS pages. NJ is an open item, not a finding.
4. **The Auctus channel has no measured conversion rate.** The 860-deal census records 0 won deals and 0 ACV (annual contract value) on any deal [internal, `project_auctus_pipeline_composition`]. Kenneth's hours aren't logged. So "payback through the Auctus channel" can only be shown as a sensitivity table, not measured.
5. **The CertifID–Closinglock deal terms are undisclosed.** Closinglock had raised about $50M. Whether it sold above or below that is unknown, and it is the best exit comp in the segment.
6. **The ALTA and Census counts disagree.** ALTA says "more than 17,000 title companies" [primary, ALTA letter]. Census County Business Patterns (CBP) counts 9,825 title abstract and settlement *establishments* with employees [primary, Census]. Both are used as a range. The gap is probably attorney-agents and underwriter offices filed under other industry codes (inference).
7. **The H19 evidence rows will not merge yet.** `merge.py` rejects any row whose hypothesis id isn't in `hypotheses.json`, and H19 isn't there. This dispatch forbids editing that file. See the note at the end.

## Verdict (5 lines)

1. **Size: no.** A segment-specific security product for brokerages and title agents is a **~$20-90M US** pool at full penetration. NJ/NY is **~$2-6M**. It clears $200M only by counting every small law and accounting firm, at which point it is generic SMB security that MSPs (managed service providers) and Huntress already own. The wire-verification category itself is roughly **$60-200M+** on purchase files, and the leader already holds a large share of it (all inference on assumed prices).
2. **Payback: unproven, and the channel points at the wrong payer.** 61% of the Auctus pipeline is brokerages. Brokerages get wire tools free; the title agent or closing attorney pays. Only 114 deals (13%) are title and settlement. With 0 measured conversions, payback runs from ~2 months on the 2 warm clients to 4-5 years on cold dials (inference).
3. **Exit: no better than a ~3x tuck-in.** The buyer universe is one consolidator (CertifID, now holding Closinglock, Paymints.io and CloseSimple) plus Qualia and the title underwriters. Closinglock, at ~$50M raised, was absorbed at an undisclosed price.
4. **The insurer moat the earlier memos pointed to is already built here.** CertifID has offered first-party Lloyd's wire cover since 2020 and now offers up to $5M per file. It sells through a licensed producer affiliate and through "the nation's largest underwriters". Qualia Shield attaches $2M of Lloyd's-backed cover. The Coalition/AIUC pattern is taken twice in this segment.
5. **Conviction: watch, and H19 reads CONTRADICTED on desk evidence.** Don't start a company here. Reselling CertifID is low-value too, because underwriters already hand agents CertifID pricing. The best use of the channel is to make Auctus's own AI-ops offer pass a title agent's FTC Safeguards / DFS Part 500 vendor review. That is an Auctus (TORQUE) offer decision, not a WARRANT pivot.

## 1. The risks Auctus's segments actually carry

**Definitions.**
- **BEC (business email compromise):** a criminal takes over or spoofs a business email account to redirect a payment.
- **Wire fraud at closing:** BEC aimed at the closing funds, usually through fake wiring instructions sent to the buyer, lender or settlement agent.
- **Seller impersonation:** someone poses as the owner of a property and "sells" it.
- **Deepfake payment redirection:** the same scheme, using a cloned voice or video to beat a phone call-back check.

**The loss pool is real and growing.**
- **Real estate, FBI IC3 2025.** 12,368 complaints and **$275.1M** in reported losses, up from $173.6M in 2024 (+58%) [primary, IC3 2025 Annual Report, p.26].
- **BEC across all sectors.** **$3.05B** in 2025, up from $2.77B, making it the second-costliest crime type [primary, IC3 2025, p.26]. The BEC complaint count of 24,768 comes from trade summaries, because the IC3 count table didn't extract cleanly [trade, HousingWire].
- **Over-60 victims.** IC3's asset-freeze team ran 104 freeze requests for BEC/real-estate incidents with victims aged 60+. The report's worked example is a $449k home-closing wire, sent after an email impersonating the buyers' attorneys, that was frozen intact [primary, IC3 2025, pp.11, 24].
- **NJ and NY are top-ten states for losses.** In 2025, NY had 45,255 complaints and **$1.23B** in losses (4th). NJ had 20,648 complaints and **$660M** (5th). These are all crime types; IC3 gives no state-by-crime-type split [primary, IC3 2025, Appendix C].
- **Fraud is a large share of title claims.** It accounts for about **21% of title insurers' claim dollars**, averaging more than **$143k per claim** and more than $207k on refinances. ALTA cites Milliman (Nov 2025) for these figures [primary, ALTA letter to the House Financial Services subcommittee, 2026-03-04].
- **Title firms are attacked constantly but usually stop it.** Qualia's 2026 survey (n=802, covering 2025) found:
  - nearly 80% of title and escrow firms saw a fraud attempt;
  - 86% say attacks start with phishing or BEC;
  - **90% stopped every attempt**, up from 80% in 2024;
  - among firms that lost money, 11% lost over $1M, 36.5% lost $100k-1M, and only 14% recovered everything;
  - adoption of industry-specific wire-fraud tools rose 36% year over year [trade, vendor survey].
- **Seller impersonation is surging.** 59% of title firms saw an attempt in 2025, up from 28% in 2024 [trade, ALTA survey via NAR News].

**The "AI-era" slice is small in the reported data. This is the load-bearing finding for an AI-native pitch.**
- **IC3 tags very little real-estate loss to AI.** Its first AI section counts 22,000+ AI-referencing complaints and ~$893M in losses overall. But only **115 real-estate complaints, worth $1.64M, referenced AI**. AI-referenced BEC was 135 complaints and $30.3M [primary, IC3 2025, pp.41-42].
- **AI-tagged real estate is therefore ~0.6% of the $275M real-estate loss.** IC3 calls its AI counts an undercount, so treat this as a floor. Even so, "deepfakes are driving real-estate losses" is not yet supported by loss data. The losses are ordinary BEC, scaled up (inference).
- **The regulator treats AI social engineering as a top threat anyway.** NY DFS's 2024-10-16 industry letter calls AI-enabled social engineering, including deepfake audio, video and text, "one of the most significant threats to the financial services sector". The letter adds no new requirements and maps the threat onto Part 500 [primary, DFS].

**AI agents with access to client data: real in principle, low-volume in these segments today.**
- **These are regulated data holders.** Title and settlement companies are "financial institutions" under the FTC Safeguards Rule, because "an entity that provides real estate settlement services is a financial institution" (16 CFR 314.2) [primary, eCFR].
- **The rule reaches their vendors by contract.** It requires them to select capable service providers, bind them **by contract** to safeguards, and reassess them periodically (314.4(f)) [primary, eCFR]. A breach touching 500+ consumers must be reported to the FTC within 30 days (314.4(j)) [primary, eCFR].
- **Firms under 5,000 consumers get only partial relief.** Section 314.6 exempts them from some provisions (the written risk assessment, the written incident-response plan and the board report). The service-provider oversight in 314.4(f) still applies [primary, eCFR].
- **NY adds its own vendor and AI rules.** DFS Part 500 covers anyone operating under a DFS license (NY title agents are licensed under the Insurance Law; the statute section was not re-fetched, so that link is an inference). Even the small-entity limited exemption, under 20 staff or under $7.5M revenue, still requires third-party service provider policies (500.11), MFA (500.12), risk assessments, training and incident notice [primary, DFS small-business page]. DFS's 2025-10-21 third-party letter names AI vendors specifically [primary, DFS].
- **Demand-side reality check.** In the four brokerage decision-maker conversations where AI came up, all four were manual ChatGPT with no automations [internal, `os/auctus/warrant-smb/call-sheet.md`; counts only]. Ledger H2 (SMBs deploying write-access agents) sits at +0.60, CONTESTED on primary evidence [internal, LEDGER].
- **So what?** The AI-agent risk in these segments is mostly a risk *Auctus itself introduces* when it deploys agents into a title agent's systems. That makes it a vendor-compliance problem for Auctus, not a product market (inference).

## 2. Who already serves these SMBs, and how

| Player | What it does | Money | Price | Insurance attached | AI-native? | Tier |
|---|---|---|---|---|---|---|
| **CertifID** | Wire-instruction exchange, identity checks (seller impersonation), payoff verification, payments, eSigning, fraud recovery. Serves title agents, law firms, real-estate agents and buyers/sellers | ~$80M raised. Series C of $47.5M led by Centana (2025-07-16); Series A and B by Arthur Ventures | Per file, not published; "exclusive pricing" through underwriters; custom plans for underwriters and national lenders | **Up to $5M first-party per file, Lloyd's (Casper Syndicate 7935), included at no extra cost, since 2020**, distributed via CertifID Insurance Services LLC, a licensed producer | No. An AI-adopting incumbent ("AI-powered fraud prevention" per trade coverage) | primary (site) + trade (rounds) |
| **Closinglock** | Wire verification, SecurePay, identity verification for title companies. Claims 1M+ home sales protected | ~$50M raised ($4M seed 2023, $12M A 2024-02, $34M B 2025-01-30, led by Sageview) | Quote only (the pricing page is a placeholder template) | Not stated | No | trade (rounds); primary (pricing page) |
| **CertifID + Closinglock** | **Acquisition announced; CertifID press list dates it 2026-10-01.** CertifID earlier bought Paymints.io and CloseSimple | Terms undisclosed | n/a | n/a | The deal note says "AI is changing both the threat and the opportunity" | primary (both companies' sites) |
| **Qualia Shield** | Wire-risk assessment inside Qualia's title production software, ID validation, "AI-powered name matching" | Qualia funding not re-checked | Sold separately, not published | **$2M wire-fraud cover, Lloyd's-backed**, only on wires Shield rates "low risk" | Partly. AI matching inside the workflow | primary (site) |
| **FundingShield** | Transaction-level wire, title and settlement-risk verification for lenders, closing agents and underwriters | Not disclosed | Not published | "Backed by insurance", loan-level guarantees | No AI claim | primary (site) |
| **Earnnest** (and similar EMD tools) | Earnest-money transfer | n/a | **Free to agents; flat $18 buyer fee** | n/a | No | primary (CertifID comparison) |
| **SafeChain** | Named in the brief. Both domains returned 403 / a domain-for-sale page | Unknown | Unknown | Unknown | Unknown | unverified; excluded |
| **Title production software** (SoftPro: "14,000+ customer sites", RamQuest, ResWare, AIM+) | The system of record; CertifID integrates into all of them | n/a | n/a | n/a | n/a | primary (CertifID integrations) |
| **MSPs + Huntress** | Generic SMB endpoint, identity and email security | Huntress: **$250M ARR, 270,000 businesses** | MSRP **$8.99/endpoint/month** on its lead tier ($4.80 and $4.00 on others); **~$926 per business per year** on average (arithmetic) | n/a | Huntress isn't sold as AI-native | primary (Huntress site) |
| **Coalition** | SMB cyber insurance plus Coalition Control scanning plus Wirespeed automated detection and response, sold through brokers | Valued at $5B (internal gtm note) | Not published | FTF (funds transfer fraud) recovery service; sublimits not public | AI SOC claims | primary (site); trade |
| **Title E&O carriers** (e.g. TitlePac) | E&O, cyber and crime on application | n/a | n/a | No public wire-tool credit found | n/a | primary (site) |
| **Underwriters** (First American, FNF, Stewart, Old Republic, CATIC, Westcor and others) | Agency agreements; ALTA Best Practices 4.2 framework (2025-08-19), identity-verification and vendor-vetting guidance, mostly behind ALTA's member login | n/a | They pass CertifID pricing to their agents | n/a | n/a | primary (ALTA, CertifID partner pages) |

**Is any of it AI-native?** No one here was founded AI-native. Everyone is bolting AI on: Qualia's name matching, CertifID's "AI-powered" positioning. The core control doesn't depend on AI. It is out-of-band verification of who owns the bank account, plus ID checks, plus insurance. A cloned voice doesn't defeat bank-account-ownership verification. It defeats *phone call-back* verification (inference).

**What is still unserved (inference unless tagged).**
1. **Agent-initiated actions inside title production software.** Examples: an AI agent drafting or changing disbursement data, or reading NPI (nonpublic personal information) to answer client emails. No incumbent page describes per-action authorization or evidence for AI agents in title workflows. But the generic primitive is commoditized (H4 −2.30, H3 −2.20) and inside the Das patent family (`12-`). Demand is near zero today (section 1).
2. **Brokerage-side agent email compromise.** Agents are often 1099 contractors on personal email. That is real exposure. But brokerages don't hold closing funds in most NJ/NY deals and won't pay much: the tools they get are free (Earnnest, CertifID's agent tools). It is generic email security, which MSPs sell.
3. **Small law firms running closings.** These are NY and North-NJ attorney-closing markets. CertifID already targets them, including through ALPS, a lawyers' professional-liability insurer [primary, CertifID partner page].

## 3. Can an AI-ops consultancy credibly attach a security product?

**Attaching security to IT services is normal, not a conflict.** Huntress built $250M ARR selling only through MSPs to 270,000 businesses [primary, Huntress]. Vanta runs an MSP partner program [primary, internal gtm note]. An SMB buying security from its existing IT or ops vendor is the dominant SMB pattern (internal gtm note, Q3).

**The conflict is narrow and specific: self-attestation.** Auctus can credibly *deploy controls* (resell CertifID-class tools, set up MFA, wire call-back procedures). It cannot credibly *attest* to the safety of its own AI deployments. That is the AIUC independence point: "an incumbent can't certify itself" [internal, gtm note Q2]. The FTC rule makes the client assess its service providers (314.4(f)(3)). If Auctus deploys the agents and also sells the assessment, the client's examiner or underwriter will discount it (inference).

**The economics of "MSP as distribution" don't transfer to Auctus yet.** Huntress works because an MSP already holds hundreds of endpoints under management and adds a line item. Auctus holds **2 active clients** (state file, as of 2026-06) and **0 won deals** across 860 [internal]. Distribution is an installed base, and Auctus has none yet (inference).

## 4. The insurer angle

**What exists.**
- **The coverage-plus-verification product is shipped twice.** CertifID's first-party Lloyd's cover (up to $5M per file, included in the licence, licensed producer affiliate) is exactly the Coalition/AIUC pattern applied to wires [primary]. Qualia attaches $2M of Lloyd's-backed cover to low-risk-rated wires [primary].
- **Underwriters are already the channel.** CertifID markets "exclusive pricing from the nation's largest underwriters" and lists eleven underwriter or insurer partners, ALPS among them [primary].
- **CertifID claims ordinary E&O and cyber "typically don't" cover socially engineered wire fraud.** That is a vendor talking its book [scraped-equivalent], but it explains why bundled first-party cover sells.
- **Carrier loss data confirms the pain.** BEC and funds-transfer fraud are **58% of Coalition's claims**, the average FTF loss is **$112k**, and 71% of FTF claims come from social engineering (2025 claims, 100k+ policyholders) [primary, carrier report]. Coalition publishes no premium credit tied to controls [primary].

**Is there a broker/MGA path for a finance-minded founder?** An MGA (managing general agent) underwrites on a carrier's paper.
- **Not as a first company, and not in this segment.** An MGA needs carrier capacity, a producer license in each state, loss data, and a risk signal the incumbents don't already price. In wire fraud, the signal (verified account ownership) is CertifID's, and CertifID already owns the producer affiliate and the Lloyd's syndicate relationship (inference).
- **The only differentiated signal would be AI-agent controls evidence.** That is ledger H1, still only **LEANING YES (+0.70)**, with no carrier publicly pricing it [internal].
- **For Kenneth personally:** a P&C producer licence is cheap optionality if Auctus ever wants a referral fee on cyber or crime cover. It is not a company (inference; licence costs not checked).

## 5. Sizing, bottom-up

**Counts [primary, Census CBP 2023 employer establishments; 2026 NAR].**

| Segment (NAICS) | US | NJ | NY | NJ+NY | Note |
|---|---|---|---|---|---|
| Title abstract and settlement offices (541191) | 9,825 | 266 | 497 | 763 (7.8% of US) | ALTA says 17,000+ "title companies" (range used: 9.8-17k) |
| Real-estate agent and broker offices (531210), all | 163,894 | 2,315 | 6,584 | 8,899 | 92% have under 5 employees |
| Same, 5+ employees | 12,793 | 408 | 735 | 1,143 | The plausible buyer of any paid tool |
| Offices of lawyers (541110) | 165,491 | 4,788 | 11,745 | 16,533 | The share doing closings is unknown |
| Offices of CPAs (541211) | 55,052 | 1,801 | 3,519 | 5,320 | |
| Existing-home sales | 3.98M SAAR (Aug 2026) | | | | New-home and refinance files are not counted |

**Price anchors.** No wire-verification price is public (Unresolved #1).
- Per-firm: Huntress's average **~$926 per business per year** ($250M ÷ 270k) is the best public anchor for SMB security bought through a channel [primary arithmetic].
- Per file: the only adjacent public price is CertifID's FinCEN real-estate-report service, listed at **$200 per report** ($99-150 discounted) [primary]. That is a compliance add-on, not wire verification. The rule behind it was **vacated on 2026-03-19** (E.D. Tex., on appeal), so it is not a live forcing function [primary, FinCEN].

**Pool A: a wire and closing-fraud product (the category CertifID leads) [inference].**
- Formula: ~4.0M purchase files × an assumed $15-50 per file = **~$60-200M/yr** US, before refinance and new-home files.
- Scale check: CertifID says it protected **900,000+ deals in 2025** [primary, vendor]. Against ~4M purchases plus refis, that is already a large share for one vendor.
- NJ/NY slice at a 6-8% establishment share: **~$4-16M**.

**Pool B: an "AI-era security" subscription for these SMBs (wire controls, AI-agent governance, email) [inference].**
- US, title (9.8-17k) plus brokerages with 5+ staff (12.8k) = 22.6-29.8k firms × $926-3,000 = **~$21-89M** at 100% penetration.
- NJ/NY: 1,906 firms × $926-3,000 = **~$1.8-5.7M** at 100%.
- Adding every US small law and CPA office (~220k) takes it past $200M at $926. That is the generic MSP/Huntress market, where Auctus has no edge.

**Payback through Auctus vs cold.** Illustrative only; every input is an assumption except the zero.
- Pricing: ACV $2,000 at 75% gross margin = $125/month of margin.
- Kenneth's time imputed at $50/h.

| Route | Pool size [internal] | Assumed hours per close | Assumed close rate | Implied CAC | Payback |
|---|---|---|---|---|---|
| Existing Auctus clients | 2 | 5 | ~100% | ~$250 | ~2 months, on 2 accounts |
| Auctus pipeline, title and settlement | 114 deals (13%) | 6 per prospect | 5-15% | $2,000-6,000 | 16-48 months |
| Auctus pipeline, brokerages | 459 primary (61% "any mention") | 6 per prospect | low; they get tools free | n/a | the wrong payer |
| Cold dial list | ~641 dialable | 3 per prospect | ~2% | ~$7,500 | ~60 months |
| **Measured to date** | 860 deals | not logged | **0 won** | not computable | not computable |

**Reading:** the Auctus channel is not yet distinct from cold sales. Its warm part is two accounts. Most of the pipeline is brokerages, who aren't the payer. The title slice (114) is the only segment-matched part. Even there, a security product competes with a free-to-agent, underwriter-priced, insured incumbent.

## 6. Verdict against the maritime and CRA tests

| Test | Maritime (`17-`) | CRA (`22-`) | Distribution-first (this scan) | Pass? |
|---|---|---|---|---|
| Market bigger than ~$200M? | ~$200M (range $100-380M) | ceiling ~$460M; ~$115-290M after the regulator's cost check | Segment-specific **$21-89M** (Pool B) or **$60-200M+** for a category already led by CertifID (Pool A); NJ/NY **$2-16M** | **No** |
| Does payback hold with this channel? | US fleets 5-10 years | EU device makers ~4 years; non-EU software ~1.9 years | 2 warm accounts pay back fast; the title pipeline takes 16-48 months; brokerages are the wrong payer; **0 measured conversions** | **No (unproven)** |
| Exit better than a ~3x tuck-in? | ~$2.2M EV | ~$1.5M EV centre | One consolidator (CertifID: Closinglock, Paymints.io, CloseSimple), plus Qualia and the underwriters. Closinglock (~$50M raised) sold at an undisclosed price. Small-SaaS median 3.3x (`22-`) | **No** |

**Conviction: watch.** Do not start a company here. H19 reads **CONTRADICTED** on desk evidence.

**Is "Auctus should just resell CertifID" the better answer?** Better than a new company, yes. A good use of the channel, no.
- Underwriters already route CertifID to their agents at "exclusive pricing". A reseller margin for Auctus is unknown and probably thin. CertifID's referral terms didn't render.
- So: **refer it free as hygiene**, but don't build a revenue line on it (inference).

**The better use of the channel isn't a security product at all.** It's making Auctus's own AI-ops offer pass the title agent's compliance gate. The pipeline memo already found that title deals "stall at compliance review", not on the sales call [internal]. The primary rules here show why:
- FTC 314.4(f) requires a contract binding Auctus to safeguards and periodic reassessment.
- DFS 500.11 requires third-party service provider policies, even from small NY licensees.
- DFS's 2025-10-21 letter names AI vendors.

A pre-built package would answer that gate: a Safeguards/Part 500-ready data-handling addendum, MFA, a log of what each deployed agent touched, and a CertifID-class referral for wires. That shortens Auctus's own sales cycle in the 114-deal title slice and in Keel's NJ title vertical. **This is TORQUE's offer-shape call, not ANVIL's.** It does not touch the WARRANT kill condition, which stays CRA-or-nothing.

**Bear case (against even the narrow Auctus-offer idea).**
- Title agents buy security through their underwriter and their production-software vendor, not from an AI consultant.
- The 2 clients and 0 won deals mean there is no installed base to attach anything to.
- The "AI" loss data is ~0.6% of real-estate losses, so an AI-flavoured security pitch has little proof behind it.
- CertifID is consolidating fast. It has made three acquisitions, the latest announced 2026-10-01.
- A non-lawyer generating closing documents is near unauthorized practice in NJ (internal pipeline memo).
- Every hour spent here competes with Alt. Ego's launch window and Auctus's 0/15 ramp.

**What would flip it (any one reopens H19 at research-deeper).**
1. **A carrier condition.** A title E&O, crime or cyber carrier publishes a premium credit or condition tied to **AI-agent controls**, not wire verification, for title or settlement agents. That would also move H1.
2. **AI-tagged real-estate losses grow 10x or more.** IC3 2026 AI-tagged real-estate losses above ~$20M, or a named deepfake call-back loss at an NJ/NY title agent.
3. **A measured Auctus channel.** At least 3 title or settlement clients paying for AI-ops within 90 days. That would turn the 114-deal slice into an installed base worth attaching to.
4. **A price quote.** A per-file quote from CertifID or Qualia of $50 or more, plus a documented gap in agent-action coverage. Pool A would then clear $200M and show an opening.

## Where I'm uncertain

- **All pool figures depend on unpublished prices.** Treat them as order-of-magnitude.
- **CBP counts only employer establishments.** It misses sole-proprietor brokers (most of NAR's membership) and splits multi-site firms. ALTA's 17,000 vs CBP's 9,825 is unexplained beyond inference.
- **The IC3 table extraction was garbled for complaint counts.** Dollar figures and the real-estate count (12,368) read cleanly. The BEC count (24,768) is from trade summaries.
- **The NY title-agent licensing statute wasn't re-fetched.** Part 500's reach to them is inferred from DFS's "operating under a licence" definition.
- **ALTA Best Practices 4.2 content is behind a member login.** Only titles and dates were read.
- **The Closinglock deal date:** CertifID's press list says 2026-10-01; one extraction of the article body said 2026-09-28.
- **NJ regulator guidance:** not retrieved (Unresolved #3).

## Sources

Accessed 2026-10-04.

1. **FBI IC3, 2025 Internet Crime Report** (PDF; real estate, BEC, AI-referenced and state tables). https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf. Tier: primary.
2. **ALTA, letter for the record to the HFSC Financial Institutions subcommittee** (2026-03-04; 17,000+ title companies; Milliman fraud share of claims). https://www.alta.org/file/ALTA-Letter-for-the-Record-HFSC-FI-Subcommittee-Hearing-on-Fraud-03052026.pdf. Tier: primary.
3. **Qualia, Wire Fraud Trends in Title & Escrow 2026** (n=802). https://blog.qualia.com/wire-fraud-in-title-escrow-is-intensifying-7-takeaways-from-qualias-2026-report/. Tier: trade (vendor survey).
4. **NAR News, ALTA seller-impersonation survey** (59% vs 28%). https://www.nar.realtor/news/real-estate-news/6-in-10-title-insurance-firms-experienced-seller-impersonation-fraud-attempts-last-year-study-finds. Tier: trade.
5. **HousingWire, IC3 real-estate loss summary.** https://www.housingwire.com/articles/fbi-cybercrime-losses-real-estate-fraud-hits-275m/. Tier: trade.
6. **CertifID, insurance page** (up to $5M per file; Casper Syndicate 7935; included). https://www.certifid.com/insurance. Tier: primary (vendor).
7. **CertifID, Money Protection Plan FAQ** (CertifID Insurance Services LLC, licensed producer). https://www.certifid.com/solutions/money-protection-plan. Tier: primary (vendor).
8. **CertifID, "Payload alternatives"** (2026-09-08; per-file pricing; Closinglock and Qualia unpublished; Earnnest $18; 900,000+ deals in 2025). https://www.certifid.com/article/payload-alternatives. Tier: primary (vendor).
9. **CertifID, acquisition of Closinglock.** https://www.certifid.com/article/certifid-acquired-closinglock. Tier: primary (vendor).
10. **Closinglock homepage** ("Closinglock acquired by CertifID", 2026/09 asset). https://www.closinglock.com/. Tier: primary (vendor).
11. **CertifID, press page** (Paymints.io, CloseSimple, Closinglock acquisitions; Series B and C). https://www.certifid.com/company/press. Tier: primary (vendor).
12. **CertifID, title-agent role page** ("exclusive pricing from the nation's largest underwriters") and partner pages (ALPS, CATIC, First American). https://www.certifid.com/roles/title-agent. Tier: primary (vendor).
13. **CertifID, FinCEN real estate report partner page** ($200 list, $99-150 discounted). https://www.certifid.com/partners/fincen-real-estate-report. Tier: primary (vendor).
14. **FinTech Global, CertifID $47.5M Series C** (2025-07-16; ~$80M total). https://fintech.global/2025/07/16/real-estate-fraud-prevention-firm-certifid-raises-47-5m/. Tier: trade.
15. **TechCrunch, CertifID $20M Series B** (2023-09-12). https://techcrunch.com/2023/09/12/certifid-real-estate-wire-fraud-prevention-startup-raises-20m. Tier: trade.
16. **Business Wire / Pulse2, Closinglock $34M Series B** (2025-01-30), and Built In Austin, $12M Series A (2024-02-08). https://www.businesswire.com/news/home/20250130096023/en/ ; https://builtinaustin.com/articles/closinglock-raises-12m-series-a-20240208. Tier: trade.
17. **Closinglock, pricing page** (placeholder template; no prices). https://www.closinglock.com/pricing/. Tier: primary (vendor).
18. **Qualia Shield** ($2M Lloyd's-backed; AI name matching). https://www.qualia.com/shield/. Tier: primary (vendor).
19. **FundingShield.** https://www.fundingshield.com/. Tier: primary (vendor).
20. **Huntress, pricing page** (MSRP tiers; $250M ARR / 270,000 businesses headline). https://www.huntress.com/pricing. Tier: primary (vendor).
21. **Coalition, 2026 Cyber Claims Report** (BEC+FTF 58%; FTF $112k; 71% social engineering). https://www.coalitioninc.com/claims-report. Tier: primary (carrier).
22. **Coalition, cyber insurance page** (Control, Wirespeed ADR, brokers; no control-tied discounts). https://www.coalitioninc.com/cyber-insurance. Tier: primary (carrier).
23. **TitlePac** (title E&O, cyber, crime; no wire-tool credit stated). https://www.titlepac.com/. Tier: primary (carrier/MGA page).
24. **eCFR, 16 CFR Part 314** (FTC Safeguards Rule: 314.2 settlement services; 314.4(f), 314.4(j), 314.6). https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-314. Tier: primary.
25. **NY DFS, Cybersecurity Risks Arising from AI** (industry letter, 2024-10-16). https://www.dfs.ny.gov/industry-guidance/industry-letters/il20241016-cyber-risks-ai-and-strategies-combat-related-risks. Tier: primary.
26. **NY DFS, managing third-party service provider risks** (industry letter, 2025-10-21). https://www.dfs.ny.gov/industry-guidance/industry-letters/il20251021-guidance-managing-risks-third-party. Tier: primary.
27. **NY DFS, small-business resources and exemptions** (500.19(a) still requires 500.11, 500.12 and others). https://www.dfs.ny.gov/cybersecurity/small-business-resources. Tier: primary.
28. **FinCEN, Residential Real Estate Rule page** (vacated 2026-03-19, on appeal). https://www.fincen.gov/rre. Tier: primary.
29. **ALTA, Best Practices page** (4.2 framework, identity-verification and vendor-vetting guidance, all 2025-08-19; content member-gated). https://www.alta.org/policies-and-standards/best-practices/. Tier: primary (titles only).
30. **US Census Bureau, County Business Patterns 2023, state file** (NAICS 531210, 541191, 541110, 541211). https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip. Tier: primary.
31. **NAR, existing-home sales** (3.98M SAAR, Aug 2026). https://www.nar.realtor/research-and-statistics/housing-statistics/existing-home-sales. Tier: primary.
32. **Internal:** `17-berkshire-diligence.md`, `22-cra-sizing-exit.md`, `07-smb-evidence-pivot.md`, `learning/LEDGER.md` (H1, H2, H3, H4, H14, H18), `research_notes/WARRANT AI native cyber pivot/gtm_category_creation.md`, `reports/WARRANT AI native cyber pivot.md`, `areas/auctus/state.md`, memory `project_auctus_pipeline_composition` (counts and segment mix only), `os/auctus/warrant-smb/call-sheet.md` (conversation count only). Tier: internal.

### Triangulation notes
- **Real-estate loss pool:** IC3 PDF (primary), HousingWire and Closinglock's IC3 summary (trade/vendor) agree on $275M and +58%.
- **Coverage-plus-verification is occupied:** CertifID's insurance page, its producer-affiliate FAQ and Qualia's Shield page (three primary vendor pages, two companies) converge.
- **Consolidation:** CertifID's article and press list plus Closinglock's homepage (both parties) agree; terms undisclosed on both.
- **No public premium credit:** TitlePac and Coalition (primary) are silent, and Coalition's claims report is silent. Three sources, but absence-of-evidence only. Not load-bearing until a broker confirms.
- **"AI-era" losses are small:** IC3 AI tables only (single primary source). DFS calls the threat significant without loss figures. Unverified as a trend.

## H19 evidence rows and the merge hazard

Rows were appended to `learning/inbox-T09.jsonl` in the inbox-T05 schema under **H19**. **`merge.py` will reject every H19 row until H19 exists in `hypotheses.json`. Because it still writes the file name to `merged.log`, a merge run before H19 is added loses the rows permanently.** Whoever owns `hypotheses.json` should add H19 *before* the next `merge.py` run. Suggested entry:

```json
{"id": "H19", "claim": "A distribution-advantaged security business exists in Auctus's SMB segments (RE brokerages, title/settlement, small professional firms) that beats CRA and maritime on size, payback and exit.", "supports_if": "segment-specific pool >$200M at a published price; a carrier credit/condition tied to controls Auctus could deploy; a measured Auctus conversion rate in title/settlement; an exit comp above ~3x revenue", "weakens_if": "incumbents already bundle verification+insurance via underwriters; pool <$200M; channel conversion unmeasured or brokerage-skewed; consolidator-only exits", "kill_relevant": false}
```
