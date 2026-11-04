# WARRANT: Pitch Council verdict (2026-11-04)

Chair: ANVIL (did not vote). Count: `tally.py` (tally.json in this dir, counted 02:43:24). One round; a 0-7 split skips round 2.
Judged as a pre-revenue idea (Kenneth's all-ideas run, os/forge/2026-11-04-all-ideas-council.md).
**Advisory.** WARRANT stands on a ratified Kenneth decision (decisions/2026-10-04-warrant-kill-condition.md), so this KILL is an input to
`/board`, not a park. `tally.py --apply` refuses a stage change for a venture whose kill check cites `decisions/`.

Run conditions: the seats ran **sequentially, under the RAM floor**, each r1 vote sealed byte-exact in `../.sealed-2026-11-04/` until all seven
were in. At unseal 6/6 hashes matched their seal-time hashes (log: os/forge/2026-11-04-all-ideas-council.md, Resume log); musk was last and
never sealed. The pitch was corrected before round 1: the console linked from the landing page predates the CRA pivot and has no CRA
function. All seven restatements describe the same product (a done-for-you CRA Art. 14 vulnerability-handling service for EU-selling makers
without a PSIRT), so the restate check passed.

## 1. Unresolved
- **Does a domain co-founder exist, and will the talks happen?** As of 2026-11-04 neither os/forge nor the registry records either co-founder
  talk happening (registry: "Still 0 conversations"). The ratified tripwire is 2026-11-15, 11 days out. The council can't settle this. Only
  the talks can. Every seat treats it as the first gate.
- **What do EU makers actually pay today for outside Art. 14 help?** Every price falsifier turns on a past-tense spend number nobody has.
  FACTS.md has only floors: the Commission impact assessment's EUR 630/yr per maker and CVD Portal's EUR 99/mo tier. The EUR 25k ACV base the
  services case rests on is marked `UNSOURCED` (FACTS.md:52), and Finite State's managed CRA price is not public (FACTS.md:218). musk's
  and andreessen's tests settle it, but both contact buyers, which the ratified decision bars before 11-15 (see §3).
- **Can the "exploited and in your build" call and the fix be made without the customer's files?** bezos and jobs both find that the most
  valuable promise needs the SBOM and code, and the hard stop forbids receiving them. Nobody has designed the version that doesn't need them.
  That is a product-design question. A vote can't answer it.

## 2. The call
**KILL, 0-7.** All seven HIGH. Not close. It kills WARRANT as pitched: the CRA services ladder, with no domain operator and no buyer contact.
It doesn't move the ratified terms. The 2026-11-15 tripwire and the 2026-12-15 kill check still decide WARRANT's stage, and this verdict
can't loosen or tighten them.

## 3. What would reopen it
A KILL has no 14-day test. These are listed because a real customer signal overrides a KILL (COUNCIL.md §1). **Walls first:** until
2026-11-15 the ratified decision permits only the two co-founder talks. Every test below except graham's contacts buyers, so it can't run
before 11-15. hoffman's channel test also needs the `/decide` entry the 10-28 NO-READ requires.
- **Domain operator and warm pull (graham), the only test inside the walls now:** hold both co-founder talks by 2026-11-15 and ask each
  candidate, past tense, which makers asked them for CRA or exploited-vuln help in the last 90 days. By 2026-11-18, write a list of 10 named
  product-security owners with a warm route to each. Passes only if there is a fit candidate (5+ yrs PSIRT/AppSec/vuln management) AND at least
  3 of the 10 already asked for this help unprompted.
- **Price (musk, andreessen), after 11-15:** at least 3 of 5 product-security leads report outside spend of EUR 10k+/yr (musk), or at least 3 of
  20 sign a priced LOI for R1 standby at EUR 24k/yr shown beside CVD Portal (andreessen).
- **Premise and offer (thiel, bezos, jobs), after 11-15:** at least 5 of a named 20 say, after seeing CVD Portal and Finite State, that the
  in-build call or the fix is unhandled and has cost them (thiel). At least 4 of 10 who read a PR/FAQ answering "how without our code?"
  say unprompted that they'd pay (bezos). At least 4 of 5 shown a page cut to R0 can say what they get at hour 24 (jobs).
- **Channel (hoffman), after a /decide entry:** one named channel produces at least 5 qualified conversations with EU product-security owners
  in 14 days, at 2.4 Kenneth-hours or less each.

## 4. Votes
| Seat | Vote | Conf. | Deciding reason (short) |
|---|---|---|---|
| graham | PASS | HIGH | No pull and no hand-made route to users. It names a buyer category, not a user; the only demand probe read NO-READ; the decision bars discovery until a co-founder exists |
| thiel | PASS | HIGH | No secret. The "hard middle" was already a funded bet when the duty went live (Finite State managed CRA; Hitachi SES + Covalent PSIRT ops, both 2026-09-10, FACTS.md:99). The one compounding moat, cross-maker build data, is barred by the hard stop. 0 of 7 strong on the *Zero to One* ch. 13 questions |
| bezos | PASS | HIGH | The valuable promise needs the customer's SBOM and code, which WARRANT never takes. What's left is a few-times-a-year triage job costed at EUR 630/yr that incumbents automate. No loop compounds, no customer to quote |
| jobs | PASS | HIGH | The page promises the in-build call and a tested fix, both needing forbidden files. R0, the only permitted rung, is "DO NOT RUN". A five-rung ladder, a legacy console in the nav, a CTA that breaks the 10-13 copy rule: nothing has been cut |
| andreessen | PASS | HIGH | The market isn't pulling and has no real price. EUR 630/yr regulator cost, EUR 99/mo workflow, every services or venture-scale number UNSOURCED or a top-down slice, rare filings, no enforcement yet, 0 conversations |
| hoffman | PASS | HIGH | No channel. Founder social (10-14 to 10-27) read NO-READ; Auctus outbound is 0 meetings from 250. Incumbents sell CRA modules into existing accounts. 24h delivery grows only with security-operator hours nobody has |
| musk | PASS | HIGH | No expensive incumbent to undercut. The core unit is free KEV/EPSS data + free Grype matching + 1-3 h of judgment, against EUR 630/yr and CVD Portal at EUR 1,188/yr, so the EUR 25k ACV is the overpriced option. The liability and 24/7 cover that could justify it are disclaimed and unstaffed |

## 5. Protected dissent
None. Seven of seven voted PASS. No minority position exists to protect.

## 6. Opportunity cost (chair, non-voting)
compass.md ranks Alt. Ego as the biggest bet and Auctus as the cashflow engine, and its 90-day markers are Auctus on its weekly ramp toward 15
qualified calls/wk and Alt. Ego's Instagram reach climbing. WARRANT appears in neither. The ratified decision already caps WARRANT's claim on
Kenneth's time at two co-founder talks before 11-15, so it costs him little today. The real risk is expansion: the buyer-contact tests in §3
would put Kenneth on EU product-security outreach while Auctus is short of its own call ramp.

**Prototype finding, verified by the chair:** jobs is right on the copy. decisions/2026-10-13-warrant-muster-distribution-first.md says
"the capture is 'get notified', not 'request a review'", but os/forge/warrant-site/index.html carries three "Request a readiness review" CTAs,
and its nav links `console.html` (line 223), the pre-pivot demo. The page is private and the form sends nothing, so nothing has gone out under
the wrong copy. But it breaches a ratified rule, and it is the page Kenneth planned to show his co-founder candidates. Fixing it means two
edits in forge's own file. ANVIL hasn't made them: the page is the thing Kenneth shows, so the change is his to approve.

## 7. Kill condition
The ratified terms stand, unchanged by this verdict (decisions/2026-10-04-warrant-kill-condition.md §5):
**Kill condition:** WARRANT is killed unless os/forge/research/cyber-2026-10/ holds a dated note attaching BOTH (a) a signed full-time commitment from a co-founder with 5+ yrs PSIRT/AppSec/vuln-mgmt AND (b) signed LOIs naming a price and start date from >=2 of 5 EU-selling-manufacturer product-security leads, each signed after being shown CVD Portal and Finite State. Tripwire: no co-founder talk by 2026-11-15 = PARK.
**Kill check:** 2026-12-15
