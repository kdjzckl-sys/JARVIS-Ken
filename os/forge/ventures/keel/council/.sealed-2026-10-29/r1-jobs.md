# Steve Jobs lens — round 1

**Restatement:** Keel is a prosumer web app ($20–50/user/mo) for founders and solo execs with no human EA. It reads their mail and calendar overnight and pushes a short morning queue of drafted replies, calendar moves and nudges. The user approves, holds or kills each one before anything is sent.

Lens sources: 1997 WWDC closing Q&A (start from the customer experience and work back to the technology; focus means saying no to good ideas), Isaacson, *Steve Jobs* (2011), ch. 25 (the product line cut to a 2x2 grid), Isaacson on end-to-end control (owning the whole experience is what makes it simple), and the simplicity principle (take things out until only the essential remains). These are paraphrased. Nothing here is quoted from the person.

No web searches were run. FACTS.md settles every fact this vote depends on.

## Through this lens

**1. The one moment, and whether it's delightful.** Here is what the page shows (I read the source; FACTS §6 says it "parses, NEVER rendered"). The first screen is a 7:40 am push: "5 decisions are drafted and waiting for you. Nothing has been sent." Under it are the headline "Five decisions, already drafted." and a tab strip captioned "Still open in your head" (Fundraise 2, Team 1, Cash 1, Hiring 1). The action is Approve, Hold or Kill on a card that shows *why it's here*, the draft, and an "If you approve:" line that states the effect before you tap. The result is that the role tabs close one by one, the ledger reads "What happens now," and the headline becomes "Nothing left running in the background." That moment is the pitch's problem sentence turned into a screen. It is clear in under 30 seconds, and the craft is real: one accent color, three verbs, keyboard shortcuts, and the effect shown before the commit. But it only delights if these are the *right* five and they can be approved as written. That part is faked. The "read 214 new emails… drafted the five that need a yes" line sits over a fixed `DECISIONS` array, and FACTS §6 lists "how drafts are generated or how accurate they are" as not shown.

**2. One sentence a non-expert understands.** Yes: "Every morning it drafts the replies and calendar moves you'd otherwise carry around in your head, and you tap approve; nothing sends without you." This passes.

**3. What did Kenneth cut?** The pitch names three refusals: no unattended computer-use, nothing sends without approval, and web-first (PITCH.md). All three are about safety and surface. None is about scope. It dropped the one scope cut the precursor research called load-bearing: R4's "It knows one vertical deeply. Horizontal assistants compete with free." R1 carries the two experience claims and not that one (FACTS §7). Meanwhile v1 already spans four roles and five action kinds. One of them, the invoice nudge "with the invoice PDF attached," needs an accounting connector the pitch never names (FACTS §6). The ask runs across "research, build, testing, security, compliance, UI/UX and brand" at UNKNOWN hours (PITCH.md). The 1997 lesson (Isaacson ch. 25) is that focus is a list of what you won't make. Here the does-list is longer than the won't-list, the reverse of what this seat's INVEST bar needs. At the portfolio level, the pitch also reverses a no: on 2026-08-28 R4 "Decided against a third company," and the registry already holds 28 venture entries (FACTS §5).

**4. Experience first, or technology looking for a use?** In origin it is experience first. It starts from the "background tabs" pain and works back to connectors. Refusing unattended computer-use, because verified completion runs 12–20% (FACTS §4), is a correct work-back-from-the-experience call. Two things undercut it. First, the only real user's record cuts the other way. The precursor pushed 621 auto-generated briefs, against 1 of 43 daily notes with human writing and 0 weekly reviews (FACTS §5). Whether a one-tap queue succeeds where a pushed brief produced no measured engagement is the untested hypothesis the product stands on. Second, there is no end-to-end control. Per Isaacson, owning the whole experience is what makes it simple. Keel owns neither the inbox, nor the calendar, nor the surface the 7:40 push arrives on: no phone or app surface is shown (FACTS §6), and Google Play bans apps that autonomously plan and execute actions (FACTS §4). The owners of those surfaces ship the same moment in place. Copilot in Outlook "reschedules conflicts and rebooks rooms," which is the prototype's card 2, and Google CC emails a daily brief and drafts emails and calendar links (FACTS §1b). If Keel's push arrives as an email, it becomes one more item in the inbox it promises to quiet.

