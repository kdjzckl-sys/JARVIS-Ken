# Thiel lens — round 1

**Restatement:** WARRANT is a done-for-you vulnerability-handling service for the EU Cyber Resilience Act's Article 14 clock. It starts with a free readiness review and moves up to on-call triage, fix-and-prove and report packs, with software later. The buyer is a device, industrial-equipment or OSS-heavy software maker that sells into the EU and has no dedicated PSIRT.

Framework: *Zero to One* (Thiel with Masters, 2014): ch. 13 "Seeing Green" (the seven questions), ch. 8 "Secrets", ch. 3–5 (monopoly vs competition, the four monopoly sources, start small, last-mover advantage), and the WSJ essay "Competition Is for Losers" (2014). All of it is paraphrased. Nothing here is quoted.

## Through this lens

**1. The secret, in one sentence most smart people would reject.** The best version the pitch supports is this: the CRA's real cost is the 24-hour "exploited, and in our build?" call plus proof the fix is closed, not the filing, and makers without a PSIRT will pay an outsider to do it (prototype gap table: "Tools track the clock. Someone still has to beat it."). Smart people don't reject that. Funded incumbents launched on that same bet on the day reporting went live: Finite State's managed hybrid "platform plus team" and Hitachi SES + Covalent's PSIRT-operations offer, both 2026-09-10 (FACTS §1, §4). Ch. 8 calls a secret something true that others don't yet see. This one is consensus.

The one genuinely contrarian position available is that makers will hand the Art. 14 determination itself to an outsider. Finite State files that determination under "What stays yours" (FACTS §1). WARRANT doesn't take it either: "AI ... drafts the call for a person to confirm", "Your named representatives review and file every report" (prototype, How it works). So no secret is held.

**2. The smallest market it can dominate first, and who is in it.** It isn't named. The prototype's "Who" section spans three archetypes: device makers, industrial-equipment makers, and OSS-heavy software makers. They sit both inside and outside the EU, and FACTS §2 says "no count exists" for the non-EU ones. The sized pool is ~6,700 medium plus ~1,070 large makers with no PSIRT, and both counts are `UNSOURCED` inferences from ETSI and a non-representative ENISA survey (FACTS §2). Ch. 5 says to start with a small market you can own by name. Here there is no list of 20–50 companies and zero buyer conversations (FACTS §5).

**3. Which of the four monopoly sources it builds, and how fast.**
- *Proprietary tech:* none. The prototype's only working software is a pre-pivot vessel and AI-agent approval console with "no CRA function" (FACTS §6).
- *Economies of scale:* none. Done-for-you services scale with headcount.
- *Branding:* none. The site is concept-stage with "No customers yet" (prototype hero).
- *Network effects:* the one source that could compound is a data effect. Each maker's builds you triage would make the next "in your build?" call faster. The venture's own ratified hard stop forbids it: receiving customer SBOM or vulnerability data before a co-founder, an entity and E&O cover all exist is an automatic KILL (FACTS §5), and the page promises "We never take your files" (prototype offer ladder).

So the only path to a moat is structurally closed at the stage the venture is in.

**4. 10x better at one thing, or 20% better at many?** Neither, on the evidence.
- *Triage:* AI triage already ships at the incumbents. ArmorCode has "Anya", CVD Portal's Enterprise tier has AI-assisted triage, and Finite State says it can tell "within minutes" whether an exploited vulnerability is present and reachable (FACTS §4, §1).
- *Reporting:* the regulator prices it at EUR 630/yr per maker, and CVD Portal's reporting tier is EUR 1,188/yr (FACTS §2). That's a ceiling, not a 10x gap.
- *Fixing:* the one slot no incumbent clearly occupies is building and testing the fix itself (Finite State leaves remediation with the customer, FACTS §1). It's open for a structural reason, not because others missed it. You can't fix a maker's firmware without its code, and WARRANT bars itself from receiving files. Upstream component vendors such as Wind River and AMI already run PSIRTs that push fixes for their own embedded stacks ([Wind River](https://windriver.com/security), [AMI](https://www.ami.com/?p=239484)).

