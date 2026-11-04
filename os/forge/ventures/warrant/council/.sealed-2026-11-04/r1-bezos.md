# Jeff Bezos lens — round 1

**Restatement:** WARRANT is a done-for-you CRA vulnerability-response service for device and software makers that sell into the EU and have no PSIRT. It runs a free readiness review, then paid on-call triage, fix-and-prove and report packs, with software later, so makers meet Article 14's 24h/72h/14-day clock while their own named representatives do the filing.

## Through this lens

**1. The press release, in the customer's words.** The PR/FAQ method in *Working Backwards* (Bryar and Carr, 2021) says to write the release first. Drafted from the landing page, it reads: *"WARRANT launches on-call CRA vulnerability response for device makers without a security team. When an exploited vulnerability hits a component you ship, you know within the day whether it's in your build, your representative has a drafted early warning, and the fix arrives with proof it's closed."* The headline names a benefit the customer feels, not a feature: making a legal clock that carries fines up to EUR 15M or 2.5% of turnover, where medium firms get no relief on the 24h warning (FACTS §2, §4).

**1b. The FAQ and the customer quote.** The FAQ breaks on its first question: "How do you know it's in my build, and fix it, without my SBOM or my code?" The page promises "The fix is built and tested against your product, with a regression check" and also "We never take your files or vulnerability data" (prototype). Meanwhile 20- says R1 needs "component matching against SBOMs" and R2 needs "the person who can fix code in customers' stacks". The quote can't be written either: there have been 0 buyer conversations, the distribution window read NO-READ, and the form's only result is "Nothing you typed has left your browser" (FACTS §5; prototype).

**2. The need that won't change in 10 years.** On the "build on what won't change" principle (Bezos, 2012 re:Invent fireside chat), this passes. Makers will still need to know fast whether an exploited flaw is in what they ship. Article 14 has applied since 2026-09-11, full application follows on 2027-12-11 (FACTS §4), and the pending Digital Omnibus single entry point is described as building on the CRA platform rather than lifting the duty (Council working document, search-result level). The weak point is frequency, not durability. A maker sees roughly 0–5 Art. 14 filings a year (UNSOURCED, FACTS §2), the strict third-party reading pushes that lower, and the regulator costs the whole reporting burden at EUR 630 a year per manufacturer (FACTS §1).

**3. Customers or competitors?** The 2016 "Day 1" letter puts customer obsession over competitor focus and warns against letting process stand in for the customer. Read that way, this pitch leans toward competitors. The wedge came out of a competitor teardown (18-) after four pivots in 48 hours on zero conversations (FACTS §3). The page's centerpiece is a gap table against three incumbent categories (prototype), and the LOI bar is defined relative to CVD Portal and Finite State (FACTS §5). The one customer-obsessed instrument is the form's question, "The last time a vulnerability report landed on your desk, what happened next?". It's the right question, and the form sends nothing.

**4. The flywheel.** Measured against Amazon's virtuous cycle (after Collins, *Good to Great*), the plan has one loop: services, then data, then software. R4 ships "only after 10+ R1 customers have produced the data" (20-). The rule against taking customer files (PITCH; prototype) starves that loop. Until it lifts, every customer is sold by the founder through a channel that logged 0 impressions and 0 signups (FACTS §5), and served by co-founder hours on a fixed 24h clock. That is the instant-PASS pattern: every customer costs the same to get and to serve. The data-rich version of the loop, SBOM ingestion with exploitability ranking across many customers, already runs at Finite State (~$69.5M raised) and ArmorCode (FACTS §1).

