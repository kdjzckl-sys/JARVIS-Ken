# liftcall: the closed-service-call-to-invoice check

For elevator service companies that bill property managers. One page, mechanism only. Auctus hasn't run this one for a client yet, so this page claims no results.

**The gap.** The tech closes the ticket when the car is back in service. Whether that call is covered by the maintenance contract or billable gets sorted at month-end, and a billable call that nobody sorts never gets billed.

## 1. The trigger

A service ticket is closed in your dispatch or field-service system, with the unit back in service.

## 2. The match rule

Each ticket gets matched to its building's contract, which decides covered or billable. The agent reads the contract record, things like contract hours and the call types the contract excludes, and *suggests* covered or billable. It doesn't decide. One billable ticket gets one invoice line, keyed on the ticket number.

It flags four things:
- a billable ticket with no invoice by the cutoff you pick
- a covered ticket that has an invoice anyway (an overbill)
- a ticket closed without a unit-back-in-service note
- any ticket the contract terms leave open between covered and billable

## 3. What the agent does

It drafts invoice lines for billable tickets with the ticket number, building, time on site, labor and parts from the ticket. The lines are grouped per property manager, as drafts, not sent. Once a day you get one list: the drafts that are ready, and the flags, each with its reason.

## 4. What a person approves

- Covered vs billable on every ticket the agent flags.
- Sending every invoice.
- Any dispute a property manager raises.

## What it needs from you

The dispatch or field-service system, your contract records for each building, your labor and parts rates, and the tool you invoice from.

## What it won't do

Decide coverage, send an invoice by itself, change a rate, or contact a property manager.

Want it running on your own tools? Free 20-minute call, Fridays and Saturdays. The link is in the bio at @auctussystemsandops.

---

## DM version (paste this; under 900 characters)

Here's the liftcall one-pager, short version.

Trigger: a service ticket closed with the unit back in service.

Match rule: each ticket gets matched to the building's contract, and the agent suggests covered or billable from the contract terms. One billable ticket, one invoice line, keyed on the ticket number. It flags billable tickets with no invoice by your cutoff, covered tickets that got invoiced anyway, and anything the contract terms leave open.

The agent: drafts the billable lines from the ticket, grouped per property manager and not sent. You get one list a day.

You approve: covered vs billable on every flag, and every send. Nothing goes out on its own.

Which dispatch system are your techs on? If you want it set up on yours, I do free 20-minute calls Fri and Sat.
