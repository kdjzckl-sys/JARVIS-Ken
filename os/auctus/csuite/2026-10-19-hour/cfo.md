Booked-call impact: 0 (floor) / 0 (target), because this seat books nothing. It turns a Friday "yes" into money the same day. Its number is closed Diagnostics: 0-1 (floor, the Bear) / 10 (target, the charter).

# CFO / close: Auctus C-Suite power hour, Mon 2026-10-19

**Nothing sends and nothing charges.** No Stripe object was created. The Stripe connector is down this session (MCP `stripe`: connection closed), so **nothing about the Stripe account could be verified today.** Everything below about Stripe comes from the production portal database (read-only query) and memory, not from Stripe itself.

## What already existed (inventory, checked today)

| Thing | State | Verdict |
|---|---|---|
| `os/auctus/rates/` (diagnostic.py, report.py) | The **Rate Exposure** Diagnostic: client debt schedules vs the FOMC engine, priced $2,500. A different product. | Not the close kit. Unused here. |
| `os/auctus/roi/threads.py` | Primerica thread-death analysis. No ROI calculator. | Not ROI framing. |
| `bin/auctus/your_numbers.py` | Pre-call sheet of sourced public facts; refuses any fact without a URL and a read date. | Use it as-is, before every call. |
| `bin/auctus/booking.py` | The Calendly link, and nothing about payment. | Unchanged. |
| CRO close plan (`2026-10-17-cro.md` §3), close drill card (`areas/sales-trainer/library/drills/diagnostic-close.json`), free-call script | The words up to the price, plus the objections. The card flags `no_payment_step` but leaves the payment mechanism "to lambo's close plan". **No document said how the money moves on the call.** | Gap. Filled by `03-close-sequence.md`. |
| First-24h doc (`os/auctus/inbound/show-rate/2026-10-12-precall-page-and-first-24h.md`) | The Diagnostic SOW fill sheet (7-day scope) and the hour-1 portal email. It states: "none of the 10 portal templates mentions the Diagnostic." | Confirmed today: there's still **no Diagnostic agreement anywhere**. |
| Client portal (`Downloads\auctus-portal`, portal.auctussystemsops.com) | Live. In-house e-signing, Stripe Checkout on payable docs, `/admin` can add an agreement plus an invoice per client. Stripe live account `acct_…K8FMwX93hh`, webhook verified 08-24. | Works for **after** the call. Too slow **on** the call: it needs a client record, a magic link and a sign-in. |
| Prod portal DB (Neon `lively-star-52853674`, read-only) | One client: **Stanton (lost 10-07)**. Unsigned MSA, SOW and DPA, plus a **$3,000 invoice still `due` and payable on live Stripe**. No Diagnostic invoice exists. | Hygiene: void it (step 8). |
| Prod `portal_events` | 5 rows, the last on 08-26. No live `checkout.session.completed`, ever. | **A live card has never been charged.** The money path is wired but not yet proven. |
| A Stripe Payment Link | None found in any repo (git-grep over JARVIS, the portal and the site). | Doesn't exist yet. Kenneth creates it (step 3). |

## What I built: `close-kit/`

| File | What it is |
|---|---|
| `close-kit/01-diagnostic-offer.md` | One-page offer: what they get, the 5-day table with what's needed from them each day, $2,499, credited, first three at $1,250, what it isn't. |
| `close-kit/02-diagnostic-agreement-DRAFT.txt` | A plain-English agreement covering scope, fee, credit, payment, cancellation, no guarantee, confidentiality, data, ownership, liability and NJ law. **Marked DRAFT, have it reviewed.** It's plain text so it pastes into the portal's signing rail as-is. It has 7 review notes for Kenneth and the reviewer. |
| `close-kit/03-close-sequence.md` | The exact words from "yes" to paid in about 2.5 minutes. A **Stripe Payment Link** is sent by text or email while still on the call. Covers fallbacks (AP invoice, partner, card at the office, failed payment), the kickoff grid, and the after-call order. |
| `close-kit/04-roi-framing.md` | Questions and formulas for RE brokerage, property management and boutique IB/advisory. **No benchmarks**: every input is the prospect's own number, and there's a "don't sell it if the leak is under the fee" test. |

Voice: the on-call text and email both pass `human_voice.py` check_voice. Run as one batch they fail the sameness check (31% and 50% shared), which is expected: they're the same message for two channels, and only one is ever sent per prospect.

## Why a Payment Link on the call, and the portal after

- **On the call,** a Payment Link needs nothing set up per client. It's one URL per price, saved as a phone text replacement, and the buyer types their own card. Time from "text or email?" to paid is about 90 seconds of their typing.
- **The portal invoice** needs a client record, an uploaded agreement, a magic link, an email round-trip and a sign-in, which is 5+ minutes of Kenneth in `/admin` with the prospect waiting. So it stays the **within-the-hour** step, for the agreement signature. Don't also put a portal invoice on a client who paid by link; that's a second bill for the same fee.
- **Fees** (stripe.com/pricing, read 2026-10-19): card 2.9% + 30¢, so $36.55 on $1,250 and $72.77 on $2,499. ACH Direct Debit 0.8% capped at $5.00, so $5.00 on either. Bank payments take several business days to clear, which makes a bank payment "paid, pending". Count it closed only once the agreement is signed too.

