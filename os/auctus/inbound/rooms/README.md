# Rooms: in-person events, Q4 2026

Source: mercedes, `JARVIS/wiki/raw/agents/mercedes/2026-10-07-njny-title-mortgage-rooms.md`. TORQUE re-checked NYAMB's date, venue and prices against nyamb.org/event-6813677 on 10-07. Every spend below is Kenneth's call; nothing is registered or paid.

## The fact that shapes everything

**No title-association event between now and 12-15 is open to a non-member.** NJLTA's convention was in June (next one June 6–8 2027, Newport RI), and NYSLTA only has executive committee meetings. Reaching title owners this quarter means outbound plus posts. In-person this quarter is a **mortgage** play.

## Recommended (spend: $285.11)

| Do | When | Cost | Why |
|---|---|---|---|
| **NYAMB 39th Annual Conference**, Marina Del Rey, Throgs Neck (Bronx) | **Tue 10-27**, 9:30–5:30 | $250 affiliate non-member | The room is NY broker owners. Licensed brokers pay $25, which fills it. "AI-Driven Lead Generation" is already on the agenda, so talk about the ops side, not "AI". |
| **MBANJ individual membership** | now | $35.11 prorated, renews at $149 on 1/1 | Gets you the 10-14, 11-11 and 12-09 2pm webinars, committee meetings, and a membership you can pitch a 2027 education slot from. A vendor (CertifID's CEO) runs the 12-09 one. |

**Skipped:**
- **NYAMB $500 sponsor:** a logo and podium mention for a firm with no client proof isn't worth $250 more than a ticket.
- **NYAMB $950 booth.**
- **Speaking tiers ($8.5k / $10k).**

## Decide later

- **Triple Play Realtor Expo**, Dec 7–10, Atlantic City, $235 non-member. Count the title and mortgage exhibitor booths by hand in the exhibitor directory first (mercedes's read was blocked). Buy only if there are 10 or more. Decide by 11-20.
- **NJLTA Agency Section Gold sponsorship**, $1,150, a 2–5 min talk to title owners. It's the cheapest paid route to the room you actually want, but no 2027 seminar date is posted. Revisit after the first paying client, when there's a receipt to show from the podium. NJLTA already sells a $40 "AI for Title & Settlement Professionals" primer, so the talk has to go further than that.

## Before 10-27

1. **This week:** send `nyamb-email.txt` (subject: "Question about the Oct 27 affiliate ticket") to etella@teammgmtsvs.com. It confirms a non-licensed consultant can buy the affiliate ticket. Slop 0.0, human_voice pass. Then register.
2. **Check your Tuesday.** 10-27 is a class day. The conference runs all day, but the useful hours are the breaks and the tradeshow floor.
3. **Bring:** the free-call booking link as a QR code with `utm_source=event&utm_medium=qr&utm_campaign=evt-nyamb-2026-10-27`, and the one-line opener: "I work on the post-contract side for broker shops: document chases, conditions, status calls. What eats the most hours at yours?" That opener is the free-call script's first question.
4. **Register the asset:** `python os/auctus/inbound/inbound.py asset --id evt-nyamb-2026-10-27 --channel event --kind conference --topic mortgage --posted 2026-10-27 --url https://www.nyamb.org/event-6813677`
5. **Within 24h after:** log every real conversation with `inbound.py log --channel event --asset evt-nyamb-2026-10-27 --firm ... --how "met at NYAMB"`. lambo drafts the follow-ups and you send them. A conversation started at an event counts as **inbound** for the 12-01 kill check, because they spent their time on you.

## Posting tie-in

Move the "I'll be at" post (calendar slot 13) up to **Thu 10-22 or Sat 10-24**. NJ/NY mortgage people who see it can find you there. The 10-22 slot's issue-07 post (wire fraud) then moves to slot 13.
