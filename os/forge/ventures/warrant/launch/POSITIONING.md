---
owner: forge (ANVIL) / overnight worker cd-warrant
date: 2026-10-13
status: DESK DRAFT. Nothing public, nothing sent. Bound by decisions/2026-10-04-warrant-kill-condition.md (ratified).
read_by: cd-defense, cd-presence, cd-reels (sibling workers)
---

# WARRANT: positioning

## What this could not resolve (read first)
1. **No one has said they would pay.** Zero buyer conversations. The sizing sheet (22-) reads WATCH / LEANING NO: realistic market ~$115-290M, services exit ~$0.5-2.5M EV.
2. **No team.** No co-founder, no entity, no E&O cover. Until all three exist, the ratified hard stop bars any SLA, on-call promise, or receipt of customer data.
3. **Which reading of the third-party-component rule wins** (Commission FAQ strict vs Ireland's NCSC broad) moves report volume 5-10x. Not settled (22-).

## One-liner
WARRANT is being built to tell EU-market device and software makers, inside the first day, whether a vulnerability is actively exploited and in their build, and to hand them a fix with proof it is closed for the 14-day report.

Short form (bios, tags): *24 hours to warn. 14 days to prove it's fixed.*

## Status line (use everywhere, verbatim)
Concept stage. No customers yet. Design-partner reviews open once our team is in place.

## ICP: who signs
- **First:** mid-market makers (50-250 staff) of connected devices or industrial equipment that sell into the EU and have no dedicated PSIRT (product security incident response team). They get no SME fine relief (Art. 64(10) relief covers micro and small firms only). Source: 22- section 1.
- **Second:** software makers with heavy open-source dependencies (250-1,000 staff), including non-EU makers selling into the EU.
- **Economic buyer:** head of product security, CTO, or VP Engineering. **Influencers:** outside counsel publishing CRA alerts; notified bodies. Source: 20- section 4.
- **Not the ICP:** micro firms, anyone already on a full CRA stack, makers with a staffed PSIRT looking for a tool.

## The problem
Since 11 September 2026 a maker must send an early warning within 24 hours of becoming aware of an actively exploited vulnerability, a fuller notice at 72 hours, and a final report within 14 days of a fix being available. Tools now track those clocks. The hard middle is still the maker's: deciding fast whether the vulnerability is really exploited and really in the shipped build, fixing it, and proving the fix is closed. Filing is done by the maker's own named representatives; the platform has no API.

## Why now
- **CRA Art. 14 reporting applies from 11 September 2026; the rest of the Regulation applies from 11 December 2027.** Verified 2026-10-13 against the text of Regulation (EU) 2024/2847, Article 71 ("However, Article 14 shall apply from 11 September 2026"; "This Regulation shall apply from 11 December 2027"). Read via the SpringLex mirror of the Official Journal text: https://www.springlex.eu/en/packages/cra/cra-regulation/article-71/ . The EUR-Lex page (https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng) returned empty to our fetcher (JavaScript-rendered), so the primary was not read directly. Cite EUR-Lex in public copy; re-check in a browser before publishing.
- Reporting is live now, so makers are filing manually (18-, gap 1).
- Vendors are closing the slice month by month (ArmorCode 06-17, Finite State 09-10, Drata 09-29; 18- and the ratified dissent). The window is narrow.

## Offer ladder (order is binding)
| Rung | Offer | State |
|---|---|---|
| R0 | **CRA Readiness Review**: map products, components and reporting chain; mock 24-hour drill on a public known-exploited CVE. Free for design partners. **We never take your files.** | Opens once our team is in place. Does NOT run before the 2026-12-15 gate clears (decision 2.8) |
| R1 | On-call Triage | In design. "Designed to give every new vulnerability a confirmed call..." No SLA language, ever, until co-founder + entity + E&O exist |
| R2 | Fix and Prove | In design |
| R3 | Report Pack (drafts for the maker's representative to file) | In design |
| R4 | Software | Later, only after 10+ R1 customers (20-) |

Never offered: filing on the maker's behalf, legal advice, certification, generic scanning.

## Five proof points (every one sourced)
1. **Art. 14 reporting has applied since 11 Sept 2026; full application 11 Dec 2027.** Regulation (EU) 2024/2847, Art. 71 (see above).
2. **0 APIs: ENISA's Single Reporting Platform has no API; each report is entered by named representatives signed in with EU Login and MFA.** ENISA SRP FAQ (Q15): https://www.enisa.europa.eu/topics/product-security/single-reporting-platform-srp/frequently-asked-questions . In deck 19-.
3. **43 days median to fix a known-exploited vulnerability, up from 32 a year earlier.** Verizon DBIR 2026, as reported by Dark Reading (deck 19-; secondary source, re-check the DBIR before public use).
4. **CISA added 245 known-exploited vulnerabilities in 2025 across 99 vendors**, so a typical maker faces a handful of "is it in our build?" judgments a year, not a flood. CISA KEV JSON feed, counted in 22- section 2: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json . (Use it honestly: it argues for standby readiness, not volume.)
5. **Existing tools track the clocks and manage statements; the exploited-and-in-your-build judgment plus fix-with-proof is the open slice.** 18-cra-and-cicd-teardown.md (H16; category language only in public copy, no competitor names).

## Banned claims (public copy; from 19-, 14-, and the ratified decision)
- No fines figures (EUR 15M / 2.5%), no counts of affected manufacturers, no "8.4% of AI-found bugs patched".
- No "we file for you" / automatic filing / "submits to ENISA".
- No SLA, guaranteed response time, or on-call/R1 promise. Intent wording only ("designed to").
- Never ask for, or imply taking, a customer's SBOM or vulnerability data. State "We never take your files."
- No competitor names, no "certified / compliant / approved by".
- No customers, logos, testimonials, traction, team members or credentials. Nothing invented.
- No claim the reviews are running. They are not.

## Three open risks (stated plainly)
1. **Sizing and exit say LEANING NO.** Rule-anchored market ~$115-290M, about maritime-sized. The Commission itself prices recurring reporting at EUR 630 per maker per year, and CVD Portal sells the workflow at EUR 99/month. A founder-led service exits at 0.7-1.2x revenue: centre ~$1.5M EV against maritime's ~$2.2M. Only software changes that, and funded incumbents sit there. (22-)
2. **No team, and the reliance liability is unresolved.** The core deliverable is a judgment a maker relies on at 2am. A two-person team cannot staff a 24/7 rota, and if the call is wrong the maker may turn on the vendor. Counsel is deferred; E&O does not exist. (22-, decision Unresolved #4)
3. **Willingness to pay is zero-measured, and the gate may be a kill in disguise.** The kill bar is a signed full-time co-founder plus 2 of 5 priced LOIs by 2026-12-15; four of five Board seats expect default-park. This launch pack is desk work against that bar, not evidence for it. (decision section 1; 23- found the same weakness in every adjacent wedge)

## Proposed registry status
`incubating - desk only (CRA-or-nothing, gated 2026-12-15)`. Not edited here.