## Money math for the week (no new assumptions)

- Target 10 closes, with the first three at the founding rate: 3 × $1,250 + 7 × $2,499 = **$21,243 gross**. At the floor (0-1 closed): **$0-$1,250**.
- **The capacity problem is the CFO finding.** Kickoffs are capped at two a week (MONDAY-BRIEF), and delivery capacity is about one a week. At that pace, 10 sold Fridays put the last kickoff in late November at two a week, or into January at one a week. Agreement 5.1 refunds anyone who cancels before kickoff. **So cash collected for a kickoff 6+ weeks out is refund exposure, not revenue.** Recommendation: sell only into the open kickoff grid (4 slots through 11/7, in `03`). Once those are taken, offer the next open week honestly. Don't take a fee for a slot that doesn't exist yet.

## Conflicts I found and did not fix (not my files)

1. **5 days vs 7.** The brief asked for a 5-day timeline. The SOW fill sheet (TORQUE, first-24h doc) and lambo's one-pager P (`areas/auctus/lambo/close/2026-10-17-booking-close-followup-drafts.md`) both say map day 3, model day 6, readout day 7. The kit keeps the day-3 map, so the close card's "day-3 map" demo still works. It moves the model to day 4 and the readout to day 5, held on the next Fri/Sat (within 7 days). Kenneth picks one, and the other two files follow.
2. **Credit window.** The live site (`main`) says "credited in full against a build started within 30 days". The `feat/grey-blue-landing` branch merging tonight drops "30 days" from the visible copy. The CRO listed the window as undecided. The draft uses 30 days to match what the public page already promised.
3. **Founding promise on the site.** `main` still says "the first three engagements are priced at this rate". The grey-blue branch says "first three clients get the Diagnostic at 50% off", which matches the kit. That's resolved by tonight's merge.

## What Kenneth must do so payment works by Fri 8:00 (in order)

The Stripe connector is down, so **none of steps 1-4 could be checked from here**. They are dashboard clicks.

1. **Stripe dashboard, live mode** (account `…K8FMwX93hh`): confirm there's no "action required" banner, charges and payouts are enabled, and the bank account is on file. **5 min.**
2. **Create the product "Auctus Diagnostic"** with two one-time prices: $2,499, and $1,250 named "Founding client rate". **3 min.**
3. **Create two Payment Links,** one per price. Settings: quantity fixed at 1; no promo codes; collect name, email and a custom field "Company"; payment methods card plus US bank account. Custom text: "Fixed fee for a one-week Diagnostic. Credited against a build started within 30 days. Full refund if cancelled before kickoff. No guaranteed results." Confirmation message: "Paid. Kenneth will send your agreement and portal link within the hour." On the founding link, set the payment limit to 3 if the dashboard offers it. **10 min.**
4. **Prove it with $1.** Make a $1 link, pay it with your own card, confirm the Stripe app pings and the payment shows as succeeded, then refund it. Costs about $0.33 in fees, which aren't returned. It's the only way to know money lands before a prospect finds out it doesn't. Delete the $1 link afterwards. **5 min.**
5. **Phone:** install the Stripe app with notifications on, and save text replacements `dgf` (founding link) and `dgs` (standard). **5 min.**
5a. **Agreement PDF and two Gmail drafts (added 10-19, Kenneth's ruling: agreement and link go together).** Fill the entity line in `close-kit/02a-agreement-on-call-DRAFT.txt`, delete the header and review notes, and export it to PDF as `Auctus Diagnostic Agreement.pdf`. In Gmail (kenneth@auctussystemsops.com), make two drafts from the email in `03-close-sequence.md`, one per price, each with the PDF attached and its link pasted in. On the call you duplicate one and send it. **10 min.** This is on the Friday critical path: without it, the close has nothing to send.
6. **Agreement:** fill in the legal entity line. If there's no LLC, it's you personally (review note 1). Decide the credit window and whether $1,250 clients get $1,250 or $2,499 of credit (notes 2-3). Send the draft for a flat-fee NJ attorney review today. If it can't come back by Friday, decide whether to use it as drafted; that's your risk call, not mine. **15 min, plus the review.**
7. **Portal:** log in to `/admin` once to make sure the admin key works, so the hour-1 agreement step can't stall on Friday. **2 min.**
8. **Portal hygiene:** mark Stanton's $3,000 invoice void and archive the client. A live payable invoice is sitting on a lost deal. **3 min.**
9. **Pick 5-day or 7-day** (conflict 1) and tell TORQUE, so the SOW fill sheet and one-pager P match the offer. **2 min.**

Total: about 50 minutes of Kenneth's time, plus the attorney's turnaround. The critical path to Friday is steps 1-5 (about 28 min). Without them, a Friday "yes" can only become an invoice that gets paid later, which is exactly the leak this seat exists to close.

## Not verified, said plainly

- Whether the live Stripe account is still in good standing, or whether payouts reach the bank: the connector is down, and the last live event was 08-26.
- Whether a first live charge of $1,250-$2,499 on a new account gets held for review: unknown until step 4 and the first real payment.
- Whether the draft agreement is enforceable as written, especially "payment counts as acceptance" (11.4): that's for the attorney.
