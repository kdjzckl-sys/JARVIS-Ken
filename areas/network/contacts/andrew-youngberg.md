---
name: Andrew Youngberg
network: s-and-t
tier: associate
tier_basis: "Export title 'Investment Banking Associate' at Guggenheim Securities (Connections.csv, 2026-09-06). 'Associate' is printed. A banking seat, not a markets desk; filed s-and-t because CRM-SPEC has no `finance` lane (same call as henry-steck.md)."
entry: sourced
role: Investment Banking Associate, Guggenheim Securities
firm: Guggenheim Securities
how_met: cold-converted
how_kenneth_knows: "LinkedIn 1st-degree since 2026-04-07. Replied to Kenneth's cold note the same day ('always have time for a pirate'), offered his cell, and set a call for Friday 2026-04-17 at 3pm."
status: replied
sourced: 2026-10-06
first_touch: 2026-04-07
planned_first_touch: ""
last_touch: 2026-04-13
next_touch: 2026-10-15
priority: high
pirate_overlap: true
email: ""
linkedin: "https://www.linkedin.com/in/andrew-youngberg"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Connections.csv + messages.csv (Complete_LinkedInDataExport_09-06-2026)"
source_urls:
  - https://www.linkedin.com/in/andrew-youngberg
  - https://www.shu.edu/leadership/great-minds/what-great-minds-can-do-andrew-youngberg.cfm
queued_at: "2026-10-06"
crm: st
---

# Andrew Youngberg

## Gate fields: all five pass

| Field | Value | Source |
|---|---|---|
| Full name | Andrew Youngberg | Connections.csv; SHU page |
| Current firm | Guggenheim Securities | Connections.csv, as of 2026-09-06 |
| Current seat | "Investment Banking Associate" | Connections.csv |
| Why-them | **Seton Hall alum who was a Portfolio Manager in the Seton Hall Student Managed Investment Fund** (now the Hall Street Fund, where Kenneth is co-VP), and the warmest reply in the export after Savastano: he answered a formal cold template with "always have time for a pirate" and set a call. | SHU "What Great Minds Can Do" profile, fetched 2026-10-06; messages.csv |
| Source URL | https://www.shu.edu/leadership/great-minds/what-great-minds-can-do-andrew-youngberg.cfm | retrieved 2026-10-06 |

Verbatim from the SHU page (undated, no class year printed): majors "Finance and Information Technology Management", Stillman; "Portfolio Manager, Seton Hall Student Managed Investment Fund"; Buccino Leadership Institute (Business Cohort); Executive Board, ALPFA; contributing writer, Pirates Providing Parity. **No class year is on the page. Don't assert one.**

## The thread (read 2026-10-06, `linkedin_graph.py thread "Andrew Youngberg"`, 5 messages)
- 2026-04-07 15:12, Kenneth: the formal March-batch template ("Hi Mr. Youngberg, I hope this message finds you well...").
- 2026-04-07 17:49, Andrew: "Hey Kenneth, always have time for a pirate. I can be pretty flexible for a call or coffee but Friday afternoons usually work best on my end..."
- 2026-04-07 18:05, Kenneth: "Friday afternoons work for me"
- 2026-04-13 19:01, Andrew: "Hows this upcoming Friday say 3pm? Can call [his cell]"
- 2026-04-13 19:03, Kenneth: "That works perfectly, looking forward to speaking with you."

His cell is in Kenneth's export because he volunteered it. It is not recorded here and is not a channel for anyone else.

## NO DRAFT: report_back held (2026-10-06)

The queue issued `report_back`. **Nothing on file says whether the 2026-04-17 call happened, or what he said.** No journal entry, no touchpoint, no thank-you in the thread after 04-13. A report-back has to name the advice and what Kenneth did with it. Inventing either to a fellow Pirate who was on the call is the failure this message class can't survive.

**Kenneth's step:** two lines here: did the call happen, and the one thing he said that stuck. The draft follows the same day. If the call never happened, the honest message is a reset that owns the miss, and the shared-fund hook (SMIF Portfolio Manager, verified above) carries it.

