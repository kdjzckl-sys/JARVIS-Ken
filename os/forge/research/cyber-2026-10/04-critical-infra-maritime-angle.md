---
owner: forge (ANVIL)
date: 2026-10-02
type: thesis addendum (Kenneth asked for a bigger B2B / government version)
status: unvalidated; incident facts are from press reports and the investigation is open
---

# The bigger version: action authorization + a "cyber black box" for critical infrastructure (maritime first)

## The trigger (reported, investigation open)
- **Corroboration caveat (learning pass 2026-10-03):** on 09-24, Dragos said it had NOT corroborated the compromise or any OT impact, and that propulsion and navigation claims then came only from Iranian state media. Bloomberg's 10-02 report says US investigators found evidence of propulsion access, but it is paywalled and unread. Treat "propulsion was hacked" as reported, not established.
- FBI and Coast Guard found evidence that hackers reached the propulsion system of the supertanker **VL Prosperity**, fully laden and bound for Galveston. Compromise on 2026-08-07, en route from Egypt. Speed and fuel systems were interfered with, and communications were lost for more than a day. The vessels were boarded in the Gulf of Mexico 08-21 to 08-24. No reported physical damage, spill or injuries. Attribution and method are unknown. (Bloomberg 2026-10-02; TechCrunch 2026-09-18; KHOU reports an Iranian claim, which is **unverified**.)
- Precision note: press calls it "US-bound", not US-flagged. Most tankers calling at US ports are foreign-flagged, which matters for who has to buy what.

## Why it maps onto the WARRANT thesis
The incident is exactly the WARRANT problem in a physical system:
- **A safety-critical command ran without authorization.** That's the authorization gap.
- **Nobody could tell quickly what happened.** Federal agents had to board at sea and reconstruct it. That's the evidence gap: no trustworthy, tamper-evident record of who commanded what on the ship's control network. A ship's voyage data recorder (VDR) captures navigation and bridge audio, not the commands on its operational network.

The bigger product is therefore the same two primitives aimed at operational technology:
1. **Command gating for safety-critical setpoints.** Propulsion, steering, fuel and ballast changes from a remote or unusual source require a local, physical confirmation on the bridge or in the engine control room.
2. **A "cyber VDR".** A tamper-evident flight recorder of every command on the vessel's OT network, so the incident report the Coast Guard now requires takes hours instead of a boarding.

## Demand drivers (verify before external use)
- **USCG Marine Transportation System cyber rule.** Published 2025-01-17, effective 2025-07-16. Incident reporting to the NRC since the effective date; training by 2026-01-12; Cybersecurity Officer, assessment and approved Cybersecurity Plan by **2027-07-16** (Dragos 2026-09-24; an earlier secondary source said the CySO was due 2026-07-16, which is superseded) (US-flagged vessels and facilities with security plans). That deadline is about 9 months out, which is a real forcing function.
- **Marine insurance.** Hull and P&I cover has long carried cyber exclusions (the Institute Cyber Attack Exclusion Clause CL380 is ANVIL's recollection, **not verified this session**). Same insurability logic as WARRANT.

## Competition (crowded at the top)
- **General OT security:** Dragos, Claroty, Nozomi, Armis, all well-funded and with maritime offerings.
- **Transportation OT:** Shift5 ($75M Series C Sept 2025, $185M+ total; aviation, rail, maritime, ground vehicles).
- **Maritime-specific:** Cydome ($8M Series A), Naval Dome, plus class societies (DNV, ABS) that certify cyber notations.
- **Gap to test:** these vendors mostly do *visibility and detection* on OT networks. Command-level authorization plus court- and insurer-grade evidence is less obviously covered. **Unverified; needs a Vision dossier.**

## Honest constraints
- **Government is the regulator and demand-creator here, not the first customer.** Direct federal sales mean authorization to operate (ATO) and compliance gates such as FedRAMP and CMMC, often clearances, and 18–36 month cycles. The realistic first buyers are fleet operators, ports and terminals, and their insurers. Military Sealift Command and Navy work comes later through defense innovation channels, once there's a product.
- **OT is a different engineering domain:** NMEA 0183/2000, Modbus, engine and ballast controllers, satcom (VSAT/Starlink), air-gapped networks, and safety certification. A wrong block on a propulsion command is itself a safety incident. Fail-safe design matters more than fail-closed here.
- **This needs a domain co-founder:** a former Coast Guard, Navy or marine engineer, or an OT security practitioner. Without one, a student pitching ship-control security doesn't get a meeting.

## Suggested sequencing
Keep WARRANT (software agents at SMBs) as the fast validation track, because it needs no hardware, clearances or class approval. Run maritime OT as a parallel **research-only** track:
- a Vision dossier on the incident, the competitive gap and the CL380 / USCG details
- 5 conversations with fleet cyber officers (CySOs) and marine underwriters, added to the 2026-12-01 validation set

If both validate, the company is one platform (action authorization plus evidence) with two markets: software agents now, vessels and critical infrastructure next.

## Sources
- Bloomberg, 2026-10-02: https://www.bloomberg.com/news/articles/2026-10-02/hackers-breached-propulsion-system-of-us-bound-oil-tanker
- TechCrunch, 2026-09-18: https://techcrunch.com/2026/09/18/fbi-coast-guard-boarded-hacked-oil-tankers-heading-towards-us-coast/
- KHOU (Iranian claim): https://www.khou.com/article/news/local/coast-guard-investigating-iranian-cyberattack-tanker-galveston/285-d65f2b0a-8413-40fa-84de-e0a8eee2d838
- Maritime Executive on the USCG rule: https://maritime-executive.com/editorials/understanding-the-coast-guard-s-cybersecurity-rule
- Armis on the USCG rule: https://www.armis.com/blog/strengthening-maritime-cybersecurity-what-the-new-u-s-coast-guard-rule-means-for-operators/
- SecurityWeek (Shift5): https://www.securityweek.com/ot-security-firm-shift5-adds-33-million-in-funding/amp/
- Calcalist (Cydome Series A): https://www.calcalistech.com/ctechnews/article/hys4lx0016
