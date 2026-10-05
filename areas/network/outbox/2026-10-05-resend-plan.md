# Resend plan: the 2026-10-05 Gmail limit day

Built 2026-10-05 from a local, read-only CDP read of kenneth.lionel73@gmail.com (no model, nothing clicked). **Nothing here sends.** Kenneth schedules every row by hand.

## What happened

Scheduled is empty: every one of today's ~60 sends fired. There were 41 failures: **31 'reached a limit'**, which means the email never left Google, **9 'message blocked'** and **1 'address not found'**. The limit errors started at 8:01, in the second wave, so this is Google's anti-spam throttle and not the ~500/day quota. Kenneth's personal 'Flight for Nov 19th' email at 11:11 bounced too, so the throttle covers the whole account.

**Process escape:** 23 of the S&T sends came from `st-emails.held.json`. That file holds drafts that were deliberately held back on 2026-09-30 because their addresses are *guessed* (pattern tier). All 9 'blocked' and the 1 'not found' are pattern addresses. The hold existed only as a file, and the Gmail drafts it was meant to stop were already sitting in the mailbox.

## Rules

- **Gmail is cold until Wed 2026-10-07.** Send nothing from it tomorrow, including the flight email. Send that one from SHU or your phone today.
- **At most 8 a day**, spaced 35–45 min apart at irregular minutes, between 9:00 and 14:00 ET. Never as hourly waves.
- **Only addresses with provenance.** Pattern-tier addresses stay held until bosch/extro confirms them.
- If any 'limit' bounce reappears, **stop for 72h**.

## Wed 2026-10-07: E-Club Oct 20 asks (time-sensitive: the event is 13 days out)

| time ET | to | subject |
|---|---|---|
| 9:12 | jakozloski@gmail.com | Seton Hall Oct 20: why Keeper built its own models |
| 9:47 | karthikn@cs.princeton.edu | Oct 20 at Seton Hall: how agents actually ship, from τ-bench |
| 10:26 | girotra@cornell.edu | Seton Hall, Oct 20: AI as an engine, not a decoration |
| 10:58 | ksubbala@stevens.edu | Oct 20 at Seton Hall: building startups on AI that still fails |
| 11:41 | dave@tanookilabs.com | Seton Hall Oct 20: what first-time founders get wrong with AI |
| 12:19 | liat@princeton.edu | NJ AI Hub at Seton Hall: AI startup night, Oct 20 |
| 13:03 | awl2108@columbia.edu | Oct 20 at Seton Hall: which AI founders actually win |
| 13:44 | a@anildash.com | Seton Hall Oct 20: little indie AIs and student founders |

## Thu 2026-10-08: rest of E-Club

| time ET | to | subject |
|---|---|---|
| 9:08 | ankur@ankurapatel.io | Seton Hall Oct 20: evals as the moat, from Multimodal |
| 9:51 | ethan@mixpeek.com | Seton Hall, Oct 20: semantic crons without the idle LLM bill |
| 10:33 | angela@aifurnace.co | Seton Hall Oct 20: what the AI Furnace sees in NYC founders |
| 11:16 | alec@bushwickdaily.com | Seton Hall Oct 20: running a Brooklyn newsroom on agents |
| 12:02 | jonah.aden@columbia.edu | Seton Hall Oct 20: a student founder on Voices of History |
| 12:47 | charlie@brooklynbridge.vc | Seton Hall E-Club, Oct 20: AI that makes you more human |

## Fri 2026-10-09: verified S&T

| time ET | to | subject |
|---|---|---|
| 9:21 | toby.shea@moodys.com | Chemical engineering, Fletcher, then utilities credit |
| 10:04 | ty@healthymarkets.org | Webster, and why market structure |
| 10:49 | rbacon@castleoaklp.com | Leaving UBS GCM for a boutique |

All 14 E-Club addresses have a published source in the campaign research files: a faculty page, the person's own site, an event page, or HN. Liat's address came from the bounced thread in Sent (liat@princeton.edu, njaihub.org leadership page). One bounce on Wednesday still means stop.

## HOLD: 13 limit-failed S&T emails to guessed addresses

These never reached anyone, so there's no harm done, but they shouldn't go out as they are. Release each one only once its contact file has a confirmed `email:`.

| to (guessed) | subject |
|---|---|
| sneha.parthasarathy@ny.frb.org | Dollar reserves fell to 56%, so who moved? |
| opayne@blaylockvan.com | Why an issuer hires a boutique syndicate |
| molly.kramer@santander.us | Credit Suisse to Santander, three weeks apart |
| scorson@comptroller.nyc.gov | New York by the Numbers: the analyst's share |
| stan@mergerfund.com | Dresdner M&A to merger arb: one question |
| reha.tutuncu@point72.com | Which chapter of the optimization book broke first? |
| wcollopy@royceinvest.com | Allianz distribution into Royce research |
| aadi.thayyar@jpmorgan.com | Chennai, and a sponsorship question |
| rteeter@silvercrestgroup.com | Your August 2026 Review: +9.1% beats, +2.8% moves |
| sbrown@miaxglobal.com | Susquehanna, PHLX, Nasdaq, PEAK6, then MIAX |
| lbarker@silvercrestgroup.com | Global Equity Analyst at Silvercrest: coverage split |
| richard.zobkiw@santander.us | Santander since 2012, through the SanCap merger |
| vina.reddy@blackrock.com | Seton Hall '29, writing to a Seton Hall '17 |

Note: `aadi-thayyar` was held as 'already emailed 2026-09-21: send as an in-thread follow-up, not a first touch'.

## DO NOT FOLLOW UP: 9 blocked + 1 not found

Read 2026-10-05: the Rizzo (JPM) and Willer (Citi) bounces both say "Message rejected" with Google's link support.google.com/mail/answer/69585. **Google refused them on the way out. The banks never saw them**, so no firm has flagged this sender. They're still pattern addresses, so they wait for confirmed addresses like the HOLD list.

| to | subject | bounce |
|---|---|---|
| stephen.liberatore@nuveen.com | FIASI's nuclear panel: tenor versus sponsor | blocked |
| rachel@provablemarkets.com | Rutgers to Barclays to stock loan: one question | blocked |
| michael.porcaro@lazard.com | Three seats inside Lazard, ending in convertibles | blocked |
| rory.cummings@pgim.com | Client relations to PGIM multi-asset PM | blocked |
| robert.torres@santander.us | The Strategy Inc ATM, between issuance notices | blocked |
| phil.mackintosh@nasdaq.com | From KPMG chartered accountant to Nasdaq | blocked |
| dirk.willer@citi.com | Quant Macro versus theme calls: a Seton Hall question | blocked |
| vbhansali@longtailalpha.com | Tail risk frameworks, from PIMCO to LongTail Alpha | blocked |
| anthony.rizzo@jpmorgan.com | The Friday call I cancelled last November | blocked |
| rojeda@peak6.com | Trading U.S. equities overnight: one question | notfound |
