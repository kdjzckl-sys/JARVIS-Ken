# Paul Graham lens — round 1

**Restatement:** A done-for-you EU Cyber Resilience Act Article 14 vulnerability-handling service for mid-market device, industrial-equipment and OSS-heavy software makers that sell into the EU without a PSIRT. It starts with a free readiness review and mock 24-hour drill, then moves to on-call "exploited and in your build" triage, fix with proof of closure, and report-pack drafts the maker's own reps file, with software later.

## Through this lens

**1. Organic or sitcom?** It's a derived idea, not an organic one. Per *How to Get Startup Ideas* (2012), the strong ideas are ones a founder notices because he lives in the future the product serves. This one came out of a desk search for a wedge. FACTS.md §3 records it as the fourth pivot in 48 hours "on zero conversations" (SMB, then maritime, then enterprise, then CRA), 20- lists its inputs as a research report and a vendor teardown, and PITCH.md says "Not a security operator." The law and its clock are real, so the pain isn't made up. But nobody on this team has ever stood on the 24-hour clock, so how urgent it feels is a guess.

**2. Who is the user, and do they want it badly enough to accept a bad v1?** The pitch names a category ("Manufacturers selling into the EU … who have no PSIRT"), not a person. No file names one target maker or product-security lead. The facts point to low urgency, not high:
- The regulator costs in-house reporting at EUR 630/yr, about 22 hours a year per maker (FACTS §1).
- Per-maker Art. 14 filings run about 0–5 a year (`UNSOURCED`, FACTS §2).
- The strict third-party-component reading pushes filings toward zero (FACTS §2).
- Micro and small firms are exempt from fines for the 24h warning (FACTS §2).

The deliverable is also a judgment on a legal deadline, with a fine ceiling of EUR 15M or 2.5% of turnover. That's the kind of product where buyers are least willing to put up with a broken v1 from two unknowns, and the essay's whole test depends on that willingness.

**3. What do they use today, and why switch?** They file by hand through ENISA's SRP. Paid options:
- CVD Portal at €99–299/mo;
- Finite State's managed CRA service;
- ArmorCode;
- Hitachi SES + Covalent's PSIRT operations;
- fractional CISOs at about $200/h (FACTS §1).

There's also a free substitute FACTS.md doesn't list: CRA Art. 17(6) requires the coordinating national CSIRTs to give helpdesk support on Art. 14 reporting, "in particular" to micro firms and SMEs (springlex, Art. 17). Why any of these is bad enough to switch away from is unknown. The claimed gap (the judgment plus the fix) is inferred from vendor pages, not from a user complaint.

**4. Is there a schlep that scares others off?** Yes, and per *Schlep Blindness* (2012) it counts for the idea: on-call 24h calls, fixing code inside customers' stacks, and carrying reliance liability plus E&O (decision Unresolved #4). Two things weaken it here. Funded players are already doing this schlep (Finite State, about $69.5M raised, and Hitachi SES's 24/7/365 ops, both from 2026-09-10), so it isn't scaring everyone off. And a schlep only helps a founder who can carry it. The person who can carry this one is a PSIRT co-founder who doesn't exist yet (FACTS §5).

**5. Can Kenneth get the first 10 users by hand in two weeks? What's the route?** No route exists:
- The ratified decision allows only the two co-founder talks before 11-15. Discovery calls and readiness reviews are barred (decisions/2026-10-04 §2.3).
- Neither co-founder talk is recorded, 11 days before the tripwire (FACTS §5).
- The one channel tried, a founder account on X, LinkedIn and Instagram (10-14 to 10-27), logged 0 rows and read NO-READ.
- The Auctus channel shows 0 won across 860, in other segments (FACTS §5).

The R0 drill has the right shape for *Do Things That Don't Scale* (2013): a hand-run, 90-minute session that delights one maker at a time. But there's no one to run it and no one named to run it for. The prototype says the same: the status line reads "Design-partner reviews open once our team is in place", and the form returns "This concept page doesn't send yet."

**6. What weekly growth metric would show it's working?** The pitch names none. Per *Startup = Growth* (2012), the right one here is qualified R0 drills booked per week with product-security owners at EU-selling medium makers, followed by R1 product lines under paid contract. Today that number is 0, and under the ratified walls it can't move before the co-founder gate. Demand would also come in lumps, tracking KEV events (245 in 2025, across 99 vendors, FACTS §2), not word of mouth.

