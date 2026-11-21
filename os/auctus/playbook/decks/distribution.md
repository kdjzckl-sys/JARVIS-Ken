---
slug: distribution
title: Where distributor margin leaks
subtitle: The quote nobody chased, the date nobody confirmed, the price that moved, the order nobody could see
audience: Owners, GMs and VPs of operations of wholesale and industrial distributors, NJ and NY first
precall: a 90-day quote export from your ERP (quote date, sent date, follow-up date, won or lost) and your price-override report for the same 90 days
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
@split
# The ERP keeps the quote. The question is who works the open ones.
left: What your system does
It records each quote with a date entered, a sent date and a status.
Your open quote report lists every quote still waiting, by age and dollar value.
right: Where it stops
The hour the RFQ arrived sits in an inbox, not in the ERP.
Whether anyone works the open quote list, and whether a lost-sale reason is required.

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
@points
# The promise is made before anyone confirms it
- Order entry promises a date before the warehouse or the vendor confirms.
- Vendor lead times in the item record are a guess nobody has updated.
- The vendor's acknowledgment lands with a later date and sits in an inbox.
- Your ERP can send backorder notices. The gap is which accounts have them on.

---
@steps
# Fix the date leak in this order
1. A buyer works a daily list of open POs with no acknowledgment or a later date.
2. No firm date on a special-order line until the vendor acknowledges it.
3. If the vendor's date is later than yours, alert a person and the customer that day.
4. Check top accounts have backorder and partial notices on, to the right contact.
5. Name one person who calls when a date moves on a job-critical line.

---
@split
# Software reads the acknowledgments. A person decides what to do.
left: What the software does
Reads vendor acknowledgments and compares each to the date you promised.
Flags the lines that will miss and drafts the backorder notice.
right: What a person decides
Whether to expedite, split-ship or source it somewhere else.
Nothing that commits a price or a date goes out unread.

---
@section
Leak 3
The price that moved
Distributors sell on matrices and contracts, not list. A price that was the customer's and was not applied, or a rebate you never claimed, comes straight out of gross margin.

---
@points
# Four places the price slips
- A renewed contract never loaded, or a ship-to is not linked to it.
- A quote retyped from a spreadsheet changes in the retype.
- A vendor increase never loaded, so cost-plus contracts bill off a stale cost.
- Rebate, special pricing and ship-and-debit claims you earned and never filed.

---
@steps
# Fix the price leak in this order
1. A weekly override and below-floor report, read by a named person.
2. Audit contracts ending in 60 days, and ended ones never renewed in the system.
3. When a vendor cost rises, load it and list open quotes and orders priced below it.
4. Each month, compare rebate and special-pricing claims filed with the sales that qualify.
5. Convert quotes in the ERP instead of retyping. Put expiry and freight on each.

---
@section
Leak 4
The order nobody could see
"Where is my order" is the call a service rep takes most. It costs selling time, and it plants doubt.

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
| Open POs with no vendor acknowledgment are listed every day. | Date | |
| A named person reads a weekly report of overrides and below-floor lines. | Price | |
| Contracts ending in 60 days are listed, and renewals are loaded on time. | Price | |
| You can list open quotes priced below a new vendor cost. | Price | |
| Top accounts can see order status without calling. | Visibility | |

0 is no. 1 is sometimes. 2 is written down and happens every time. The full 14-question scorecard is in the playbook.

---
@table
# What the price leak costs you, in gross margin dollars
| Input | Where it lives | Your number |
|---|---|---|
| Override and below-floor lines per month | Price-override report | ____ |
| Average margin dollars given up per line | Same report | ____ |
| Lines billed off an ended or unloaded contract | Contract audit | ____ |
| Average dollars missed per contract line | Contract audit | ____ |
| Qualifying rebate and special-pricing claims not filed, per month | Claims against sales | ____ |
| Monthly cost: lines x dollars, plus lines x dollars, plus claims | | ____ |

---
@statement
Invented example. 95 override lines at $30, 20 contract misses at $45 and $1,500 of unfiled claims a month.
That is $5,250 a month, or $63,000 a year, before you fix any of it.

---
@table
# What the quote leak costs you, in gross margin dollars
| Input | Where it lives | Your number |
|---|---|---|
| Quotes entered per month | Open quote report | ____ |
| Share sent more than one business day after the request | Entered and sent dates | ____ |
| Hit rate on quotes sent promptly | Quote-to-order history | ____ |
| Gross margin dollars per won order | Order history | ____ |
| Monthly upper bound, multiply the four | | ____ |

---
@statement
Invented example. 600 quotes, 140 sent a day late, 25 percent win rate, $400 margin: $14,000 a month at most.
Recover a third, pay 20 percent commission on margin and 5 percent for freight and handling, and $42,000 a year adds to contribution.

---
@steps
# Your first 30 days
1. Week 1, measure. Run the override report, list open POs with no acknowledgment, score the questions.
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
@steps
# The free 20-minute call, what you get
1. Send us a 90-day quote export and your price-override report, read-only, from your ERP.
2. We read both before the call and sort what we find into the four leaks.
3. You leave with your biggest leak and its cost in gross margin dollars, on your numbers.
4. You also get a straight answer on whether to fix it yourself or with help.
5. There is no price here. The fee is set by size and quoted on the call.
