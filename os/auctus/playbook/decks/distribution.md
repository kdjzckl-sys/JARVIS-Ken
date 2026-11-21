---
slug: distribution
title: Where distributor margin leaks
subtitle: The quote nobody chased, the date nobody confirmed, the price that moved, the order nobody could see
audience: Owners, GMs and VPs of operations of wholesale and industrial distributors, NJ and NY first
source: os/auctus/playbook/editions/distribution.md
---

@statement
Margin leaves a distributor on quotes nobody chased, dates nobody confirmed and prices nobody checked.
Your ERP already holds the answers. The leaks sit between the system and the person who acts on it.

---

@table
# Your customers do not review you. They move the next order.

| Leak | In their words |
|---|---|
| The quote | "I sent the RFQ Monday. Your competitor had a price Tuesday morning." |
| The date | "You told us Thursday. The crew stood around Thursday." |
| The price | "The invoice does not match the quote." |
| The order | "Can you tell me if my order shipped?" |

Composites written to show the pattern, not real quotes.

---

@section
Leak 1
The quote that goes out and dies
Answered late is bad. Answered and never chased is quieter and usually bigger.

---

@quote
"I sent the RFQ Monday. Your competitor had a price Tuesday morning."
"We got a quote, then nobody called. We bought it somewhere else."
Composites written to show the pattern, not real reviews.

---

@split
# The ERP can quote. The question is who works the open quotes.
left: What your system does
Epicor says Prophet 21 applies contract pricing in quote and order entry (vendor brochure).
right: Where it stops
Whether anyone works the open quote report by age and dollar value.
Whether the lost-sale reason is required, and the manufacturer wait is a status.

---

@steps
# Fix the quote leak in this order
1. One RFQ queue with an age on each, not one inbox per rep.
2. Acknowledge with a name and a time: "Dana will send your price by 3 p.m. tomorrow."
3. Add a "waiting on manufacturer" status so the vendor delay gets chased.
4. Second touch on open quotes, a set day after sending and again before expiry.
5. A lost-sale reason on every quote that closes without an order, reviewed monthly.

---

@section
Leak 2
The date nobody confirmed
People forgive a slip they hear about early. They do not forgive finding out at the dock.

---

@quote
"You told us Thursday. The crew stood around Thursday."
"Half the order showed up. Nobody said it was split."
Composites written to show the pattern, not real reviews.

---

@points
# The promise is made before anyone confirms it
- Order entry promises a date before the warehouse or the vendor confirms.
- The vendor's acknowledgment arrives with a different date and sits in an inbox.
- A backorder updates the ERP. The customer is not told.
- Most ERPs record the slip. They rarely tell a person or the customer.

---

@steps
# Fix the date leak in this order
1. No firm date on a special-order line until the vendor acknowledges it.
2. If the vendor's date is later than your promise, alert a person that day.
3. Send the backorder or partial-shipment notice the day you learn of it.
4. Confirm orders with the date and window. Send will-call notices with a pickup time.
5. Name one person who calls when a date moves on a job-critical line.

---

@section
Leak 3
The price that moved
Distributors sell on matrices and contracts, not list. The leak is a price that should have been the customer's and was not.

---

@quote
"The invoice does not match the quote."
"We have a contract price on that item. Why is this higher?"
Composites written to show the pattern, not real reviews.

---

@points
# Four places the price slips
- A renewed contract never loaded, or a ship-to is not linked to it.
- A quote retyped from a spreadsheet changes in the retype.
- A vendor cost rises between quote and ship. Margin shrinks unseen until month end.
- Freight is not on the quote, so it first shows on the invoice.

---

@steps
# Fix the price leak in this order
1. A weekly override and below-floor report, read by a named person.
2. Audit contracts ending in 60 days, and ended ones never renewed in the system.
3. Convert quotes in the ERP instead of retyping them.
4. Put an expiry date, freight and surcharges on every quote.
5. When a vendor cost rises, list the open quotes and orders priced below it.

---

@section
Leak 4
The order nobody could see
"Where is my order" is the call a service rep takes most. It costs selling time, and it plants doubt.

---

@quote
"Can you tell me if my order shipped?"
"Who is my rep now? Dan left."
Composites written to show the pattern, not real reviews.

---

@split
# The system can show status. The failure is who gets told.
left: What your system does
Most ERPs and portals show status and send notices. EDI carries them for accounts that require it.
right: Where it stops
Notices are on for some accounts and not others.
The portal shows stale data, or nobody reads a failed EDI transmission.

---

@steps
# Fix the visibility leak in this order
1. Send order confirmation, shipping notice with tracking and delivery notice automatically.
2. Give top accounts a status link or portal. Check EDI acknowledgments go out.
3. Name an inside and an outside owner on every account, and a rule for when a rep leaves.
4. Script an answer to the five questions behind most status calls.

---

@note
# Two rules to check with counsel before you change anything
A merchant's signed quote that promises to stay open can be irrevocable for the time stated, never more than three months [UCC 2-205]. Texting customers from an automated system needs prior express consent, at $500 per violation [47 U.S.C. 227(b)]. Whether either applies to you is a question for counsel.

---

@table
# Score yourself, 0 to 2
| Question | Leak | Score (0-2) |
|---|---|---|
| Every RFQ gets a named person and a time, the same business day. | Quote | |
| Every quote over your dollar line gets a second touch before it expires. | Quote | |
| A person is alerted the day a vendor's date is later than your promise. | Date | |
| Backorders and partials reach the customer the day you learn of them. | Date | |
| A named person reads a weekly report of overrides and below-floor lines. | Price | |
| Contracts ending in 60 days are listed, and renewals are loaded on time. | Price | |
| You can list open quotes priced below a new vendor cost. | Price | |
| Top accounts can see order status without calling. | Visibility | |

0 is no. 1 is sometimes. 2 is written down and happens every time. The full 14-question scorecard is in the playbook.

---

@table
# What the quote leak costs you, in gross margin dollars
| Input | Your number |
|---|---|
| RFQs per month | ____ |
| Share answered after a competitor, or after one business day | ____ |
| Hit rate on promptly answered RFQs | ____ |
| Gross margin dollars per won order | ____ |
| Monthly upper bound, multiply the four | ____ |

The playbook has the same worksheet for the other leaks.

---

@statement
Invented example. 600 RFQs a month, 140 answered late, 25 percent win rate at $400 margin is $14,000 a month at most.
Recover a third and pay 8 percent commission, and $51,520 a year reaches the bottom line. Your records give the real inputs.

---

@steps
# Your first 30 days
1. Week 1, measure. Pull the four numbers and score the questions with your sales and service leads.
2. Week 2, fix the biggest leak. Do the first two fix steps and nothing else.
3. Week 3, fix the second leak. Do not start a third.
4. Week 4, rerun week 1. Keep what worked, drop what did not.

---

@points
# Four things that have to be true before you automate
- Quotes, price records and order status live in the ERP, not on sticky notes.
- Ended contracts are closed and renewed ones are loaded.
- A person approves anything that commits a price.
- You know today's number, so you can tell if the change worked.

---

@note
# How we handle your data
Before any access, an NDA. Read-only exports, never logins we keep, and we can mask customer names. Your data goes only to Anthropic's Claude, whose commercial terms say it "may not train models on Customer Content from Services" [Anthropic Commercial Terms]. On request, we delete it at the end.

---

@points
# The free 20-minute call, what you get
- Your top leak.
- A rough monthly cost in gross margin dollars, on your numbers.
- A straight answer on whether to fix it yourself or with help.
- There is no price here. The fee is set by size and quoted on the call.
