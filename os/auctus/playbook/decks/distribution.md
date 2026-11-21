---
slug: distribution
title: Where distributor margin leaks
subtitle: The quote nobody chased, the date nobody confirmed, the price that moved, the order nobody could see
audience: Owners, GMs and VPs of operations of wholesale and industrial distributors, NJ and NY first
precall: a 90-day quote export with customer names and SKUs masked (NDA if you want one, we delete it after the call), or just three numbers: quotes a month, share sent late, win rate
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
| The date | "You told us Thursday. The line was down Thursday." |
| The price | "Pricing and profitability is a daily fight." Baird-MDM survey, 2Q26 |
| The order | "Can you tell me if my order shipped?" |

The price line is from the Baird-MDM 2Q26 survey of distributors. The others are composites, not real quotes.

---
@section
Leak 1
The quote that goes out and dies
Answered late is bad. Answered and never chased is quieter and usually bigger.

---
@split
# The ERP keeps the quote. The question is who works the open ones.
left: What your system does
Prophet 21, Eclipse and NetSuite each keep a quote with a date entered and a status.
Your open quote report lists every quote still waiting, by age and dollar value.
right: Where it stops
The hour the RFQ arrived sits in an inbox, not in the ERP.
Whether anyone works the open quote list, and whether a lost-sale reason is required.

---
@steps
# Fix the quote leak in this order
1. One RFQ queue with an age on each, not one inbox per rep.
2. Stock items get a same-day price. Special orders get a named time once the manufacturer quotes.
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
The price that moved, or never passed through
Distributors sell on matrices and contracts, not list. A price not applied, a cost not passed on or a rebate never claimed comes straight out of gross margin.

---
@points
# Four places the price slips
- A renewed contract never loaded, or a ship-to is not linked to it.
- A quote retyped from a spreadsheet changes in the retype. Freight goes unbilled.
- A vendor increase never loaded, so cost-plus contracts bill off a stale cost.
- SPA cost-down claims and vendor growth rebates you earned and never filed.

---
@steps
# Fix the price leak in this order
1. A weekly override report, with a reason and approver on each, read by a named person.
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
A merchant's signed quote that promises to stay open can be irrevocable for the time stated, never more than three months [UCC 2-205]. If you text customers from an automated system, you need prior express consent, at $500 per violation [47 U.S.C. 227(b)]. Whether either applies to you is a question for counsel.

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
| Override lines with no reason or approver, per month | Override fields on order lines | ____ |
| Average margin dollars given up per line | Same lines | ____ |
| Lines billed off an ended or unloaded contract | Contract audit | ____ |
| Average dollars missed per contract line | Contract audit | ____ |
| Qualifying SPA and rebate claims not filed, per month | Claims against sales | ____ |
| Monthly cost: lines x dollars, plus lines x dollars, plus claims | | ____ |

---
@statement
Invented: a $50M house at 22 percent margin. 900 unapproved overrides at $30, 60 contract misses at $45, $1,500 unfiled claims a month.
That is $31,200 a month, $374,400 a year, 3.4 percent of the $11M gross margin, before any fix.

---
@table
# What the quote leak costs you, in gross margin dollars
| Input | Where it lives | Your number |
|---|---|---|
| Quotes entered per month | Open quote report | ____ |
| Share sent more than one business day after the request | Inbox time stamps, 20 RFQs | ____ |
| Hit rate on quotes sent promptly | Quote-to-order history | ____ |
| Gross margin dollars per won order | Order history | ____ |
| Monthly upper bound, multiply the four | | ____ |

---
@statement
Invented: 3,000 quotes, 700 sent a day late, 20 percent win rate, $400 margin. At most $56,000 a month.
Recover a third, pay 20 percent commission on margin, and $179,200 a year adds before freight and handling.

---
@table
# What the date and status leaks cost you
| Input | Where it lives | Your number |
|---|---|---|
| Status and date-slip contacts per month | Phone log, shared inbox | ____ |
| Average minutes per contact | A week of sampling | ____ |
| Loaded hourly cost of the person who takes it | Payroll | ____ |
| Expedite freight per month on slipped dates | Freight invoices | ____ |
| Monthly cost: contacts x minutes / 60 x hourly cost, plus freight | | ____ |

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
1. Kenneth Lionel, founder of Auctus Systems & Ops, Hoboken NJ. We build the systems in this deck.
2. Before the call, send only the masked quote export, or bring three numbers.
3. Your override report stays yours. Screen-share it on the call or skip it.
4. You leave with your biggest leak, costed on your numbers, and a straight answer on help.
5. No price here. The fee is quoted on the call and credited to the build.
