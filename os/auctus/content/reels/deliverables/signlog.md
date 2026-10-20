# signlog: the signing-to-invoice check

For loan-signing notaries and signing services. One page, mechanism only. Auctus hasn't run this one for a client yet, so there are no results on this page.

**The gap.** A signing is done when the last page is signed and notarized. The invoice usually waits until someone goes back through the day's completed appointments at the desk. A signing that never makes that list never gets billed.

## 1. The trigger

An appointment marked complete, in a record you already keep. Use whichever of these shows up first: the appointment status in your scheduling tool or the signing company's portal, your journal entry, the scanback upload, or the return-shipment tracking number.

## 2. The match rule

Every completed appointment gets exactly one invoice line. The line is keyed on the signing company's order number. If there isn't one, it's keyed on signer last name + date + signing company. The fee comes from your fee schedule for that signing company and that signing type.

It flags three things:
- a completed appointment with no invoice by the cutoff you pick (for example, end of the same business day)
- an invoice amount that doesn't match the fee schedule
- two invoices on one order

## 3. What the agent does

It reads the completion records and drafts the invoice in your billing tool (QuickBooks, Wave, a spreadsheet). It's a draft, not sent. The draft carries the order number, date, signing type, the scheduled fee, and any add-on you logged (printing, travel, wait time). Once a day you get one list: the drafts that are ready, and the flags, each with its reason.

## 4. What a person approves

- Sending every invoice, one at a time or as a batch.
- Any fee that differs from the schedule.
- Every no-sign, partial signing or reschedule. The agent marks it and stops. Whether it's billable under that signing company's terms is your call.

## What it needs from you

Where completions get recorded today, the billing tool you invoice from, and your fee schedule for each signing company.

## What it won't do

Send an invoice by itself, change a fee, or chase a payment.

Want it running on your own tools? Free 20-minute call, Fridays and Saturdays. The link is in the bio at @auctussystemsandops.

---

## DM version (paste this; under 900 characters)

Here's the signlog one-pager, short version.

Trigger: a signing marked complete. That's the appointment status, journal entry, scanback upload or return tracking number, whichever you already record.

Match rule: every completed appointment gets exactly one invoice line, keyed on the signing company's order number, at the fee on your schedule. It flags no invoice by your cutoff, a fee that doesn't match, and two invoices on one order.

The agent: drafts the invoice in your billing tool (not sent) and gives you one list a day, with the drafts that are ready and each flag with its reason.

You approve: every send, any fee off the schedule, and every no-sign or partial. The agent marks those and stops.

Which tool do you invoice from today? If you want it set up on yours, I do free 20-minute calls Fri and Sat.