**5. Would someone show this to a friend unprompted?** Unknown. No user has seen it, and the "DM me 'keel'" caption has no posted date and no response on record (FACTS §5). The ledger's "You made 5 decisions in X s… Nothing left running in the background" is the most screenshot-worthy frame on the page. That is my reading, not evidence.

**Instant-PASS patterns.** None fires cleanly. The page isn't feature soup, it isn't a technology looking for a problem, it doesn't need a paragraph, and it isn't merely functional. The PASS comes from the INVEST bar's focus requirement failing and from the moment's hinge being faked. It doesn't come from a pattern.

**The question this seat asks Kenneth: what are the three things v1 will not do?** The pitch's three answers are about safety and channel. It doesn't refuse a single role, user type or action kind.

## The deciding reason

The screen is good. But in this lens the work is taking things out until only the essential remains, and this pitch took out the one cut that would have made Keel's moment its own (the vertical). What it kept is a horizontal queue on top of inboxes and calendars whose owners already ship drafted replies and conflict moves in place. What belongs to Keel alone is the screen. The part that would make the screen delightful, picking the right five out of 214 and drafting them well enough to approve untouched, is a hardcoded array that has never been tried on anyone. That includes the founder, whose own push layer produced 621 briefs against one human-written note in 43. A beautiful screen on someone else's inbox, with no cut, isn't yet a product.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "Keel is a prosumer web app ($20-50/user/mo) for founders and solo execs with no human EA that reads their mail and calendar overnight and pushes a short morning queue of already-drafted replies, calendar moves and nudges, each of which the user approves, holds or kills before anything is sent.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "prototype: first screen is a 7:40 am push ('5 decisions are drafted and waiting for you. Nothing has been sent'); the action is Approve/Hold/Kill on a card showing why it's here, the draft and 'If you approve:'; the result is role tabs closing and the ledger headline 'Nothing left running in the background.' The core moment is clear in under 30 s.",
    "prototype: the 'read 214 new emails and three calendars and drafted the five that need a yes' selection and all five drafts are a fixed DECISIONS array; FACTS.md section 6 lists 'how drafts are generated or how accurate they are' as not shown, and says the file 'parses, NEVER rendered' (R5)",
    "FACTS.md section 7: R4's load-bearing claim 'It knows one vertical deeply. Horizontal assistants compete with free.' R1 carries the first two and not the third",
    "FACTS.md section 1b: Copilot in Outlook 'reschedules conflicts and rebooks rooms' (the prototype's card 2); Google CC 'emails a daily Your Day Ahead brief' and 'drafts emails and calendar links'",
    "FACTS.md section 5: precursor usage was 1 of 43 daily notes with human writing, 0 weekly reviews, 0 focus contracts, against 621 auto-generated briefs",
    "FACTS.md section 6: not shown are 'a phone or app surface' and 'any invoice/accounting connector (the invoice card implies one; R1 names only mail and calendar)'",
    "PITCH.md: the ask spans 'research, build, testing, security, compliance, UI/UX and brand' at UNKNOWN hours; the only refusals named are no unattended computer-use, nothing out without approval, and web-first",
    "FACTS.md section 5: R4 on 2026-08-28 'Decided against a third company'; the registry holds 28 venture entries"
  ],
  "falsifier": "Two things together flip this to INVEST: (1) a 14-morning log on a real inbox showing the queue picked decisions the user agreed were the right ones, with at least 60% of drafts approved with no edit; and (2) a written v1 cut (one vertical or one role) whose morning queue Copilot in Outlook and Google CC cannot reproduce inside the inbox, plus at least five named things v1 refuses to do. Either half alone keeps this a PASS.",
  "kill_condition": "By 2026-11-28 (the kill check already in projects/keel.md): if Kenneth's own drafts-only morning queue was cleared on fewer than 10 of 14 mornings, or no founder other than Kenneth has asked to run Keel on their own inbox after using the prototype, Keel is dead.",
  "test": "14 days, two arms, nothing sent by any system. (1) Kenneth runs a queue of up to 5 drafted decisions on his own mail and calendar each morning, drafts only, and logs each item as approved unedited, edited, held or killed. (2) Kenneth puts the prototype in front of 5 founders with no human EA and says nothing while they use it. Pass: the queue is cleared on at least 10 of 14 mornings with at least 60% of drafts approved unedited, AND at least 4 of 5 founders reach the ledger without help and at least 2 ask to run it on their own inbox. Fewer than 7 of 14 mornings, or 0 of 5 asks, kills it.",
  "changed": false,
  "new_evidence": ""
}
```
