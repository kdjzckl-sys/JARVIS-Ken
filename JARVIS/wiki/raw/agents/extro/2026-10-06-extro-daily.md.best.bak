---
agent: extro
mode: campaign
date: 2026-10-06
revised: 2026-10-08
network: mixed
people_count: 10
send_ready_today: 2   # savastano (re-dated), stier
send_ready_this_week: 4   # + thayyar, youngberg (Fri 10-09)
top_priority: albert-savastano (report_back, send 10-08 or 10-09; call ask re-dated to Tue 10-13 at 4)
---

# Extro daily, 2026-10-06 (revised 2026-10-08): the send sheet

[CRM mode] Nothing sent. No LinkedIn action of any kind. Every message below is the full, final text: copy the blockquote, send it by hand on its date, then run the `mark_sent` line. Two dates in the 10-06 sheet went stale because nothing went out on 10-07 (checked 10-08: no new touchpoint on Savastano or Stier). Both are re-dated here. Every message cleared the gate on its own (`py -3 os/career/outreach/cli.py score --stdin --level <tier>`; pass = MASS <= 40 and SIGNAL >= 60), and no two share a sentence besides the greeting and sign-off.

**What changed vs. the 10-06 index:** (1) all nine message texts are inline, each with the one hook it uses and where that hook was verified. (2) Savastano's call ask moved from Thu 10-08, which is today and now stale, to **Tue 10-13 at 4**. (3) Youngberg is **no longer held**. His new draft is true whether or not the April call happened, so it can go out without anything from Kenneth. (4) Posner stays held, and the reason is spelled out below with what would release him.

## Send calendar

| date | person (seat) | network / tier | channel | hook (rung) | send as-is? |
|---|---|---|---|---|---|
| **Thu 10-08 (today)** | Albert Savastano (Lazard AM; met at 30 Rock 03-19) | s-and-t / vp | LinkedIn, March thread | met in person (2) | **Yes** |
| **Thu 10-08 (today)** | Grayson Stier (JPMorganChase, Emerging Talent Intern) | s-and-t / analyst | LinkedIn, Aug thread | his seat (4) | **Yes** |
| Fri 10-09 | Aadi Thayyar | s-and-t / md | Email reply in Sent thread `1a0a628299d9d68f` | prior thread | Yes, after a bounce check |
| Fri 10-09, after 3pm | Andrew Youngberg (Guggenheim Securities, IB Associate; ex-SMIF PM) | s-and-t / associate | LinkedIn, April thread | shared affiliation (1) | **Yes** (optional 1-line swap) |
| Tue 10-13 | Christopher Salvato (Rowan, RSIG President) | college / analyst | Email from SHU address to salvat97@rowan.edu | his role (4), verified first-party | Yes |
| Wed 10-14 | Alan Xu (JPMorganChase, Associate Banker) | s-and-t / associate | LinkedIn msg, 1st-degree, never messaged | his seat (4) | Yes, unless he got a Primerica pitch off-LinkedIn |
| Fri 10-16 | Paul Tscherednikov (State Street, AVP Derivatives) | s-and-t / associate | LinkedIn msg, 1st-degree, never messaged | his seat (4) | Yes, after a 5-second profile check |
| Wed 10-21 | Alyssa Collazo (JPMorgan Chase, Associate Banker) | s-and-t / associate | LinkedIn msg, 1st-degree, never messaged | her seat (4) | Yes |
| Tue 10-27 | Henry Steck (Morgan Stanley, Transportation & Infrastructure) | s-and-t / associate | LinkedIn msg, 1st-degree, never messaged | shared affiliation (1) | Only after the Stillman Exchange editor OKs the feature |
| not before 11-16 | Scott Posner (Lazard AM, Sr. Business Analyst, PM Ops IT) | s-and-t / analyst | intro via Savastano | n/a | **No message exists. Held on purpose** |

Expected yield, from Kenneth's own base rates: LinkedIn threads Kenneth opened replied 89/213 (42%), so the 7 LinkedIn sends above should bring back about 3 replies. Cold email produced 0 calls from 66 delivered, so the two emails (Thayyar, Salvato) are low-odds by design and are not where this week's effort goes.

## The messages, in send order

### 1. Albert Savastano, today. LinkedIn, in the March thread

Why him: the only in-person relationship at Lazard (30 Rock, 2026-03-19). He gates two intro asks (Nelson Peña, then Scott Posner). Hook: in March Kenneth told him he'd adjust based on his advice, and this message closes that loop. Give: the Hall Street Fund co-VP seat. Ask: one call, in the afternoon window he said works.

> Hey Al,
>
> In March you had me up to 30 Rock and I said I'd adjust based on your advice. Since then I've moved from banking toward markets, and the Hall Street Fund elected me co-VP.
>
> I built a model of the Fed's reaction function, and it left me one question for your seat: how fast does a rate call reach your bank earnings estimates? You said afternoons work. Could I call Tuesday the 13th at 4?
>
> Kenneth

