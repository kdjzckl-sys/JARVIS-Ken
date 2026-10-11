---
agent: extro
mode: campaign
date: 2026-10-06
revised: 2026-10-11
network: mixed
people_count: 10
send_ready: 5   # savastano, stier, salvato, youngberg, steck: every one goes out exactly as written
held: 4         # xu, collazo, tscherednikov (no hook on file), posner (taker trade)
fed_model_mentions: 1   # was 6 of 9
top_priority: albert-savastano (Mon 10-12, LinkedIn; call ask Thu 10-15 at 4)
---

# Extro daily, 2026-10-06 (revised 2026-10-11): the send sheet

[CRM mode] Nothing sent, and no LinkedIn action of any kind. Every message below is the full and final text. Copy the blockquote, send it by hand on its date, then run the `mark_sent` line. Nothing went out between 10-07 and 10-10 (touchpoints re-read on Savastano, Stier, Youngberg), so every date from the 10-08 sheet has been moved forward.

## What changed vs. the 10-08 sheet, and why

1. **Three drafts withdrawn: Xu, Collazo, Tscherednikov.** Each one restated the job title and nothing else. kenneth-t1's ladder says that when nothing provable is on file, you don't send yet. I searched the LinkedIn export (Connections, Invitations, messages, Events, Endorsements) and the public web on 10-10. The search found no school, shared organization, event or news for any of the three. A seat-only note to a Chase branch banker is mass mail with a name on top. Each person now has a single fact that would unlock a real draft (bottom section), plus the one question Kenneth can answer in seconds to get it.
2. **Steck can go out as-is.** The 10-06 text asked him to sit for a Stillman Exchange interview, which needed the editor's yes first. The new text leads with the rung-1 SMIF hook and asks one question about his path. It mentions the Exchange only as an offer to pitch his path to the editor, which Kenneth can do as a staff writer whatever the editor decides. The interview ask moves to the follow-up and goes only after the editor says yes.
3. **The Fed model is in one message, not six.** It stays with Savastano because his seat is Financials Research, and a rate call moves bank earnings. Every other message carries a different give, taken from `os/career/connect/profile.json`: the 300+ Acquisition Network screens (Stier), the Hall Street Fund pitch cycle (Salvato), the Merck thesis (Youngberg), the Exchange feature pitch (Steck).
4. **The gate now checks the hook, not just the wording.** Every message was scored in file mode, with the file named for the CRM slug: `py -3 os/career/outreach/cli.py score --level <tier> <slug>.txt`. File mode loads each contact's own anchors and fails any message that holds no fact true only of that person. That's how Savastano's first rewrite failed, and it now passes by naming his seat. Why the FOMC line spread: `--stdin` can't judge anchors at all. It gives SIGNAL points for "I built" plus any two-digit number, so "I built a 36-year FOMC model" lifted every draft from 49 to 69, and every pass reached for it.

## Send calendar

| date | person (seat) | lane / tier | channel | hook (rung, source) | give | gate (file mode) |
|---|---|---|---|---|---|---|
| **Mon 10-12** | Albert Savastano (Director, Financials Research, Lazard AM) | s-and-t / vp | LinkedIn, March thread | met at 30 Rock 03-19 (2, thread) | Fed reaction-function model | MASS 7 / SIGNAL 94, SEND |
| **Mon 10-12** | Grayson Stier (Emerging Talent Intern, JPMorganChase) | s-and-t / analyst | LinkedIn, Aug thread | Aug thread + his program (2/4, thread) | 300+ company screens, Acquisition Network | 7 / 94, SEND |
| **Mon 10-12** | Aadi Thayyar (MD, JPM AM) | s-and-t / md | email, Sent thread `1a0a628299d9d68f` | prior thread | public FOMC dashboard (the news) | already filed in `connect/drafts/2026-10-10.md` (one copy, not re-issued here) |
| Tue 10-13 | Christopher Salvato (President, Rowan RSIG) | college / analyst | email, SHU address to salvat97@rowan.edu | Rowan student-org page (4, first-party) | Hall Street Fund pitch-cycle structure | 5 / 84, SEND |
| Fri 10-16, after 3pm | Andrew Youngberg (IB Associate, Guggenheim; ex-SMIF PM) | s-and-t / associate | LinkedIn, April thread | SMIF PM, SHU Great Minds page (1) | Merck position thesis | 5 / 94, SEND |
| Tue 10-27 | Henry Steck (Associate, Transportation & Infrastructure, Morgan Stanley) | s-and-t / associate | LinkedIn msg, 1st-degree, never messaged | SMIF leadership, SHU class-of-2020 feature (1) | Stillman Exchange feature pitch | 5 / 94, SEND |

Expected yield, from Kenneth's own base rates: LinkedIn threads he opened replied 89/213 (42%), so the four LinkedIn sends should bring back about 1.7 replies. Three of the four go into threads where the person already answered him once. Cold email produced 0 calls from 66 delivered, so Thayyar is a long shot. Salvato is a peer president, not a desk, so that number doesn't apply to him either way.

