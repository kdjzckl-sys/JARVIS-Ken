---
owner: forge (ANVIL)
date: 2026-10-04
type: products & services spec (offer ladder), WARRANT, wedge B (maritime-first)
inputs: 08-overnight-synthesis.md, 09-enterprise-pivot.md, 11-ot-remote-access-teardown.md, learning/LEDGER.md (H6, H11, H13, H15)
pending inputs: 12-fto-prescreen.md (Vision), 14-landing-claims-audit.md (Vision), berkshire diligence memo (BALLAST). Reconcile when they land.
status: hypothesis. Zero buyer, surveyor or underwriter conversations. No prices are set here on purpose (see section 4).
---

# WARRANT: what we sell, in what order

## What this could not resolve (read first)
1. **Nobody has said they'd pay.** Every line below is a hypothesis. The ladder is ordered to get a paid "yes" with the least code.
2. **The co-founders' domain is unknown.** The ladder assumes wedge B. If both co-founders turn out to be AppSec people, this doc gets superseded by a wedge-A version and isn't patched.
3. **Price levels are open.** The unit (vessel-year, site-year) is set. The dollar figures wait for berkshire's comparables and the first five calls. A number guessed here would anchor the calls and teach us nothing.
4. **The patent position is open.** The core primitive is public prior art (the IETF draft), so we plan as if we can't own it. If the FTO pre-screen turns up a blocking claim, the broker (section 2) changes shape. The service and the recorder don't.

## 1. The logic of the ladder
The T05 teardown settles it: OPSWAT or Trout could ship the *primitive* in one release. So the product can't be the moat. What compounds is three things the incumbents don't hold:
- evidence that surveyors and underwriters have already accepted;
- a fleet installed base on satcom conduits;
- the insurer channel.

So we sell in the order that builds those assets, not in the order the tech gets impressive:

**Service, then passive recorder, then active broker, then evidence and insurer layer.**

That order also matches the regulation. E26/E27 allow only *passive* intrusion detection and accept *session-level* remote access. A passive recorder fits the rulebook on day one. An inline per-write gate is something an owner opts into once they trust us.

## 2. The offers

| # | Offer | What the buyer gets | Unit | Why it exists | Gate to sell the next rung |
|---|---|---|---|---|---|
| S0 | **Remote Access Exposure Review** (service, design-partner phase) | A map of every remote path into a vessel or site: OEM, vendor, VSAT/Starlink, VPN, the credentials each one holds, and what is and isn't logged. Includes a gap read against E26 §4.2.6 remote access and the USCG Subpart F plan sections. | Per fleet, fixed scope | Sells before any code exists. Gives us the data model of real conduits. It's the cheapest test of whether anyone cares. | 3 of 5 reviews end with "can you record this going forward?" |
| P1 | **WARRANT Recorder** (passive) | A tap or proxy on the remote-access conduit. It records sessions and the individual protocol writes (Modbus/TCP, OPC UA first), hash-chains them, and anchors them externally. Never inline, never blocks. | Per vessel or site per year | Matches E26's passive-only rule. Install risk is near zero, because nothing it does can stop a ship. It produces the evidence asset. | A surveyor or underwriter accepts a Recorder report as evidence at least once |
| P2 | **WARRANT Broker** (active) | Per-write approval inside an approved session. Single-use credentials. Writes to propulsion, steering, fuel or ballast wait for a named local approver. Fails closed on the conduit, and local control stays independent (E26 §4.4.2). | Per vessel or site per year (upsell over P1) | The thing nobody ships whole (H15). Only sold where the owner opts in. | A Broker pilot runs a full voyage or month with no blocked legitimate operation |
| E1 | **Evidence Pack** | Generated from the ledger: annual class-survey evidence, the USCG plan's access-control and incident sections, and an insurer renewal attestation. | Included with P1, or per renewal | Turns the record into money at the buyer's three recurring deadlines. | An underwriter changes terms or a premium because of a pack (H11 made real) |
| E2 | **Underwriter view** (later) | Read-only, consented attestations for marine and cyber underwriters across insured fleets. | Per insurer, platform fee | The channel moat. Insurers pull operators onto WARRANT. | Not before 2 insurers have used E1 packs |
| X1 | **Incident reconstruction** (service, on demand) | After a suspected remote-access incident: who connected, what they wrote, what changed. Built from Recorder data when it exists, from logs and interviews when it doesn't. | Per incident | High-urgency entry point. The 2026 tanker intrusions showed investigators reconstructing events at sea (page claim; being re-verified in 14-). | Opportunistic, no gate |

### Parked, deliberately
- **Enterprise AI-agent connector** (an MCP proxy into the same ledger). Per-action approval for agents is commoditizing (H3/H4 contradicted: Copilot Studio, Auth0, Vercel, Permit.io). Keep it as a later connector, or as an Auctus feature for SMB clients, not a product line. The landing page's co-equal enterprise column is under review in 14-.
- **Monitoring / IDS, pentests, class certification consulting.** These are Nozomi, Dragos, Cydome, DNV and ABS territory. We integrate with them; we don't compete.

## 3. Who buys, who uses, who signs
- **Economic buyer:** fleet technical director or fleet cybersecurity officer at an operator running pre-E26 tonnage (contracted before 2024-07-01). Later: terminal operators, then utilities.
- **User:** the chief engineer or officer on watch (approver); shoreside the DPA/CSO (designated person ashore / company security officer). Also the OEM or vendor technician, whose experience has to stay frictionless or the OEM fights the install.
- **Influencers who can make it mandatory:** marine underwriter (H11), class surveyor (E26 survey), USCG plan reviewer.
- **Not the buyer:** shipyards and class societies (08: shortest path is operators).