Gate vp: MASS 7 / SIGNAL 69, SEND (re-scored 2026-10-08). 78 words. **If it slips past Fri 10-09, change the last line to "Thursday the 15th at 4" and nothing else.** No reply in 21 days means stop, and the Peña and Posner asks stay frozen. After sending: `py -3 bin/network/mark_sent.py albert-savastano`.

### 2. Grayson Stier, today. LinkedIn, in the August thread

Why him: an analyst-tier JPMorganChase intern. That's the junior end the lane is short on (about 48% md vs. 21% analyst/associate). The first line takes ownership of the unanswered August Primerica ask. Without it, this message would read as a second pitch.

> Hey Grayson,
>
> My August ask about training was the wrong one, and I've dropped that project.
>
> Real question: how did you land JPMorganChase's Emerging Talent internship, and what does the work look like? I'm aiming at a markets seat and I built a 36-year FOMC model getting there.
>
> Kenneth

Gate analyst: MASS 7 / SIGNAL 69, SEND. 49 words, 283 characters. No reply in 14 days means the thread is closed. `py -3 bin/network/mark_sent.py grayson-stier`.

### 3. Aadi Thayyar, Fri 10-09. Email, reply inside Sent thread `1a0a628299d9d68f`

This is follow-up t1 on the 2026-09-21 note, 11 days past its 09-28 due date. What's new since that note: the public FOMC dashboard, live 2026-09-30. There's no call ask because the md gate forbids one. **Before sending:** search that mailbox for a bounce on the 09-21 send, because the address is pattern-derived. If it bounced, don't send. Mark `email_status: bounced` in his file instead.

> Hey Aadi,
>
> One update since my note of 21 September: I built a public dashboard for my Fed reaction-function model. Ordered logit, 36 years of FOMC decisions, walk-forward tested.
>
> The question in that note is still the one I most want answered. Could you give it a line when the desk is quiet?
>
> Kenneth Lionel

Gate md: MASS 10 / SIGNAL 69, SEND. 55 words. Follow-up t2 (release, no ask) goes on or after 10-26. Its text is verbatim in `areas/network/connect/drafts/2026-10-05.md` § aadi-thayyar. Then stop. `py -3 bin/network/mark_sent.py aadi-thayyar`.

### 4. Andrew Youngberg, Fri 10-09 after 3pm. LinkedIn, in the April thread. **New 10-08, replaces the hold**

Why him: the warmest reply in the export after Savastano. He answered a formal cold template with "always have time for a pirate" and set a call for Fri 04-17 at 3pm. He was a Portfolio Manager in Seton Hall's Student Managed Investment Fund (SHU "What Great Minds Can Do" page, fetched 2026-10-06), the fund Kenneth is now co-VP of. The 10-06 sheet held him because nothing on file says whether the call happened. This draft doesn't need to know. The thread proves only two things, that he set the call and that Kenneth never wrote after 04-13, and both are true either way. Friday after 3pm is the window he named himself.

> Hey Andrew,
>
> You made time for a pirate in April and I never followed up after we set the call. That's on me.
>
> Seton Hall's Great Minds page has you as a portfolio manager in the Student Managed Investment Fund. It's the Hall Street Fund now, I'm its co-VP, and this fall I built a walk-forward Fed model covering 36 years of meetings. Which habit from running that fund carried over to your seat at Guggenheim?
>
> Kenneth

Gate associate: MASS 5 / SIGNAL 69, SEND (2026-10-08). 77 words, 421 characters. **Optional, only if the call did happen:** replace the first paragraph with "On our April call you told me <the thing that stuck>, and I never wrote back to say what I did with it." No reply in 21 days means stop. If he answers, propose a Friday after 3pm. `py -3 bin/network/mark_sent.py andrew-youngberg`.

### 5. Christopher Salvato, Tue 10-13. Email from Kenneth's SHU address to salvat97@rowan.edu

Subject: **Seton Hall's student fund, one question about RSIG**. This is the peer-fund lane, not recruiting. Hook re-verified first-party on 2026-10-06: Rowan's Student Organizations page lists "President: Christopher Salvato" for RSIG, with Dr. Richard Ogden as advisor. The hook expires 2026-12-05. Re-verify it before using it after that.

> Hey Christopher,
>
> Rowan's student organizations page lists you as RSIG's president this year, with Dr. Ogden as the new advisor. I'm co-VP of Seton Hall's student fund, the Hall Street Fund, and a Mathematical Finance sophomore.
>
> What was the first thing you changed when you took over? In return I'll tell you what has worked for us and what hasn't, and I can send the model of 36 years of FOMC decisions I built.
>
> Best regards,
> Kenneth Lionel

Gate analyst: MASS 5 / SIGNAL 69, SEND. 78 words. One followup-t1 10 days after the send (cap 10-30), with something new in it, then stop. `py -3 bin/network/mark_sent.py christopher-salvato`.

### 6. Alan Xu, Wed 10-14. LinkedIn message, 1st-degree since 2026-06-09, 0 messages

Low S&T value because it's a Chase branch seat. He stays on the sheet because the ask is cheap and specific. **Check before sending:** he's on `areas/primerica/cohort-august.csv`. If Kenneth pitched him Primerica off-LinkedIn, add one opening line that owns it, the way the Stier draft does.

