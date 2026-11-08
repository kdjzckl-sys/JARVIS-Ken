# Steve Jobs lens — round 1

**Restatement:** Keel is a phone-first app where a founder or executive talks an assistant into existence for one job, such as Pipeline for sales follow-ups. Keel writes the assistant's charter as one editable page, and he can add more assistants, one per job. Each assistant tracks and remembers on its own and drafts anything addressed to another person for a one-tap approve. Price: $20–50/user/month.

Lens sources: the 1997 WWDC closing Q&A (start from the customer experience and work back to the technology; focus means saying no), the 1997 product-line cut (Isaacson, *Steve Jobs*, ch. 25), BusinessWeek 1998 (the product leads, because customers can't specify what they want), and Isaacson on end-to-end control and simplicity. These are paraphrases, not quotes.

## Through this lens

**1. The one moment, and is it delightful?**

What the snapshot shows:
- **First screen.** The heading is "Tell Keel what this assistant is for." Below it is a big **Hold to talk** button.
- **The setup.** Holding the button plays Rae Calder's scripted 2:20 setup at 8x, about 18 seconds. The charter fills in live, section by section: Name, Job, Watches, Does on its own, Drafts for you, a locked Never section, How it sounds, Remembers.
- **The result.** A screen titled "Pipeline is running" shows an activity strip and a queue (Dana, Theo, Priya) with Approve, Hold and Kill.
- **The best moment.** Hold to change a line and say "Make it five days of quiet, not a week." The line shows Before and Now, and Owen Achebe appears in the queue tagged *New*. Pressing "Forget this" on Marisol's memory puts her back in the queue.

That cause and effect is the most carefully designed moment in either Keel prototype, and with "Show it all at once" it reads in under 30 seconds. The delight comes from the script, though. Rae dictates in the charter's own section order (name, job, watches, alone, drafts, tone, memory). The page also says typed input is sorted by keyword, not understood. The step that would make this delightful for real, turning an unscripted monologue into the right charter, is the one the snapshot can't show (FACTS §8: "how the transcript becomes rules" is not shown).

**2. One sentence a non-expert understands?**

Pipeline passes: "Tell it about your sales once; it remembers every lead, flags who's gone quiet, and drafts the follow-up for your tap."

The pitch as written does not pass. Its sentence is "create your own assistants, several, each for a different job" (PITCH lines 9–10). That is a platform sentence, and Claude Duet's page already says nearly the same thing: "through text or voice with no prompts or setup" (FACTS line 11; I checked this today at the URL below). So does Lindy's: "Describe what you need in a conversation" (FACTS A1).

**3. What did Kenneth cut?**

He cut nothing from the scope. v2 adds to it:
- "multiple assistants… each taking care of different tasks" (PITCH line 10)
- a request to "think of all possible use cases" (USE-CASES line 3)
- ten assistant types that need CRM, Stripe, Slack, ATS and bank connectors (USE-CASES lines 22–31)

The only "no" list is the Never list (USE-CASES line 14). Those are safety rules, not product cuts, and Duet publishes the same rule: it "asks you before sensitive operations like sending messages or paying."

The pitch never names which assistant v1 ships, so this seat's standing question, "what are the three things v1 will not do?", has no answer. The snapshot is more focused than the pitch: one assistant is built, two are greyed out as "Suggested next", and the add sheet says "Adding a fourth isn't part of this prototype." That instinct is right, but it lives in the stage set, not in the plan.

**4. Experience first, or technology first?**

The idea started from Kenneth's experience as the builder of JARVIS ("similar to how i created you", PITCH line 9), not from the user's experience. The user he describes wants the outcome: "the assistant's gonna worry about follow-ups" (PITCH line 12). Working back from that outcome, a setup of "two or three minutes" of talking (the snapshot's lede) is a cost the user pays, not the product. Per BusinessWeek 1998, the product should lead rather than ask the customer to dictate a spec.

Run the simplicity edit and take the voice setup out. The most valuable line in the snapshot survives untouched: "Read 30 days of your sent mail. Logged 23 leads and 2 things to remember." Most of what Rae says (7 days, short, sign it Rae, interrupt only on reply) is a default a good product ships with. The field is moving toward less setup, not more: Fyxer "learns from your corrections", Town "Learns how you work", and Duet needs "no prompts or setup" (FACTS lines 11, 17, 18).

Per Isaacson's point about end-to-end control, the signature input is the piece Keel can't own on a phone:
- The snapshot's own source note says browser speech recognition "sends audio to a third party".
- Safari uses Siri's engine, and local processing is limited to Chrome and Edge (Edge's local model is Canary/Dev only) (FACTS lines 36–40).
- Anthropic's API takes no audio (FACTS line 45), while the repo promises that "user mail never leaves Anthropic" (FACTS line 47).

**5. Would someone show it to a friend unprompted?**

Unknown. No founder reaction to either prototype is logged (FACTS line 187), and the founder-test log is 10 blank rows (FACTS line 128). The live charter is the most demo-able thing Keel has made. That counts for it, but a builder enjoying the demo is not the same as a user showing someone the result.

## The deciding reason

v2 moves the center of the product from the result the user wants (a follow-up handled) to a setup the user has to perform (a spoken spec of two to three minutes). It also widens Keel from one queue to a roster of up to ten assistant types, and it names no v1 scope.

Through this lens it fails twice:
- **Nothing was cut.** Without a v1 scope, there is no short list of what v1 does and no longer list of what it refuses to do.
- **The new piece is what a simplicity edit removes.** The snapshot's most valuable moment, logging 23 leads from sent mail and flagging who has gone quiet, needs no voice at all.

The reason this seat passed on 10-29 also stands unanswered: no vertical, so no moment Keel owns (2026-10-29 VERDICT line 28). The re-pitch went more horizontal, not less. The prototype is well made and its spoken-change ripple is clear in seconds, but the setup is scripted in the charter's own order, and on a phone the real input can't run without sending audio to a third party.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "A phone-first app where a founder or exec talks an assistant into existence for one job (e.g. Pipeline for sales follow-ups), Keel writes its charter as one editable page, he can add one assistant per job, and each tracks and remembers on its own while drafting anything to another person for a one-tap approve, at $20-50/user/month.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "PITCH.md line 10: 'have like multiple assistants if you want to, each taking care of different tasks'; USE-CASES.md lines 22-31: ten assistant types needing CRM, Stripe, Slack, ATS and bank connectors; neither file names a v1 scope",
    "PITCH.md line 29: v1.3 has 'no voice, no charters, no lead memory, a single assistant', so the ask is a new build of all of v2",
    "prototype (PROTOTYPE-SNAPSHOT.html): Rae Calder's scripted setup is dictated in the charter's own section order; typed input is 'sorted by keyword ... not understood'; the clearest moment is 'Make it five days of quiet' adding Owen Achebe to the queue",
    "prototype: the setup's most valuable output, 'Read 30 days of your sent mail. Logged 23 leads and 2 things to remember.', needs no voice",
    "prototype: roster shows Calendar and Investors as 'Suggested next' and 'Adding a fourth isn't part of this prototype': the stage is focused, the pitch is not",
    "FACTS.md §1 line 11 and https://claude.com/product/claude-duet: 'through text or voice with no prompts or setup'; 'asks you before sensitive operations like sending messages or paying'",
    "FACTS.md §1 lines 17-18: Fyxer 'learns from your corrections'; Town 'Learns how you work'",
    "FACTS.md §2 lines 36-47: Chrome Web Speech sends audio to a web service; Safari uses Siri's engine; Anthropic's API takes no audio; repo promise 'user mail never leaves Anthropic'",
    "FACTS.md line 187: no founder reaction to either prototype; line 128: founder test 0/10 with a blank log",
    "2026-10-29 VERDICT.md line 28: jobs passed because the pitch dropped the vertical; v2 is more horizontal, not less"
  ],
  "falsifier": "Kenneth writes a one-assistant v1 (Pipeline only) with an explicit list of what it refuses to do, AND unguided founders who do their own cold outreach, setting it up in their own unscripted words, accept the resulting charter with two or fewer edits and prefer the version with the spoken setup over the same queue built from sent mail with defaults. That would show the setup is the moment, not a cost.",
  "kill_condition": "By 2026-11-28 (the ratified registry kill check): fewer than 3 of 10 named founders with no human EA, not friends of the project, each walked through the snapshot, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo.",
  "test": "14 days, $0: 5 founders who do their own cold outreach (not friends of the project) use the snapshot unguided, but each speaks or types their own setup instead of pressing play on Rae's script, with Kenneth writing their charter by hand (Wizard of Oz). Then show each the same 'Pipeline is running' queue with no setup, built from sent mail and defaults. Pass: at least 4 of 5 reach the queue without help, at least 3 of 5 prefer the spoken-setup version, and at least 2 ask to show it to someone. Fewer than 3 of 5 preferring the setup confirms this PASS.",
  "changed": false,
  "new_evidence": ""
}
```
