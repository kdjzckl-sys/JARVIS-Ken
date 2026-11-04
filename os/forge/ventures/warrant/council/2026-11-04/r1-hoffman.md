# Hoffman lens — round 1

**Restatement:** WARRANT is a done-for-you vulnerability-handling service for the EU Cyber Resilience Act's Article 14 reporting clock: a free readiness review, then on-call triage, fix-and-prove and report packs, with software later. It is aimed at device, industrial-equipment and software makers that sell into the EU and have no dedicated PSIRT.

Lens: distribution and scale, per *Blitzscaling* (Hoffman and Yeh, 2018). Its growth factors are market size, distribution, gross margin and network effects, and its growth limiters are product/market fit and operational scalability. I also draw on the *Masters of Scale* theme that distribution has to be designed before launch, not discovered after it.

## Through this lens

1. **What channel gets the first 100 users, and has Kenneth already worked it?**
   - **No channel is named.** PITCH.md has no distribution line.
   - **The one channel he worked failed.** For WARRANT he posted from one founder account on X, LinkedIn and Instagram from 10-14 to 10-27. It logged 0 rows: 0 impressions, 0 clicks, 0 signups, score.py read NO-READ, and the posting itself can't be verified (FACTS §5).
   - **His outbound record is also zero.** Auctus outbound in his home market went 250 contacted, 0 meetings, 0 won (FACTS §5). That channel reaches US SMB real estate, not EU product-security leads (FACTS §3, H19 CONTRADICTED).
   - **Nothing in the pitch says what changes this time.** It doesn't even name where the 5 leads the kill condition needs would come from.

2. **Does the product spread itself, or does every user cost a sale?**
   - **Every user costs a sale.** There is no network effect, no invite loop and no embedded virality.
   - **The work is confidential.** "We never take your files" (prototype). A maker doesn't advertise how it handled an exploited vulnerability.
   - **The one outward artifact is unbranded by design.** The free R0's written read is specified with "No pricing, no R1 offer and no logo" (21- §4).
   - **The incumbents already have embedded distribution.** Drata, ArmorCode, Anchore and Aikido shipped CRA modules into installed bases they already have (FACTS §1, §4), so their CAC for this buyer is near zero. CVD Portal's own homepage treats "consultants and resellers who onboard manufacturers" as a secondary audience. That channel would flow from WARRANT to CVD Portal, not the other way.

3. **What's the gross margin at scale? Can it fund paid distribution?**
   - **Margin: unknown, and the structure points low.** Prices are "None set" (FACTS §7). R0 is free, and R1–R3 are human labour: 24-hour on-call calls and fixes built against the customer's product.
   - **The paid moment is rare.** There are about 0–5 Art. 14 filings per maker per year (UNSOURCED), and the Commission's strict reading on third-party components pushes that toward zero (FACTS §2).
   - **The substitutes are cheap.** CVD Portal costs €99–299/mo, and the regulator prices in-house reporting at EUR 630/yr (FACTS §1).
   - **It can't buy growth.** Under these numbers there is nothing to fund a paid, high-touch EU enterprise sale.

4. **Is the market winner-take-most? If so, can Kenneth move fast enough?**
   - **Not winner-take-most.** The market is already fragmented: consultancies, test houses, Hitachi SES + Covalent, Finite State's managed service and 10+ tools (FACTS §1). Blitzscaling speed isn't the lever.
   - **The lever is trusted, efficient reach to EU product-security owners,** and Kenneth has none.
   - **Even a normal pace doesn't fit his calendar.** He has five courses, and the kill check falls on reading day before finals (FACTS §5). Auctus is on its 13th straight weekly miss, and his hours aren't logged.

5. **What breaks first at 10x?**
   - **Delivery breaks first.** Ten customers on a 24-hour triage promise need a staffed rotation of qualified security operators. Kenneth is "not a security operator", the co-founder is unsigned, and no entity or E&O exists (PITCH; FACTS §5).
   - **Operations scale linearly with operator hours.** One wrong "not in your build" call is a liability event before it is a support ticket.

