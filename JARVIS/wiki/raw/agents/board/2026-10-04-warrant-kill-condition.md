---
type: board-deliberation
date: 2026-10-04
decision: decisions/2026-10-04-warrant-kill-condition.md
brief: os/forge/proposals/2026-10-04-warrant-board-brief.md
class: A (all seats on Claude)
mode: default (5 seats, 1 round, dissent quota, fresh eyes)
---

# Board deliberation: WARRANT kill condition and pivot

Related: [[WARRANT]] · [[Decision Board]] · [[EU Cyber Resilience Act]]

## Jurisdiction
The kill line alone is cheap. What it gates is not: recruiting co-founders, patent-counsel spend, a possible seed raise, and whether a forge incubation keeps drawing Kenneth's time against Alt. Ego and Auctus. Both conditions are met (consequential and hard to reverse), so the board convened. There was no prior WARRANT entry in decisions/.

## Step 0: restate gate (passed)
All five seats independently framed the same three linked questions: (1) maritime vs CRA, (2) active, narrow or park, (3) one dated kill condition gating co-founders, counsel and a raise. The restatements did not diverge.

## Step 1: isolated positions, with source slices
- chairman read the calendar, compass, daily note, beta-readiness and forge MEMORY.
- kenny read 15-, 17-, 20- and the pivot report (market).
- berkshire read 18-, the pivot report, LEDGER and 12- (summary).
- ultron read 12-, 11-, 18- (ENISA), 14- and 20-.
- maybach read compass, beta-readiness and beta-launch.

Anonymized as A=chairman, B=maybach, C=ultron, D=kenny, E=berkshire. The Step 1 text as circulated:

ANONYMIZED POSITIONS (Board Step 2). Seat identities are stripped.

A. DEFER. Wedge: the co-founder decides (CRA and maritime need different partners). Status: NARROW until the tripwire, then PARK by default. Kill: by 2026-11-15, if both co-founder talks haven't happened, OR neither person has 5+ yrs in the chosen wedge's domain and can go full-time, then PARK until the Alt. Ego friends-beta has live users. No discovery calls, counsel or raise before then. Check 2026-11-15. Conf MEDIUM. Evidence: Auctus 0/15 qualified calls 11 days before the Oct-15 ramp; the two live deals are at 32d cold; 397 drafts blocked on one null field; Alt. Ego prod has 0 users ever; Goldman/Bain deadlines; no self data for 14d; compass 16d overdue; 21 failed loops; WARRANT pivoted SMB→maritime→enterprise→CRA in 48h on zero conversations. Estimate: co-founder talks ~2-3h total; 10 discovery calls ~15-20h (~1.5h/wk), taken from Auctus dialing. Falsifier: a qualified full-time co-founder before 11-15; Auctus 5+ calls/wk plus Alt. Ego first users; a dated deadline inside the window.

B. DEFER. Wedge: no view. Status: PARK, except the two co-founder talks (~2h). Unpark trigger: beta-launch/tracker.md shows 25+ signed up and 10+ finished the identity test, AND @altdotego has 12+ feed posts in the trailing 30d. "Beta ships" is too vague, and the friends beta opens 2026-10-05, so it would fire with no users. Kill: by check, neither co-founder talk has happened, OR the unpark trigger is unmet and WARRANT took Kenneth-hours anyway. Check 2027-01-15. Conf MEDIUM. Evidence: beta-readiness.md (0 users, 0 magic links, smoke:auth never run on prod); pattern of built-but-never-fired (209 reels/0 posted, 145 contacts/0 sends); midas silent 68d; ferrari store empty. Inference: Alt. Ego needs 8-12 Kenneth-h/wk over Oct-Dec. Falsifier: the tracker trigger is hit in 2-3 wks without Kenneth's daily hours; WARRANT work shown to be co-founder-run.

C. PROCEED WITH CONDITIONS. Wedge: CRA. Status: NARROW, the free R0 review only; R1 (24h on-call triage) off the table. Kill: by check, <3/10 qualified manufacturer security leads signed an LOI/paid pilot for R1, OR no full-time co-founder with 5+ yrs PSIRT/AppSec/vuln-mgmt committed. Immediate kill on any R1 commitment or receipt of a customer SBOM before a co-founder commits. Check 2027-01-15, keeping the 11-15 tripwire. Conf MEDIUM. Exposures: P0 R1 reliance liability (a wrong "not exploited/not in build" call → a missed Art.14 24h warning → the maker turns on the firm; no entity, no E&O, nobody on call at 2am). P0 customer SBOM+vuln data on this box (auto-commit hook, machine-wide gh token, third-party fleet lanes). P1 Das §154(d) reach-back is maritime-only, notice already given. P2 Finite State already runs a managed CRA service with reachability. P2 15 unsourced/6 stale page claims (audit was of the maritime page, not CRA v3). Cheap/reversible: free review on public CVEs, discovery calls. Irreversible: pitching co-founders before the wedge is fixed, a counsel retainer, any R1 SLA, holding customer data. Falsifier: Das claims cover triage; counsel says no reliance liability; a PSIRT co-founder commits before 11-15.