## The messages, in send order

### 1. Albert Savastano, Mon 10-12. LinkedIn, in the March thread

Why him: the only in-person relationship at Lazard. He replied in four minutes, gave his cell, and hosted Kenneth at 30 Rockefeller Center on 2026-03-19. Then nothing for six months. Two intro asks wait on him: Nelson Peña, then Scott Posner. This message closes the loop Kenneth opened in March and asks for one call at a named time inside the afternoon window Al gave.

> Hey Al,
>
> In March you had me up to 30 Rock and I said I'd adjust based on your advice. Since then I've moved from banking toward markets, and the Hall Street Fund elected me co-VP.
>
> I built a model of the Fed's reaction function, and it left me one question for your seat in Financials Research: how fast does a rate call reach your bank earnings estimates? You said afternoons work. Could I call Thursday the 15th at 4?
>
> Kenneth

78 words. **If it slips past Tue 10-13:** change the last line to "Could I call Tuesday the 20th at 4?" and nothing else. **Follow-up trigger:** no reply by 11-02 means stop, and the Peña and Posner asks stay frozen. `py -3 bin/network/mark_sent.py albert-savastano`

### 2. Grayson Stier, Mon 10-12. LinkedIn, in the August thread

Why him: an analyst-tier JPMorganChase intern. That's the junior end the lane is short on: about 48% of the s-and-t lane is md, against 21% analyst/associate. He answered Kenneth's casual 08-09 opener, then went quiet after the Primerica ask. The first line owns that ask. Without it, the message reads as a second pitch.

> Hey Grayson,
>
> My August training ask was the wrong one, and I've dropped that project.
>
> How did you land JPMorganChase's Emerging Talent internship, and what's a normal week like? I ran 300-plus company screens at Acquisition Network and want markets next.
>
> Kenneth

39 words, 265 characters. The Acquisition Network line is in past tense, per the profile's `acqnet` note. **Follow-up trigger:** no reply by 10-26 means the thread is closed. `py -3 bin/network/mark_sent.py grayson-stier`

### 3. Christopher Salvato, Tue 10-13. Email from Kenneth's SHU address

**To:** salvat97@rowan.edu. **Subject:** Seton Hall's student fund, one question about RSIG. This is the peer-fund lane, not recruiting. The hook was verified first-party: Rowan's Student Organizations page lists "President: Christopher Salvato" for RSIG, with Dr. Richard Ogden as advisor. The give is something a new president can use right away: how the Hall Street Fund runs its pitch cycle (from `os/career/hsf`). The old "10 minutes by phone" line is cut because the gate flags it as the most standardized sentence in the corpus.

> Hey Christopher,
>
> Rowan's student organizations page lists you as RSIG's president this year, with Dr. Ogden as the new advisor. I'm co-VP of Seton Hall's student fund, the Hall Street Fund, and a Mathematical Finance sophomore.
>
> What was the first thing you changed when you took over? Happy to send how we run our pitch cycle in return: three checkpoints, then a stock pitch to the full fund with live Q&A.
>
> Best regards,
> Kenneth Lionel

69 words. **Follow-up trigger:** if he's silent, send one followup-t1 on 10-23 with something new in it, then stop. **Hook expires 2026-12-05.** Re-verify the roster before any later use. `py -3 bin/network/mark_sent.py christopher-salvato`

### 4. Andrew Youngberg, Fri 10-16 after 3pm. LinkedIn, in the April thread

Why him: the warmest reply in the export after Savastano. He answered a formal cold template with "always have time for a pirate" and set a call for Fri 04-17 at 3pm. Kenneth never wrote again after 04-13. He was a Portfolio Manager in Seton Hall's Student Managed Investment Fund (SHU "What Great Minds Can Do" page), the fund Kenneth is now co-VP of. Every sentence below is true whether or not the April call happened. The give is the Merck thesis, which shows a former SMIF PM where his old fund is today. Friday after 3pm is the window he named himself.

> Hey Andrew,
>
> You made time for a pirate in April and I never followed up after we set the call. That's on me.
>
> Seton Hall's Great Minds page lists you as a portfolio manager in the Student Managed Investment Fund. It's the Hall Street Fund now, and I'm its co-VP. Which habit from running it carried over to Guggenheim? I wrote the thesis behind our 200-share Merck position and can send it over.
>
> Kenneth

71 words, 405 characters. **Optional, only if the call did happen:** replace the first paragraph with "On our April call you told me <the thing that stuck>, and I never wrote back to say what I did with it." **Follow-up trigger:** no reply by 11-06 means stop. If he answers, propose a Friday after 3pm. No Hall Street Fund speaker ask from pirate inside four weeks of this send. `py -3 bin/network/mark_sent.py andrew-youngberg`

### 5. Henry Steck, Tue 10-27. LinkedIn message, 1st-degree since 2026-04-13, never messaged

