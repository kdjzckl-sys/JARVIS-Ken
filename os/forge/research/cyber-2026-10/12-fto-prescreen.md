---
owner: forge (ANVIL)
date: 2026-10-04
type: FTO pre-screen
author: vision (dispatched by ANVIL)
mode: dossier
status: pre-screen only. NOT a legal opinion. Public sources only. Claims read for US patents; claims NOT read for the WO/PCT family that matters most. A patent attorney runs the real FTO before any raise.
depends_on: 03-warrant-product-spec.md, 08-overnight-synthesis.md, 11-ot-remote-access-teardown.md
---

# WARRANT wedge B: freedom-to-operate pre-screen

**This is not a legal opinion.** It's an engineer's triage of public records, written so a patent attorney can start from a shortlist instead of a blank page. Nothing here clears WARRANT to ship, raise, or sell. Before any fundraise, a registered patent attorney does the real freedom-to-operate (FTO) analysis.

**Three terms used throughout:**
- **Freedom to operate (FTO):** whether you can make and sell a product without infringing someone else's *in-force* patent claims. It's a separate question from whether *you* can patent something.
- **Independent claim:** a patent claim that stands alone and doesn't refer back to another claim. You infringe only if your product does *every* element of at least one claim. Independent claims are the broadest, so they're the ones that matter for FTO.
- **Priority date:** the earliest filing date a patent application can rely on. Anything public before that date can be prior art against it. Anything you build after it can infringe it once it grants.

---

## What this could not resolve