## Touchpoints
- 2026-11-07: Intro ask for alexander-duerr staged (`connect/drafts/2026-11-07.md`). It sends only after Andrew answers the 11-04 re-engage. Nothing sent.
- 2026-04-07: Kenneth cold template; Andrew replied in under 3 hours.
- 2026-04-13: Call set for Fri 2026-04-17, 3pm. Outcome not recorded.
- 2026-10-06: Entered from the connect queue (`li:andrew-youngberg`, report_back). SMIF Portfolio Manager role verified on SHU's own page. Held: nothing to report back on file. Nothing sent.
- 2026-10-15 — Call-push re-engage (OUTCRY dispatch): close-the-loop draft now ends in a concrete call ask on his own Friday-afternoon window (Fri 10/23 or Fri 10/30, around 3). Older drafts retired, not deleted. Send 10-16 -> 10-15. Gate associate: SEND. Nothing sent.

## Notes
- `pirate_overlap: true`. pirate's alumni log lists him (Guggenheim Securities NYC). Any Hall Street Fund speaker ask waits until this relationship has had its own touch, and never inside the same 4-week window.


## Draft: report_back as a reset (2026-10-08). Send Fri 2026-10-09, after 3pm (his stated Friday-afternoon window).

**Channel:** LinkedIn, existing thread (last message Kenneth, 2026-04-13). Supersedes the 10-06 hold. Written so every sentence is true whether or not the 04-17 call happened: the thread proves he set the call and that Kenneth never followed up after 04-13. Hook rung 1, shared affiliation: SMIF Portfolio Manager, SHU Great Minds page (fetched 2026-10-06).

> Hey Andrew,
>
> You made time for a pirate in April and I never followed up after we set the call. That's on me.
>
> Seton Hall's Great Minds page has you as a portfolio manager in the Student Managed Investment Fund. It's the Hall Street Fund now, I'm its co-VP, and this fall I built a walk-forward Fed model covering 36 years of meetings. Which habit from running that fund carried over to your seat at Guggenheim?
>
> Kenneth

- Gate `--level associate`: MASS 5 / SIGNAL 69, SEND (2026-10-08). 77 words, 421 characters.
- **Optional one-line swap, only if Kenneth confirms the call happened:** replace the first paragraph with "On our April call you told me <the thing that stuck>, and I never wrote back to say what I did with it." Nothing else changes. Without that confirmation, send as written.
- Follow-up: none. If silent 21 days after send, stop. If he answers, propose a Friday after 3pm.
- After sending: `py -3 bin/network/mark_sent.py andrew-youngberg`.

- 2026-10-08: Reset draft written (extro), send Fri 10-09 after 3pm. Nothing sent.

## (retired 2026-10-15, superseded by the call-ask draft below) 2026-10-10: LIVE SEND (extro-daily 10-06 retry). Supersedes the 10-08 draft. Send Fri 2026-10-16, after 3pm.

