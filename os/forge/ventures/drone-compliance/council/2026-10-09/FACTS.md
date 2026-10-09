# FACTS: drone-compliance (round 1 fact pack)

Clerk: pitch-seat, CLERK mode, 2026-10-09. Facts only, no opinion, no vote. Every line carries a source tag ([S#] external, [R#] repo); the list is at the bottom. Anything without a primary source is marked `UNSOURCED`. Sources tagged "via scout" were cited by the 2026-10-09 Berkshire scout brief [S41] and were **not re-read by the clerk** this run.

---

## 1. Competitors and substitutes

| Name | What it does | Price | Funding / scale |
|---|---|---|---|
| **Altana: Defense Supply Chain Compliance** ([page](https://altana.ai/auvsi-continuous-compliance)) | The user uploads a BOM and product data "once into a shared catalog." Screens NDAA §1260H, §889 and DFARS specialty-metals origin at product and facility level, plus Blue UAS eligibility, FOCI, ITAR/EAR, the Entity List, MEU lists and forced labour. Output is a "Product Passport" with alerts when the chain changes. Suppliers are invited to verify their tier "without a separate subscription." The page says Altana powers the supply-chain layer of AUVSI's Green UAS and ran continuous compliance for DDP Gauntlet I, "certifying 30+ platforms in two weeks." FCC is not mentioned. Small companies and self-serve are not mentioned [S1]. | Not listed. Change screening is "at no additional cost" [S1] | $200M Series C (2024-07-29) at a $1B valuation; ~$322M total raised [S2][S3]. No 2025-26 round found [S2]. Customers include Unusual Machines (NYSE American: UMAC), signed 2026-09-03 for supplier validation, NDAA/FCC compliance and Blue UAS Framework documentation [S4]. AUVSI partnership since 2025-10-29 [S5] |
| **AUVSI Green UAS** (Cleared / Certified tiers) ([IUS](https://insideunmannedsystems.com/auvsi-enhances-green-uas-program-with-new-tiers-aligned-with-federal-push-for-trusted-ndaa-compliant-u-s-drone-systems/)) | Industry certification of supply chain plus cyber. "Cleared" is a faster tier focused on component provenance, FOCI and cyber posture. Both tiers are recognized routes to Blue UAS [S18][S5] | No published fee found [S18] | Altana runs its supply-chain layer [S1][S5] |
| **Blue UAS Recognized Assessors**: AUVSI, Dark Wolf Solutions, Edgesource, Legion X, MTSI, SpiderOak ([DIU](https://www.diu.mil/latest/diu-seeking-recognized-assessors-to-support-blue-uas-ndaa-compliance)) | Third-party assessments of platforms and components for Blue UAS. Assessors "in most cases" contract directly with the applicant [S10] | Not public [S18] | Six named [S10]. The Blue list moved from DIU to DCMA in Dec 2025 (bluelist.dcma.mil) [S14] |
| **DCMA BOM template / DDP submission package** | The government's free template. DDP applicants file a BOM on it, plus a FOCI data sheet, a covered-telecom certification and "Part E – Supply Chain Compliance" assertions [S26 via scout] | Free [S26 via scout] | n/a |
| **Z2Data** ([page](https://www.z2data.com/landing/lpb/z2-vs-siliconexpert/)) | Component-data platform. Says it attaches country of origin and HTS code to each BOM line, and screens suppliers against §889, OFAC, the BIS Entity List, UFLPA and "30+ watchlists," with continuous monitoring. Whether it screens §1260H wasn't found [S12] | Not found | Not checked this run |
| **SiliconExpert** (Arrow) | Named by Z2Data as its direct comparison for component risk and compliance data [S12] | Not found | Not checked this run |
| **Cofactr** ([release](https://www.businesswire.com/news/home/20241212219735/en/Cofactr-Raises-$17M-Series-A-to-Streamline-Supply-Chain-So-Hardware-Manufacturers-Can-Iterate-Fast-While-Complying-With-Regulations-and-Policies)) | Component sourcing, procurement and supply-chain-risk platform for hardware teams. Customers in aerospace, defense and robotics; "50+ companies." Described as ITAR-compliant on AWS GovCloud. Its formal DDTC registration is not confirmed [S13] | Not found | $17.2M Series A, Dec 2024, led by Bain Capital; $28.8M total [S13] |
| **UAS Nexus: Drone Syndicate Store** ([DroneXL](https://dronexl.co/2025/11/20/uas-nexus-drone-syndicate-solve-blue-uas-supply-chaos)) | A vetted marketplace of NDAA- and Blue-compliant components, launched Nov 2025. It's a substitute on the sourcing side rather than the evidence side [S11] | Not found | Early stage; no public case studies [S11] |
| **Enterprise SCRM**: Govini, Exiger, Interos | Defense and federal supply-chain risk platforms | Not found | Govini: >$100M ARR, $150M from Bain (2025-10-13) [S37 via scout]. Exiger and Interos were named by the scout, not verified (UNSOURCED here) |
| **Defense consultancies** (e.g. BWCo) | Advisory on DDP entry [S30 via scout] | Not found | Not found |

**What makers do today with no product:**
- Gauntlet One findings put most supply-chain problems at tiers 3-5, "invisible to traditional country-of-origin screening." One OEM executive: "We don't really have that level of traceability" [S28 via scout].
- Component vendors publish their own NDAA compliance statements. Examples: ARK Electron's "NDAA compliant" page and a Frontier Precision NDAA Compliance Statement PDF dated 2026-06. The clerk saw these as search-result titles and didn't open them [S24].
- Makers fill in the free DCMA template [S26 via scout] and engage a recognized assessor [S10].
- Whether a 20-200-person maker has in-house compliance staff: UNKNOWN (no source found).

**Search for a direct occupant.** In this run's searches the clerk found no startup selling a self-serve DDP-phase or FCC-65% evidence workflow to small makers [S41 notes the same]. This is absence of evidence from search, not a census. Altana's page already offers BOM upload plus free supplier verification for drone makers [S1].

## 2. Market size

**Buyer counts (sourced):**
- DDP Qualifier (Camp Grayling, 2026-06-08 to 06-19): **49** drone companies competed and **19** advanced to Gauntlet II [S16].
- Gauntlet II (Fort Carson, Aug 2026): the top 5 in each of two mission areas were selected, so **10** companies. DDP will order **60,000 drones** from them, with quantities "finalized upon contract award" [S17].
- Blue UAS Cleared List: **>50 platforms from >30 manufacturers** as of early/mid 2026 [S14].
- A vendor-maintained directory lists **60+** US drone manufacturers. It's a commercial list, not a registry [S15].
- Altana says it processed **30+ platforms** in Gauntlet I [S1].
- Component makers selling into these OEMs: count UNKNOWN (no source found).
- Commercial makers filing new FCC IDs: count UNKNOWN (no source found).

**Spend per buyer:**
- No public price exists for Altana [S1], Green UAS [S18] or the Blue UAS assessors [S18].
- The scout's $12-36k/yr ACV is an assumption: **UNSOURCED**.
- The pitch-block hypothesis of $1-3k/month [S41] is **UNSOURCED**.

**Bottom-up arithmetic.** It can't be computed without an unsourced price.
- With sourced counts only (30-60 OEMs) × the scout's assumed $12-36k/yr, the result is **$0.36-2.16M/yr**. The price input is **UNSOURCED**.
- The scout's own figure, 150-400 companies × $12-36k = **$1.8-14.4M/yr** [S41], rests on two assumptions: **UNSOURCED**.

**Dollars at stake, as context (not the product's TAM):**
- DDP is a "$1 billion" plan to buy drones over two years, with 200,000+ drones by 2027 [S25 via scout][S1].
  - **Discrepancy:** PITCH.md says **$1.1B**. No source the clerk or the scout read gives $1.1B.
- Phase II order economics are an estimate of $5,500/$4,500 per drone and 4,000-9,500 drones per vendor, i.e. **~$22-47M per vendor**. These are pre-award trade estimates [S29 via scout].
- Late delivery at 5-8 months costs 20% of payment [S26 via scout].
- Phase III is ~Feb 2027 at ~$350M. This is a **single source** (a consultancy citing industry-day slides) [S30 via scout].
- The FY2027 request has >$74B for drone and counter-drone. It is **requested, not enacted** [S35 via scout]. The FY27 NDAA passed the House 216-212 (2026-07-22), and Senate cloture failed 50-46 (2026-07-14) [S34 via scout].

**Wider rules that touch more than drones:**
- **EO 14415** (signed 2026-07-20) directs the Secretary of War to create a regulatory process. Covered contractors and subcontractors would have to trace components, parts, software and materials to raw-material origin and run supply-chain due diligence. From 2027-01-01, waivers for certain covered materials are restricted [S23]. The implementing regulation was not found, and the number of covered contractors is UNKNOWN.
- **FY23 NDAA §5949** (chips) applies to federal procurement from 2027-12-23. The NPRM is out; no final rule was found [S39 via scout].
- **FY26 NDAA §842** (batteries) applies to new DoD programs from 2028-01-01 [S40 via scout].

## 3. Closest failed attempt

The clerk found **no failed startup with this exact wedge** (drone or defense supply-chain evidence packs). Three adjacent deaths follow, each with its stated reason.

- **TradeLens** (Maersk + IBM, a shared supply-chain documentation network). It was announced as discontinued in late 2022 and went offline by the end of Q1 2023.
  - **Stated reason:** it did not become commercially viable as an independent business. Maersk's head of business platforms: "the need for full global industry collaboration has not been achieved."
  - It had 300+ members at closure [S19].
  - Commentators add that competitors were wary of joining a rival's platform. That is opinion, not the stated reason [S19].
- **Everledger** (provenance and traceability platform, ~US$55M raised). It entered voluntary administration in April 2023.
  - **Stated reason:** an existing investor didn't fund its second tranche.
  - Jeweller reported early investors had withdrawn support, raising questions about the business model [S20].
- **AirMap** (drone *airspace* compliance and LAANC app, owned by DroneUp from 2021). It shut down its app on 2023-06-22 and exited LAANC.
  - **Stated reason:** to refocus on autonomy and BVLOS at scale.
  - A forum commenter tied it to the FAA dropping a proposed connectivity requirement. That is unconfirmed: **UNSOURCED** [S21].

## 4. Timing (what changed in the last 24 months)

- **2025-07-10:** the Hegseth "Unleashing U.S. Military Drone Dominance" memo, which puts one-way-attack drones in every Army squad by end-FY2026 [S36 via scout].
- **2025-10-29:** AUVSI integrated Altana into Green UAS and its Blue UAS assessor role [S5].
- **DIU recognized-assessor model:** Blue UAS reviews moved to third-party assessors [S10]. The Blue list moved from DIU to DCMA in Dec 2025 [S14].
- **2025-12-22:** the FCC put all foreign-produced UAS and UAS critical components on the Covered List (DA 25-1086). The exemptions are Blue UAS items and "domestic end products" (FAR 25.101(a): >65% domestic component cost for 2024-2028, 75% from 2029) [S31][S32 via scout].
- **2026-07-21:** the FCC extended the Blue and 65% exemptions from 2027-01-01 to **2028-01-01** and removed the end date for Conditional Approvals. It also sought comment on banning foreign military-grade drones for non-USG use [S7][S8][S9].
- **April 2026:** the DDP Supply Chain Migration Schedule set **13 component areas × 4 levels**: Phase 2 minimum and preferred (Aug 2026), Phase 3 minimum (Feb 2027), Phase 4 minimum (Aug 2027) [S6].
  - Phase 2 requires non-Chinese batteries and motors [S6].
  - Phase 3 adds §842-compliant cells, magnets with disclosed rare-earth feedstock, and US-controlled GCS repos. Phase 4 adds US-controlled flight-controller firmware repos. All of this is from trade press; the schedule PDF was **not read** by the clerk or the scout [S41].
- **May and Aug 2026:** the RFS makes the framework mandatory and "verified by the Drone Dominance Program." Non-compliance "may result in the rejection of the prototype delivery and forfeiture of payment" [S26][S27 via scout]. The clerk fetched the RFS PDF, but the text couldn't be decoded, so the quote is **not re-verified**.
- **June-Sept 2026:** the Qualifier (49), Gauntlet II (19), and 10 selected with 60,000 drones to order [S16][S17].
- **2026-07-20:** EO 14415 on defense supply-chain tracing to raw-material origin [S23].
- **2026-08-11:** the FCC revoked Odyssey Robot's authorizations over a false US-production claim [S33 via scout].
- **2026-09-03:** Altana signed Unusual Machines for Blue Framework documentation [S4]. The incumbent moved in the same window.
- **Technology timing:** PITCH.md cites no technology change. That LLM extraction of datasheets, certificates of origin and invoices is newly good enough: **UNSOURCED**.

## 5. The founder (repo files only)

**Live bets and how compass ranks them.**
- The compass bet is Alt. Ego as "the biggest bet," Auctus as "the cashflow engine," a 4.0 year and a high-performance body [R1 l.7].
- Its Dec 2027 targets: Auctus at $100k MRR; Alt. Ego with 10M beta users and seed funding; a 4.0; an S&T internship at JP Morgan [R1 l.10-15].
- Its 90-day markers: Auctus toward 15 qualified calls/wk, and Alt. Ego's Instagram reach climbing [R1 l.33].
- The compass doesn't mention defense, drones or a third venture.
- The compass was refreshed 2026-06-20 with the next refresh due 2026-09-18 [R1 l.3-4]. The 10-09 brief calls it "20 days overdue" [R12 l.27].
- A parent holding company "sits above both for future ventures" [R2 l.14].

**Status of each bet (registry):**
- **Alt. Ego:** friends beta; the 7-day funnel was 42 views, 15 starts, 6 completes. Pitch Council KILL 1-6 on 2026-10-08 (advisory) [R5].
- **Auctus:** live, "Zero paying clients. Stanton lost" [R5][R7 l.9].
- **WARRANT:** research stage, 0 conversations [R5].
- **Holdfast:** idea stage, Hult Prize 2027 entry [R5].
- The registry holds 25 ventures [R6 l.88].

**Time commitments:**
- **School:** Fall 2026 has 5 courses and 144 class meetings. The semester runs 2026-08-31 to 12-14, with finals 12-16 to 12-22. Tuesday runs 12:30 to 7:30 pm [R4 l.5-24].
- **WOW Brand:** Business Development Intern (Outbound), Jul 2026 to present [R2 l.15]. Hours available for an internship: "10-15"/wk, confirmed 2026-08-28 [R3 l.90].
- **Alt. Ego reels:** three a day (D2C, meme, founder-led), and Kenneth posts every one by hand [R10]. The founder lane "needs filming every day from day 1." The decision itself records "Filming every day sits against the non-negotiables in the compass" [R10 l.52-53]. Founder reels move to his personal IG [R11]. Kill check 2026-10-25 [R10][R11].
- **Auctus:**
  - The free-call front door has kill check 2026-12-01 [R9].
  - Newsletter issues 11-13 must be written by 10-27 [R7 l.25].
  - He is Co-VP of Hall Street Fund [R7 l.26].
- **WARRANT:** until 2026-11-15, the only permitted work is two co-founder talks. Tripwire 11-15, kill check 12-15 [R8].
- **Holdfast:** kill check 2026-12-15 [R5].
- **S&T recruiting:** small-firm first sends Tue 10-13 [R12 l.77]. Two applications closed 10-09 with "0 submitted from 33 packets" [R12 l.11].
- **Compass non-negotiables:** 8+ h sleep, gym 4+ days/wk, 15 min reading/day, time for self, friends and family [R1 l.23-29].
- The Self OS shows "14+ days of blank journal. Non-negotiables unverifiable" [R12 l.30].
- Kenneth's hours aren't logged [R8 l.19]. The board estimated **10 discovery calls at about 15-20 Kenneth-hours** [R8 l.108]. The pitch's ask is exactly 10 calls over two weeks (PITCH.md l.17).

**Track record relevant to this venture:**
- **Defense network / clearance:** PITCH.md says he has neither (l.15). A grep of `decisions/` for drone or defense returned 0 files. No repo file names a defense or drone contact.
- **B2B outbound selling (Auctus, founded Jan 2026 [R2 l.24]):**
  - 0 of 1,303 deals came inbound, all bmw outbound.
  - 17 LinkedIn posts lifetime, 0 replies [R7 l.15].
  - Zero paying clients [R7 l.9].
  - 99 recovered call outcomes: 53 connects, 0 booked [R5, sales-trainer].
  - Keel phase-0 gate: 0 of 12 [R5].
- **Compliance products:**
  - **WARRANT** (EU CRA compliance) has 0 conversations. Its CRA sizing reads "LEANING NO" [R5]. The board chairman's quote: it "moved from SMB to maritime, then to enterprise, then to CRA in 48 hours … on zero conversations" [R8 l.83]. WARRANT "does not pivot a fifth time" [R8 l.29].
  - The scout says this venture is **not** a WARRANT pivot [S41].
- **Regulatory research and writing:** The Bottleneck newsletter is built from primary regulatory and agency data (FinCEN rule, HMDA, MBA) [R7 l.28-31].
- **Prior roles:** IB intern at Acquisition Network (M&A deal sourcing), Oct 2025 to Mar 2026, ended [R2 l.15].
- **Contacts:** he knows 2 cybersecurity people, backgrounds unknown [R6 l.29].
- **Kill check on this venture:** none. The registry has `kill_check: null` [R5], and no `decisions/` file mentions this venture.

**US-person status** (PITCH.md l.15 marks it UNKNOWN and says it gates DDP work):
- `areas/career/profile.yml` records `work_authorization: US citizen or permanent resident - authorized without sponsorship`, under a header reading "Confirmed by Kenneth 2026-08-28" [R3 l.67-72].
- 22 CFR 120.62 defines a U.S. person to include a lawful permanent resident (8 U.S.C. 1101(a)(20)) and a "protected individual" (8 U.S.C. 1324b(a)(3)) [S22].
  - The page cites §1324b(a)(3) but doesn't reproduce it, so that it covers US citizens is **UNSOURCED** in this file.
- The file doesn't record which of the two (citizen or LPR) applies.
- SBIR ownership requires >50% US citizens or permanent residents [S38 via scout].

## 6. The prototype

**No prototype on disk** when this file was written. A glob of `os/forge/ventures/drone-compliance/**` on 2026-10-09 returned only `council/2026-10-09/PITCH.md`. The chair says `prototype/index.html` is being built in parallel, so seats should open that path themselves and describe what they see. The clerk describes nothing it didn't see.

## 7. Open unknowns

**From PITCH.md:**
- Whether the target buyers have compliance staff today: UNKNOWN.
- Price: UNKNOWN. No competitor or certification fee is public [S1][S18].
- "Why Kenneth": UNKNOWN.
- US-person status: marked UNKNOWN in the pitch, but a repo file records "US citizen or permanent resident" (see §5) [R3]. Citizen vs LPR is not recorded.

**What the clerk couldn't find or verify:**
- **ITAR / CUI status of a part-number-only BOM** for a DDP drone. No guidance was found. It needs export counsel [S41]. This decides whether hosting must be ITAR- or DFARS-7012-grade.
- **Altana's reach to small makers.** Its page lists no price and doesn't mention small companies or self-serve [S1]. Whether a 20-person maker can buy it, at what price, is UNKNOWN.
- **The DDP Supply Chain Migration Schedule PDF.** It wasn't read. Phase contents come from trade press [S6], and one consultancy disagrees on which items are minimum vs preferred [S41].
- **The RFS forfeiture quote** is primary per the scout [S26]. The clerk's fetch couldn't decode the PDF, so it isn't re-verified.
- **Who the 10 Gauntlet II selectees are.** The names weren't retrieved [S17].
- **Phase III timing and size** (~Feb 2027, ~$350M): single source [S30 via scout].
- **The $1.1B DDP figure in PITCH.md:** no source found. The sources say $1 billion [S1][S25].
- **Component-maker and FCC-filer counts:** UNKNOWN.
- **Whether makers would upload BOMs to commercial SaaS:** UNKNOWN. No source found.
- **EO 14415's implementing regulation** (scope, dates, covered population): not found [S23].
- **Reliance and E&O exposure** if an evidence binder is wrong: UNKNOWN [S41].
- **A failed attempt at this exact wedge:** none found (§3).
- **Z2Data and SiliconExpert §1260H coverage, and funding:** not found [S12].

---

## Sources

External, read or searched by the clerk this run (accessed 2026-10-09):
- S1. Altana, "Defense Supply Chain Compliance & Verification" (AUVSI Continuous Compliance). https://altana.ai/auvsi-continuous-compliance, read via r.jina.ai. Vendor page.
- S2. Crunchbase News, Altana $200M Series C at $1B. https://news.crunchbase.com/venture/supply-chain-startup-unicorn-altana
- S3. Caplight, Altana profile (round date 2024-07-29). https://www.caplight.com/company/altana-ai
- S4. Unusual Machines press release, Altana partnership (2026-09-03). https://www.newswire.com/news/unusual-machines-strengthens-supply-chain-intelligence-through-strategic
- S5. Inside Unmanned Systems, "AUVSI and Altana Partner…" (2025-10-29). https://insideunmannedsystems.com/auvsi-and-altana-partner-to-bolster-supply-chain-security-for-green-uas-and-blue-uas-programs/
- S6. Inside Unmanned Systems, "Inside the Drone Dominance Supply Chain" (2026-07-22). https://insideunmannedsystems.com/inside-the-drone-dominance-supply-chain-what-every-u-s-drone-company-must-source-and-by-when/
- S7. FCC fact sheet DOC-423277A1 (2026-07-21). https://docs.fcc.gov/public/attachments/DOC-423277A1.pdf
- S8. FCC Public Notice DA 26-761. https://docs.fcc.gov/public/attachments/DA-26-761A1.pdf
- S9. Inside Unmanned Systems, "FCC Widens Drone Crackdown". https://insideunmannedsystems.com/fcc-widens-drone-crackdown-exemptions-extended-new-import-ban-proposed-first-revocation-case-opened/
- S10. DIU, "DIU seeking recognized assessors to support Blue UAS NDAA compliance". https://www.diu.mil/latest/diu-seeking-recognized-assessors-to-support-blue-uas-ndaa-compliance
- S11. DroneXL, UAS Nexus Drone Syndicate (2025-11-20). https://dronexl.co/2025/11/20/uas-nexus-drone-syndicate-solve-blue-uas-supply-chaos
- S12. Z2Data, "Z2 vs SiliconExpert". https://www.z2data.com/landing/lpb/z2-vs-siliconexpert/ Vendor page.
- S13. Business Wire, Cofactr $17M Series A (2024-12-12). https://www.businesswire.com/news/home/20241212219735/en/
- S14. DroneXL, "Blue UAS Cleared List" guide (updated Aug 2026). https://dronexl.co/guides/blue-uas-cleared-list/
- S15. ModalAI, "2026 U.S. Drone Manufacturers Comprehensive List". https://www.modalai.com/pages/2026-u-s-drone-manufacturers-comprehensive-list Vendor list.
- S16. Inside Unmanned Systems, "19 Companies Out of 49 Contenders Qualify…". https://insideunmannedsystems.com/19-companies-out-of-49-contenders-qualify-for-drone-dominance-gauntlet-2-trial/
- S17. SoldierSystems, "Drone Dominance Program Announces Gauntlet II Results" (2026-09-25). https://soldiersystems.net/2026/09/25/drone-dominance-program-announces-gauntlet-ii-results/
- S18. Inside Unmanned Systems, AUVSI Green UAS new tiers. https://insideunmannedsystems.com/auvsi-enhances-green-uas-program-with-new-tiers-aligned-with-federal-push-for-trusted-ndaa-compliant-u-s-drone-systems/ The search for Green/Blue pricing found no fee.
- S19. TradeLens shutdown. https://www.supplychaindive.com/news/Maersk-IBM-shut-down-TradeLens/637580/ and https://www.gtreview.com/news/top-stories/maersk-and-ibm-pull-the-plug-on-tradelens/
- S20. Everledger administration. https://rapaport.com/news/everledger-australia-in-administration-after-investor-pulls-out/ and https://www.startupdaily.net/?p=111461
- S21. AirMap app shutdown. https://dronedj.com/2023/05/30/airmap-laanc-drone-app-shutdown/ and https://uavcoach.com/airmap-closes-app/
- S22. 22 CFR 120.62 ("U.S. person"), Cornell LII. https://www.law.cornell.edu/cfr/text/22/120.62
- S23. EO 14415, "Securing America's Defense Supply Chains…" (2026-07-20). https://www.whitehouse.gov/presidential-actions/2026/07/securing-americas-defense-supply-chains-and-ensuring-domestic-acquisition-of-critical-materials/ , https://www.wiley.law/alert-New-Executive-Order-Expands-Supply-Chain-Due-Diligence-for-Defense-Contractors , https://blog.protiviti.com/2026/08/05/executive-order-14415-aerospace-defense-supply-chain-readiness/
- S24. Vendor NDAA statements, seen as search-result titles only. https://arkelectron.com/ndaa-compliant/ and https://shop.frontierprecision.com/wp-content/uploads/2026/06/Frontier-Precision-Flybotix-ASIO-X-NDAA-Compliance-Statement.pdf

External, via the scout brief [S41], not re-read by the clerk:
- S25. dronedominance.mil home page. https://www.dronedominance.mil/
- S26. S2MARTS DDP Gauntlet II RFS Rev 1 (2026-05-05). https://www.dronedominance.mil/assets/images/S2MARTS%20Drone%20Dominance%20G2%20RFS.pdf The clerk fetched it, but the PDF text was undecodable.
- S27. S2MARTS DDP Phase 2.5 Mission C RFS Rev 2 (2026-08-05).
- S28. Inside Unmanned Systems, "Scaling What Works" (2026-07-14).
- S29. Inside Unmanned Systems, "Gauntlet II: What the DDP Is Asking…" (2026-07-14).
- S30. BWCo Consulting, "Drone Dominance Program: three doors for founders". Single source.
- S31. FCC Public Notice DA 26-22 (2026-01-07).
- S32. 48 CFR 25.101(a), Cornell LII.
- S33. DroneLife / Hogan Lovells, Odyssey Robot revocation (2026-08-11).
- S34. CRS IN12704 (2026-09-01).
- S35. FY27 request: Forecast International, Defense One, DroneXL.
- S36. Breaking Defense / DefenseScoop on the 2025-07-10 Hegseth memo.
- S37. Bain Capital, Govini >$100M ARR (2025-10-13).
- S38. 13 CFR 121.702, Cornell LII.
- S39. Inside Government Contracts / Crowell on the §5949 NPRM.
- S40. robotics.press on FY26 NDAA §842.
- S41. Berkshire scout brief, `JARVIS/wiki/raw/agents/berkshire/2026-10-09-ai-native-defense.md` (internal; conviction "research-deeper").

Repo:
- R1. `compass.md`
- R2. `memory.md`
- R3. `areas/career/profile.yml`
- R4. `areas/school/state.md`
- R5. `os/forge/ventures/registry.json`
- R6. `os/forge/MEMORY.md`
- R7. `os/auctus/MEMORY.md`
- R8. `decisions/2026-10-04-warrant-kill-condition.md`
- R9. `decisions/2026-10-07-auctus-free-call-and-reminders.md`
- R10. `decisions/2026-10-08-altego-unflinching-and-three-lane-daily.md`
- R11. `decisions/2026-10-09-altego-founder-lane-personal-account.md`
- R12. `journal/daily/2026-10-09.md`

Sources: 53 cited, 8 UNSOURCED.
