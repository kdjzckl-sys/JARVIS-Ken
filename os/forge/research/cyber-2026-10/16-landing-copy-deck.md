---
owner: forge (ANVIL)
date: 2026-10-04
type: landing page copy deck. VERBATIM. The builder may not add, reword or "improve" any visible string.
inputs: 14-landing-claims-audit.md (35 claims), 15-products-and-services.md, learning/LEDGER.md
rule: every factual line traces to a SUPPORTED row in 14-. Design claims are written as intent ("is built to", "where the owner opts in"), never as shipped fact.
---

# WARRANT landing page: copy deck v2 (maritime-first)

## Cut from v1, and why (do not reintroduce)
- **The "22s attacker hand-off" stat.** It isn't in the ledger, and the inference cuts against a product that holds writes for minutes.
- **The OWASP "1" card.** A rhetorical number, not a stat.
- **"Nobody can rewrite it later. Not even us."** Overclaim. A hash chain makes rewrites detectable, not impossible.
- **"Trusted for everything."** OPSWAT and Trout already restrict writes by static rule.
- **"Stop the one bad write in time."** Others block. Our gap is human approval plus proof.
- **"Insurers can verify."** No underwriter has been asked.
- **The NIST AI RMF row.** Unsourced.
- **Short-lived credentials, the MCP proxy, and "one ledger across every agent platform" as differentiators.** All STALE.
- **The co-equal "Large enterprise / AI agents" column.** Demoted to an exploratory block per 14-.

---

## NAV
WARRANT · How it works · What we offer · Evidence · Console · [button] Request an exposure review

## HERO
Eyebrow: Remote-access authorization and evidence for ships and critical infrastructure

H1 (three lines):
Every remote write.
Approved by a person.
Provable afterwards.

Sub:
OEMs and vendors reach vessels and plants over satellite links. The session gets approved; what happens inside it is mostly invisible. WARRANT is being built to sit on that remote-access link, record every write, hold the ones that matter for a named person on board, and seal the record so any later change shows.

Buttons: [primary] Request an exposure review · [secondary] Try the working console

Status line: Concept stage. No customers yet. Recruiting design partners among fleet, terminal and plant operators.

Chart caption (keep the existing nautical chart art): CHART · ILLUSTRATIVE

## THE GAP
H2: Sessions are approved. Writes aren't.

Body:
Maritime remote access is approved at the session level. Someone on board accepts the connection, and the session is logged. Some brokers also block whole classes of protocol writes by fixed rule. What we haven't found in any remote-access product is a person approving an individual write, with a tamper-evident record of who sent which command.

Footnote: Based on public documentation from 20 OT remote-access and privileged-access vendors, October 2026. Absence from documentation is not proof of absence.

Four cards (big figure / label / text / source):

1. **2027** / The plan deadline / U.S.-flagged vessels and facilities need an approved cybersecurity plan by 16 July 2027. Incident reporting has been in force since 16 July 2025. The 2025 final rule invited comment on a possible delay; none has been published. / 33 CFR Part 101, Subpart F · Federal Register docket USCG-2022-0802

2. **Session** / What class rules require / For ships contracted from 1 July 2024, IACS UR E26 requires remote access to be accepted on board and logged. It doesn't require approval of individual commands. / IACS UR E26 Rev.1 §4.2.6.3

3. **VDR** / What the black box misses / Voyage data recorders capture rudder and telegraph orders. They don't record which remote session sent which command. / IMO MSC.333(90)

4. **Aug 2026** / Investigators boarded at sea / After U.S.-bound tankers were reported compromised, the Coast Guard boarded with a cyber protection team and the FBI. / The Record; The Maritime Executive, 2026

## HOW IT WORKS
H2: Four steps on every remote write
Lead: Designed for the link where vendor sessions arrive: VSAT, Starlink or VPN.

1. **Record.** Each remote write is captured on the link, starting with Modbus and OPC UA. Recording is passive: nothing on board depends on it.
2. **Decide.** Plain code checks the write against your policy: allow, hold or deny. No AI model sits in the decision path.
3. **Hold.** Where the owner opts in, writes to propulsion, steering, fuel or ballast wait for a named person on board.
4. **Seal.** Request, rule, decision, approver and result are hash-chained and anchored outside the vessel. Change any entry later and the chain breaks visibly.