**5. One-way or two-way door?** The 2015 letter splits decisions into Type 1 (one-way) and Type 2 (two-way). The next step here is a two-way door: talking to co-founders and putting a PR/FAQ in front of buyers are cheap and reversible, and that genuinely lowers the bar. The product behind that door is one-way. A 24-hour judgment on a regulated filing carries reliance liability, and it needs an entity, E&O cover and a full-time co-founder (FACTS §5, §7 #12). It also puts a standing on-call duty on a founder carrying five courses, with finals starting 12-16 (FACTS §5). And nobody has walked through the cheap door yet: 11 days before the 11-15 tripwire, no co-founder talk is recorded (FACTS §5).

## The deciding reason

The release's most valuable promise is the in-build call plus a fix with proof it's closed, and the page's own "43 days" card says the fix is the slow part. That promise needs the customer's SBOM and code. The pitch says WARRANT never takes either, and only ~35% of ENISA's engaged SME sample even keeps an SBOM. Without files, what's left is a triage-and-draft job that comes up a few times a year, which the regulator costs at EUR 630/yr and incumbents already automate. With files, after the gate, it's PSIRT-as-a-service sold against Hitachi SES + Covalent and Finite State's managed service, vendors with balance sheets. Either way no loop compounds, and after a month there's still no customer to quote. A cheap two-way door lowers the bar to test, but the release has to hold together before the test is worth Kenneth's time, and this one doesn't yet.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "WARRANT is a done-for-you CRA vulnerability-response service for device and software makers that sell into the EU and have no PSIRT. It runs a free readiness review, then paid on-call triage, fix-and-prove and report packs, with software later, so makers meet Article 14's 24h/72h/14-day clock while their own named representatives file.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "prototype: How it works step 3 promises 'The fix is built and tested against your product, with a regression check', while the partners section promises 'We never take your files or vulnerability data'",
    "PITCH.md: 'WARRANT never files for the customer and never receives customer files or vulnerability data'",
    "os/forge/research/cyber-2026-10/20-products-and-services-cra.md: R1 needs 'component matching against SBOMs'; R2 needs 'The person who can fix code in customers' stacks'; R4 comes 'Only after 10+ R1 customers have produced the data'",
    "FACTS.md §1: the Commission IA costs in-house reporting at EUR 630/yr per manufacturer (~22 h/yr)",
    "FACTS.md §2: ~0-5 Art. 14 filings per maker per year (UNSOURCED); the strict third-party-component reading pushes filings toward zero",
    "FACTS.md §1: Finite State shows 'within minutes whether an actively exploited vulnerability is present and reachable'; CVD Portal runs the 24h/72h/14d workflow at EUR 99/mo; Hitachi SES + Covalent build and operate PSIRTs for manufacturers",
    "FACTS.md §5: WARRANT buyer conversations 0; the 10-14 to 10-27 distribution window read NO-READ (0 impressions, 0 signups); no co-founder talk recorded",
    "prototype: the form's only result is 'This concept page doesn't send yet. Nothing you typed has left your browser.'",
    "https://www.cyberresilienceact.eu/news/enisa-sme-cra-survey-high-awareness-low-readiness.html: ~35% (67 of 194) of a voluntary, engaged-skewed SME sample use an SBOM; ENISA flags incident response as one of the weakest capability areas"
  ],
  "falsifier": "At least 4 of 10 product-security leads or CTOs at medium device or software makers that sell into the EU and have no PSIRT read a one-page PR/FAQ that answers 'how do you make the in-build call and the fix without our code', then say unprompted that they'd pay and name what they'd stop using or which budget it comes from. One signed, priced LOI from such a buyer would also flip this vote.",
  "kill_condition": "The ratified one stands. With no recorded co-founder talk by 2026-11-15, WARRANT parks. Without a dated note holding a signed full-time PSIRT/AppSec co-founder plus at least 2 priced LOIs by 2026-12-15, it's dead. Through this lens it's also dead if, by 2026-12-15, fewer than 2 of 10 buyers who read the PR/FAQ say they'd pay.",
  "test": "Write a one-page PR/FAQ: the headline, a blank customer-quote line, and the five hardest FAQs ('how do you know it's in my build without my SBOM?', 'how do you fix it without my code?', 'why not CVD Portal at EUR 99/mo or Finite State?', 'who is liable if your 24h call is wrong?', 'who is on your team?'). Within 14 days, put it in front of 10 product-security leads at medium makers that sell into the EU and have no PSIRT, reaching them through the co-founder candidates' networks, with no SLA offered and no data taken. Pass: at least 4 of 10 say unprompted that they'd pay or switch and name what they'd stop using, and at least 1 supplies the customer quote in their own words. Kill: fewer than 2 of 10.",
  "changed": false,
  "new_evidence": ""
}
```
