# Paul Graham lens — round 1

**Restatement:** Alt. Ego is a free web app for ambitious 18-24-year-olds that reads their archetype, turns it into a 90-day plan, and (planned, not yet built) puts that plan in front of a peer "House" that holds them to it, with a shareable Origin Card as the growth loop.

## Through this lens

Function: users and where the idea came from. Sources: "How to Get Startup Ideas" (2012), "Schlep Blindness" (2012), "Do Things That Don't Scale" (2013), "Startup = Growth" (2012), "Frighteningly Ambitious Startup Ideas" (2012).

**1. Organic or sitcom?** It's mixed, and it leans sitcom where it counts. The roots are partly organic. Kenneth is in the target group (CLAUDE.md §1 lists philosophy, psychology and high-performance goals), and the wiki traces the engine to his own earlier Jungian/astrology prototype (`wiki/pages/entities/alt-ego.md` line 135). But "How to Get Startup Ideas" puts the test in the founder's own urgent use, and nothing on file shows Kenneth using Alt. Ego to hold himself to anything. His own non-negotiables are "unverifiable" after "14+ days of blank journal" (FACTS §5), and the accountability world can't hold anyone because it isn't multi-user (FACTS §6). Unknown: whether he opens it weekly.

**2. Who is the user, and do they want it badly enough to put up with a bad v1?** PITCH.md gives a demographic ("ambitious 18-24 year-olds into self-development") with size and current spend `UNKNOWN`, and no named person. The measured signals of wanting it are all zero: 15 intake starts, 6 completes (test sessions included), 0 waitlist, 0 fit-check submits, 0 feedback notes (`dashboard/latest.json`). The shape is the wide-and-shallow one the essay warns about: three worlds for a whole age cohort, not one thing a small group needs now.

**3. What do they use today, and why switch?** They use free type tests (16Personalities, 1.58B+ tests), habit trackers, group chats and ChatGPT (FACTS §1). The landing page names these substitutes itself. The part of Alt. Ego that works today is the read, which is the free substitute's job, and it takes about 25 measured minutes against a promised 10 (FACTS §5). The one place FACTS shows real follow-through pull is a narrower, lower-friction product: Tomo, an accountability coach over text with 10,000+ paying users in about 3.5 months (company claim, FACTS §1). Nothing shows a user who feels the gap between quiz, tracker and chat badly enough to switch to this.

**4. Is there a schlep that scares others off?** Yes, and it's untouched. The real schlep is Brotherhood: matching strangers into Houses, verifying proof, moderating groups of young men, and solving cold start. That would count for the idea. But the House card prints a hardcoded "47 active members. House standing: rising." for every user (`alt-ego-app.html` lines 6190, 12111), and `server/routes/` has no House, feed or multi-user route (FACTS §6). The schlep actually done (the deterministic engine, 51.1% top-1 on a synthetic benchmark, e2e tests) is engineering on the commodity part, and it scares no one off.

**5. Can he get the first 10 users by hand in two weeks?** The route exists on paper: his own Story, 30 one-to-one texts, then the Seton Hall group chats he's already in (GOLDEN-GTM §3d). That's enough to reach 10. But the friends beta has been live since 10-04 with the tracker row blank and no confirmed non-test user (FACTS §5, §7), and his other send-it-yourself channels sit at zero: 41 reels rendered and 0 posted, 126 VC drafts and 0 sent (FACTS §5). Also, the planned ask is "post yours," which recruits people to share a quiz card, not people who need a House.

**6. What weekly growth metric would show it's working?** The plan tracks share rate and card k (GOLDEN-GTM §5). Those measure whether a personality card spreads, which Wrapped's 2022 types and 16Personalities already proved. They don't measure whether anyone wants the product. Per "Startup = Growth," the metric should track the value claimed: weekly users who come back for a second week and log a plan or proof action. That can't be measured today, because D1/D7 retention isn't confirmed queryable (FACTS §7), and its baseline is effectively zero.

## The deciding reason

Through this lens, nobody in particular wants this badly. The pitch names a demographic, not a user. Every voluntary pull signal in the funnel is zero. The only part that works is the commodity read that the landing page itself says leaves people stuck, while the part that makes it different, Brotherhood, is a hardcoded member count. That fits the tarpit pattern (social goal-setting and accountability: 43 Things, Pact, tbh shut for "low usage", FACTS §3), and there's no stated why-now to set this attempt apart. "Frighteningly Ambitious Startup Ideas" ends by noting that big things are usually reached from deceptively small starts, not head-on, and the proposed 14 days aims at whether a quiz card spreads, not whether ten people need the product, so even a pass wouldn't answer this seat's question.

Asked directly: would Kenneth use it himself this week, and who are the ten people he'd hand it to first? Neither answer is on file.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "Alt. Ego is a free web app for ambitious 18-24-year-olds that reads their archetype, turns it into a 90-day plan, and (planned, not yet built) puts that plan in front of a peer House for accountability, with a shareable Origin Card as the growth loop.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "PITCH.md: 'Who has it. Ambitious 18-24 year-olds into self-development... How many, and what they pay today: UNKNOWN.' A demographic, no named user",
    "os/altego/dashboard/latest.json: 7-day funnel 42 landing views, 15 intake starts, 6 completes (test sessions included), 0 waitlist, 0 fit-check submits, 0 feedback notes",
    "FACTS.md §5: friends-beta tracker has no counts; the 2026-10-05 row is blank. §7: no non-friend user confirmed, D1/D7 retention not confirmed queryable",
    "prototype: alt-ego-app.html lines 6190 and 12111 print a hardcoded '47 active members. House standing: rising.' for every user; FACTS.md §6: server/routes has no House, feed or multi-user route",
    "FACTS.md §1: 16Personalities 1.58B+ free tests. The working part of Alt. Ego (the read) is the substitute its own landing page says 'reveals you, then it's done with you'",
    "FACTS.md §1: Tomo, an accountability coach over iMessage, 10,000+ paying in about 3.5 months (company claim). Follow-through pull shows up in a narrow, low-friction form, not in this one",
    "FACTS.md §3: 43 Things closed, Pact shut down, tbh shut for 'low usage'. PITCH.md: 'Why now. UNKNOWN.'",
    "FACTS.md §5: page says about 10 minutes, measured intake about 25 minutes. 41 reels rendered and 0 posted, 126 VC drafts and 0 sent"
  ],
  "falsifier": "Evidence that a narrow group wants it urgently: 3 or more of 10 hand-delivered users in one segment keep logging proof unprompted into their second week, or any user pays or pre-orders, or a named group turns out to already be hacking this by hand (a team or club chat doing type plus public proof). Kenneth logging his own non-negotiables through the product daily for 14 days would also answer the organic-origin question in its favor.",
  "kill_condition": "By 2026-11-06, fewer than 5 users outside Kenneth's friends and test sessions have come back for a second week and logged a plan or proof action (by event log), whatever the Origin Card share rate is. If so, Alt. Ego has no user pull and should not hold the biggest-bet seat.",
  "test": "Pick one narrow segment Kenneth is part of (e.g., the athletes he trains with, or Hall Street Fund members). By 2026-10-15, hand-deliver the live beta one-to-one to 10 named people and run their House by hand in a single group chat: Kenneth posts each person's plan and checks proof daily, with no new code (concierge Brotherhood). Pass: by 2026-10-22, at least 3 of 10 are still posting proof unprompted in week 2, or ask when the real Brotherhood ships. Kill: 2 or fewer.",
  "changed": false,
  "new_evidence": ""
}
```
