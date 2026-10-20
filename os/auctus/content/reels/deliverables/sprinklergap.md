# sprinklergap: the winterization-to-invoice check

For irrigation and landscaping companies that run fall winterizations. One page, mechanism only. Auctus hasn't run this one for a client yet, so there are no results on this page.

**The gap.** The tech closes the work order once the system is blown out and winterized. Billing waits for the office's end-of-week run, and repairs the tech spotted on site sit in the notes.

## 1. The trigger

A winterization work order closed in your field app, with the tech's notes (zones, backflow, anything found).

## 2. The match rule

Each work order gets matched to the customer's seasonal agreement, which decides how it bills: per visit, or as a draw against a prepaid package. One visit gets one invoice or one prepaid draw, keyed on the work order number.

It flags three things:
- a closed visit with no invoice or draw by the cutoff you pick
- a prepaid customer who got invoiced again (a duplicate)
- a repair noted during the visit, like a broken head or a backflow issue. That becomes a quote for approval, never an invoice.

## 3. What the agent does

It drafts the invoices and prepaid draws, plus a repair quote drafted from the tech's notes, as drafts, not sent. Once a day you get one list: the drafts that are ready, the quotes, and the flags, each with its reason.

## 4. What a person approves

- Sending every invoice.
- Every repair quote, before any repair work happens.
- Any price that's different from the agreement.

## What it needs from you

The field app, your seasonal agreements (prepaid vs per visit), your price list, and the tool you invoice from.

## What it won't do

Send an invoice or a quote by itself, book repair work, change a price, or chase a payment.

Want it running on your own tools? Free 20-minute call, Fridays and Saturdays. The link is in the bio at @auctussystemsandops.

---

## DM version (paste this; under 900 characters)

Here's the sprinklergap one-pager, short version.

Trigger: a winterization work order closed in your field app, with the tech's notes.

Match rule: each work order gets matched to the customer's seasonal agreement, so it bills either per visit or as a draw on a prepaid package. One visit, one invoice or draw. It flags a closed visit with nothing billed by your cutoff, a prepaid customer invoiced twice, and repairs found on site, which become a quote and never an invoice.

The agent: drafts the invoices, draws and repair quotes (none sent) and gives you one list a day.

You approve: every send, every repair quote before any work, and any price off the agreement.

Which field app are your techs on? If you want it set up on yours, I do free 20-minute calls Fri and Sat.
