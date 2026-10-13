# WARRANT: one page

**24 hours to warn. 14 days to prove it's fixed. We do the work in between.**

Concept stage. No customers yet. Design-partner reviews open once our team is in place.

## The problem
Since 11 September 2026, makers of products with software that sell into the EU must report actively exploited vulnerabilities under Article 14 of the Cyber Resilience Act: an early warning within 24 hours of becoming aware, a notification at 72 hours, and a final report within 14 days of a fix or mitigation being available. The rest of the Regulation applies from 11 December 2027. (Regulation (EU) 2024/2847, Art. 14 and 71.)

Tools now track the clocks and manage vulnerability statements. The hard middle is still the maker's: deciding fast whether a vulnerability is really exploited and really in the shipped build, fixing it, and proving the fix is closed. ENISA's reporting platform has no API; named representatives enter every report, signed in with EU Login and multi-factor authentication (ENISA SRP FAQ). The median time to fix a known-exploited vulnerability is 43 days, up from 32 a year earlier (Verizon DBIR 2026, as reported by Dark Reading).

## What WARRANT is being built to do
1. **Triage.** AI checks each new vulnerability against exploitation evidence and your components, and drafts the call for a person to confirm.
2. **Warn.** Your representative gets a drafted early warning to review and file.
3. **Fix.** The fix is built and tested against your product, with a regression check.
4. **Prove.** A final-report pack carries the fix, the tests and the evidence it is closed.

You stay in control. Your named representatives review and file every report. WARRANT never files on your behalf.

## Offer, in order
| | Offer | State |
|---|---|---|
| 1 | CRA Readiness Review: map your products, components and reporting chain; mock 24-hour drill on a public, known-exploited vulnerability. We never take your files. | Free for design partners. Opens once our team is in place |
| 2 | On-call Triage | In design |
| 3 | Fix and Prove | In design |
| 4 | Report Pack | In design |

## Who it is for
Device and industrial equipment makers, and software makers with heavy open-source dependencies, that sell into the EU and need to meet a 24-hour clock without a dedicated product security team.

## Design partners
Most useful to us: someone who owns product security, or who would be on the hook when the 24-hour clock starts. Contact: [CONTACT TBD]

*WARRANT is a concept. It holds no certification and makes no claim of regulatory acceptance. Your representatives file every report. References to the Cyber Resilience Act are for orientation, not legal advice.*

---

## Appendix: co-founder conversation only (delete before sending to a design partner)
Use in the second, named conversation after discovery (decision 2026-10-04 section 2.5). Do not hand this out in talk 1.

- **The bet:** CRA vulnerability handling for EU-selling makers, and only that. If the co-founder's domain does not match (PSIRT, AppSec, vulnerability management, or EU GRC), WARRANT parks. It does not pivot again.
- **The seat:** a full-time co-founder with 5+ years in product security incident response, AppSec or vulnerability management. The first job is the exploited-and-in-our-build judgment and the fix-with-proof method.
- **The gate, stated plainly:** by 2026-12-15 WARRANT needs your signed full-time commitment and signed price-and-start-date LOIs from at least 2 of 5 EU-selling manufacturer product-security leads. Without both, it is killed.
- **Open questions we will not hide:** sizing reads as watch, not yet a venture; a services exit is small; the reliance liability on a 2am call is unresolved and needs counsel and E&O; nobody has said they would pay.
- **Hard stops:** no on-call/SLA commitment and no receipt of any customer's SBOM or vulnerability data before co-founder, legal entity and E&O all exist.