**Channel:** LinkedIn, the April thread. Fri 10-09 passed unsent. The Fed-model line is gone. The give is now the Merck thesis (profile fact `merck_thesis`: Kenneth wrote the thesis behind the fund's 200-share Merck position), which shows a former SMIF PM what the fund looks like today.

> Hey Andrew,
>
> You made time for a pirate in April and I never followed up after we set the call. That's on me.
>
> Seton Hall's Great Minds page lists you as a portfolio manager in the Student Managed Investment Fund. It's the Hall Street Fund now, and I'm its co-VP. Which habit from running it carried over to Guggenheim? I wrote the thesis behind our 200-share Merck position and can send it over.
>
> Kenneth

- Gate `--level associate`, file mode: MASS 5 / SIGNAL 94, SEND (2026-10-10). 71 words, 405 characters.
- Optional swap, only if the 04-17 call happened: replace the first paragraph with "On our April call you told me <the thing that stuck>, and I never wrote back to say what I did with it."
- No reply by 2026-11-06 means stop. If he answers, propose a Friday after 3pm. No Hall Street Fund speaker ask inside 4 weeks of this send (pirate_overlap).
- After sending: `py -3 bin/network/mark_sent.py andrew-youngberg`.

## Gone-quiet ledger (2026-10-12): what actually failed

The 10-06 hold said "nothing to report back on file". The thread says more. Andrew answered the cold template in 2h37m ("always have time for a pirate"), **he** picked the slot (Fri 2026-04-17, 3pm) and gave his cell, and Kenneth confirmed at 19:03 on 04-13. Those are the last messages. No thank-you, no reschedule, nothing about the call. Whether the call happened is not on file. Either way the failed touch is the same one: **the message after the call was never sent.** 181 days silent on 2026-10-11. Kenneth's move.

## Draft (retired 2026-10-15, superseded by the call-ask draft below): LinkedIn, existing thread, send 2026-10-16

> Hey Andrew, in April you set a Friday at 3 for me and I never followed up afterward. That's on me. Since then I was elected co-VP of the Hall Street Fund, the SMIF you were a Portfolio Manager in. What do you know now at Guggenheim Securities that you wish you'd known as a PM there? Happy to take a Friday afternoon whenever one works.

Works whether or not the 04-17 call happened. **Before sending, Kenneth answers one question: did the call happen?** If yes and he remembers one thing Andrew said, add it as the second sentence; that turns this into a real report_back. No speaker or HSF-event ask: that is pirate's lane (`pirate_overlap: true`).

**If he replies:** book the Friday within 48 hours and send a thank-you the same day as the call. **If no reply in 10 business days:** one followup-t1 with new information, then stop.

- 2026-10-12: Gone-quiet ledger. Close-the-loop drafted for 2026-10-16 (was held 10-06). Nothing sent.

## Draft - call ask, LinkedIn message, 2026-10-15 (send 2026-10-15)

**Channel:** LinkedIn, the April thread. Kenneth sends by hand.
**Last real exchange on file:** 2026-04-13 19:03, Kenneth: "That works perfectly, looking forward to speaking with you" (Andrew had set Fri 2026-04-17, 3pm). Nothing after; whether the call happened is not on file, so the draft does not claim it.

```
Hey Andrew,

In April you set a Friday at 3 for me, and I never followed up afterward. That's on me.

Since then I was elected co-VP of the Hall Street Fund, the SMIF you were a Portfolio Manager in. You said Friday afternoons work best: could I call you for 10 minutes Fri 10/23 or Fri 10/30 around 3, on what from running the fund carried over to Guggenheim Securities?

Kenneth
```

*Length (len(), 2026-10-15):* 380 characters, 72 words.
*Gate, 2026-10-15 (score.py --level associate): MASS 32 / SIGNAL 84 / boilerplate 0% / SEND.*

**Follow-up:** None. Silent 21 days after it actually goes out = stop. No Hall Street Fund speaker ask inside 4 weeks (pirate_overlap).
Call days are his stated Friday-afternoon window, not the Tue/Wed/Thu table. If it goes out after 10-20, move to the next two Fridays. Optional swap if Kenneth confirms the April call happened: second sentence becomes the one thing Andrew said.
After sending: `py -3 bin/network/mark_sent.py andrew-youngberg` (if the file already carries a `first_touch`, mark_sent reports SKIPPED; log the send as a touchpoint instead).

## 2026-10-21 (extro daily)
- Re-dated / rewritten in `connect/drafts/2026-10-21.md` (call days in the 10-15 text had passed or were too close). That section supersedes the 10-15 call-ask here. Nothing sent.

## 2026-11-04 (extro daily)
- New text written in `connect/drafts/2026-11-04.md` (section `andrew-youngberg`); it supersedes any earlier unsent text in this file. Nothing sent.

## 2026-11-18 (extro daily re-fire)
- New text in `connect/drafts/2026-11-18.md` (section `andrew-youngberg`), supersedes the 11-04 text (its Fridays 11/13 and 11/20 passed or were too close). Thread re-read 11-18: still 5 messages, last 04-13. **Send Fri 11-20 after 3pm.** Nothing sent.
