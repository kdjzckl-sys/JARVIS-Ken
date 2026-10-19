# Close sequence: "yes" to paid in under 3 minutes

**Closed = signed or paid.** On the call, the thing that gets sent is a **Stripe Payment Link**: one fixed link per price, made in the Stripe dashboard before Friday (cfo.md, step list). The agreement follows within the hour through the portal. If they pay on the call, that's the close. If they sign but pay later, that's also a close; record it as signed and check for payment.

Nothing in this file sends anything. Kenneth sends every message.

## Before the first call (Fri, 7:45)

- The two links are saved on the phone as text replacements: `dgf` for the founding $1,250 link, `dgs` for the standard $2,499 link. iPhone: Settings, General, Keyboard, Text Replacement. Both are also pinned in a note on the laptop.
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

**0:30. Pick the channel.**

> "I'm sending you the payment link right now. Text or email, which is easier?"

- Text: "What's your cell?" Type `dgf` or `dgs`, then send the text below.
- Email: "What's the best email?" Send the email below from kenneth@auctussystemsops.com.

**1:00. Walk them onto the page.**

> "It's a Stripe checkout. Card or bank, $1,250. I'll stay on while you do it."

Then **stop talking**. Don't fill the silence with a justification or a discount.

**1:00 to 2:30. They pay.** The Stripe app pings.

> "Got it, thank you. Stripe is emailing you a receipt now. Within the hour you'll get a second email from me with your portal link. The agreement is in there to sign, plus the week laid out day by day. Kickoff is [day] at [time]. Bring the last 30 days of [workflow], exactly as it lives today. Don't clean it up."

**2:30. Hang up.** Then do the after-call steps.

## Text (send while on the call)

> Hi [first name], it's Kenneth from Auctus. Here's the link for the Diagnostic: [dgf or dgs]. Kickoff is [day] at [time].

## Email (send while on the call)

> **Subject:** Diagnostic payment link
>
> [First name],
>
> Here's the link for the Diagnostic: [link]. It's $[1,250 or 2,499], card or bank, through Stripe.
>
> Kickoff is [day] at [time]. The agreement and your portal link follow within the hour.
>
> Kenneth

Both pass `bin/outbound/human_voice.py` check_voice (run 2026-10-19, results in cfo.md).

## When it doesn't go straight through

| They say | Do | Counts as |
|---|---|---|
| "I'll pay later / tonight." | "Sure. The link stays live. I'll hold [kickoff slot] until 5pm today. If it isn't through by then, I'll text you once." | Not closed. Verbal yes. |
| "My card's at the office / I need my partner." | "No problem. Can your partner join a 15-minute call Friday or Saturday? I'll hold the kickoff slot until then." | Not closed. |
| "Send it to our AP / I need an invoice." | "What's the AP email?" Same day, create a Stripe invoice in the dashboard to that address for the same amount, due on receipt. Put the agreement in the portal that day. | Closed when the agreement is signed or the invoice is paid. |
| "Can I pay by check or wire?" | "Bank transfer is on the same link, and it's cheaper for both of us." If they insist on a check: "Fine. The kickoff is booked when it arrives." | Closed when signed. |
| "Can I see the agreement first?" | "Yes. I'll have it in your portal within the hour. The link's there whenever you're ready, and I'll hold the kickoff until tomorrow at noon." Load the agreement first, before anything else after the call. | Closed when signed or paid. |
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
2. **Email 1** (`os/auctus/inbound/show-rate/2026-10-12-precall-page-and-first-24h.md`, "Hour 1"): the portal link, from your mailbox.
3. **Log it:** `python os/auctus/inbound/inbound.py update --firm "<firm>" --held yes --qualified yes --won 1250` (or `2499`). Move the card to Won on `/pipeline` only when it's paid.
4. **Founding count:** cross one off.
5. **Hour 24:** if it's not signed, send the one nudge in the first-24h doc. Nothing else.

Report two numbers each day: verbal yeses, and closed (signed or paid).
