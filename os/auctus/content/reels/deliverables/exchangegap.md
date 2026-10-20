# exchangegap: the closing-to-fee-release check

For exchange coordinators at qualified intermediaries, and for title and escrow offices that run 1031 files. One page, mechanism only. Auctus hasn't run this one for a client yet, so there are no results on this page.

**The gap.** The replacement property funds at the title company, and the closing confirmation arrives that day. The fee on that exchange file gets posted when someone works through open files at the weekly review. In between, the file sits open with nothing left to do but the fee.

## 1. The trigger

The title or escrow company's closing confirmation for the replacement property. Use whichever lands first: the funding confirmation, the final settlement statement, or the outgoing wire from the exchange account.

## 2. The match rule

One exchange file, one fee. The fee is keyed on your exchange file number. If that's missing, it's keyed on replacement property address + closing date. The fee amount is read from that file's exchange agreement. Nobody types it in fresh.

It flags three things:
- a replacement closing confirmed, with the fee not posted by the cutoff you pick
- a posted fee that doesn't match the agreement
- a file with more than one replacement property where only some have closed. Fee timing then depends on the agreement, so it flags and posts nothing.

## 3. What the agent does

It watches the inbox or portal where closing confirmations arrive and ties each one to its exchange file. Then it drafts the fee entry or invoice for that file, at the agreement amount, with the settlement statement attached. Everything goes into one queue: the drafts that are ready, and the flags, each with its reason.

## 4. What a person approves

- Every fee release from an exchange account. Money in an exchange account moves only on a person's say-so.
- Any fee that differs from the agreement.
- Partial exchanges and anything involving boot. The agent flags those and doesn't interpret them.

## What it needs from you

Where closing confirmations arrive today, your file list (exchange software or a spreadsheet), and the fee terms in your exchange agreements.

## What it won't do

Move money, touch exchange funds, give tax advice, or change any identification or exchange deadline.

Want it running on your own tools? Free 20-minute call, Fridays and Saturdays. The link is in the bio at @auctussystemsandops.

---

## DM version (paste this; under 900 characters)

Here's the exchangegap one-pager, short version.

Trigger: the title company's closing confirmation on the replacement property. That's the funding confirmation, the final settlement statement or the outgoing wire, whichever lands first.

Match rule: one exchange file, one fee, keyed on your file number, at the amount in that file's exchange agreement. It flags a confirmed closing with no fee posted by your cutoff, a fee that doesn't match the agreement, and multi-property files where only some have closed.

The agent: ties each confirmation to its file and drafts the fee entry with the settlement statement attached. It never moves money.

You approve: every release from the exchange account, any fee off the agreement, and anything with boot.

What runs your file list today? If you want it set up on yours, I do free 20-minute calls Fri and Sat.
