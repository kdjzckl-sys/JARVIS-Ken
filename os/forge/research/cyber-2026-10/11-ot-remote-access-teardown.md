---
owner: forge (ANVIL), evidence pass 2026-10-03T05, run by Vision
date: 2026-10-03
type: competitive teardown, WARRANT wedge B (per-write approval + tamper-evident command record on the OT remote-access conduit)
hypothesis: H15 (No OT secure-remote-access or PAM vendor ships per-write approval plus a tamper-evident protocol-level command record on the remote conduit)
rows: learning/inbox-T05.jsonl (26 rows: H15 14+ / 10 zero / 0 minus; H6 2+)
status: vendor-docs only. No demo, no sales call, no hands-on testing of any product.
---

# OT secure remote access and PAM: does anyone already ship wedge B?

## Answer
**Nobody I checked ships the whole thing, but every piece of it already exists in someone's product.** H15 holds as literally stated: across 20 vendors, I found no OT remote-access or PAM product that documents all three of these together on the remote conduit:
- a human approves an individual protocol-level write before it reaches the controller;
- a structured record of that write (function code, address, value);
- tamper evidence on that record.

The gap is real, but it's an *integration* gap, not a technical one. Each piece ships somewhere:

| Piece of wedge B | Who ships it | Where it falls short |
|---|---|---|
| Write blocking at the protocol level, on a remote-access broker | **OPSWAT MetaDefender OT Access**: Modbus/OPC UA/S7 opcode allow/deny per user and session. **Trout Access Gate v26.6**: protocol-value ACLs, "blocking out-of-range Modbus writes". | Static policy. No human in the loop. |
| A human approves each command in real time | **Kron PAM** and **Huawei Cloud Bastion** | SSH/Telnet only, IT targets, no OT protocols. |
| Tamper-resistant audit evidence | **Xage**: distributed ledger over "policies, identities, access decisions, and audit evidence". | Records access decisions, not individual writes. |
| Two-person approval of each PLC write, plus a "tamper-evident record" with "cryptographic integrity verification" | **iFactory AI** (2026-06-03), the full combination as a claim | Inside its own manufacturing platform, not a third-party conduit. Product reality unassessed (see below). |
| Per-write single-use authority with hash-bound evidence | **IETF draft-das-ot-actuation-finality-00** (2026-08-27) | A spec with no product. The primitive is now public prior art. |

**Verdict: wedge B is a feature-sized gap sitting next to two companies that could close it in one release.** OPSWAT or Trout adding an "approve" action to an existing protocol rule, plus hash-chaining the rule log, would cover most of it. What stays defensible is *maritime packaging* rather than the primitive:
- the record produced as E26 annual-survey evidence;
- a VSAT/Starlink-tolerant broker;
- fail-closed behaviour that's safe because E26 §4.4.2 keeps local control alive.

Price this as "possibly a feature, with a short window." It isn't proof that the combination is permanently open. (inference)

**Closest competitor on the remote conduit:** OPSWAT MetaDefender OT Access. It's a remote-access broker that already parses Modbus, OPC UA and S7 and denies write opcodes per user and session. Trout Access Gate is a close second and is moving fastest: protocol-value ACLs and an OT PAM shipped in the same release, 2026-06-17. **Closest on the full combination as a claim:** iFactory, but it's off-conduit and unverified.

## Capability matrix

Key: **S** = session/request-level only. **P** = protocol-level static policy (allow/deny by function code or value). **H** = human approval per command. **?** = not documented / couldn't verify. All cells come from vendor docs fetched 2026-10-03 unless marked.