**5. Does the position hold in 2036, and what erodes it?** No. The rest of ch. 13 says the same:
- *Engineering:* weak (point 4).
- *Timing:* real but shared. Art. 14 has applied since 2026-09-11, and the supply side arrived in the same window (FACTS §4). The strict third-party-component reading in the 2026-07-27 guidance pushes filings toward zero, a "kills it faster" item in 22- (FACTS §2). Ch. 13 uses the cleantech wave to show a policy-created market posing as good timing while failing the other questions.
- *Monopoly:* weak (point 2).
- *People:* weak. The founder is "Not a security operator", no co-founder talk is recorded, and the tripwire is 11 days out (FACTS §5).
- *Distribution:* weak. The only window read NO-READ with 0 rows, and the Auctus channel shows "0 won deals across 860" (FACTS §5).
- *Durability:* weak. ArmorCode (~$81M raised) and Finite State (~$69.5M) hold the SBOM data and will productize the hard middle before full application on 2027-12-11. Services exits price at 0.7–1.2x revenue (FACTS §1, §2). The last great development in this market is likelier to come from whoever holds component data than from a services shop that refuses it.
- *Secret:* none (point 1).

Score: 0 of 7 strong and 1 mixed (timing). This lens needs 5.

**Unknown:** whether Finite State's staff make the 24-hour call (FACTS §7 #6), and real willingness to pay above the EUR 630–3,588 anchors (FACTS §7 #9). Neither could lift more than one of the seven answers.

## The deciding reason

This is a crowded, regulation-created category with no secret behind the entry. Two incumbents with roughly $150M between them, plus Hitachi, launched managed CRA offers the same week the duty went live, and WARRANT's wedge competes with them on service features. That is the "Competition Is for Losers" pattern. The one mechanism that could compound into a monopoly, proprietary data across many makers' builds, is the thing the venture's own ratified hard stop forbids it to collect. With 0 of 7 strong answers to ch. 13, there is nothing here to put time into.

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "WARRANT is a done-for-you EU Cyber Resilience Act Article 14 vulnerability-handling service (free readiness review, then on-call triage, fix-and-prove and report packs, software later) for EU-selling device, industrial and OSS-heavy software makers with no dedicated PSIRT.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1: Finite State runs a hybrid platform-plus-team managed CRA offer (~$69.5M raised) and Hitachi SES + Covalent announced PSIRT operations for manufacturers, both 2026-09-10, so the 'hard middle' premise is already funded consensus, not a secret",
    "FACTS.md §1: Finite State lists the Art. 14 determination under 'What stays yours', and prototype How-it-works keeps it with the customer too ('drafts the call for a person to confirm'; 'Your named representatives review and file every report'), so WARRANT doesn't hold even the one contrarian position available",
    "FACTS.md §5: hard stop, receipt of customer SBOM or vulnerability data before co-founder + entity + E&O = KILL; prototype offer ladder: 'We never take your files', so the only compounding monopoly source (cross-maker build data) is foreclosed",
    "FACTS.md §4 and §1: AI triage already ships at ArmorCode ('Anya'), CVD Portal Enterprise and Finite State ('within minutes'); FACTS.md §2: regulator prices reporting at EUR 630/yr per maker and CVD Portal at EUR 1,188/yr, so there's no 10x gap on triage or reporting",
    "FACTS.md §2: starting market is ~6,700 medium + ~1,070 large no-PSIRT makers, both UNSOURCED, non-EU count 'no count exists'; prototype 'Who' spans three archetypes; zero named buyers",
    "FACTS.md §5: 'Not a security operator', no recorded co-founder talk, distribution window NO-READ with 0 rows, Auctus channel '0 won deals across 860'",
    "https://windriver.com/security",
    "https://www.ami.com/?p=239484"
  ],
  "falsifier": "A named list of 20-50 product-security owners at EU-selling medium device or industrial makers, of whom 5 or more say in their own words on a call, after seeing CVD Portal and Finite State, that the in-build call and the fix are still unhandled and that they'd let an outsider make the call or touch the code; plus a PSIRT co-founder who brings a proprietary edge (e.g. a component-vendor data relationship) that incumbents lack. That would turn secret, monopoly and people from weak to strong.",
  "kill_condition": "By 2026-11-15, no dated record of a co-founder talk with a 5+ year PSIRT/AppSec/vuln-management candidate (the ratified tripwire); or by 2026-12-15, fewer than 5 of a named 20-lead list state the unserved-hard-middle premise after seeing CVD Portal and Finite State.",
  "test": "By 2026-11-08, write a named list of 20 product-security owners at EU-selling medium (50-249 staff) device or industrial makers with no PSIRT. By 2026-11-18, hold 10-minute past-tense discovery calls (no review, no files, no offer, no SLA) with as many as will take one, showing each CVD Portal and Finite State. Pass: 5 or more of the 20 say in their own words that the in-build call or the fix is still unhandled and has cost them hours or money. Kill: fewer than 3, or the list can't reach 20 names.",
  "changed": false,
  "new_evidence": ""
}
```