> Hey Alan,
>
> You're an associate banker at JPMorganChase. Which client question comes up most often that the branch has to hand off to a J.P. Morgan specialist?
>
> I'm a Math Finance sophomore at Seton Hall aiming at markets, and I built a public model of 36 years of FOMC decisions. Could you answer that in a line or two?

Gate associate: MASS 5 / SIGNAL 69, SEND. 59 words, 315 characters. If he's still silent by 12-15, park him. `py -3 bin/network/mark_sent.py alan-xu`.

### 7. Paul Tscherednikov, Fri 10-16. LinkedIn message, 1st-degree since 2025-12-11, never messaged

The one net-new person sourced 10-06 (Part B), and a real markets seat: "Assistant Vice President, Derivatives" at State Street (export). **Check his profile first:** "swap book" assumes he works on rates swaps. If it shows FX forwards or listed options, swap that noun and nothing else.

> Hey Paul,
>
> You're an assistant vice president in derivatives at State Street. When a client's swap book reprices after an FOMC surprise, what breaks first on your side: collateral calls, valuations, or the client's questions?
>
> I built a walk-forward model of 36 years of Fed decisions, so I know the rate call but not what happens downstream of it. Seton Hall Math Finance sophomore.
>
> Kenneth

Gate associate: MASS 3 / SIGNAL 69, SEND. 65 words, 386 characters. If he's silent for 14 days, send one t1 carrying the model's call for the next FOMC meeting, then stop. `py -3 bin/network/mark_sent.py paul-tscherednikov`.

### 8. Alyssa Collazo, Wed 10-21. LinkedIn message, 1st-degree since 2026-05-14, 0 messages

Same title and same house as Xu, so she goes a week later with a different question and a different give.

> Hey Alyssa,
>
> As an associate banker at JPMorgan Chase, what share of your week goes to deposits versus moving clients toward the investing side?
>
> Seton Hall sophomore, Mathematical Finance. I ran 300-plus M&A screens interning at Acquisition Network, so retail banking is the part of the business I've never seen up close.

Gate associate: MASS 5 / SIGNAL 69, SEND. 52 words, 318 characters. If she's still silent by 12-15, park her. `py -3 bin/network/mark_sent.py alyssa-collazo`.

### 9. Henry Steck, Tue 10-27. LinkedIn message, 1st-degree since 2026-04-13, never messaged

Hook, rung 1: SHU's class-of-2020 feature has him in leadership roles in Stillman's SMIF, then in Morgan Stanley's Institutional Securities rotational program. **Gate before sending:** the Stillman Exchange editor has to agree to run an alumni-path feature. Ask the editor this week. Without a yes, this message promises something Kenneth can't deliver. Spacing: Morgan Stanley's other sends are Carswell (10-14) and Hoffman (11-04), and the three share no sentence.

> Hey Henry,
>
> Seton Hall's 2020 feature has you leading in Stillman's Student Managed Investment Fund, then joining Morgan Stanley's rotational program. I'm co-VP of that fund now, renamed the Hall Street Fund, and I write for the Stillman Exchange.
>
> I'd like to profile your path from the fund to Transportation & Infrastructure for current Stillman students. Would you sit for an interview for the piece in the next two weeks? I can send the questions ahead.
>
> Kenneth

Gate associate: MASS 7 / SIGNAL 69, SEND. 77 words. If he's silent for 14 days, send one message with the three interview questions written out, then stop. **The older 10-05 seat-question draft in `henry-steck.md` is superseded. Do not send it.**

### Held: Scott Posner. No message, on purpose

The queue's move was `ask_for_intro` via Savastano. Writing it now would be a taker trade, for three reasons on file. First, Al has been dormant for six months and hasn't had his report-back yet (message 1). Second, Al already carries a gated intro ask for Nelson Peña, an equities trader and the better S&T door. Third, Kenneth cold-messaged Posner directly on 2026-04-02 and got no reply, so a named intro now reads as a workaround. **Release condition:** Al replies to message 1 and the Peña intro has resolved, and not before 2026-11-16. The draft gets written then.

## Sourcing (10-06 pass)

4 net-new into the CRM: Youngberg, Xu and Collazo from the queue, plus Tscherednikov sourced. Tier split: **associate 4, md 0**, which is inside the quota (at least half junior, md capped at 1). One Seton Hall alum (Youngberg, verified on shu.edu). The sourced quota of 3 was missed, and the reasons are on file. Rose Habwe's export firm (J.P. Morgan) conflicts with FINRA BrokerCheck, which shows her Active at Citigroup Global Markets. Four other export rows carry titles that map to no tier ("Credit Trading", "Equities", "Systematic Trading", "FX Product Manager"). SHU news surfaces are mined out.

## Kenneth's two actions this week

1. **Today: send messages 1 and 2.** Two LinkedIn sends, about 2 minutes total. Message 1 unlocks two intro paths (Peña, Posner), each worth more than any cold touch on this sheet.
2. **Fri 10-09 after 3pm: send message 4 (Youngberg).** Add the one-line swap first, but only if the April call did happen.
