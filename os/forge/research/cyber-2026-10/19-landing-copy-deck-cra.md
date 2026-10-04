---
owner: forge (ANVIL)
date: 2026-10-04
type: landing page copy deck v3 (CRA pivot). VERBATIM. The builder may not add, reword or "improve" any visible string.
inputs: reports/WARRANT AI native cyber pivot.md, 18-cra-and-cicd-teardown.md, ledger H16
verified by ANVIL this session: Art. 14 deadlines + 11 Sept 2026 start (Finnish NCSC); ENISA SRP has no API, EU Login + MFA, 1 primary + up to 20 secondary representatives (ENISA SRP FAQ 9, 15)
status: concept. The Board has not picked the pivot. Maritime v2 is kept at warrant-site/index.v2-maritime.html.
---

# WARRANT landing page: copy deck v3 (EU CRA vulnerability handling)

## Kept out on purpose (do not add)
- **Fine amounts** (€15M / 2.5%). The regulation text hasn't been re-read.
- **Counts of affected manufacturers.** Unknown.
- **The 8.4% "AI-found bugs patched" stat.** Unverified.
- **"Automatic filing", or any claim that we submit to ENISA.** The platform has no API, and filing is done by your named representatives.
- **Competitor names.** Categories only.
- **"Certified", "compliant" or "approved by"** anything.

---

## NAV
WARRANT · The clock · How it works · What we offer · Console · [button] Request a readiness review

(The "Console" link stays pointed at console.html for now.)

## HERO
Eyebrow: Vulnerability handling for the EU Cyber Resilience Act

H1 (three lines):
24 hours to warn.
14 days to prove it's fixed.
We do the work in between.

Sub:
Since 11 September 2026, makers of products with software that sell into the EU must report actively exploited vulnerabilities on a legal clock. WARRANT is being built to tell you fast whether a vulnerability is exploited and in your build, ship the fix, and hand your team a final report with proof the fix is closed.

Buttons: [primary] Request a readiness review · [secondary] See how it works

Status line: Concept stage. No customers yet. Recruiting design partners among device and software makers selling into the EU.

Hero visual (design element, not copy): a three-stop timeline reading "24h", "72h", "14 days".

## THE CLOCK
H2: The reporting clock is already running.

Three timeline stops (label / text):
1. **24 hours** / Early warning, from when you become aware of an actively exploited vulnerability or severe incident.
2. **72 hours** / Full notification.
3. **14 days** / Final report for a vulnerability, counted from when a fix or mitigation is available.

Source line: EU Cyber Resilience Act, Article 14. Reporting obligations apply from 11 September 2026. Full application follows on 11 December 2027.

Two cards (big figure / label / text / source):
1. **0 APIs** / Filing is done by people / ENISA's Single Reporting Platform has no API. Each report is entered by your named representatives, signed in with EU Login and multi-factor authentication. / ENISA, Single Reporting Platform FAQ
2. **43 days** / The fix is the slow part / Median time to fix a known-exploited vulnerability, up from 32 days a year earlier. / Verizon DBIR 2026, as reported by Dark Reading

## THE GAP
H2: Tools track the clock. Someone still has to beat it.

Body:
Product security platforms now track the CRA deadlines and manage your vulnerability statements. Compliance platforms map the requirements. What they leave to your team is the hard middle: deciding whether a vulnerability is really exploited and really in your build, fixing it, and proving the fix is closed before the final report is due.

Table:
| Category | What it does today | What WARRANT adds |
|---|---|---|
| Compliance platforms | Map CRA requirements to controls | The work behind each report, not just the checklist |
| Product security platforms | Track the 24h / 72h / 14-day clocks and manage VEX | A fast call: exploited, and in your build or not |
| Reporting portals | Give you the forms and the workflow | A fix with proof it's closed, ready for your filer |

Line under table: We're built to work alongside these tools, not replace them.

## HOW IT WORKS
H2: Four steps, inside the clock
Lead: Designed for teams without a full-time product security response team.

1. **Triage.** AI checks each new vulnerability against exploitation evidence and your actual components, and drafts the call for a person to confirm.
2. **Warn.** Within the first day, your representative gets a drafted early warning to review and file.
3. **Fix.** The fix is built and tested against your product, with a regression check.
4. **Prove.** The final report pack carries the fix, the tests and the evidence it's closed, ready for your representative to file.

Callout: You stay in control. Your named representatives review and file every report. WARRANT never files on your behalf.

## WHAT WE OFFER
H2: What we offer, in order

1. **CRA Readiness Review.** Badge: Open to design partners. We map your products, your components and your reporting chain, and run a mock 24-hour drill with your team.
2. **On-call Triage.** Badge: In design. Every new vulnerability gets a confirmed call, exploited and in your build or not, inside the first day.
3. **Fix and Prove.** Badge: In design. Fixes built, tested and evidenced, so the final report has proof behind it.
4. **Report Pack.** Badge: In design. Early warning, notification and final report drafts, ready for your representative to review and file.

## WHO IT'S FOR
H2: Built for makers without a product security team
Body: Device and industrial equipment makers, and software makers shipping heavy open-source dependencies, that sell into the EU and need to meet a 24-hour clock without a dedicated team.

## DESIGN PARTNERS (form)
H2: Request a readiness review
Body: We're working with a small number of device and software makers. We'll map your reporting chain and run a mock 24-hour drill with you, at no cost during the design-partner phase.
Most useful to us: Someone who owns product security, or who would be on the hook when the 24-hour clock starts.

Fields:
- Name
- Role and company
- What you make: Connected devices · Industrial equipment · Software · Other
- The last time a vulnerability report landed on your desk, what happened next?

Button: Request a readiness review
Post-submit text (form stays inert, sends nothing): Thanks. This concept page doesn't send yet. Nothing you typed has left your browser.

## FOOTER
WARRANT · Concept stage · © 2026
WARRANT is a concept. It holds no certification and makes no claim of regulatory acceptance. Your representatives file every report. References to the Cyber Resilience Act are for orientation, not legal advice.

## v3.1 changes (2026-10-04), VERBATIM. These replace the matching v3 strings
Sources: the ratified decision (no reviews before the co-founder gate; hard stop on customer data or an SLA), plus 21-readiness-review-kit.md and 22-cra-sizing-exit.md.
- **Status line:** "Concept stage. No customers yet. Design-partner reviews open once our team is in place."
- **Offer 1:** "We map your products, your components and your reporting chain, and run a mock 24-hour drill on a public, known-exploited vulnerability. We never take your files."
- **Offer 2:** "Designed to give every new vulnerability a confirmed call, exploited and in your build or not, inside the first day." (This was an SLA-like promise. It's now design intent.)
- **Form body, appended sentence:** "We never take your files or vulnerability data."
- **Form body, first sentence:** "We'll start with a small number of device and software makers." (It said "We're working with", which contradicted the gate.)
