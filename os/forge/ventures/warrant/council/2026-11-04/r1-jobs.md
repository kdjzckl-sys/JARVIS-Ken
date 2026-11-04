# Steve Jobs lens — round 1

**Restatement:** WARRANT is a done-for-you vulnerability-handling service for manufacturers that sell products with digital elements into the EU without a PSIRT. It starts with a free readiness review, then moves up a ladder of on-call triage, fixes and report packs, with software later, to help them meet the CRA Article 14 clock of 24 hours, 72 hours and 14 days.

## Through this lens

Sources for the lens: the 1997 WWDC closing Q&A (start from the customer experience and work back to the technology; focus means saying no), Isaacson's *Steve Jobs* (2011), ch. 25 (the product line cut to four on a 2x2 grid) and its account of end-to-end control, and the 1998 BusinessWeek interview (the product has to lead). These are paraphrases, not quotes.

**1. What is the one moment, and is it delightful or only functional?**
I opened `os/forge/warrant-site/index.html`. The first screen is the strongest thing in the venture. "24 hours to warn. / 14 days to prove it's fixed. / We do the work in between." sits over an animated 24h/72h/14-day rail, and the promise lands in well under 30 seconds. The product's real moment never appears on any screen, though. That moment is hour 24, when the maker gets a confirmed call ("exploited, and in your build or not") and a drafted early warning. The page offers one action, "Request a readiness review", and the result is "Thanks. This concept page doesn't send yet. Nothing you typed has left your browser." The R0 deliverable, the 2-page read with the four drill timings, exists only as a markdown template marked "DRAFT, DO NOT RUN" (21-readiness-review-kit.md). So the prototype shows a promise. It doesn't show an experience, delightful or functional.

**2. Can it be explained in one sentence to a non-expert?**
Yes. The hero line is the explanation, and that's real craft. This question passes.

**3. What did Kenneth cut?**
He cut legal risk well: "WARRANT never files on your behalf", no SLA, no fine figures, no certification claims. Product scope wasn't cut. PITCH.md carries a five-rung ladder (R0 review, R1 triage, R2 fix and prove, R3 report pack, R4 software). The page sells four steps that run from AI triage to "the fix is built and tested against your product". The nav still links "Console" to `console.html`, which runs "Run vessel remote session" on "MV Sample Trader" and approves AI-agent payments. FACTS.md §6 says it "contains no CRA function". That is a second, already-rejected product in the main nav. Across the portfolio, WARRANT is one of 25 registry entries, "does not appear in compass.md", and shares one founder account with MUSTER (FACTS.md §5; decisions/2026-10-13 rule 2). Isaacson's ch. 25 lesson is cutting to four products. Nothing here has been cut to one. Asked directly what three things v1 won't do, the pitch gives two refusals: never file, and never take files. The second one removes the core of the product (see 4).

**4. Did this start from the experience or from a technology?**
It started from a technology, and the console is the fossil. The same policy-engine and hash-chain vessel moved "from SMB to maritime, then to enterprise, then to CRA in 48 hours … on zero conversations" (FACTS.md §3). The CRA wedge was reached from a regulation by desk research. No customer experience was observed: the buyer-conversation count is 0. The experience the page sells also contradicts its own walls. Triage "checks each new vulnerability against … your actual components", and Fix is "built and tested against your product". Yet the same page says twice, "We never take your files", and the ratified hard stop kills WARRANT on receipt of any customer SBOM or vulnerability data (FACTS.md §5). Without the components list, the "in your build" half of the call goes back to the customer, and the "is it exploited" half is what KEV and the incumbents already flag. On Isaacson's account of end-to-end control, owning the whole experience is what makes it simple. WARRANT owns neither end: the customer's tools hold the components and the customer's representative files. Its middle can't run without those ends.

