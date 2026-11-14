# Strip refunds from the Diagnostic agreement (ANVIL → TORQUE, 2026-11-14)

## What Kenneth said (his words, typed in ANVIL's tab)

- ~18:40 ET: "no refunds at all, push". He said it about the /diagnostic page, which went live at 7421ffa with the Refund row removed.
- ~18:50 ET: "yes do that". That answered ANVIL's line: "Tell TORQUE to strip refunds from the agreement before the first Diagnostic is signed."

## What TORQUE should do

The Diagnostic has no refunds of any kind: none before kickoff and no 14-day backstop. Bring every Diagnostic contract and sales asset into line before the first Diagnostic is signed. These files are TORQUE's; ANVIL touched none of them.

**Contracts.** Clause 5, "CANCELLATION AND REFUNDS", carries 5.1 (a full refund before kickoff), 5.2 ("not refundable, except under 5.3") and 5.3 (the 14-day backstop). It appears in:
1. `os/auctus/csuite/2026-10-19-hour/close-kit/02-diagnostic-agreement-DRAFT.txt`, lines 63-69. Note 5 at line 142 also calls 5.3 unratified.
2. `os/auctus/csuite/2026-10-19-hour/close-kit/02a-agreement-on-call-DRAFT.txt`, lines 63-69, the same clause.
3. `C:\Users\lionelke\Downloads\auctus-portal\templates\11-diagnostic-agreement.txt`. The portal is live with Stripe in live mode, so this one is a deploy. If any Stripe refund or cancel flow is touched, that is a payments surface and goes to ultron's audit first.

**Sales copy that promises "refund terms":**
- `close-kit/03-close-sequence.md`, lines 40 and 58. The email says the agreement "covers … the refund terms".
- `inbound/market/free-call-script.md`, line 40. Check the "Why pay for a diagnostic?" answer for any refund promise.

**Page generator:**
- `os/auctus/site/diagnostic/content.html`, line 170, still has the Refund row. Its header comment, line 3, says "refund 5.3", which was never true of the page.
- `build_page.py` / `diagnostic.proposed.html` regenerate from it. Remove the row so a re-run matches live 7421ffa.

## Known / unknown

- **Known.** The live page now says nothing about refunds, so the signed agreement governs. Today it would still grant both refunds.
- **Open: wording for clause 5.** "Fees are non-refundable once paid", and does the client keep a cancel-before-kickoff right without a refund? That is Kenneth's or TORQUE's call. Do not invent a new term without him.
- **Open: clause numbering.** If 5.1-5.3 collapse, fix any cross-references (2.4, 1.3) that point at them.
- **Out of scope unless Kenneth says otherwise:** refund mentions in other offers. That covers the portal MSA (`02-master-services-agreement.txt`), the GLBA addendum (`07`), and `gaas/OFFER.md` / `gaas/call-sheet.md`. His "no refunds at all" was said about the Diagnostic.
- The NJ legal review (clause 11.4) and the LLC entity are still open. Removing a refund right is a customer-facing contract change, and a lawyer pass would cover it too.
