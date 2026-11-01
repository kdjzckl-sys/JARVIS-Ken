# Graham lens — round 1

**Restatement:** Keel is a prosumer web app ($20–50/user/mo) for founders and solo execs with no human EA. It reads their mail and calendar overnight and pushes a morning queue of already-drafted decisions (a reply, a calendar move, an invoice nudge) for them to approve, hold or kill, and nothing goes out without them.

## Through this lens

**1. Organic or sitcom?** It's half and half. The *problem* is organic. Kenneth wrote it about himself ("the ones he isn't currently touching keep running as background tabs", PITCH.md), and he has measured his own ritual failure: 1 of 43 notes with human writing, 0 weekly reviews (FACTS §1d). The *user and the decisions* are made up, though. The prototype's persona, "Rae Calder", has an investor partner, a board meeting, a design candidate and a $4,800 overdue invoice (prototype, DECISIONS array), and none of those is in Kenneth's week (FACTS §5: Auctus has zero paying clients, so there are no invoices to chase). *How to Get Startup Ideas* warns about exactly this: an idea that sounds plausible because the founder imagined the user instead of noticing one.

**2. Who, exactly, and how urgently?** The pitch's user is "Founders and solo execs who run several roles with no human EA" (PITCH.md). That's a category, not a person. FACTS finds no primary count of this buyer (§2a) and "any conversation with a founder or solo exec about this version. None is logged" (§7). Urgency is unknown. Tolerance for a bad v1 is also unknown, and it is structurally low in this category. A weak draft under your own name costs you, and FACTS §4 records an Instinct user who said an unchecked send "broke her trust". The essay asks for a few people who want something urgently, and the pitch shows none.

**3. What do they use today, and why switch?** The pitch says `UNKNOWN`. FACTS §1 fills it in. Fyxer drafts replies for 180,000+ users at $30–50. Cora sends a twice-daily brief with drafted replies at about $20. Google CC emails a daily "Your Day Ahead" brief and drafts. Copilot in Outlook triages and reschedules in the background for a $21 add-on. The pitch's two claims, push-not-prompt and an approve queue, are already shipping at or below its price. No reason to switch has been shown, and Fyxer's realized ~$7.9/user/mo against a $30–50 list (FACTS §1a) suggests users downgrade even with the category leader.

**4. A schlep that scares others off?** There's a real schlep: Google's CASA review for send scopes, trust, and draft accuracy (FACTS §2c). But funded incumbents have already crossed it (Fyxer, Cora, Superhuman). Here it protects them and raises the cost for Kenneth, so it doesn't leave the field open the way *Schlep Blindness* describes. The cross-role "tabs" view in the prototype is the only thing the incumbents don't foreground. Nothing in PITCH or FACTS shows that a user wants it separately from inbox triage.

**5. First 10 users by hand in two weeks?** No route is named. Every channel Kenneth has pointed at operators or founders has come back at zero (FACTS §5): 53 Auctus connects with 0 booked, 7 cold emails with 0 replies, free call slots with 0 bookings, the WARRANT/MUSTER founder posts log empty, and the Keel carousel never posted. The one channel that works, LinkedIn-opened networking (89/213), reaches finance professionals, not EA-less founders. *Do Things That Don't Scale* asks for exactly this kind of hand-recruited list, and it doesn't exist yet.

**6. Weekly growth metric?** At this stage, the metric is the number of named target users who ask to keep using it. After a v1, it's weekly active approvers who clear the morning queue on 5 or more of 7 days (projects/keel.md's own Phase-1 bar, FACTS §5). *Startup = Growth* says 5–7% a week on that. Right now there's no baseline at all.

**Asked of Kenneth directly: would you use it yourself, this week?** The repo says probably not. JARVIS already pushes to him, and the queue piles up: 621 auto-generated briefs, 356 inbox items pending routing, and 22 loops needing attention on 10-28 (FACTS §5). JARVIS's inbox is an internal routing queue, not an approve/hold/kill queue, so this is an analogue, not proof. Still, it's the one measured user, and he isn't clearing what gets pushed to him.

## The deciding reason

The pitch names no one who wants this badly. The persona is invented, "what they do today" is `UNKNOWN`, and no conversation with a target founder is logged. It enters a category where 180,000 people already use Fyxer and Google, Microsoft and OpenAI ship the same morning push. When a crowded, well-funded category already exists, this lens needs the pitch to show a narrow group that is urgent, reachable, and badly served by those incumbents. Instead it shows a broad group, no route to the first 10, and a founder whose own pushed queues go uncleared. Changing user, channel and price after the 0-of-12 title-agency gate (PITCH.md) didn't add any new evidence of pull.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "Keel is a $20-50/user/mo prosumer web app for founders and solo execs with no human EA that reads mail and calendar overnight and pushes a morning queue of already-drafted replies, calendar moves and invoice nudges to approve, hold or kill, with nothing sent unless approved.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'What they do today. UNKNOWN' and user defined only as 'Founders and solo execs who run several roles with no human EA'",
    "FACTS.md §7: 'Any conversation with a founder or solo exec about this version. None is logged in the repo'",
    "FACTS.md §1a: Fyxer 180,000+ users at $30-50, realized ~$7.9/user/mo; Cora $20 twice-daily brief with drafted replies",
    "FACTS.md §1b: Google CC daily brief with drafts (2025-12-16); Copilot in Outlook background triage and rescheduling, $21 add-on",
    "FACTS.md §5: Auctus 53 connects / 0 booked; 7 cold emails / 0 replies; founder-account posts.csv has no rows; Keel carousel never posted",
    "FACTS.md §5: JARVIS 621 auto-generated briefs, 356 inbox items pending routing, 22 loops needing attention on 2026-10-28",
    "prototype: persona Rae Calder (investor partner, board meeting, design candidate, $4,800 invoice) is invented and does not match Kenneth's own week",
    "FACTS.md §3: Pragmatic Jamie, the closest product at $12/mo, shut down because too few users would pay and actively use it"
  ],
  "falsifier": "A written list of 10 named founders or solo operators with no human EA, of whom at least 3, after a hands-on look at the prototype, ask to keep using it or ask when it ships; or evidence that a narrow named group is already hacking a workaround (paying a VA or Fyxer/Cora and complaining it waits for them). Kenneth himself clearing a hand-run Keel queue from his own inbox on at least 5 of 7 mornings for two weeks would also count toward it.",
  "kill_condition": "By 2026-11-28 (the existing kill check in projects/keel.md), either no list of 10 named target founders exists, or fewer than 3 of those 10 have asked to keep using it or when it ships: the idea is dead.",
  "test": "Within 14 days (by 2026-11-15), Kenneth writes down 10 named founders or solo operators with no human EA before day 1, then walks each through the prototype in a 15-minute screen-share of his own. Pass: at least 3 of 10 ask to keep using it or ask when it ships, and at least 1 offers to let him hand-run a concierge morning queue on their real inbox. Fewer than 3 confirms this PASS.",
  "changed": false,
  "new_evidence": ""
}
```