## 4. Pricing: structure now, numbers later
- **Unit:** vessel-year (site-year for terminals and plants). It matches how operators budget and how E26 scopes. Per-connection pricing was rejected because it punishes exactly the sessions we want routed through us.
- **Shape:** S0 is a fixed fee that's credited against year one of P1. P2 is an uplift on P1, not a separate SKU. E1 is included with P1, to drive adoption; it becomes paid only for non-P1 fleets.
- **Numbers:** two sources set them. Berkshire's comparables (what operators pay today for maritime OT monitoring and remote-access per vessel), and the first five discovery calls, asked past tense: "what did you pay last time for...". They don't come from here.

## 5. What exists vs what each rung needs to be built

| Rung | Exists today | Missing before a pilot |
|---|---|---|
| S0 | Discovery kits (05-, 10-) | A review template and deliverable mock. Scoping rules. Who on the team can credibly walk an engine room (the domain co-founder) |
| P1 | Console concept: policy engine, SHA-256 hash chain, tamper/verify, JSON evidence report (warrant-site/console.html). Sample attestation (assets/). | Protocol capture on a real conduit (Modbus/TCP, OPC UA). Offline-tolerant buffering for satcom. External anchoring. A hardware/VM form factor that a ship's IT will accept |
| P2 | Policy and hold logic in the console concept | Inline broker. Local approver UI for the bridge or engine control room. Fail-closed testing. Safety review. The FTO answer |
| E1 | Sample attestation | Mapping of ledger fields to E26 survey items and USCG plan sections, validated by one surveyor and one underwriter |

## 6. Kill and check
- **Ladder-level kill:** if by **2027-01-15**, S0 can't close 3 paid or LOI'd reviews from 10 qualified operator conversations, the service has no pull and the products behind it don't get built. This aligns with the proposed maritime kill check in 08-, which still needs Kenneth's ratification.
- **Rung kill (P2):** if no operator opts into inline approval after 2 Recorder pilots, WARRANT stays a recorder and evidence company. That's still a business, and a smaller raise.

## 7. Next moves (nothing sends; contacts are Kenneth's)
1. Fold in the FTO pre-screen, the claims audit and the berkshire memo when they land. Revise sections 2, 4 and 5 in a dated addendum.
2. After the claims audit: rebuild the landing page around this ladder, with S0 as the call to action ("Request an exposure review") instead of a generic design-partner form.
3. Co-founder conversations (13-) decide whether this ladder or a wedge-A ladder survives.

## Addendum 2026-10-04: FTO pre-screen landed (12-)
- **P2 Broker carries real patent risk; S0, P1 and E1 mostly don't.** The IETF draft's author has a pending WO/PCT programme on exactly the per-write, digest-bound, single-use authority primitive (IETF IPR #7569/#7610, ANVIL spot-checked #7569). Nothing is granted, but a US grant could reach back to the WO publication date for anyone with actual notice. The FRAND promise covers only an IETF-adopted spec. The same holder's disclosure also lists the agentic drafts (`draft-das-agentic-execution-finality`, `-agentic-tool-binding`), so the exploratory agent block sits near it too.
- **Cisco US 12,744,779 B2** (approving individual actions inside a remote session, with a shared session view): design around with a structured write card and no mirrored session view. ANVIL couldn't re-fetch it (503), so it's unverified here.
- **Ladder impact:** sequencing stays the same and gets stronger. Lead with S0 and the passive Recorder (P1), which issue no authority and so don't touch the claimed primitive. P2 does not get built until counsel maps the Das WO claims. A hash-chained log alone is free prior art (expired US 5,978,475).
- **Patentability:** we can't own the primitive. Default to a defensive publication of our own design choices, decided with counsel.

## Addendum 2026-10-04: S0 pricing decided
Kenneth: the exposure review is **free** during the design-partner phase. This supersedes the "fixed fee credited against P1" shape in section 4. The validation bar in section 6 becomes LOIs or paid follow-on work (a Recorder pilot), not review fees. The kill condition itself has gone to the Decision Board: `os/forge/proposals/2026-10-04-warrant-board-brief.md`.

## Addendum 2026-10-04: berkshire diligence landed (17-)
- **Who to sell to directly: ship managers with 20+ vessels, mostly foreign-flagged.** Direct sales pay back in about 0.7–1.5 years on a 25-vessel fleet, but take 5–10 years at the US average of 3.8 vessels per owner (USCG RA, primary). The US small fleets the USCG rule forces are reachable only through a channel: satcom (Marlink, KVH), an MSP, or a P&I club program. So the S0 design-partner target becomes international ship managers with 20+ vessels. US Subpart F operators come later, through a channel.
- **Price hypotheses to test in calls, not to anchor them** (berkshire, all inference): P1 at $3k–8k per vessel-year (base $5k). The anchor is Claroty SRA at £2,880 per instance per year, a G-Cloud listing (primary). P2 is a 40–60% uplift. Facilities run $10k–25k per site-year. Berkshire priced S0 at $15k–40k; Kenneth's free-S0 decision stands, so the ~$250k of services revenue in berkshire's 36-month SOM (serviceable obtainable market) drops out. The honest base case is now under ~$0.7M ARR by year 3.
- **Market size:** the maritime slice is about $200M/yr at 100% penetration (range $100–380M, inference). USCG's whole-rule cost is $138.7M/yr (primary), so the regulation by itself does not fund this market. Venture scale requires ports, energy and utilities later.
- **Moat:** none at inception. The only route to one is getting the evidence format accepted first by a named underwriter program and a class society, and pushing it through a channel before OPSWAT, Trout or Marlink do.
- **The channel partner is both the customer and the most dangerous competitor** (Marlink invoices the vessel). Diligence question 8 (resell or build?) moves up.
