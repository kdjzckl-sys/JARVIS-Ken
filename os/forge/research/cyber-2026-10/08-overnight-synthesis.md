---
owner: forge (ANVIL)
date: 2026-10-03 (overnight run)
type: synthesis. Supersedes the verdict in 00-brief.md; does not edit it.
inputs: learning/LEDGER.md (107 rows, passes T00–T04), 05-validation-kit.md, 06-maritime-technical-dossier.md, 07-smb-evidence-pivot.md, assets/sample-attestation.html
status: thesis, still zero customer or underwriter conversations
---

# WARRANT after the overnight run

## What this could not resolve (read first)
1. **H1, will insurers price off agent evidence, fell back to CONTESTED (+0.10).** Armilla and AIUC tie cover to certification. HSB (Munich Re) sells SMB AI liability with no published controls requirement. Only the underwriter calls settle this, and the SMB thesis now rests on them.
2. **No maritime buyer has said they'd pay.** The ledger shows a real gap and real insurer mechanics, but nobody has said "I'd pay for that."
3. **I could not re-read E26 §4.3.1.3 myself** (that intrusion detection must be passive and OEM-qualified). The PDF wouldn't extract here. The application date and the bridge authentication exemption are corroborated by a second source; the passive-only clause rests on Vision's read.

## The SMB thesis: the gate is gone, the evidence layer is thin
- **The per-action approval gate is commoditized** (H3 −2.20, H4 −2.30):
  - Copilot Studio's per-tool approval is on the Microsoft roadmap for Sept 2026.
  - Auth0 sells it from $35/mo, and Google ships it.
  - Vercel's AI SDK and Permit.io have it in open source, and Arcade raised a $60M Series A.
- **The evidence layer is a real technical gap** (H14 +3.80): none of 9 platforms documents a tamper-evident log, approver identity is often missing, and SMB no-code tools keep log streaming on Enterprise plans.
- **But the obvious owner has already arrived from above.** Drata AI Agent Governance (limited availability since 2026-08-04, enterprise, Anthropic-first) logs agent actions, enforces policy before execution and maps to AIUC-1. Drata built its AIUC-1 support with AIUC.
- **What the SMB thesis can still be:**
  - an SMB connector that feeds Drata, Vanta or AIUC, or
  - a narrow title-and-settlement wire-approval control, where the BEC loss is concrete and the buyer is identifiable.

  Either is a decent Auctus line item, not a standalone venture, unless the underwriter calls show SMB carriers will price off it.

## The maritime / critical-infrastructure thesis: stronger, but reshaped
- **Incumbents only watch** (H6 +3.00): Nozomi, Dragos, Shift5 and Cydome monitor. Naval Dome blocks at the endpoint. Claroty and Xage gate remote *sessions*. Nobody sells per-write authorization plus an evidence-grade record.
- **Insurers already price off cyber evidence in maritime** (H11 +2.00): DNV says partner insurers use its cyber assessments to underwrite and set premiums, and P&I cover ties to MSC.428(98) cyber risk management. This is the link the SMB thesis can't find.
- **The Navy has already written the requirement down** (H10 +0.60): NAVSEA topic DON26BZ03-NV059 asked for "hash-chained, cryptographically signed append-only" audit records on shipboard OT. It closed 2026-07-22 and targeted combat systems. Nothing relevant is open today.
- **The regulation helps, but less than hoped** (H13): the score says LEANING YES (+0.80, 5/5/6), but the qualitative read is mixed.
  - E26/E27 (mandatory on ships contracted from 2024-07-01) require onboard acceptance of remote sessions, MFA and remote-session logs.
  - They do **not** require per-command authorization, and they allow only passive intrusion detection.
  - Bridge HMIs needing immediate access are exempt from authentication.
  - Kongsberg already ships E27-tested systems.

  The positive rows support the access-control and logging mandate; the negative rows hit inline per-command gating. Treat H13 as "the mandate fits a remote-access broker, not an inline gate."
