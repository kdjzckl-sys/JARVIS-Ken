# Bezos lens — round 1

**Restatement:** Keel is a standalone web app at $20–50/month for founders and solo execs with no human EA. Overnight it reads their mail and calendar, then pushes a morning queue of already-drafted actions (a reply, a calendar move, an invoice nudge) for them to approve, hold or kill. Nothing sends without their tap.

## Through this lens

**1. The press release, in the customer's words.** The PR/FAQ process in *Working Backwards* (Bryar and Carr, 2021) starts by writing the release that announces the finished product. Here is the best draft this pitch supports (mine, not a quote from anyone):

> **Keel clears a founder's morning in two minutes.** At 7:40 every morning, Keel sends you the handful of things waiting on you, already drafted: the investor who needs the data room, the review that clashes with your dentist, the invoice twelve days late. Tap approve, hold or kill. Nothing goes out until you do.

The benefit is something the customer feels, not a feature the company is proud of. The prototype's result screen ("You made 5 decisions in X s… Nothing left running in the background") is relief a founder would recognize. But the release has no real customer to quote. No founder or solo exec has been spoken to about this version (FACTS §7), so the only people it could quote are an invented one (Rae Calder in the prototype) and Kenneth. A customer forwards a release that is news to them, and this paragraph is close to what Cora already markets at $20/mo (a twice-daily brief and drafted replies, "your $150,000 chief of staff") and to what Google CC emails every morning as "Your Day Ahead" (FACTS §1a, §1b).

**2. The need that won't change in 10 years.** Two constants sit under this pitch, and both are real. Founders will always have more roles than attention, and they will always want nothing sent in their name that they didn't OK. The Instinct incident, where an assistant sent an email without checking and "broke her trust," shows what breaking the second one costs (FACTS §4). Following the 2012 re:Invent "what won't change" framing, the approve/hold/kill queue is built on that second constant, and the first is paid for today: 502,800 US executive assistants earn a median $70,310 (FACTS §1c). This question passes.

**3. Customers or competitors?** Neither. The pitch is obsessed with its founder. The problem statement is a quote from Kenneth's own system brief, the evidence is his own notes, and "What they do today" and "Why now" are both UNKNOWN (PITCH.md). The 2016 "Day 1" letter warns against managing to a proxy, and the proxy for the customer here is the founder. Even on him, the push evidence is weak: 621 auto-generated briefs, 1 of 43 daily notes with human writing, and 356 items still waiting to be routed on 10-28 (FACTS §5). The pitch's one competitor claim, "Every assistant waits for you to ask," is contradicted by FACTS §1b: Pulse, Google CC and Copilot in Outlook all push without being asked.

**4. The flywheel.** The only loop I can find runs inside each user. Every approve, edit or kill can improve the drafts, a higher approval rate earns more trust, and more trust means more gets delegated. That loop is real but small. It doesn't make the next customer any cheaper to win or serve, and Fyxer already runs it across 180,000+ users (FACTS §1a). The cost side of an Amazon-style flywheel runs backwards here. The only measured cost is about $1,970/mo for one JARVIS user, against a $20–50 price, and the category leader collects about $7.9/user/mo in practice (FACTS §1a, §2c). The acquisition side has no working channel on record: the founder-account posts log has no rows and 0 impressions, and nobody has confirmed the Keel carousel was posted (FACTS §5). That comes close to the instant-PASS pattern where every customer costs the same to win and serve, forever.

**5. One-way or two-way door?** The test is a two-way door. Showing a one-page PR/FAQ to ten founders takes days and leaves nothing to unwind, and under the 2015 letter's Type 2 rule that gets decided fast. The ask is not a two-way door. PITCH.md asks for build time across research, build, testing, security, compliance, UI/UX and brand. A product that sends mail for its users needs Gmail send-level scopes and an annual CASA security assessment (reported at $540 up to $15K–75K, tier unconfirmed, FACTS §2c), so it is a commitment of months. The low bar applies to the test, not to the build.

