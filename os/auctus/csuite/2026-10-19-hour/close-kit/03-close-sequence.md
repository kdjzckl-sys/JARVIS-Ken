# Close sequence: "yes" to paid on the same call (about 3 minutes, plus the time they take reading the agreement)

**Closed = signed or paid.** On the call, **one email goes out with two things in it**: the agreement as a PDF attachment (`Auctus Diagnostic Agreement.pdf`, made from `02a-agreement-on-call-DRAFT.txt`) and the **Stripe Payment Link** (one fixed link per price, made in the Stripe dashboard before Friday; cfo.md, step list). The buyer sees the terms before paying (Kenneth's ruling 10-19, from the Buyer review). The portal copy for both signatures follows within the hour. If they pay on the call, that's the close. If they sign but pay later, that's also a close; record it as signed and check for payment.

Nothing in this file sends anything. Kenneth sends every message.

## Before the first call (Fri, 7:45)

- Two Gmail drafts ready to duplicate, one per price, each with `Auctus Diagnostic Agreement.pdf` attached and the matching link in the body (the email below). Gmail on the laptop is the send path, because a text can't carry the attachment.
- The two links are also saved on the phone as text replacements: `dgf` for the founding $1,250 link, `dgs` for the standard $2,499 link. iPhone: Settings, General, Keyboard, Text Replacement. These are for the text nudge only, never on their own.
- Stripe app open on the phone with notifications on, so a payment shows up while you're still on the call.
- Founding count written on a sticky: **0 of 3 used**. Cross one off at each founding payment.
- The kickoff grid (below) is open next to Calendly.

## Which link

| Situation | Link |
|---|---|
| Founding slots left (fewer than 3 paid at $1,250) | `dgf`, $1,250 |
| All three founding slots paid | `dgs`, $2,499 |

Say the founding rate as fact, once: "My first three clients get it at half, $1,250 instead of $2,499." Don't use it as a closing pressure tactic, don't invent scarcity ("only one left today") and don't stack another discount on top. If three are already paid, it's gone: say so.

## The words (each step is about 30 seconds)

**0:00. Yes, then lock the kickoff.** They've said yes, or "let's do it".

> "Good. Two things and we're done: the kickoff, and payment. Kickoff is a 45-minute call. I've got Friday the 30th at 10am or Saturday the 31st at 11am. Which one?"

Wait for a slot. Put it in the calendar while they're talking.

**0:30. Send both together.**

> "I'm sending you the one-page agreement and the payment link together. What's the best email?"

Duplicate the matching Gmail draft, put in their address, first name and kickoff, and send it from kenneth@auctussystemsops.com. If they'd rather get a text too, send the text below as a nudge pointing at the email.

**1:00. Walk them through it.**

> "The agreement's attached: seven days, what you get each day, and the refund terms. The link under it is a Stripe checkout, card or bank, $1,250. Take a minute with the agreement first. I'll stay on."

Then **stop talking**. Don't fill the silence with a justification or a discount.

**1:00 to 2:30. They pay.** The Stripe app pings.

> "Got it, thank you. Stripe is emailing you a receipt now. Within the hour you'll get one more email from me: the workflow we picked, written down so you can correct it, and your portal link with the same agreement there for us both to sign. Kickoff is [day] at [time]. Bring the last 30 days of [workflow], exactly as it lives today. Don't clean it up."

**2:30. Hang up.** Then do the after-call steps.

## Email (send while on the call; this is the one that matters)

> **Subject:** Diagnostic agreement and payment link
>
> **Attachment:** Auctus Diagnostic Agreement.pdf
>
> [First name],
>
> The agreement is attached. It covers the seven days, what you get each day, and the refund terms.
>
> Once you've read it, this is the payment link: [link]. It's $[1,250 or 2,499], card or bank, through Stripe.
>
> Kickoff is [day] at [time]. Your portal link follows within the hour, with the same agreement there for us both to sign.
>
> Kenneth

## Text (optional nudge, only after the email has gone)

> Hi [first name], it's Kenneth from Auctus. Just sent the agreement and the payment link to your email. Kickoff is [day] at [time].

Both pass `bin/outbound/human_voice.py` (re-run 2026-10-19 on the agreement-plus-link versions, 1/1 each).

## When it doesn't go straight through

| They say | Do | Counts as |
|---|---|---|
| "I'll pay later / tonight." | "Sure. The link stays live. I'll hold [kickoff slot] until 5pm today. If it isn't through by then, I'll text you once." | Not closed. Verbal yes. |
| "My card's at the office / I need my partner." | "No problem. Can your partner join a 15-minute call, say tomorrow at 1 or Thursday at 3? I'll hold the kickoff slot until then." | Not closed. |
| "Send it to our AP / I need an invoice." | "What's the AP email?" Same day, create a Stripe invoice in the dashboard to that address for the same amount, due on receipt. Put the agreement in the portal that day. | Closed when the agreement is signed or the invoice is paid. |
| "Can I pay by check or wire?" | "Bank transfer is on the same link, and it's cheaper for both of us." If they insist on a check: "Fine. The kickoff is booked when it arrives." | Closed when signed. |
| "I want to read the agreement properly first." | "Of course. It's attached to that email, and the link's right under it whenever you're ready. I'll hold the kickoff until tomorrow at noon." | Closed when signed or paid. |
| Payment fails. | "It didn't go through on my end. Can you try bank instead? It's on the same page. If that fails too, I'll send an invoice." | Not closed until it goes through. |

**Never:** take card numbers over the phone, type their card into anything, or start kickoff before the fee is received (agreement 3.2).

## Kickoff grid (two a week at most, Fri and Sat only)

Default pairs. Check them against the real calendar Thursday night. Capacity is about one Diagnostic of delivery a week (MONDAY-BRIEF), so stagger and don't double-book a Friday.

| Kickoff | Readout (7-day Diagnostic: day 7 for a Sat kickoff, day 8 for a Fri) |
|---|---|
| Fri 10/30 10:00 | Fri 11/6 |
| Sat 10/31 11:00 | Fri 11/6 |
| Fri 11/6 2:00pm | Fri 11/13 |
| Sat 11/7 2:00pm | Fri 11/13 |

Offer the earliest open pair. When both slots in a week are taken, offer the next week, not a third slot.

## After the call (within the hour, in order)

1. **Portal** (`/admin`, portal.auctussystemsops.com): create the client, add `02-diagnostic-agreement-DRAFT.txt` with the review notes and header deleted, fill the bracketed fields, set it signable, sign first as Kenneth, then mint the magic link. Don't add a portal invoice if they already paid by link, because that would be a second bill for the same fee.
2. **Email 1** (`os/auctus/inbound/show-rate/2026-10-12-precall-page-and-first-24h.md`, "Hour 1"): the portal link, from your mailbox. **Add one line naming the workflow in their words from the call** ("The workflow we're measuring: [workflow]. If I've got that wrong, reply and tell me."). The on-call agreement (§1.1) relies on this email to fix the workflow and the kickoff in writing, so it can't be skipped.
3. **Log it:** `python os/auctus/inbound/inbound.py update --firm "<firm>" --held yes --qualified yes --won 1250` (or `2499`). Move the card to Won on `/pipeline` only when it's paid.
4. **Founding count:** cross one off.
5. **Hour 24:** if it's not signed, send the one nudge in the first-24h doc. Nothing else.

Report two numbers each day: verbal yeses, and closed (signed or paid).