D. PROCEED WITH CONDITIONS. Wedge: CRA only if a PSIRT/AppSec/EU-GRC co-founder appears, otherwise neither; maritime fails the math. Status: NARROW, co-founder talks ONLY until 11-15, no reviews, no build. Kill: by check, <3/10 qualified EU-selling manufacturers signed a PAID R1 pilot or an LOI naming a price and start date after the free review, OR no full-time 5+yr co-founder committed. Park if no co-founder talk by 11-15. Check 2027-01-15. Dominant variable: whether a full-time domain co-founder exists (it sets both delivery probability and whether every hour is Kenneth's), and it's the cheapest to resolve. Maritime: 1,686 US owners at 3.8 vessels; ACV ~$19k/US owner (inference); <$0.7M ARR yr3; ~3.1x tuck-in ≈ $2.2M EV (arithmetic). CRA: buyer count, ACV and cycle unmeasured; the only anchor is CVD Portal €99/mo. Kenneth time 150-225h (assumption) ≈ 1-2 Auctus closes ≈ $29.5-59k yr-1 revenue (assumed). A free review is zero signal; an unpriced LOI is as cheap as a free yes. Conf MEDIUM (HIGH maritime fails; LOW CRA upside). Falsifier: a 20+ vessel intl manager gives a priced LOI ≥$5k/vessel-yr; CRA dies early if WTP clusters near €99/mo.

E. PROCEED WITH CONDITIONS (in practice, defer every spend). Wedge: CRA or neither, the co-founder decides; maritime out. Status: NARROW, the two co-founder talks + at most 5 discovery calls with EU-selling makers; no product, counsel or public page. Kill: by 2026-12-15, a dated note in os/forge/research/cyber-2026-10/ must show BOTH (a) a co-founder with 5+ yrs PSIRT/AppSec/vuln-mgmt committed in writing to full-time AND (b) at least 2 of 5 product-security leads, after being shown CVD Portal (€99/mo) and Finite State's managed service, signed an LOI/paid pilot for the exploited-in-build judgment + closure evidence. Either missing kills it. 11-15 tripwire parks early. Check 2026-12-15. Bear case: (1) the open slice is mostly already sold (Finite State managed CRA w/ reachability+VEX+signed packages 2026-09-10; ArmorCode clocks+VEX+agentic AI; CVD Portal €99; Drata 09-29); what's left is a feature sold as a low-margin service needing PSIRT credibility nobody on the team has; ENISA SRP filing is by the maker's own named EU Login reps, so "done-for-you" may not be ours to do. (2) Team is the binding constraint. (3) A free review gives no price signal while it takes time from Alt. Ego/Auctus/S&T. Maritime dies on 3.8 vessels/owner, a ~$200M slice, ~3x exits and Das §154(d). Conf MEDIUM (HIGH competitor map; LOW WTP). Falsifier: a PSIRT co-founder commits full-time AND 2+ makers take a paid pilot after seeing incumbents.

Chair's neutral fact note (from the brief, Addendum 2): the CRA vulnerability-REPORTING clock has been live since 2026-09-11. 2027-12-11 is full application. USCG MTS plan deadline is 2027-07-16.

## Step 2: anonymized rankings
- kenny: E > A > C > D > B
- berkshire: C > A > D > E > B
- chairman: E > D > C > A > B
- maybach: E > A > D > B > C
- ultron: E > D > C > A > B

E was ranked first by 4 of 5 seats. B was ranked last by 4 of 5 seats (its clause "took Kenneth-hours anyway" can't be checked); maybach ranked its own position 4th.

## Step 3: round 1 (agreement above 70% on "no market work before a co-founder", so the dissent quota went to ultron)
Final positions and every evidence-cited change are in the decision §3. The verbatim dissent is in decision §4, including ultron's assigned steelman for "ACTIVE on CRA now".

What converged: maritime out (5–0); the 11-15 co-founder tripwire (5–0); free review = zero signal and unpriced LOI = zero signal (5–0); the incumbent-anchored test (5–0).
What stayed split: the kill check (11-15 ×2 vs 12-15 ×3); status (DEFER/PARK ×2 vs NARROW ×3); sequence (ultron alone wants ≤5 calls before the talks).

Process note: several round-1 changes cited facts first raised by *other* seats, which the changing seat did not verify itself (kenny and maybach said so). Under the rule this counts as new evidence, but it is a weaker grounding than fresh evidence the seat checked.

## Step 4: fresh eyes (ford, verdict only)
Ford raised six objections. Three were internal contradictions, which the Chair fixed in wording without changing any vote:
- a paid pilot needs SBOM data, which would trip the hard stop;
- the wedge itself is on-call triage;
- the free review was both permitted and banned.

Three were substantive and were left as dissent or unresolved:
- the 30-day bar may be a kill in disguise;
- CRA was never sized like maritime;
- the unpark gate is gameable and ignores Auctus.

## Outcome
STAGED for Kenneth's ratification. Kill check 2026-12-15, with the 11-15 tripwire and the hard stop as riders.