Safety note (callout): Local control never depends on WARRANT. Bridge and engine-room controls keep working with the link cut, as IACS UR E26 requires.

Policy example (keep v1 code block, unchanged):
when surface = "ot-remote" and action in [set_setpoint, ballast, fuel_valve] then HOLD for role "Chief Engineer" via local console · timeout 120s → DENY · seal request, rule_id, approver, result
Caption under it: Owners write rules in plain language. They're compiled into deterministic rules a reviewer can read, and enforced in ordinary code.

## WHERE WE FIT
H2: What exists, and what we add

| Category | What it does today | What WARRANT adds |
|---|---|---|
| OT monitoring | Watches the network and alerts | A record of each remote write, kept as evidence |
| Remote-access platforms | Approve and log the session | Approval of individual writes inside the session |
| Protocol firewalls | Block writes by fixed rule | A named person decides, and the decision is sealed |

Line under table: We're built to work alongside these tools, not replace them.

## WHAT WE OFFER
H2: What we offer, in order

1. **Remote Access Exposure Review.** Badge: Open to design partners. We map every remote path into a vessel or site: who connects, with what credentials, and what gets logged. You get a gap read against IACS UR E26 and your USCG plan.
2. **WARRANT Recorder.** Badge: In design. A passive recorder on the remote-access link. It seals every remote write into a record for your annual survey, your plan and your incident response.
3. **WARRANT Broker.** Badge: In design. Opt-in approval of individual writes inside a session, with a named approver on board. Fails closed on the link; local control stays independent.
4. **Evidence Pack.** Badge: In design. The record, formatted for the three deadlines you already have: the class survey, the USCG plan and your insurance renewal.

## EVIDENCE
H2: Records built for the people who check
Lead: Class surveyors ask for remote-session records at every annual survey. Insurers already use cyber assessments to price maritime risk. We're building the record to fit both.

Ledger illustration (keep v1 four-entry animation, label it "simulated"). Caption: Change one entry and its hash no longer matches, so the next link fails verification.

Framework table (3 rows; NIST row removed):
| Framework | What it asks for | What WARRANT is designed to record |
|---|---|---|
| IACS UR E26 (§4.2.6.3) | Remote access accepted by a responsible person on board, with remote sessions logged. Mandatory for ships contracted from 1 July 2024. | Session records, plus write-level history inside each session. This goes beyond what E26 requires. |
| USCG MTS cyber rule (33 CFR Part 101, Subpart F) | An approved cybersecurity plan by 16 July 2027. Incident reporting in force since 16 July 2025. | A history of remote writes to support the plan's access-control and incident sections. The rule doesn't specify command logs. |
| Marine insurance | DNV says partner insurers use its cyber risk assessments to underwrite and set premiums. | We're testing whether write-level records can feed the same process. No insurer has accepted them yet. |

Disclaimer under table: References are for orientation. WARRANT is a concept and holds no certification, class approval or regulatory acceptance.

## SECONDARY BLOCK (small, below Evidence, visually lighter)
Eyebrow: Exploratory
H3: The same record, for AI agents
Body: Approval steps now ship inside most agent platforms. What most still don't keep is who approved each action, in a record that can't be quietly changed. The same ledger can take agent tool calls and feed the compliance platform you already use.

## DESIGN PARTNERS (form)
H2: Request an exposure review
Body: We're working with a small number of fleet, terminal and plant operators. We'll map the remote paths into one vessel or site with you, at no cost during the design-partner phase, and you keep the map.
Most useful to us: Someone who has had to explain, after the fact, what a remote session actually did.

Fields:
- Name
- Role and company
- Where it would sit: Vessels · Terminal or port · Plant or utility · AI agents (exploratory)
- The last time you had to reconstruct what a remote session did

Button: Request an exposure review
Post-submit text (form stays inert, sends nothing): Thanks. This concept page doesn't send yet. Nothing you typed has left your browser.

## FOOTER
WARRANT · Concept stage · © 2026
WARRANT is a concept. It holds no certification, class approval or regulatory acceptance. Framework references are for orientation only.
