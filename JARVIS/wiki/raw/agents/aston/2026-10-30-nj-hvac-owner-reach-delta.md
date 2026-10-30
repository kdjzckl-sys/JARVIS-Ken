---
agent: aston
query: "Off Mercedes 2026-10-27-nj-hvac-owner-reach (latest Mercedes brief, unchanged since 10-27). Pick the single highest-fit gap and draft a LinkedIn post + 2 cold outreach variants (conservative + assertive) for ops-heavy owner-run NJ HVAC/plumbing shops. DELTA ONLY: slug already in state 10-27"
date: 2026-10-30
platform: LinkedIn (personal profile, hand-posted) + Phone (Kenneth's own handset)
audience: Owner and licensee of record of a 3-7-tech HVAC or plumbing shop in the NJ 8 ex-Hudson counties, whose published shop number is a wireline or VoIP line someone else often answers
offer: "Free 20-minute call: October's Local Services lead list matched against the shop's own call log. Paid step behind it: the $2,499 Diagnostic, named only if asked"
cta: "Post: comment LEADS. Call A: a yes to the email, or a slot. Call B: Fri 11/6 4:30pm or Sat 11/7 11am, booked on the call. Gatekeeper: a callback time, never a transfer"
angle_picked: "Angle 1, 'October's list' (November re-cut of the 10-27 'Call from Google' post, no deadline line). Hand-post Mon 11-2 6:30am"
angle_alternates: "Angle 2 = 10-27 Angle 3 'Two bills', unchanged: post it Mon 11-2 instead if the 10-27 Angle 1 already went up. Angle 3 = 10-27 Angle 2 'retired badge', unchanged: spoken answer to 'we're Google Guaranteed'"
source_brief: JARVIS/wiki/raw/agents/mercedes/2026-10-27-nj-hvac-owner-reach.md (gap #1 LSA charge blindness, Tooling MISSING, pain 4)
prior_output: JARVIS/wiki/raw/agents/aston/2026-10-27-nj-hvac-owner-reach.md (this file is a delta against it; everything not restated here stands)
---

# NJ HVAC/plumbing: Saturday dial sheet + November post (delta vs 10-27)

Platform: LinkedIn, Kenneth's personal profile, hand-posted. Phone from Kenneth's own handset.
CTA: Post, comment LEADS. Calls, a booked Fri 11/6 or Sat 11/7 slot, or a callback time from whoever answers.
Offer: October's Local Services lead list matched against the shop's call log, free, 20 minutes. Behind it, the $2,499 Diagnostic.

**Delta, not a fresh campaign.** The Mercedes brief hasn't changed since 10-27 01:23, and aston already shipped the full pack against it at 12:56 the same day. Gap #1 is still the pick for the same reasons (gap #2 isn't sold; gap #3 is #1 on weaker footing). What changed is the calendar and what didn't happen. As of Fri 10-30 18:05 ET:

1. **Friday's 7:15-8:30am window passed with 0 HVAC dials on tape.** `areas/sales-trainer/ground-truth/calls.jsonl` is still 99 rows with 0 HVAC/plumbing rows. Saturday 10-31 8:00-9:15am is the only window left this week.
2. **bmw's LSA sweep never ran.** bmw's runs since 10-27 are NJ/NY accounting (10-28) and hedge fund S&T (10-30). Under the 10-27 rule that sends every row to Variant A, so the B/A test can't run tomorrow. **This pack fixes that:** Variant B now qualifies LSA on the call, which needs no sweep.
3. **Nothing shows the 10-27 Angle 1 post went up.** `areas/content/auctus/performance.jsonl` has no entry after 2026-04-05. Its "before it closes Saturday" line goes false tomorrow, and posting it Saturday breaks the Mon-Thu marketing rule. It's retired. Angle 1 below replaces it for Monday.
4. **physical_address is still null** (chairman 10-30, day 30), so the 9 HVAC cruise emails stay blocked. The two hand-sent post-call emails in the 10-27 pack are unchanged and still pass human_voice.

## Audience

Unchanged from 10-27. The owner of a five-truck heating and plumbing shop in Bergen, Passaic or Morris County, 40 to 58, licensee of record, on the tools from 7am. The number on the van is a landline or VoIP line, so whoever's near the desk answers it, or nobody does. New this week: October is over. If the shop runs Local Services ads, the first full month of charges under the October 1st rule is now sitting in its lead inbox, and nobody at the shop has lined it up against the phone log.

Dominant emotion: low-grade suspicion about what Google billed. Avoidance game. Frame: "Google knows which of your missed calls it charged for. Your phone doesn't."

## Angle 1: "October's list" (LEAD, LinkedIn, Mon 11-2 6:30am)

> October was the first full month Google could bill you for a Local Services call nobody answered.
>
> Your phone can't tell you which ones.
>
> Local Services calls come in through a Google forwarding number, so when you pick up you hear "Call from Google" before the customer says a word. Miss one and nothing on the phone says it was Google's.
>
> The rule since October 1st: a business-hours Local Services call nobody answers can be charged as a lead once the caller has held on past 20 seconds. One exception: a caller who never presses a key on a press-1 menu isn't charged.
>
> The lead inbox in your Local Services account is the only place that marks which calls were Google's. Start there. Then look for each number in your phone log.
>
> Comment LEADS and I'll send the four steps.

## Angle 2: "Two bills" (10-27 Angle 3, unchanged)

Text as written in the 10-27 pack. It has no date that expires. Post it Mon 11-2 instead of Angle 1 **only if** the 10-27 Angle 1 did go up this week, because the two share the "Call from Google" hook and readers.

## Angle 3: "The retired badge" (10-27 Angle 2, unchanged)

Text as written in the 10-27 pack. Its main use this week is on the phone: Kenneth's answer when an owner says "we're Google Guaranteed" (see Variant B).

## Why these work

- **Angle 1: the field the reader watches vs the test the rule applies (les-00032).** The owner watches the phone's missed list. Google charges off a different record, and only the lead inbox can join the two. The failure is a missing marker on the phone, not the owner. **Loss aversion** on a charge they can look up in their own account, with no dollar figure we can't source. The press-1 line is the rule-quoted negative case (les-00034). It shows the post read Google's notice and doesn't overclaim. The hook is a past fact ("October was the first full month"), so the post doesn't need a deadline to work and stays true all November. That's the reason it replaces the Saturday version and doesn't just get re-dated.
- **Angle 2: reversing where you start.** Carried from 10-27: the carrier bill can't do the check, and Google's side can. **Commitment** via a one-word comment.
- **Angle 3: correcting an operating assumption the reader can check in a minute (les-00031).** Carried from 10-27.

## Recommended pick

**Lead: Angle 1** ("October's list"), Mon 11-2 at 6:30am. It's the only angle that uses the fact that changed this week (October closed), and the LEADS DM lands people in the 11/6 and 11/7 call slots.

**Why Monday and not Tuesday:** Tue 11-3 is Election Day, and the 6:30am feed will be politics. That's a judgment call, not a measured result. Thu 11-5 is the fallback. Check either against the CMO plan before booking.

**Alternate-use:**
- **Angle 2:** the Monday post if the 10-27 Angle 1 already ran. Otherwise it's the pinned first reply under Angle 1, cut to its first three lines.
- **Angle 3:** spoken objection answer on Variant B. Post it later for shops that aren't on Local Services, never in the same week as Angle 1.

**LEADS reply (DM):** the 10-27 four steps, unchanged. Start from the Local Services lead list, then find each number in the phone log.

## Cold outreach: Saturday 10-31 dial sheet

**Window:** Sat 10-31, 8:00 to 9:15am. 23 rows in 75 minutes is about 3 minutes a row, which works when most rows are no-answers. Dial order is Mercedes's: first the 2 reach≥3 rows on wireless prefixes and the shop with an owner-answered review, then the rest of the reach≥3 rows, then everything else. No voicemail on the first pass.

**Routing (changed):** there's no sweep, so route by row number. **Odd rows get Variant B, even rows get Variant A.** B asks the LSA question before it mentions the rule, so the 10-27 rule ("never read the LSA rule to a shop it may not apply to") still holds.

**Log every row:** `owner` / `gatekeeper+time` / `voicemail` / `no answer`, line type, and on B rows `lsa_said: yes / no / unsure`. Log in /dial as each call ends, not after the window.

### Gatekeeper: one line for every row tomorrow

Without a sweep, every row is `lsa: unknown`, so every gatekeeper gets the 10-27 unknown line, re-dated for a Saturday:

> "Hi, it's Kenneth Lionel. Is [first name] around, or out on a job? It's about the calls the shop misses while everyone's out. When's the best time to catch [first name], next Friday before 8 or Saturday morning?"

The 10-27 follow-ups stand: give the number if they ask, still ask for the time, and dial it. Never ask for a transfer. Take one if offered.

### Variant A, conservative: "what happens to that call?" (even rows, unchanged)

**Owner:**
> "Hi [first name], Kenneth Lionel with Auctus. Quick one. When you're on a job and the shop phone rings, what happens to that call?"

Listen. Then:

> "I do a free twenty-minute call where we pull October's missed calls off your own phone log, the ones during business hours, and how long each one took to get a call back. You keep the number either way. Want me to email you the details, or grab a time now?"

- **Yes, email:** "What's the best address?" Then Email A (10-27 pack), same day, by hand.
- **Yes, a time:** "Friday the 6th at 4:30 or Saturday the 7th at 11?" Then Email B (10-27 pack).
- **"We don't miss calls":** "Then it's a short call and you've got it on paper. Friday or Saturday?"
- **"Jobber / the answering service handles it":** "Good. The number tells you whether it's catching them. That's all the call is."
- **"What do you sell?":** "If the number's bad, a Diagnostic that fixes the callback side. It's $2,499, and only if the number says it's worth it."

### Variant B, assertive: "ask first, then the rule" (odd rows, rewritten)

**Owner:**
> "Hi [first name], Kenneth Lionel with Auctus. Quick one. Do you run Google's Local Services ads, the pay-per-lead ones at the top of the search page?"

**Yes** → log `lsa_said: yes`, then:

> "Since October 1st, Google can bill you for one of those calls when nobody picks up during business hours and the caller holds on past twenty seconds. Your phone doesn't mark which missed calls were Google's. Do you know how many you paid for in October?"

Listen. Then:

> "Twenty minutes, Friday the 6th at 4:30 or Saturday the 7th at 11. Have your Local Services lead list and your phone log open, and you leave with the count and how long each callback took. Which works?"

**No** → log `lsa_said: no`, then go straight to A's question:

> "Then it's the shop phone. When you're on a job and it rings, what happens to that call?"

Then Variant A's close and objections, word for word.

**"Not sure / my office manager handles that"** → log `lsa_said: unsure`, go to A's question, and add one line before the close: "If you are on them, have your office manager pull October's lead list too."

B-only objections (10-27, unchanged):
- **"Send me something":** "Sure. I'll hold Friday at 4:30 while you look." Then Email B.
- **"We answer everything":** "Then the list shows zero and you've spent twenty minutes. Friday or Saturday?"
- **"We're Google Guaranteed":** "That badge was retired last year. It's Google Verified now. Are you still running the ads?" Yes keeps B. No goes to A's question.
- **"That's not what my rep told me":** "It's in Google's advertiser notice. Unanswered business-hours calls over twenty seconds are billed, and a caller who never presses a key on a phone menu isn't. Your lead inbox will show it either way."

## Constraints that shaped the draft

- **Delta only.** Gap pick, offer, both emails, the four-step DM and the kill logic are carried from the 10-27 pack, not re-derived. The Mercedes brief didn't change, so no gap was re-ranked.
- **No deadline on the post.** The 10-27 hook relied on "before it closes Saturday." October has closed, and nothing true replaces that deadline in November. The LSA lead-inbox retention window is unsourced, so a "before the list disappears" line would be invented. The post rests on the past fact instead.
- **Qualify before the claim.** The 10-27 rule kept the LSA rule away from shops that may not run LSA, keyed on a sweep that never ran. The in-call question carries the same guard without the sweep. "Pay-per-lead ones at the top of the search page" is Mercedes's own description of the Sponsored unit [Mercedes 10-27, src 8], so no new fact.
- **No claim about caller ID.** Unchanged: copy says nothing on the phone marks the call as Google's, and never says what number shows.
- **"Held on past 20 seconds," "business hours," "press-1": the same rule text as 10-20 and 10-27.** Not re-opened this run (SERoundtable re-read 10-20). The post introduces no new external fact.
- **No pronouns for owners or gatekeepers.** [first name] throughout.
- **No prospect names, carrier mix or the UK 93% in copy.** Internal-only, as in 10-27.
- **Copy-only run.** No visual, no design skill loaded.

## Gates (run 2026-10-30)

- **`bin/slop/score.py`, Angle 1: 0.0, no tells.** The first pass scored 89.5 on structure alone (sentence-length CV 0.378 against 0.45), the same failure as the 10-27 first pass. Re-cut for rhythm: two sentences merged, "Start there." split out, and "One exception:" restored from 10-27. No claim changed. FK 6.3.
- **`bin/slop/score.py`, Variant B (all spoken lines): 0.0, no tells.** FK 4.7.
- **`bin/outbound/human_voice.py`:** not re-run. Emails A and B are unchanged from 10-27, where they passed 2 of 2.
- Angles 2 and 3 are unchanged, so their 10-27 scores (0.0) stand. Call scripts are spoken, so they're scored for tells only, not gated.

## VERIFY before dial / post

1. **Lead inbox shows the caller's number on a missed, charged call** (10-27 VERIFY #3, still open). Angle 1's last paragraph and the DM depend on it. Confirm on any LSA account or a screenshot before the first LEADS DM goes out, which is Mon 11-2 at the earliest.
2. **Was the 10-27 Angle 1 posted?** No registry entry. If yes, Monday is Angle 2, not Angle 1. Either way, run `bin/loops/log-post.ps1 register` when it goes up. The registry has nothing after April, which is why the lessons ledger still has 0 [GT] lessons.
3. **Kill-date conflict.** Chairman 10-30 says the HVAC owner-pickup check "expires Oct 31, KILLED BY DEFAULT without logged dials." That's the 10-20 test. Mercedes's 10-27 falsifier, which this pack runs, checks on **2026-11-07** after 20 logged dials. There are three windows left (Sat 10-31, Fri 11-6, Sat 11-7) and 0 dials so far, so tomorrow has to log at least 10 for the 11-07 read to mean anything.
4. **`lsa_said` is self-report, not the sweep.** An owner's "yes" counts toward Mercedes's 4-of-23 LSA threshold. A "no" or "unsure" doesn't count against it until bmw's sweep agrees.
5. **Call-log adapter** (10-27 VERIFY #4): needed by Thu 11-5 for the 11/6 call, or the count is done by hand on a screen share.
6. **Calendly:** Fri 11/6 4:30pm and Sat 11/7 11:00am still need setting by hand (chairman 10-30: Calendly still 401).

## Kill condition

**Kill condition:** unchanged from 10-27. Under 3 owner pickups in 20 logged dials, counting callbacks at the gatekeeper's time, means owner-reach by phone is dead for this ICP and the campaign moves to email-first. If under 4 of 23 are LSA advertisers (sweep or owner yes), Variant B and Angles 1 and 2 drop to fallback. Copy-specific, new: if fewer than 2 of the first 8 Variant B owners say yes to the LSA question, B's opener is wasting the first ten seconds of every call, and all rows go to A.
**Kill check:** 2026-11-07

## Sources

Accessed 2026-10-30. No external source re-opened this run. Every external fact is carried from the 10-27 pack and Mercedes 2026-10-27.
1. **Mercedes 2026-10-27-nj-hvac-owner-reach.** JARVIS/wiki/raw/agents/mercedes/2026-10-27-nj-hvac-owner-reach.md. Gap #1, "Call from Google" forwarding [its src 5], Sponsored unit [its src 8], falsifier.
2. **Aston 2026-10-27-nj-hvac-owner-reach.** JARVIS/wiki/raw/agents/aston/2026-10-27-nj-hvac-owner-reach.md. Variant A, emails, DM, objections.
3. **Google Local Services, "Manage leads and jobs."** https://support.google.com/localservices/answer/6224859. "Call from Google," forwarding number, lead inbox (via Mercedes).
4. **LSA billing rule (2026-10-01, 20 seconds, press-1 exception):** Search Engine Roundtable, https://seroundtable.com/google-lsa-missed-subsequent-calls-41940.html. Re-read 2026-10-20.
5. **Internal state, read 2026-10-30:** `areas/sales-trainer/ground-truth/calls.jsonl` (99 rows, 0 HVAC), `areas/content/auctus/performance.jsonl` (last entry 2026-04-05), bmw brief list, chairman 2026-10-30 executive brief.