**Asked of Kenneth directly:** He wouldn't use it himself this week, because he doesn't make or ship a product with digital elements. He can't name the ten people he'd hand it to first. Neither PITCH.md nor FACTS.md names a single one.

## The deciding reason

The pitch shows no pull and no route to users. The idea came from a desk search for a wedge, on zero conversations, not from Kenneth's life. The pitch names a category of buyer, not a user. Nothing in PITCH.md or FACTS.md shows one maker hacking a workaround, paying for a bad substitute, or asking for this, and the only demand probe read NO-READ. The hand-made route to the first ten users, which this framework requires, is also closed: Kenneth is barred from discovery and reviews until a PSIRT co-founder exists, and that talk hasn't happened 11 days before the tripwire. The burden of proof is on the pitch, and it hasn't been met. Let the 11-15 tripwire stand.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "A done-for-you EU Cyber Resilience Act Article 14 vulnerability-handling service (free readiness review and mock 24h drill, then on-call exploited-and-in-build triage, fix with proof of closure and report-pack drafts the maker's reps file, software later) for mid-market device, industrial-equipment and OSS-heavy software makers selling into the EU without a PSIRT.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §5: WARRANT buyer conversations: 0; distribution window 10-14 to 10-27 logged 0 rows, score.py NO-READ (0 impressions, 0 clicks, 0 signups)",
    "FACTS.md §3: WARRANT 'moved from SMB to maritime, then to enterprise, then to CRA in 48 hours ... on zero conversations' (chairman dissent, verbatim)",
    "PITCH.md: 'Why him. Not a security operator.'",
    "FACTS.md §1-2: regulator costs Art. 14 reporting at EUR 630/yr (~22 h/yr) per maker; ~0-5 filings/yr per maker (UNSOURCED); strict third-party reading pushes filings toward zero; micro/small exempt from 24h-warning fines",
    "FACTS.md §5: no file records either co-founder talk taking place; 11-15 tripwire is 11 days out",
    "decisions/2026-10-04-warrant-kill-condition.md §2.3: until 2026-11-15 only the two co-founder discovery talks are permitted; discovery calls and readiness reviews are not",
    "prototype: index.html status line 'Design-partner reviews open once our team is in place'; the 'Request a readiness review' form returns 'This concept page doesn't send yet. Nothing you typed has left your browser.'",
    "https://www.springlex.eu/en/packages/cra/cra-regulation/article-17/ : Art. 17(6), coordinating CSIRTs must provide helpdesk support on Art. 14 reporting, in particular to micro firms and SMEs (a free substitute not listed in FACTS.md)",
    "FACTS.md §1: Finite State managed CRA service and Hitachi SES + Covalent PSIRT operations, both announced 2026-09-10, already carry the triage/ops schlep"
  ],
  "falsifier": "At least 3 named product-security owners at EU-selling medium makers who have, unprompted, asked for help with a live Art. 14 case, or who report a past-tense spend above CVD Portal's EUR 299/mo tier on CRA vulnerability handling, reachable through a co-founder candidate with 5+ years of PSIRT/AppSec experience. Real pull from a named list would flip this to INVEST.",
  "kill_condition": "Dead if, by 2026-11-15, neither co-founder talk has happened or neither candidate has 5+ years in PSIRT/AppSec/vuln management; or if, by 2026-11-18, no list exists of 10 named product-security owners at EU-selling makers with a warm route to each.",
  "test": "Within the ratified walls (only co-founder talks before 11-15): hold both co-founder discovery talks by 2026-11-15, and in each ask, in the past tense, which makers have asked the candidate for help with CRA reporting or exploited-vulnerability triage in the last 90 days. By 2026-11-18, write a list of 10 named product-security owners at EU-selling makers, with the warm route to each. Pass: a domain-fit candidate exists AND at least 3 of the 10 have already asked someone on that route for this help, unprompted. Fewer than 3, or no fit candidate: the PASS stands and WARRANT parks.",
  "changed": false,
  "new_evidence": ""
}
```