- **Where the product actually sits** (Vision's dossier): on the conduit where remote sessions arrive over VSAT/Starlink. That's a remote-access broker that turns session approval into per-write approval, plus a passive recorder that produces evidence for the annual class survey. Failing closed is safe there, because E26 §4.4.2 requires local control to keep working with every network cut.
- **Shortest buyer path:** fleet operators running pre-E26 ships (contracted before 2024-07-01), selling evidence for the USCG plan (due 2027-07-16) and for marine underwriters. Not shipyards or class societies. The FEMA Port Security Grant ($95M FY2026, closed 2026-07-24) and the FY27 Navy SBIR releases are the government openings to watch, not to bet on.

## Updated verdict
**The company, if there is one, is maritime-first.** It's one primitive, an authorized remote write plus a tamper-evident record, sold where insurers already price off evidence and a dated mandate exists. SMB software agents drop to the fast, cheap validation track and a possible Auctus feature.

Two hard constraints, unchanged from 04:
- **This needs a domain co-founder** (a former Coast Guard, Navy or marine engineer, or an OT security practitioner). A student pitching ship-control security doesn't get a meeting.
- **Focus cost.** Alt. Ego is the biggest bet and Auctus is the cashflow business. This stays a forge incubation thesis until it passes /board.

## What moves next (nothing sends; every contact is Kenneth's)
1. **Underwriter calls (OUTCRY drafted Track A).** The best warm opener writes cyber, tech E&O *and* marine. Put Track C questions into that call, and ask about pre-E26 fleets.
2. **SMB calls (TORQUE drafted Track B).** Rulings are in the kit: off-vertical SMBs count, an Auctus client is tagged and can't carry the pass, 3/10 is a ceiling.
3. **Show the sample report only after the underwriter has described what they'd want** (`assets/sample-attestation.html`). It's watermarked on every page and makes no certification or acceptance claims.
4. **Co-founder search, maritime.** Not started. Belongs to OUTCRY or extro (the network) if Kenneth wants it. ANVIL can route it on his word.
5. **Kill check stays 2026-12-01 for SMB.** Proposed for maritime: by 2027-01-15, fewer than 2 of 5 fleet cybersecurity officers or marine underwriters would pay for per-write remote-access evidence, OR no domain co-founder candidate has been identified. This needs Kenneth's ratification.
6. **Learning loop:** still session-only. Permanent version staged in `os/forge/proposals/2026-10-03-warrant-learning-loop-workload.md`.

## Addendum 2026-10-03 (pass T05: OT secure remote access / PAM, 20 vendors)
- **H15 SUPPORTED, narrowly.** No vendor documents the full combination of per-write *human* approval and a tamper-evident protocol-level record on the remote conduit. But every piece ships somewhere:
  - OPSWAT MetaDefender OT Access enforces static per-function-code Modbus policies on a remote broker (ANVIL spot-checked: no approval workflow or signed logs in the docs).
  - Trout Access Gate v26.6 adds protocol-aware ACLs.
  - Kron PAM and Huawei bastion do per-command approval, but SSH only.
  - Xage keeps a ledger-backed audit of access decisions.
  - iFactory AI claims two-person PLC writes inside its own platform.
- **Prior art / IP watch:** IETF individual draft `draft-das-ot-actuation-finality-00` (2026-08-27, an independent inventor) specifies single-use, per-write authority with evidence committed before actuation (ANVIL confirmed it exists). An "independent inventor" author can signal a patent filing. Get a freedom-to-operate check before any fundraise.
- **Implication:** wedge B's primitive is feature-sized. OPSWAT or Trout could add an "approve" rule action in a release. The defensible part is distribution and packaging:
  - maritime focus
  - E26/E27 survey evidence and USCG plan evidence
  - insurer-facing records (H11)
  - satcom-conduit deployment on pre-E26 fleets

  It's a services-heavy wedge into maritime that has to earn its moat through data and channels, not code.
- **What would flip H15:** an OPSWAT or Trout admin guide showing an approve action or signed log export. Re-check each quarter.