Why him: he sat in Kenneth's exact student seat six years earlier. SHU's class-of-2020 feature has him in leadership roles in Stillman's SMIF and then in Morgan Stanley's Institutional Securities rotational program. He's now an associate at a target house, the kind of internal name the Summer 2028 objective needs. **No prerequisite.** The editor's yes now gates only the follow-up. The date holds for Morgan Stanley spacing: Carswell goes 10-14 and Hoffman 11-04, and none of the three messages shares a sentence.

> Hey Henry,
>
> Seton Hall's class of 2020 feature has you in leadership roles in Stillman's Student Managed Investment Fund before Morgan Stanley's rotational program. I run that fund now as co-VP, under its new name, the Hall Street Fund.
>
> How did the rotation land you in Transportation & Infrastructure? I also write for the Stillman Exchange, and if you're open to it, I can send your path to my editor as a feature pitch.
>
> Kenneth

72 words, 432 characters. **Follow-up trigger:** if he's silent by 11-10 and the editor has approved an alumni-path feature, send the 10-06 interview-ask text in `henry-steck.md`, once. If the editor hasn't approved, stop. The 10-05 seat-question draft and the 10-06 feature-ask draft are both superseded. `py -3 bin/network/mark_sent.py henry-steck`

## Held: no hook on file. Each needs one fact, and Kenneth has it or can get it in seconds

| person | why held | the one fact that unlocks a draft | if the answer is no |
|---|---|---|---|
| Alan Xu (Associate Banker, JPMorganChase) | Export: blank-note invite from Kenneth 2026-06-09, accepted the same day, 0 messages. Web: no match. | **He's on Kenneth's own Primerica August warm-market list**, so Kenneth already knows where he knows Alan from. A school, team or job is a rung-1/2 hook. Also: did a Primerica pitch reach him off LinkedIn? If so, the draft opens by owning it, as Stier's does. | Park. A branch seat with no hook isn't worth a slot. |
| Alyssa Collazo (Associate Banker, JPMorgan Chase) | Export: blank-note invite 2026-03-07, accepted 2026-05-14 (the same day as four unrelated finance accepts, so that's a cluster, not a shared event). Web: only a same-name Texas softball player, unrelated. | The Education line on her profile, read by Kenneth himself. Seton Hall or a shared school is rung 1. | Park. |
| Paul Tscherednikov (AVP, Derivatives, State Street) | The one real markets seat of the three, but there's zero public footprint: 0 web hits, 0 FINRA BrokerCheck hits. The old draft's "swap book" guessed his product, which rung 4 forbids. | His Experience line: the product (rates swaps, FX, equity derivatives, collateral) makes a correct rung-4 seat hook, and a school match makes rung 1. With either, the next pass drafts within a day, and the old Fri 10-16 slot still works. | Leave him 1st-degree and unmessaged. Don't guess. |
| Scott Posner (Sr. Business Analyst, Lazard AM) | A taker trade right now. Al hasn't had his report-back yet, Al already carries the better Peña intro, and Posner ignored a direct cold note on 2026-04-02. | Al replies to message 1 and the Peña intro resolves. | Not before 2026-11-16. |

The contact files for Xu, Collazo and Tscherednikov now carry a "DRAFT WITHDRAWN" section, with `next_touch` cleared. The old texts in `areas/network/connect/drafts/2026-10-06.md` are superseded by the 2026-10-10 sections in each contact file. Don't send from the 10-06 drafts file.

## Sourcing

The 10-06 pass entered 4 people: Youngberg, Xu and Collazo from the queue, plus Tscherednikov sourced. Tier split: associate 4, md 0, which is inside the quota. This revision ran three more public searches: shu.edu S&T alumni in 2024-25 seats, SMIF alumni at bulge brackets, and Hall Street Fund alumni pages. The only person they surfaced is Youngberg, who is already in the CRM. **Net-new this revision: 0.** The real constraint hasn't changed: SHU's public surfaces are mined out for junior markets seats, and the next junior names will come from Kenneth's own 1st-degree export (the `linkedin_graph gap --markets` list), not the open web.

## Kenneth's actions, in order

1. **Mon 10-12, about 4 minutes:** send messages 1 and 2 on LinkedIn, then the Thayyar email from `connect/drafts/2026-10-10.md`. Check for a bounce on the 09-21 send first, because the address is pattern-built.
2. **Tue 10-13:** the Salvato email.
3. **Fri 10-16 after 3pm:** Youngberg. Add the one-line swap first, but only if the April call did happen.
4. **Tue 10-27:** Steck. Any time before 11-10, ask the Stillman Exchange editor about an alumni-path feature. The answer decides Steck's follow-up, not his first touch.
5. **Three 30-second answers that unlock three drafts:** where you know Alan Xu from, and whether he got a Primerica pitch; Alyssa Collazo's school; Paul Tscherednikov's product and school.