**Prototype read (distribution only).**
- **The single action** is a high-touch "Request a readiness review" form. It sends nothing, and the page states "Design-partner reviews open once our team is in place."
- **There is no share, referral or self-serve path.**
- **The linked console** has no CRA function (FACTS §6).

## The deciding reason

WARRANT has no designed distribution:
- The pitch names no channel.
- The one channel Kenneth worked for this venture produced a NO-READ, and his outbound record in his home market is 0 meetings from 250 contacts.
- The buyer is an EU product-security owner he has no route to.

The product has no spread mechanism, while the incumbents sell CRA modules into installed bases they already own. Delivery scales linearly with security-operator hours that don't exist yet. That hits three of this seat's instant-PASS patterns at once:
- distribution amounts to "post content and do outreach";
- every user needs a high-touch sale;
- operations scale linearly with hours.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "WARRANT is a done-for-you EU Cyber Resilience Act Article 14 vulnerability-handling service (free readiness review, then on-call triage, fix-and-prove and report packs, later software) for device, industrial and software makers selling into the EU without a dedicated PSIRT.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: no distribution channel is named anywhere in the pitch",
    "FACTS.md §5: the WARRANT founder-account window on X/LinkedIn/Instagram (10-14 to 10-27) logged 0 rows; score.py reads NO-READ with 0 impressions, 0 link clicks, 0 signups; posting can't be verified from the box",
    "FACTS.md §5: Auctus outbound funnel '1,428 sourced / 250 contacted / 0 meeting / 0 won'; the Auctus channel as a security route is '0 won deals across 860' and H19 read CONTRADICTED (FACTS §3)",
    "FACTS.md §1 and §4: Drata, ArmorCode, Anchore and Aikido shipped CRA modules into their existing customer bases, so the incumbents' distribution is already embedded",
    "FACTS.md §2: per-maker Art. 14 filings ~0-5/yr (UNSOURCED); the Commission's strict third-party-component reading pushes filings toward zero; CVD Portal EUR 99-299/mo and the regulator's EUR 630/yr in-house reporting cost anchor price low",
    "FACTS.md §5: Kenneth is 'not a security operator'; the co-founder is unsigned; no entity or E&O exists, so 24h on-call delivery scales only with operator hours",
    "prototype: the single action is a 'Request a readiness review' form that sends nothing; the status line reads 'Design-partner reviews open once our team is in place'; there is no share, referral or self-serve path",
    "os/forge/research/cyber-2026-10/21-readiness-review-kit.md §4: the R0 written read carries 'No pricing, no R1 offer and no logo', so the one outward artifact has no spread built in",
    "https://cvdportal.com/: lists 'Consultants and resellers who onboard manufacturers' as a secondary audience, a channel that flows customers to CVD Portal, not to WARRANT"
  ],
  "falsifier": "A named, single channel into EU product-security owners shown to work. For example: a written referral commitment from a notified body, test house, EU industry association or SBOM/CVD tool vendor; or one channel producing 5+ qualified conversations with product-security owners at EU-selling makers inside 14 days at a measured cost of 3 Kenneth-hours or less each. Either one also needs a signed operator co-founder who can deliver the R0.",
  "kill_condition": "By 2026-12-15 (the ratified kill check), if no single named channel has produced at least 5 qualified conversations (logged with source and date) with product-security owners at EU-selling makers without a dedicated PSIRT, WARRANT is dead on distribution, whatever happens on the co-founder leg.",
  "test": "Pick ONE channel aimed at the actual buyer and log it: manual, interactive LinkedIn connection requests with a 3-line plain note to 60 named PSIRT or product-security owners at EU-selling medium device and industrial makers. Ask for a 20-minute '24-hour clock' discovery call with no service promised and no data taken. Budget: 12 Kenneth-hours, $0. Pass: 5 or more qualified conversations (meeting the kit §1 checklist), i.e. 2.4 hours or less per qualified conversation, with 2 or more naming a 24h-clock gap they would pay to close. Kill: 1 or fewer. This changes the channel, so it needs the /decide entry the 10-28 NO-READ requires before it runs.",
  "changed": false,
  "new_evidence": ""
}
```
