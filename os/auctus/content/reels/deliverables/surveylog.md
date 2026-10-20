# surveylog: the delivered-survey-to-invoice check

For land surveying firms. One page, mechanism only. Auctus hasn't run this one for a client yet, so there are no results on this page.

**The gap.** The crew marks the job done in the field app. Billing finds out at month-end from a stack of completed-job printouts, not when the job closes.

## 1. The trigger

Two events, kept separate:
- **Field complete.** The crew closes the job in the field app.
- **Delivered.** The signed and sealed survey goes to the title company, the attorney or the client.

Billing keys on delivery, unless your terms bill at field completion. You set which.

## 2. The match rule

One job number, one invoice. It bills the quoted price plus any add-on on the signed work order.

It flags three things:
- a delivered survey with no invoice by the cutoff you pick
- a job that's field-complete but still not delivered after the number of days you set. That flag goes to the office, not to billing.
- work done that isn't on the signed work order. A person decides whether it's billable.

## 3. What the agent does

It reads job status from the field app and delivery from the sent email or your delivery log. It drafts the invoice in your billing tool, not sent, with the job number, quote and add-ons, plus a reference to the delivery. Once a day you get one list: the drafts that are ready, and the flags, each with its reason.

## 4. What a person approves

- Sending every invoice.
- Any scope change and any work not on the work order.
- The licensed surveyor's sign-off, which always comes before delivery. The agent never marks a survey final.

## What it needs from you

The field app, wherever deliveries get recorded (an outbound email folder works), your quotes or work orders, and the tool you invoice from.

## What it won't do

Mark a survey final, send an invoice by itself, change a quote, or chase a payment.

Want it running on your own tools? Free 20-minute call, Fridays and Saturdays. The link is in the bio at @auctussystemsandops.

---

## DM version (paste this; under 900 characters)

Here's the surveylog one-pager, short version.

Trigger: two events, kept apart. Field complete (the crew closes it in the app) and delivered (the sealed survey goes to the title company, attorney or client). Billing keys on whichever one your terms say.

Match rule: one job number, one invoice, at the quote plus the add-ons on the signed work order. It flags a delivered survey with no invoice, a field-complete job still undelivered after your set days (that one goes to the office), and work that isn't on the order.

The agent: drafts the invoice (not sent) and gives you one list a day.

You approve: every send, any scope change, and the surveyor's sign-off, always before delivery.

Which field app is your crew on? If you want it set up on yours, I do free 20-minute calls Fri and Sat.