1. **The claims of the Das PCT family are unread.** That includes WO2026150382, the "Mothership" (8,598 pages, "200+ claims" by the holder's own count), WO2026150383, and PCT/IB2026/055615, which the IETF draft cites. WIPO PATENTSCOPE served a bot challenge, and so did Espacenet. Google Patents doesn't index these WO numbers yet and later rate-limited this box. **I can't say whether any Das claim reads on WARRANT.** This is the single biggest open item.
2. **Whether PCT/IB2026/055615 and WO2026150382 are the same application.** The IPR disclosure calls both of them "the Mothership" [3]. That they're one filing is an inference, not a verified fact.
3. **Whether any US patent listed here is still in force.** I didn't check maintenance-fee status, because USPTO Patent Center is interactive-only. "Granted" doesn't mean "in force".
4. **Continuations.** Cisco and others often file continuation applications with broader or different claims. I couldn't see pending unpublished continuations, and nobody can see them until they publish.
5. **EP and WO coverage is thin.** Claim-text search ran on USPTO full text (US grants and published US applications) [16]. For EP and WO I only screened titles through Google Patents before the rate limit hit. Some EP-only titles weren't read, for example Siemens EP3613171B1 (blockchain access control in an industrial network) and Honeywell EP3444684B1 (secure connection to field devices).
6. **Claim construction.** Whether WARRANT "reads on" a claim depends on how a court would interpret words like "view of the interface" and "access to an endpoint device". Everything below about reading or not reading is an engineering reading, marked as such.

---

## Answer

**The primitive is public and partly owned. The full combination is not claimed by anything I could read, but one live portfolio could not be read at all.**

- **The IETF draft is not a neutral spec. It's the public face of a patent programme.** `draft-das-ot-actuation-finality-00` [1] specifies the WARRANT primitive almost exactly: hold every OT write as "non-effective", bind device, tag, value, units and mode into a SHA-256 "write digest", commit evidence *before* issuing authority, issue single-use authority bound to that digest, and have the sink verify, consume and only then drive I/O. Timeout must never actuate (fail-closed). Section 24 of the draft says "Related concepts appear in the DAS Protocols family, including PCT/IB2026/055615." Two formal IETF IPR disclosures, **#7569 (2026-08-28) and #7610 (2026-09-20), list this exact draft** [2][3]. They name WO2026150382, WO2026150381 and WO2026150384, plus 18 PCT applications and 32+ Indian provisionals, with a stated priority chain back to **2025-08-17** [2][3][4].
- **None of those claims is granted yet.** The holder says so himself [2][5]. He also says the International Searching Authority (ISA) raised inventive-step objections on some of them [3]. A PCT application can never be infringed directly, because the PCT grants no "international patent" [13]. The risk is in the future: a US national-phase filing (deadline about **2028-02-17**, 30 months from the stated priority; my inference [13]) that grants with claims covering WARRANT.
- **That future risk can reach back in time.** Under 35 U.S.C. §154(d), a granted US patent can collect a "reasonable royalty" for use since the *WO publication date*, if two things hold: the issued claims are "substantially identical" to the published ones, and the user had "actual notice" of the published application [12]. ANVIL now has notice of these WO numbers. Counsel needs to know that.
- **The FRAND promise doesn't protect WARRANT.** FRAND means "fair, reasonable and non-discriminatory" licensing. The holder limits it to "Necessary Patent Claims" of a specification the IETF actually *adopts* [3][5]. These are individual drafts with no working-group adoption, and he says outright that "Entire Mothership ≠ FRAND".
- **The one granted claim that sits closest to WARRANT is Cisco's US 12,744,779 B2**, granted 2026-09-22 [6]. It claims real-time approval of individual actions in a remote access session. In every independent claim, though, the approval prompt is shown as "enhanced contextual information overlaid on the view of the interface" that both the user device and the overseeing device display. **WARRANT avoids it by never mirroring a session view to the approver.** The approver gets a structured write card instead: device, tag, old and new value, digest. Cisco sells an OT remote access product (Secure Equipment Access) whose approver console already shows "commands sent to the asset" [17]. That makes Cisco the most motivated potential asserter (inference).
- **Hash-chained audit logs are free to use.** The foundational patent, Counterpane US 5,978,475 (Schneier–Kelsey, filed 1997), has expired [11]. A plain hash chain is prior art, not a risk. A blockchain or consensus ledger is a different matter, so stay away from it (see Rockwell below).
- **Can we patent the primitive?** (inference) Almost certainly not. Per-write hold, human approval, digest-bound single-use authority and evidence committed before actuation were publicly described on 2026-08-27 [1], in WO publications from mid-2026 [2], and per-action approval in remote sessions is in Cisco's filing [6]. **What might still be patentable is narrow.** Candidates are below, and each is weak.

---

## Hits table

Status means what the record shows. "In force" isn't verified for any of them (see the unresolved items). Risk reads are engineering reads (inference), not legal conclusions.

| # | Number | Title (short) | Assignee | Priority / filed | Status | Independent claim, in one plain sentence | Risk read |
|---|---|---|---|---|---|---|---|
| 1 | **WO2026150382** (+ PCT/IB2026/055615, WO2026150381/-383/-384, 18 PCTs, 32+ IN provisionals) | Hardware-rooted execution-finality system ("Mothership") | Sangam (Kumar) Das, individual | Holder states priority chain to 2025-08-17; WO filed 2026-06-04 [2][4] | **Pending, international phase**; not granted (holder-stated); ISA inventive-step objections on some (holder-stated) | **Claims not read.** Spec family covers digest-bound, single-use, consumed authority at an actuation sink for OT writes [1] | **UNRESOLVED, potential BLOCKING-RISK in future.** Highest-priority counsel item. |
| 2 | **US 12,744,779 B2** (pub. app. US 2025/0323915 A1) | Granular administrator approval of user commands and actions in remote access sessions | Cisco Technology | Filed 2024-04-10 | **Granted 2026-09-22** | A device gives a user and an overseer the same view of a remote device's interface, lets allowed actions through, and holds restricted actions for the overseer's real-time approve/deny, shown as context *overlaid on that shared view* (cl. 1, 12, 18) [6] | **DESIGN-AROUND.** Don't render the approval on a mirrored session view. Use a structured write card on a separate approver surface, and don't screen-share RDP/VNC to the approver with an approve overlay. Becomes a near-BLOCKING-RISK if WARRANT adds watch-the-session approvals. |
| 3 | **US 12,519,751 B2** | Controlling and executing anomaly commands in multi-network environment | Samsung SDS | Filed 2024-05-30 | Granted 2026-01-06 | A bastion host with workers in subnets of several networks pulls out user commands, matches them to anomaly patterns, blocks those not permitted, and tells the user an approval procedure that *differs by pre-classified anomaly level* (cl. 1) [7] | **DESIGN-AROUND.** Reads only if WARRANT pattern-classifies writes into preset levels with level-specific approval procedures across multi-site bastion workers. Keep one uniform per-write approval rule, or define risk tiers by the write's *target and value envelope* rather than by "anomaly pattern" matching. Counsel should confirm. |
| 4 | **US 10,542,007 B2** | Command authentication related to control of industrial systems | General Electric | Filed 2017-12-28 | Granted 2020-01-21 | A jump host in front of a unit controller lets a remote command through only if its syntax-string identifier exactly matches a whitelist, while commands are stored in a cloud app that the jump host periodically polls (cl. 1, 12) [8] | **DESIGN-AROUND.** This is a real trap for ships: outbound-only polling over VSAT is the natural architecture. Reads only if WARRANT combines exact-match whitelist auto-authentication with cloud store-and-poll. Use human approval (not whitelist) as the gate, or push over a broker-initiated tunnel rather than "periodically sending a query" for stored commands. |
| 5 | **US 12,071,201 B2** (pub. US 2021/0171158 A1) | Vessel secure remote access system and method | Kongsberg Maritime | Filed 2019-07-05 | Granted 2024-08-27 | (cl. 1) An on-board maintenance access device, enabled or disabled by a remote control station over a second link, plus a manual on-board selector with a "forced remote off" state. (cl. 10) A three-state on-board switch: remote-on, forced-off, forced-on [9] | **DESIGN-AROUND.** Direct maritime overlap with "local control preserved". Don't build a three-position on-board selector with remote/forced-off/forced-on semantics, and don't let a separate remote control station toggle the broker over a second link. A two-state local kill switch looks clear of cl. 10, but cl. 1 still needs counsel. |
| 6 | **US 9,961,112 B2; US 10,348,772 B2** | Enforcing realtime access controls for endpoints | Bomgar (now BeyondTrust) | Priority 2015-04-20 | Granted 2018 / 2019 | A PAM appliance sets up a session per policy and sends a session report to an approver device ('112 cl. 1). An approver device receives a request to grant an accessor access to an endpoint and answers per policy ('772 cl. 7) [10] | **DESIGN-AROUND / watch.** Per-*write* approval looks like a different act from per-*session access* approval (inference). But if WARRANT also offers just-in-time session-access approval (every SRA does), '772 cl. 7 reads broadly. Validity against pre-2015 PAM dual-control is questionable (inference, unverified). Counsel item. |
| 7 | **US 10,075,415 B2** | Content-aware firewalling ... for industrial automation | Bayshore Networks (acq. by OPSWAT) | Priority 2014-09-16 | Granted 2018-09-11 | A device applies a policy object, written in a language different from the machine's control language, to industrial traffic, translates the communication into the control language, and modifies traffic based on whether the constraint holds (cl. 1, 5, 9) [14] | **DESIGN-AROUND (low).** Every independent claim requires translating between a policy language and the control language. WARRANT parses Modbus/S7/OPC UA natively and forwards the original frame unmodified on approval (no translation step). Counsel should check whether rendering a write for the approver counts as "translating". |
| 8 | **US 10,356,226 B2** | Secure connection with protected facilities | Waterfall Security Solutions | Priority 2016-02-14 | Granted 2019-07-16 | Two TCP proxies emulate one TCP connection over two separate one-way paths with distinct interface addresses [15] | **IRRELEVANT** unless WARRANT adopts a unidirectional-gateway split-path transport. |
| 9 | **US 5,978,475** | Event auditing system (Schneier–Kelsey secure audit log) | Counterpane | Filed 1997-07-18 | **Expired** (20 years from filing, 35 U.S.C. §154(a)(2) [12]) | Each log entry is chained to the previous entry's verification value under a key evolved by hashing the previous key (cl. 1, 23, 25) [11] | **PRIOR-ART-ONLY.** Helps us: a forward-secure hash-chained log is free to use. |
| 10 | **US 10,928,803 B2** | Managing blockchains for multiple components in an industrial facility | Rockwell Automation | Priority 2018-05-02 | Granted 2021-02-23 | An industrial controller runs a control program and takes part in consensus validation of events on an industrial blockchain shared with other devices (cl. 1, 12, 18) [18] | **IRRELEVANT** if WARRANT's log is a single-writer hash chain (no consensus, no ledger on the controller). Don't put a blockchain on the PLC. |
| 11 | US 12,432,218 B1; US 11,201,872 B2 | Zero-trust enforcement in OT; inline filtering for IoT access | Xage Security | 2023 / 2019 | Granted | Multi-layer MFA with a zero-trust access score per layer or zone; identity-based firewall rules with session info posted to a distributed repository [19] | **IRRELEVANT** to per-write approval as claimed. Watch Xage's continuations (it's the closest OT vendor by product). |
| 12 | US 10,091,239 B2 | Auditing and policy control at SSH endpoints | SSH Communications Security | Priority 2012-01-24 | Granted 2018 | A stateful firewall intercepts and decrypts encrypted traffic per a policy-server instruction and sends it to an external audit server [20] | **IRRELEVANT** (WARRANT terminates OT protocols. It doesn't decrypt-and-forward to an audit server). |
| 13 | US 12,556,540 B2; US 9,385,870 B2; US 10,250,619 B1 | Rockwell secure remote access; Tosibox trust grant; Mission Secure overlay | Rockwell / Tosibox / Mission Secure | 2021 / 2013 / 2015 | Granted | A cloud VPN to selected assets with no inbound port plus digital-twin analytics; key-device certificate trust-relationship setup; physical-signal overlay forensics [21] | **IRRELEVANT** as claimed. |

**Non-patent prior art that helps us (PRIOR-ART-ONLY):** the Das draft itself (public 2026-08-27) [1]; OPSWAT MetaDefender OT Access, which ships static per-function-code protocol policies on a remote-access broker [22]; the expired Schneier–Kelsey design [11]. All of these are prior art against *anyone's* later filing on the same primitive. That includes ours, and any later continuation by a third party. They don't invalidate the Das family, though, because its stated priority (2025-08-17) predates them.

**No patent I read claims the full WARRANT combination.** That combination is: protocol-aware OT write interception on a remote conduit, plus named-human per-write approval, plus digest-bound single-use authority, plus a hash-chained log exported as survey or insurance evidence. Two caveats: the Das claims are unread, and the search was US-text-only.

---

## Is any of this patentable by us?

(inference throughout; for counsel to test)

The core primitive is gone. Novelty died on 2026-08-27 [1] at the latest, and the WO publications and Cisco's application (published 2025) push the date earlier. The US one-year grace period only covers the inventor's *own* disclosures, so it doesn't help us. Anything we file has to be narrow and practical. These are the candidates, weakest first:

1. **The maritime survey-evidence artefact.** A method that turns the per-write log into a class-survey package. Each approved remote write maps to the specific IACS UR E26/E27 requirement it evidences, and the package carries inclusion proofs that a surveyor can verify offline, with no access to the broker. Weakness: mapping log records to compliance clauses is likely to be found obvious.
2. **Approval under intermittent satellite links.** Fail-closed behaviour when the approver is ashore and the VSAT/Starlink link drops mid-pending-write: a pre-delegated on-board approver, pending writes that expire with the link epoch, and a reconciliation proof once the link returns. Weakness: Das §16.2 already describes "hot-path envelopes" pre-approved by a cold evaluation [1].
3. **OEM–owner co-signature.** The vendor's engineering tool signs the intended write, the owner's approver co-signs, and the PLC-side broker accepts only the joint signature. Weakness: maker-checker is in Das §14 [1].

**My read:** the cheaper and more durable move is probably a **defensive publication** of WARRANT's specific embodiments. That would block later third-party claims, including Das continuations, from narrowing onto them. Pair it with trade-secret protection of the protocol parsers and the evidence-package format. This is a strategy call for counsel, not a recommendation.

---

## Top 3 risks to resolve with counsel

1. **The Das PCT family.** Pull the published claims and ISA written opinions for WO2026150382, -381, -383, -384, the WO numbers in disclosure #7578, and PCT/IB2026/055615 from PATENTSCOPE, then map them to WARRANT element by element. Also ask:
   - How should ANVIL handle "actual notice" under §154(d) now that it has the WO numbers?
   - Is it worth filing third-party observations at WIPO citing pre-August-2025 prior art? Candidates: OPSWAT/Bayshore protocol-write policy (2014 priority) [14], DNP3 Secure Authentication, Cisco's per-action remote approval application, and the expired Schneier–Kelsey log [11].
   - Does the holder's stated inability to fund broad national-phase entry [5] mean the US is likely or unlikely? His own statement cuts both ways.
2. **Cisco US 12,744,779 B2 and continuations.** Get a claim-construction read on "view of the interface associated with the remote device" and "overlaid". Does a structured tag/value card count as a "view of the interface" of a PLC? Search for pending Cisco continuations. Freeze the approver-UX design-around (no mirrored session view) into the spec before any demo.
3. **Maritime architecture traps.** Kongsberg US 12,071,201 B2 (on-board three-state selector, remote toggle station), GE US 10,542,007 B2 (whitelist plus cloud store-and-poll), and Samsung SDS US 12,519,751 B2 (anomaly-level approval procedures across multi-network bastion workers). All three read on architectures a ship product would reach for by default. Decide the on-board local-control mechanism, the VSAT transport pattern, and how risk tiers are defined with counsel *before* building them. Also check maintenance-fee status on all three.

---

## How this connects

- **Strengthens** `11-ot-remote-access-teardown.md` row 26 and finding 6 ("the primitive is now public prior art"). It's public, and it's also under a pending patent programme. The teardown's "weakens any novel-primitive patent story" holds. The risk it missed is that the same author may *own* claims on it.
- **Strengthens** `08-overnight-synthesis.md` IP watch. The guess that an "independent inventor" signals a filing is now confirmed by the record [2][3].
- **Contradicts** any reading of the Das draft as a free, open standard to implement against. It's an individual draft with a non-FRAND reservation on everything outside Necessary Claims of an adopted spec [3].
- **New page worth writing (wiki, via JARVIS):** `[[ietf-ipr-and-frand]]`. It would cover how BCP 79 / RFC 8179 disclosures work, why "FRAND" on an individual draft protects nobody, and how §154(d) provisional rights reach back to the publication date. That's reusable for any future standards-adjacent build (MCP authorization, agent auth).

## If ANVIL wants to push further

- Pull the WO claims from a box that can pass the PATENTSCOPE challenge (interactive browser), and fill row 1 of the table. That's a one-hour job that turns the biggest unknown into a known.
- Run the same pre-screen on the **agent-side WARRANT** (MCP proxy, single-use tokens per tool call). The Das portfolio has a dedicated agentic family (`draft-das-agentic-execution-finality`, `draft-das-agentic-tool-binding`, `draft-das-execution-handle`, all under disclosure #7610 [3]), and that family is likely *closer* to the SMB agent product than the OT draft is to wedge B (inference).

---

## Sources

Accessed 2026-10-04. Tiers: **primary** (statute, patent record, IETF record, official docs), **trade**, **scraped**. US claim text was read in full from USPTO Patent Public Search (ppubs.uspto.gov) full-text records [16]. The Google Patents URLs are given as stable human-readable links to the same documents.

1. **IETF, draft-das-ot-actuation-finality-00, "A Setpoint Write Is Not Actuation", S. Das, 2026-08-27.** https://www.ietf.org/archive/id/draft-das-ot-actuation-finality-00.txt — full text read. §§7–12 cover the primitive, §16.2 hot-path envelopes, §14 dual control, §24 cites PCT/IB2026/055615. Tier: primary.
2. **IETF IPR disclosure #7569, Sangam Kumar Das, 2026-08-28.** https://datatracker.ietf.org/ipr/7569/ — read via datatracker API (`/api/v1/ipr/holderiprdisclosure/7569/`, `/api/v1/ipr/iprdocrel/?disclosure=7569`). Lists draft-das-ot-actuation-finality rev 00. WO2026150382/-381/-384. "Priority framework dates back to 17 August 2025". "Patent claims are not granted yet". Tier: primary (holder's own statement).
3. **IETF IPR disclosure #7610, Sangam Kumar Das, 2026-09-20.** https://datatracker.ietf.org/ipr/7610/ — covers 41 drafts including draft-das-ot-actuation-finality-00. Lists 18 PCT/IB applications (incl. PCT/IB2026/055615 "THE DAS PROTOCOLS / Mothership — Examined"), Indian app. 202631112226, "200+ claims", ISA inventive-step objections, FRAND limited to Necessary Patent Claims of an adopted IETF spec. Tier: primary (holder's own statement).
4. **IETF IPR disclosure #7566, 2026-08-25.** https://datatracker.ietf.org/ipr/7566/ — WO2026150382 filed 2026-06-04, WO2026150384 filed 2026-06-10, "32 Indian provisional patent applications beginning in December 2025", priority traces to August 2025. Tier: primary (holder-stated).
5. **IETF IPR disclosures #7576, #7577, #7578, #7582 (2026-08-31 / 09-01).** https://datatracker.ietf.org/ipr/7578/ — adds WO2026176422, WO2026172334, WO2026172336, WO2026150383 and WO2026172333. Each says "Entire Mothership ≠ FRAND", "claims not granted yet", and limited funds for national phase. Tier: primary (holder-stated).
6. **US 12,744,779 B2, Cisco, "Granular administrator approval of user commands and actions in remote access sessions", appl. 18/631,160, filed 2024-04-10, granted 2026-09-22.** https://patents.google.com/patent/US12744779B2/en — all 20 claims read. Tier: primary.
7. **US 12,519,751 B2, Samsung SDS, filed 2024-05-30, granted 2026-01-06.** https://patents.google.com/patent/US12519751B2/en — claim 1 read. Tier: primary.
8. **US 10,542,007 B2, General Electric, filed 2017-12-28, granted 2020-01-21.** https://patents.google.com/patent/US10542007B2/en — claims 1 and 12 read in full. Tier: primary.
9. **US 12,071,201 B2, Kongsberg Maritime, filed 2019-07-05, granted 2024-08-27; pre-grant pub. US 2021/0171158 A1.** https://patents.google.com/patent/US12071201B2/en — claims 1 and 10 read. Tier: primary.
10. **US 9,961,112 B2 and US 10,348,772 B2, Bomgar Corp., priority 2015-04-20.** https://patents.google.com/patent/US10348772B2/en — independent claims read. Tier: primary.
11. **US 5,978,475, Counterpane Internet Security, "Event auditing system", filed 1997-07-18.** https://patents.google.com/patent/US5978475A/en — claims 1, 23, 25 read. Expired by term. Tier: primary.
12. **35 U.S.C. §154(a)(2), (d)(1), (d)(2), (d)(4)(A).** https://www.law.cornell.edu/uscode/text/35/154 — 20-year term from filing; provisional reasonable-royalty rights from publication (including PCT publication designating the US), subject to "actual notice" and "substantially identical" claims. Tier: primary.
13. **WIPO, PCT FAQs.** https://www.wipo.int/pct/en/faqs/faqs.html — "The PCT does not grant an 'international patent'". National phase "usually 30 months" from priority. Publication at 18 months. Tier: primary.
14. **US 10,075,415 B2, Bayshore Networks, priority 2014-09-16.** https://patents.google.com/patent/US10075415B2/en — claims 1, 5, 9 read. Tier: primary.
15. **US 10,356,226 B2, Waterfall Security Solutions, priority 2016-02-14.** https://patents.google.com/patent/US10356226B2/en — claims 1, 6, 10 read. Tier: primary.
16. **USPTO Patent Public Search (full-text US grants and pre-grant publications).** https://ppubs.uspto.gov/pubwebapp/ — claim-field (`.clm.`) Boolean searches for per-write/per-command approval, OT protocols plus write approval, digest-bound single-use authority, hash-chained command logs, bastion command approval, and vessel remote access, filtered to filings from 2010 on. Tier: primary.
17. **Cisco, Secure Equipment Access data sheet / blog.** https://www.cisco.com/c/en/us/products/collateral/security/industrial-security/secure-equipment-access/sec-equipment-access-ds.html ; https://blogs.cisco.com/industrial-iot/gain-control-over-ot-remote-access-with-session-monitoring-recording-and-termination — OT ZTNA remote access in which an approver can "watch session activities as they happen, including commands sent to the asset" (search-result summary; page body not fetched). Tier: primary (vendor docs), unverified detail.
18. **US 10,928,803 B2, Rockwell Automation, priority 2018-05-02.** https://patents.google.com/patent/US10928803B2/en — claims 1, 12, 18 read. Tier: primary.
19. **US 12,432,218 B1 and US 11,201,872 B2, Xage Security.** https://patents.google.com/patent/US12432218B1/en — independent claims read. Tier: primary.
20. **US 10,091,239 B2, SSH Communications Security.** https://patents.google.com/patent/US10091239B2/en — claims 1, 7, 11 read. Tier: primary.
21. **US 12,556,540 B2 (Rockwell), US 9,385,870 B2 (Tosibox), US 10,250,619 B1 (Mission Secure).** https://patents.google.com/patent/US12556540B2/en — independent claims read. Tier: primary.
22. **OPSWAT MetaDefender OT Access v2.1.0 overview** (carried from pass T05, already verified there). https://www.opswat.com/docs/metadefender-ot-access/v2.1.0/overview/overview — per-function-code Modbus/OPC UA/S7 policies on a remote-access broker, with no per-write human approval. Tier: primary.
23. **RFC 8179 (BCP 79), Intellectual Property Rights in IETF Technology.** https://www.rfc-editor.org/info/rfc8179 — the disclosure regime the draft invokes in §24. Tier: primary (cited, not re-read this pass).

### Triangulation notes
- **"The Das draft is backed by pending patent applications"**: the draft's own §24 [1], two independent IPR disclosures that each list the draft by name [2][3], and the API document-relation records [2][3] all converge. The WO bibliographic facts (filing 2026-06-04, priority 2025-08-17) come **only** from the holder [2][4]. They're not verified against PATENTSCOPE.
- **"No granted claims"**: the holder says so in #7569, #7576, #7577 [2][5]. A USPTO full-text search for inventor "Sangam Das" returned 0 US publications [16]. So there's no US filing yet that has published, which fits with the international phase.
- **"Cisco's claim requires the overlay on a shared view"**: verified in all three independent claims (1, 12, 18) [6]. This is the load-bearing basis for the design-around.
- **Search coverage**: claim-text coverage is US-only. Google Patents title screens covered US/EP/WO for 25+ assignee queries before rate-limiting. PATENTSCOPE and Espacenet were blocked. So "nothing else claims the combination" is **(unverified)** for EP-only and WO-only documents.