**What the user sees in the prototype.** I read the source. Four of the five cards are things shipped products already do. The investor reply, the candidate's next-step reply and the panel decline are drafted emails (Fyxer, Cora, Google CC), and the clash reschedule is what Copilot in Outlook does (FACTS §1a, §1b). The fifth card, the $4,800 invoice nudge, is the most distinctive one, and it needs an accounting connector the pitch doesn't include (FACTS §6). The "Still open in your head" role-tab strip is the one new idea on screen, and no customer has been asked whether grouping by role is worth paying for.

## The deciding reason

A press release a customer would forward has to tell them about something they don't already have, and this one doesn't. Its headline claim ("every assistant waits for you to ask") is contradicted by the shipped products in FACTS §1b. Four of the five prototype cards are drafts and reschedules those products already produce, and the fifth needs a connector the pitch leaves out. The release has no real customer to quote because no founder has been asked, and the one user's own data (621 pushed briefs, 356 items unrouted) doesn't yet show push closing any tabs. The need is durable and the test is cheap, but on this evidence I wouldn't put time into the build the pitch asks for. The PR/FAQ test below is the way to overturn this vote.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "Keel is a standalone web app at $20-50/month for founders and solo execs with no human EA. Overnight it reads their mail and calendar, then pushes a morning queue of already-drafted actions (replies, calendar moves, nudges) to approve, hold or kill, and nothing sends without their tap.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'Every assistant waits for you to ask. I'm building one that doesn't.'; 'What they do today. UNKNOWN'; 'Why now. UNKNOWN'",
    "FACTS.md §1b: ChatGPT Pulse (overnight cards, flags important email), Google Labs CC (daily 'Your Day Ahead' brief, drafts emails) and Copilot in Outlook (background triage, reschedules conflicts) already push without being asked",
    "FACTS.md §1a: Cora offers a twice-daily brief and drafted replies from $20/mo; Fyxer drafts replies at $30-50 for 180,000+ users and collects about $7.9/user/mo in practice",
    "FACTS.md §3.1: Pragmatic Jamie, a $12/mo assistant that took action on email, shut down because too few users would pay for it and actively use it",
    "FACTS.md §7: no conversation with a founder or solo exec about this version is logged",
    "FACTS.md §5: 621 auto-generated briefs vs 1 of 43 daily notes with human writing; 356 inbox items pending routing on 2026-10-28",
    "FACTS.md §2c: JARVIS measured at about $1,970/mo for one user, against a $20-50 price",
    "FACTS.md §5: the founder-account posts log has no rows and 0 impressions; the Keel carousel was never confirmed posted",
    "prototype: five cards (investor reply, calendar-clash move, invoice nudge, candidate next-step reply, panel decline); four are drafted replies or a reschedule that FACTS §1a/§1b products already do, and the invoice card needs an accounting connector PITCH.md doesn't name (FACTS §6)",
    "prototype: the result screen ('You made 5 decisions in X s... Nothing left running in the background') states a benefit the customer feels, credited in Q1"
  ],
  "falsifier": "At least 4 of 10 founders or solo execs with no human EA, shown the one-page PR/FAQ and the prototype, say unprompted that they would pay $20+/mo or switch and name what they would stop using, and at least 2 of those 4 already use or have tried Cora, Fyxer, Superhuman, Google CC or Copilot and name something Keel does that those don't.",
  "kill_condition": "By 2026-11-28 (the kill check already recorded in projects/keel.md), the idea is dead if fewer than 4 of 10 target founders shown the PR/FAQ say unprompted that they'd pay or switch and name what they'd stop using, or if the PR/FAQ hasn't been put in front of 10 target founders at all.",
  "test": "Within 14 days, write the one-page PR/FAQ: a headline, a first paragraph, an FAQ that answers 'How is this different from Cora, Fyxer and Gmail's own daily brief?', and a customer-quote slot left blank. Kenneth shows it, with the prototype, to 10 founders or solo execs with no human EA who aren't friends of the project. Before showing anything, ask what they do today for inbox and calendar; that fills PITCH.md's UNKNOWN. Pass: at least 4 of 10 say unprompted that they'd pay $20+/mo or switch and name what they'd stop using, and the release's customer quote is then filled verbatim with one of their sentences. Kill: 1 or fewer.",
  "changed": false,
  "new_evidence": ""
}
```