| Vendor / product | (a) Approval granularity | (b) Recording type | (c) Tamper-evident logs | (d) Maritime | (e) Protocol-aware write blocking |
|---|---|---|---|---|---|
| **Cyolo** (PRO / supervision) | S: approvers plus Active/Observer supervisors who can join and revoke [1] | RDP video + keystroke/mouse; SSH text; AI session summaries (add-on) [2] | ? (not mentioned) [2] | ? | SSH command allow/deny only, no OT protocols [3] |
| **Dispel** | S: time-boxed Access Windows [4] | Full session recording, over-the-shoulder viewing [5] | ? | ? | No ("65,000+ protocols supported" = transport, not inspection) [5] |
| **Claroty xDome Secure Access / SRA** | S: approve/deny access requests [6][7] | Session recordings (HD video since 2017) [7] | ? ("audit trails", no integrity claim) | ? (not on page) | No on the SRA page. Its separate detection product alerts on controller logic changes after the fact [7] |
| **Xage Fabric** | S: JIT access + approval workflows [8] | Session recording [8] | **Yes, at access level**: distributed ledger protects access decisions and audit evidence [8] | Yes, positions for USCG / maritime (prior row, T03) | XEP "filters" Modbus/DNP3 (2019 datasheet), with no read/write or per-command detail [9] |
| **CyberArk** (now **Idira**, Palo Alto Networks) | S (vendor PAM JIT; search-snippet level only, unverified) | Isolated, recorded sessions (unverified, snippet) | ? | ? | ? Current Idira page shows no OT command control [10] |
| **BeyondTrust PRA** | S: session-request approval workflows (search snippet) | Video + session forensics (snippet) | ? | ? | SSH/Telnet shell command filtering only [11]. Protocol tunnels for OT carry traffic without inspection (blog 403; unverified) |
| **SSH Communications PrivX OT** | S / JIT | Recording + audit (snippet) | ? | Has a maritime & ports sales sheet (404 on fetch) | No: "protocol-agnostic access" [12] |
| **OPSWAT MetaDefender OT Access** | S + **P** per user/session policy | ? (overview doesn't cover it) | ? | ? | **Yes, static**: Modbus function-code allowlist, OPC UA "Read Only" denies write services, S7Comm [13] |
| **Trout Access Gate** | S (sessions brokered per enclave) + **P** | Sessions "audited" (format unclear) | ? (signed *upgrade packages*, not logs) | ? | **Yes, static**: allow/deny on protocol values, e.g. out-of-range Modbus writes [14] |
| **TXOne EdgeIPS / EdgeFire** (inline IPS, not SRA) | **P** (Monitor / Prevention modes) | Rule-match logs | ? | ? | **Yes, static** OT-protocol allow/blocklists [15] |
| **Fortinet FortiGate** + OT Security Service (firewall) | **P** | IPS/app-control logs | ? | ? | **Yes, static**: Modbus write signatures with user parameters, default Monitor [16] |
| **Stormshield SNS** (firewall, extra) | **P** | Alarms | ? | ? | **Yes, static**: "function code denied" set to Block [17] |
| **Honeywell** (Forge / Cyber Insights / MSS Secure Remote Access) | S ("authenticated, authorized users ... under audited conditions", snippet) | ? | ? | ? | ? Trade article 403; datasheet gated. **Unverified** |
| **Waterfall HERA** | ? | ? | ? | ? | ? Hardware segmentation; launch PR (2024-07-17) gives no mechanism [18] |
| **Tosibox** | S: user/port/protocol/MAC-level access checkboxes | Audit log of access times and devices (snippet) | ? | ? | No (port/protocol reachability, not commands) [19] |
| **Secomea** | S: one-click request approval (snippet) | Video of in-browser RDP/VNC/SSH/Telnet only, 90-day retention [20] | ? (none described) [20] | ? | No |
| **BlastWave BlastAccess / BlastShield** | S | Remote-desktop video [21] | ? | ? | No |
| **Mission Secure → ServiceNow** | Change-ticket approval, not write gating [22] | n/a | ? | Prior maritime work (T03 row) | ? Level 0-1 enforcement not re-checked post-acquisition |
| **Safous** (maritime SRA, extra) | **S, explicitly** "identity-first, session-level access model" [23] | "Action log recording" at the App Gateway [23] | ? | **Yes**: Indonesian maritime operator, 200 lighthouses, 1,000 port facilities [23] | No |
| **Kongsberg** Remote Services / Vessel Insight | S "upon customer request" [24] | ? | ? | **Yes** (OEM) | ? |
| **Cydome EverTrust** (maritime) | S: create and cease vendor access on demand (search snippet) | ? | ? | **Yes** (with Inmarsat) | ? Product page 404 |
| **Marlink OT Security** (2026-08-31) | n/a (monitoring + SOC) | n/a | ? | **Yes** | No [25] |
| **Inmarsat Fleet Secure / KVH** | n/a (endpoint, UTM, remote expert video; snippet) | n/a | ? | **Yes** | KVH "deep packet inspection" (snippet; not OT-command) |
| **Wärtsilä** | ? Only a 2019 LR ShipRight data-collection cert found | ? | ? | **Yes** (OEM) | ? |
| **Kron PAM** (IT PAM, extra) | **H: real-time per-command manager approval**, SSH only [26] | ? | ? | No | No OT protocols |
| **Huawei Cloud Bastion** (IT, extra) | **H: command approval tickets**, SSH/Telnet Linux only [27] | ? | ? | No | No |
| **iFactory AI** (MES/AI platform, extra) | **H: two-person approval per PLC write** (claimed) [28] | Request / approve / execute timestamps (claimed) | **Claimed**: "tamper-evident", "cryptographic integrity verification" [28] | No | Within its own platform; OPC UA, EtherNet/IP, Modbus TCP (claimed) |

## Evidence notes

1. **The SRA/PAM category is session-shaped by design.** Every SRA vendor whose approval model I could read documents approval at the request, window or session level: Cyolo [1], Dispel [4], Claroty [6][7], Safous [23], Kongsberg [24], Secomea/Tosibox/BeyondTrust (snippets). Recording is video or keystroke for RDP/VNC and text for SSH [2][20][21]. None records Modbus/OPC UA/S7 writes as structured events. That matches E26's own framing: session acceptance plus session logs, which the H13 rows already established.
2. **Protocol-aware write control on the conduit exists, and it's static.** OPSWAT [13] and Trout [14] are the two remote-access products that parse industrial protocols and deny writes. Firewalls and IPS (Fortinet [16], TXOne [15], Stormshield [17]) do the same inline. All of them are policy engines: an admin decides in advance and nobody approves a specific write at runtime.
3. **Per-command human approval is a shipped IT-PAM pattern.** Kron PAM [26] and Huawei CBH [27] hold an SSH command until an approver says yes. JumpServer has an "Approve" command-ACL action (search snippet; its docs host didn't resolve, unverified). The UX and workflow are solved for shells. Nobody has carried it over to OT protocols on a remote broker. That's the wedge, and it's also why the moat is thin.
4. **Tamper resistance exists at the access layer.** Xage's ledger-backed "audit evidence" [8] is the only integrity claim in the SRA set. It covers access decisions and policy changes, not individual writes. Everyone else is silent on log integrity, which is the same pattern as H14 on the SMB side.
5. **The one full-combination claim is off-conduit and low-confidence.** iFactory's "Critical Writes" page [28] (2026-06-03) describes exactly wedge B's primitive inside a plant AI platform. Reasons for caution:
   - It doesn't say how enforcement works, and writes have to originate through iFactory.
   - The homepage gives "1000+ clients" with testimonials that carry no company names.
   - The site publishes many templated industry articles.

   Treat it as a signal that the idea is in the market's vocabulary, not as a proven competitor. (inference)
6. **Prior art is public.** draft-das-ot-actuation-finality-00 [29] specifies single-use per-write authority with SHA-2 write digests. It's an individual draft with no product, and it weakens any "novel primitive" patent story.
7. **Maritime remote-access providers sell sessions and monitoring.**
   - Safous says "session-level" explicitly [23].
   - Kongsberg connects on customer request [24].
   - Marlink's new OT offering is monitoring and SOC [25].
   - Xage maritime is session/zone-level (T03).
   - Cydome EverTrust is vendor-access on/off (page 404).

   The demand-side signal holds: ShipUniverse [30] says owners can't reconstruct "which commands were used and what changed."

## Unknowns (explicit)
- **Unverified or missing:**
  - Honeywell: trade page 403, PDF gated.
  - Waterfall HERA mechanics: no technical page read.
  - CyberArk/Idira OT specifics: OT resources now redirect to the Idira marketing page.
  - BeyondTrust tunnel inspection: blog 403.
  - Cydome EverTrust: page 404.
  - PrivX OT maritime sheet: 404.
  - JumpServer: docs host didn't resolve.
  - Wärtsilä: nothing current.
  - Mission Secure Level 0-1 enforcement under ServiceNow.
- **Doc-depth risk.** OPSWAT, Trout, Claroty and Xage may have per-command approval or log signing in admin guides I didn't read. Marketing silence isn't absence. The one check that would flip H15 is an OPSWAT or Trout admin guide showing an "approve" or "prompt" rule action, or signed audit export.
- **Trout's direction.** v26.6 shipped OT PAM and protocol-value ACLs in one release. A per-write approval action is a plausible next release. (inference)
- **iFactory.** Real deployments and architecture are unknown. A demo request or a named customer would settle it.

## Implication for WARRANT (inference)
The wedge B combination is open today, so H15 holds, but it can't carry a company on novelty. Defensibility has to come from three things:
1. **The evidence artefact a class surveyor and a marine underwriter accept.** E26 annual-survey records, plus the H11 insurer link.
2. **Satcom-tolerant, fail-closed deployment on pre-E26 fleets.**
3. **Speed, before OPSWAT or Trout bolt an approve button onto their protocol rules.**

Add OPSWAT, Trout and iFactory to the discovery kit as named comparators. Ask fleet CSOs: "would a read-only/write-deny policy from OPSWAT already satisfy you, or do you need a human to approve the specific write?" Their answer decides whether the "H" in wedge B is worth anything.

## Sources (accessed 2026-10-03)
1. Cyolo, Supervision Roles. https://docs.cyolo.io/docs/supervision-roles (primary)
2. Cyolo, Session Recordings & Session Intelligence. https://docs.cyolo.io/docs/session-intelligence (primary)
3. Cyolo, Commands Control. https://docs.cyolo.io/docs/command-control (primary)
4. Dispel, Access Windows. https://help.dispel.io/en/articles/6904787-feature-access-windows (primary)
5. Dispel, Dispel vs. Other SRAs. https://dispel.com/compare/dispel-vs-other-sras (primary, vendor marketing)
6. Claroty, xDome Secure Access page. https://claroty.com/industrial-cybersecurity/sra (primary; already in evidence.jsonl, not re-added)
7. Claroty, SRA launch press release, 2017-06-26. https://blog.claroty.com/press-releases/claroty-adds-secureremoteaccess-product-to-the-clarotyplatform-and-further-enhances-companys-industry-leading-ics-threat-detection (primary)
8. Xage, Zero Trust for Cryptographic Threat Readiness datasheet. https://info.xage.com/hubfs/Datasheets/Xage%20Zero%20Trust%20for%20Cryptographic%20Threat%20Readiness.pdf (primary)
9. Xage, XEP datasheet (2019). https://www.xage.com/wp-content/uploads/2019/08/Xage-XEP.pdf (primary; read, no row: too thin)
10. Palo Alto Networks, Idira. https://www.paloaltonetworks.com/idira (primary)
11. BeyondTrust, PRA Jump Items (shell filtering). https://docs.beyondtrust.com/pra/rs/docs/pf-jump-items (primary)
12. SSH Communications, PrivX OT. https://www.ssh.com/solutions/privx-ot-secure-access-management (primary)
13. OPSWAT, MetaDefender OT Access v2.1.0 overview. https://www.opswat.com/docs/metadefender-ot-access/v2.1.0/overview/overview (primary)
14. Trout Software, What's new in Access Gate v26.6, 2026-06-17. https://www.trout.software/blog/whats-new-access-gate-v26-6 (primary)
15. TXOne, Policy Enforcement Monitor & Prevention modes. https://help.txone.com/docs/how-to-configure-policy-enforcement-monitor-prevention-modes-for-edge-series-devices (primary)
16. FortiGuard, App control 48887 Modbus_Func15.Write.MultiCoils.Validation. https://fortiguard.com/appcontrol/48887 (primary)
17. Stormshield, Building a customized security policy (industrial). https://documentation.stormshield.eu/SNS/v5/en/Content/Identifying_industrial_protocol_commands/70-Build-Policy.htm (primary)
18. Waterfall, HERA launch, 2024-07-17. https://waterfall-security.com/?p=24849 (primary; read, no row: no mechanism)
19. Tosibox, OT networking campaign page. https://campaign.tosi.net/oilgas-cybersecurity-otnetworking (primary; read, no row: thin)
20. Secomea KB, Session recording. https://kb.secomea.com/docs/session-recording (primary)
21. BlastWave, BlastAccess. https://www.blastwave.com/blastaccess (primary)
22. ServiceNow docs, OT change approval. https://www.servicenow.com/docs/r/M1UeSWa1a9l1udbNODnNSg/3hni46l0RfgiCH6FBvoiXQ (primary)
23. Safous, Privileged Remote Access for Shipping and Maritime (flyer). https://www.safous.com/hubfs/website%20assets/safous-flyer-maritimesector.pdf (primary)
24. Kongsberg, Remote Services through Vessel Insight, 2020-04-03. https://www.kongsberg.com/news/news-archive/20202/kongsberg-remote-services-now-available-through-vessel-insight/ (primary)
25. Ocean News, Marlink launches OT Security offering, 2026-08-31. https://oceannews.com/news/science-technology/marlink-launches-ot-security-offering-for-maritime-and-industrial-operations/ (trade)
26. Krontech, Kron PAM managerial approval for commands. https://docs.krontech.com/kronpam-reference-guide-3-6-0/managerial-approval-for-commands (primary)
27. Huawei Cloud, CBH Command Approval Ticket. https://support.huaweicloud.com/eu/usermanual-cbh/cbh_02_0037.html (primary)
28. iFactory AI, Permit-Gated PLC Writes With Two-Person Supervisor Approval, 2026-06-03. https://ifactoryapp.com/article/permit-gated-plc-writes-supervisor-approval (primary vendor claim; credibility unassessed)
29. IETF, draft-das-ot-actuation-finality-00, 2026-08-27. https://datatracker.ietf.org/doc/html/draft-das-ot-actuation-finality-00 (primary, individual draft)
30. ShipUniverse, Remote OEM access risks in smart-ship service agreements, 2026-06-03. https://www.shipuniverse.com/tech/remote-oem-access-risks-inside-smart-ship-service-agreements/ (scraped)

Snippet-only (search results, not fetched, no rows): CyberArk vendor PAM session isolation; BeyondTrust PRA approvals and recording; Tosibox audit log; Secomea approval workflow; Honeywell MSS Secure Remote Access; Cydome EverTrust; KVH/Inmarsat; JumpServer command-ACL "Approve".