**5. Would someone show it to a friend unprompted?**
Unknown, and not testable as built. The page is a private artifact, the distribution window read NO-READ with 0 impressions (FACTS.md §5), and nobody outside the repo has seen it. A product-security lead might forward the clock graphic. If they did, the colleague would land on "Concept stage. No customers yet. Design-partner reviews open once our team is in place." and a form that sends nothing. The one action also breaks the ratified copy rule: "the capture is 'get notified', not 'request a review'" (decisions/2026-10-13-warrant-muster-distribution-first.md, line 23). The CTA says "Request a readiness review" in the nav, the hero and the form.

## The deciding reason

The page leads with a moment it can't deliver. Its differentiating promise is a fast "exploited and in your build" call and a fix tested against the maker's product. Both need the customer's components and code, which the product's own walls refuse to touch, and the only rung allowed to run (R0) is itself marked DO NOT RUN. Beneath a strong headline sit a five-rung ladder, a legacy vessel console in the nav and a CTA that breaks the venture's own copy rule. Focus was never imposed, either on the product or across the 25-venture portfolio it sits in. A strong headline over a product with no shown moment and nothing cut doesn't earn my time.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "WARRANT is a done-for-you vulnerability-handling service (a free readiness review first, then on-call triage, fixes and report packs, software later) for EU-selling manufacturers without a PSIRT who must meet the CRA Article 14 24h/72h/14-day reporting clock.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "prototype: os/forge/warrant-site/index.html hero '24 hours to warn. / 14 days to prove it's fixed. / We do the work in between.': the promise is clear in under 30 seconds, but no screen shows the hour-24 call or any deliverable",
    "prototype: the one action 'Request a readiness review' returns 'Thanks. This concept page doesn't send yet. Nothing you typed has left your browser.'",
    "prototype: the Triage step 'AI checks each new vulnerability against exploitation evidence and your actual components' and the Fix step 'built and tested against your product' contradict the offer and CTA copy 'We never take your files or vulnerability data'",
    "FACTS.md §5: hard stop, 'receipt of customer SBOM or vulnerability data, before co-founder + entity + E&O all exist, means KILL'",
    "prototype: the nav 'Console' link opens console.html ('Run vessel remote session', 'MV Sample Trader', AI-agent payments); FACTS.md §6: 'It contains no CRA function'",
    "21-readiness-review-kit.md: status 'DRAFT, DO NOT RUN'; the R0 written read exists only as a template",
    "decisions/2026-10-13-warrant-muster-distribution-first.md line 23: 'the capture is \"get notified\", not \"request a review\"', while the prototype CTA reads 'Request a readiness review'",
    "PITCH.md: a five-rung ladder R0-R4 (review, triage, fix, report pack, software); nothing cut",
    "FACTS.md §3: moved 'from SMB to maritime, then to enterprise, then to CRA in 48 hours ... on zero conversations'",
    "FACTS.md §5: 'WARRANT does not appear in compass.md'; 'The registry holds 25 venture entries'"
  ],
  "falsifier": "A prototype cut to one rung (R0), with the Console link removed and the CTA changed to 'get notified', plus one static screen of the hour-24 deliverable (drill timings against 24h/72h/14d and a drafted early warning for a public KEV CVE) whose 'in your build' call is redesigned to work without customer files. Then 4 of 5 EU product-security owners, unguided, correctly describe what they'd get at hour 24, and at least 2 ask to show it to a colleague.",
  "kill_condition": "Dead if no co-founder talk has happened by the ratified 2026-11-15 tripwire, or if by 2026-11-18 fewer than 3 of 5 product-security owners shown the cut page plus the hour-24 deliverable mock can say, unaided, what WARRANT gives them at hour 24.",
  "test": "Days 1-3: cut the page to R0 only, delete the Console nav link, change the CTA to 'Get notified' per the 10-13 copy rule, and add one static screen of the R0 written read built on a public KEV CVE (no customer data). Days 4-14: Kenneth shows it, unguided, to 5 product-security owners at EU-selling makers (the same pool the 10-04 LOI leg needs). Pass: at least 4 of 5 state within 30 seconds, in their own words, what they get at hour 24, AND at least 2 ask to show it to a colleague who owns the clock. Kill: 2 or fewer of 5 can state it.",
  "changed": false,
  "new_evidence": ""
}
```
