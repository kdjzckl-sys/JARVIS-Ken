# Andreessen lens — round 1

**Restatement:** WARRANT is a services-first ladder (a free readiness review, then on-call triage, fix-and-prove, report packs and finally software) that makes the "exploited and in your build?" call and proves the fix is closed inside the EU Cyber Resilience Act's Art. 14 24h / 72h / 14-day clock, for medium and large device, industrial-equipment and software makers that sell into the EU and have no dedicated PSIRT.

Lens: market first, per "The Only Thing That Matters" (pmarchive, 2007). In a market with lots of real potential customers, the market pulls the product out of the startup. In a poor one, team and product don't save it. The second reference is "Why Software Is Eating the World" (WSJ, 2011).

## Through this lens

**1. How many real customers, and what do they spend on this today?**
- **The bound population is large:** 615,272 makers (Commission IA, primary, which says the count "may be overestimated").
- **The paying target is far smaller.** About 6,700 medium and about 1,070 large EU makers without a PSIRT, but the no-PSIRT shares are `UNSOURCED`, and the non-EU count is "invented scaffolding" (FACTS §2). One vendor blog says only 14% of makers have baseline vulnerability-reporting mechanisms (UpGuard; I couldn't verify its method). So the gap is real. A gap is not a budget, though.
- **Spend today:** the only primary spend anchors are the Commission's **EUR 630/yr per maker** for reporting (about 22 staff-hours) and CVD Portal at **EUR 1,188–3,588/yr** (FACTS §1, §2).
- **Where the size comes from:** the EUR 25k base ACV is `UNSOURCED` and is about 40x the regulator's figure. The base SAM equals about 100% of the regulator's EUR 0.39bn total reporting cost across *every* maker. The "realistic" $115–290M slice is a percent-of-a-pool construction (5–15% × 10–30% of EUR 13.13bn), also `UNSOURCED`. That is this seat's top-down instant-PASS pattern.
- **Answer to the seat's direct question** (who already spends on this, and how much): no buyer in the file is shown paying more than EUR 3,588/yr for this slice. HackerOne's $41.5k median is for adjacent disclosure programmes, not Art. 14.

**2. Is the market growing, flat or shrinking, and why?**
- **The obligation is growing, and it is law:** Art. 14 has applied since 2026-09-11, and full application is 2027-12-11 (FACTS §4). So the "regulation isn't law yet" pattern doesn't apply.
- **The wedge's trigger is shrinking.** The Commission's final guidance (2026-07-27), as Hogan Lovells reads it, requires a report only where a vulnerability is exploited *in the maker's own product*. 22- lists that strict reading as a "kills it faster" item, because it pushes filings toward zero (FACTS §2).
- **No felt risk yet.** I found no CRA enforcement action as of 11-04, and national authorities are still being set up (Malta named its authorities on 09-11). The EUR 15M / 2.5% ceiling isn't yet a risk anyone has felt.
- **Supply is growing faster than demand.** Six funded or corporate CRA offers appeared between March and September 2026 (FACTS §4).

**3. Would a good product be pulled, or pushed one customer at a time?** Pushed.
- **Low frequency.** A typical maker files about 0–5 Art. 14 reports a year (inference, `UNSOURCED`), so the buyer is buying standby insurance. The rational purchase is a EUR 99/mo workflow tool plus an incident retainer (FACTS §2; 22- §2).
- **No pull signs anywhere in the file.** Buyer conversations: 0. The 10-14 to 10-27 window read NO-READ, with 0 impressions, 0 clicks and 0 signups. There is no waitlist, and no one is shown paying for a bad substitute above CVD Portal's tiers (FACTS §5).
- **The law creates the duty, but each buyer still has to be sold the premium.** Every customer would need convincing that the 24h call is worth more than the EUR 630/yr the regulator says it costs them in-house. Commercially, that is the "convince them the problem exists" pattern.

**4. What would PMF look like here, as a number?**
- **Proof:** product-security leads at EU-selling medium and large makers signing priced commitments at an ACV well above CVD Portal (at least EUR 15–25k/yr) *after* seeing CVD Portal and Finite State.
- **The event rate would have to hold up:** at least 20 "in our build?" judgments per maker per year (22- §6). Otherwise renewals fail on a product that is rarely used.
- **Today the number is 0 of 0.** The prototype's only action is a free review, and its result is "This concept page doesn't send yet". No price appears anywhere on the page.

**5. Is a non-software industry being eaten by software, and is this the software that eats it?**
- **Yes, vulnerability handling at manufacturers is being eaten by software**, but by the incumbents: ArmorCode's "Anya" agent, Finite State's reachability and exploitability ranking plus its managed tier (~$69.5M raised), and CVD Portal Enterprise's AI triage (FACTS §1, §4).
- **WARRANT puts software last (R4).** Its wedge is the human-judgment slice those vendors are automating. That makes it the layer being eaten, not the thing doing the eating.
- **The prototype has no software for this job.** The console has no CVE/KEV intake, SBOM matching or Art. 14 draft (FACTS §6).

## The deciding reason
The market isn't pulling and isn't priced. The regulator's own figure for what this duty costs a maker is EUR 630 a year. The going rate for the workflow is EUR 99 a month. Every number that makes the market look venture-sized or even services-sized is `UNSOURCED`, and the realistic slice is a top-down percentage of a pool. On top of that, the triggering event is rare and getting rarer under the strict third-party reading. There is no enforcement to make the fine felt, and after the first full distribution window there is no sign of any buyer (0 conversations, 0 signups). A compliance floor this cheap gets met by the cheapest compliant tool, so a done-for-you service would have to be pushed one customer at a time, with nothing pulling it.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "WARRANT is a services-first ladder (free readiness review, then on-call triage, fix-and-prove, report packs, later software) that makes the 'exploited and in your build?' call and proves fix closure inside the EU CRA Art. 14 24h/72h/14-day clock, for medium and large device, industrial-equipment and software makers selling into the EU without a dedicated PSIRT.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1/§2: the Commission IA prices in-house CRA reporting at EUR 630/yr per manufacturer (~22h/yr) [39] primary; CVD Portal sells the Art. 14 workflow at EUR 99/mo (EUR 1,188/yr) and EUR 299/mo [23] primary",
    "FACTS.md §2: done-for-you ACVs (EUR 15-40k; $40-100k), no-PSIRT shares and the non-EU multiplier ('invented scaffolding') are all UNSOURCED; the base SAM equals ~100% of the regulator's EUR 0.39bn total reporting cost across every maker; the $115-290M 'realistic' slice is a percent-of-pool construction, UNSOURCED",
    "FACTS.md §2: ~0-5 Art. 14 filings per maker per year (UNSOURCED); the Commission's 2026-07-27 guidance read strictly (Hogan Lovells) requires a report only where the vulnerability is exploited in the maker's own product, which 22- lists as pushing filings toward zero",
    "FACTS.md §5: WARRANT buyer conversations 0; the 10-14 to 10-27 distribution window read NO-READ with 0 impressions, 0 link clicks, 0 signups",
    "FACTS.md §1/§4: Finite State (~$69.5M raised) sells a managed CRA hybrid; ArmorCode 'Anya', CVD Portal Enterprise AI triage and Finite State reachability ranking are already shipping",
    "prototype: index.html's only action is a free 'Request a readiness review'; the result is 'This concept page doesn't send yet. Nothing you typed has left your browser.'; no price appears anywhere; status line 'Concept stage. No customers yet.'",
    "https://www.cyberdelegate.com/the-eu-cyber-resilience-act-moves-from-paper-to-practice-malta-sets-up-its-enforcement-framework/ : national enforcement structures are still being set up as of 2026-09-11; my search found no CRA Art. 14 enforcement action or fine as of 2026-11-04",
    "https://www.upguard.com/blog/cyber-resilience-act-preparedness-whos-ready-and-who-cant-be-reached : vendor blog says only 14% of manufacturers have baseline vulnerability-reporting mechanisms (method unverified), so the readiness gap is real but carries no spend figure"
  ],
  "falsifier": "Any one of these flips the vote: (a) at least 3 signed LOIs naming a price of EUR 15k/yr or more and a start date, from product-security leads at EU-selling medium or large makers, signed after seeing CVD Portal and Finite State; (b) primary evidence that makers already pay EUR 10k/yr or more for outsourced Art. 14 triage, such as a published Finite State managed-CRA price with dozens of customers, or public tenders for the service; (c) an ENISA or Commission count showing Art. 14 notifications per bound maker well above 0-5 a year; or (d) a published fine against a medium maker for a missed 24h early warning.",
  "kill_condition": "By 2026-12-15 (the ratified check date), fewer than 2 signed LOIs naming a price of EUR 15k/yr or more and a start date from EU-selling makers' product-security leads, each shown CVD Portal and Finite State first, means the market isn't pulling and WARRANT is dead. The ratified 2026-11-15 co-founder tripwire still parks it earlier.",
  "test": "14-day priced-demand test, run by Kenneth inside the 2026-10-04 decision's walls (no SLA, no customer data, non-binding). Send one priced offer to 20 named product-security leads at EU-selling makers with 50-1,000 staff: R1 standby triage at EUR 2,000/month (EUR 24k/yr), start 2027-Q1, shown next to CVD Portal's EUR 99/mo tier. Pass: at least 3 of 20 sign a priced LOI, or at least 5 of 20 book a scoping call with a budget owner and state past-tense spend above EUR 3,588/yr. Kill: 0-1 of 20.",
  "changed": false,
  "new_evidence": ""
}
```
