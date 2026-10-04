---
owner: forge (ANVIL)
date: 2026-10-04
type: products & services spec (offer ladder), WARRANT, CRA pivot candidate
inputs: reports/WARRANT AI native cyber pivot.md, 18-cra-and-cicd-teardown.md, 19-landing-copy-deck-cra.md, ledger H16
status: PENDING BOARD. This is the CRA counterpart to 15- (maritime). Whichever pivot the Board picks, the other spec parks. Zero buyer conversations.
standing calls (Kenneth, 2026-10-04): readiness review FREE for design partners; page PRIVATE.
---

# WARRANT (CRA): what we sell, in what order

## What this could not resolve (read first)
1. **Nobody has said they'd pay.** The free review is how we find out.
2. **Market size is unknown.** No count of bound manufacturers and no price paid today were found. No revenue figure appears here.
3. **The opening is narrow (18-).** ArmorCode tracks the clocks and VEX. CVD Portal sells the workflow at €99/mo. Drata has a CRA framework. What's open is the *judgment* (exploited, and in your build?) plus the *fix with proof of closure* for the 14-day report.
4. **Co-founder fit.** This needs someone who has run a PSIRT (product security incident response team), AppSec or vuln management, or EU-facing GRC. Without that person, the service can't be delivered credibly.

## 1. The logic of the ladder
ENISA's platform has no API, so a human representative files every report. That rules out a pure self-serve filing tool. It favours a **done-for-you service** that hands the filer a finished pack, with software growing underneath it. This is the Drata-alongside-auditors pattern, run on a deadline someone else set (the CRA).

**The ladder: free review, then paid on-call triage, then fix-and-prove, then report packs as standard, then software.**

## 2. The offers

| # | Offer | What the buyer gets | Unit | Gate to the next rung |
|---|---|---|---|---|
| R0 | **CRA Readiness Review** (FREE, design partners) | See section 3 | Per manufacturer, fixed scope | 3 of 10 reviews end in a paid pilot or LOI for R1 (this is the report's kill-condition test) |
| R1 | **On-call Triage** | Every new vulnerability gets a confirmed call inside the first day: actively exploited or not, and in your shipped build or not. AI drafts; a person confirms. | Per product line per year (price TBD from calls) | Calls land inside 24h on a real case for 2 pilots |
| R2 | **Fix and Prove** | The fix is built and tested against the product, with a regression check and closure evidence | Per fix, or bundled with R1 | A surveyor-equivalent (notified body or customer auditor) accepts the closure evidence once |
| R3 | **Report Pack** | Drafts of the early warning, notification and final report, for the representative to file | Included with R1/R2 | Standard on every engagement |
| R4 | **Software** (later) | The triage + closure engine as a product for teams that have a PSIRT | Subscription | Only after 10+ R1 customers have produced the data |

**Never offered:** filing on the customer's behalf (their EU Login representatives file), legal advice, conformity certification, generic scanning.

## 3. The free Readiness Review: what's actually in it
1. **Product and component inventory.** Which products with digital elements ship into the EU, their versions, and the SBOM status per product.
2. **Reporting chain map.** Who the primary and secondary representatives are (ENISA allows 1 primary + up to 20 secondary). Whether their EU Login with MFA is set up. Who becomes "aware" at 2am, and how that reaches the representative.
3. **Mock 24-hour drill.** We take one real, public, actively exploited CVE in a component they plausibly use, and time their team from alert to a drafted early warning.
4. **Gap read.** Against Article 14 reporting, with the Annex I vulnerability-handling items flagged for the 2027-12-11 full application.
5. **Deliverable.** A short written read: their clock times, the gaps, and what would have to be true to meet 24h/72h/14d. They keep it.

The review is also our discovery call: every review logs (nameless) what they use today, what they paid, and whether they'd pay for R1. Logged like the WARRANT calls, to `learning/calls.jsonl`.

## 4. Who first
- **First:** mid-market makers of connected devices or industrial equipment selling into the EU, with no dedicated PSIRT.
- **Second:** software makers with heavy open-source dependencies.
- **Later:** larger makers with an overloaded PSIRT, who buy R2 (proof), not R1.
- **Economic buyer:** head of product security, CTO or VP Engineering.
- **Influencers:** outside counsel already publishing CRA alerts, and the notified body (conformity assessor).

## 5. Pricing
None set. Comparables found: CVD Portal at €99/mo (workflow only, the floor); ArmorCode (enterprise platform, price unpublished). R1 prices come from the first reviews, asked in the past tense ("what did your last vulnerability response cost you?").

## 6. Build state vs needs
| Rung | Exists | Missing |
|---|---|---|
| R0 | Talk-sheet method (13-), discovery kits (05-, 10-) | A review template, the drill script, and the deliverable mock |
| R1 | Nothing CRA-specific | An exploitation-signal feed (CISA KEV, EPSS, vendor advisories), component matching against SBOMs, a human-in-loop queue |
| R2 | Nothing | The person who can fix code in customers' stacks (the AppSec co-founder), plus a closure-evidence format |
| R3 | Nothing | Templates that track ENISA's form fields (manual web form, no API) |

## 7. Kill and check (from the report; Board to ratify)
Kill by **2027-01-15** if any one of these holds:
- fewer than 3 of 10 qualified manufacturer security or engineering leads describe real CRA reporting pain AND take a paid pilot or LOI; OR
- no full-time co-founder with 5+ years in a matching domain; OR
- a platform ships AI CRA reporting plus proof of closure as standard. ArmorCode already has half of this; watch it every quarter.

Tripwire: the co-founder conversations by **2026-11-15**.
