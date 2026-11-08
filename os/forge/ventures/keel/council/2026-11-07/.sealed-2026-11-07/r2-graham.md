# Paul Graham lens — round 2

**Restatement:** Keel is a phone-first app where a founder or executive with no human EA talks job-specific assistants (Pipeline first) into existence by voice, edits each one's one-page charter, and lets them track and remember inside his own accounts while anything sent to another person waits as a draft for his tap, at $20-50 per user per month.

## Through this lens
My round-1 answers stand: the origin is organic, the user is a category with no named person, what they use today is UNKNOWN in the pitch, the schlep is neutral at this stage, the first-10 route exists only on paper, and there's no growth metric.

The cross-read sharpened two readings, both of material I had in round 1:
- **Substitutes.** In round 1 I said sequencers "go further" because they auto-send. FACTS A2 also shows the drafts-only version already exists: Apollo's "Manual email" steps, and Pipedrive's "Send automatically" toggle switched off. Lindy's "Anything with outside impact waits for your OK" (A1) is the same boundary again. So Keel's approval boundary isn't a reason for anyone to switch.
- **The user moment.** The prototype's most valuable output, "Read 30 days of your sent mail. Logged 23 leads" (snapshot L615), needs no voice. Typed input is "sorted by keyword, not understood" (L17). The test has to separate wanting the outcome from liking the interface.

## Response to the cross-read
No position votes INVEST, so there's no opposing vote to answer. Seven PASS votes on one model are correlated (COUNCIL §1) and count as no evidence. The strongest challenge to my reasoning is Position B's. It questions my test, not my vote: having each founder talk his own charter measures whether he likes the setup, not whether he wants the queue. I've adopted that change. Nothing in the cross-read shows a named user pulling, so the vote holds.

## The deciding reason
PITCH.md says "There is no new customer fact." The founder test is 0/10 with blank rows (FACTS §7). A product change can't answer a question about users. The people who demonstrably want this hand-build it themselves or already have a draft-mode tool.

```vote
{
  "seat": "graham",
  "round": 2,
  "restatement": "Keel is a phone-first app where a founder or executive with no human EA talks job-specific assistants (Pipeline first) into existence by voice, edits each one's one-page charter, and lets them track and remember inside his own accounts while anything sent to another person waits as a draft for his tap, at $20-50 per user per month.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'There is no new customer fact.'; 'What they do today. UNKNOWN. No founder conversation is logged.'",
    "FACTS.md §7: founder test 0/10, 10 blank rows; founder-facing channels cold email 0/66, 53 connects 0 booked, WARRANT/MUSTER 0 rows",
    "FACTS.md A2: Apollo 'Manual email' steps; Pipedrive 'Send automatically' toggle, a draft when off",
    "FACTS.md A1: Lindy 'Anything with outside impact waits for your OK'; Duet takes 'text or voice', in Pro/Max/Ultra",
    "FACTS.md line 30: 'Right now I just use Gmail and copy paste into ChatGPT'; 'Some solos even use Claude to draft follow-up emails'",
    "prototype L615: 'Read 30 days of your sent mail. Logged 23 leads', which needs no voice; L17: typed input 'sorted by keyword, not understood'",
    "https://github.com/mimurchison/claude-chief-of-staff: 487 stars, 96 forks, a hand-built DIY version"
  ],
  "falsifier": "3 or more of 10 named founders with no human EA, not friends of the project, ask to run Pipeline on their own inbox or offer $20+/mo after naming the tool they use today; or 3 or more of 10 executives who hand-built a Claude Code chief of staff say they'd replace it with Keel.",
  "kill_condition": "By 2026-11-28 (the registry kill check), fewer than 3 of 10 named non-friend founders with no EA ask to run it on their own inbox or offer $20+/mo; or fewer than 5 of the 10 calls are booked by 2026-11-21.",
  "test": "By 2026-11-21, live calls with 10 named founders who do their own outbound and have no EA, drawn from hand-built chief-of-staff authors and the LinkedIn connect path (89/213 on S&T). On each call: ask what they use for follow-ups today, show the sent-mail-built Pipeline queue first, and only then the voice setup. Pass: 3 or more of 10 ask to run it on their own inbox or offer $20+/mo. Kill signal: 5 or more name a sequencer, a draft-mode toggle or a DIY setup they're content with.",
  "changed": false,
  "new_evidence": ""
}
```
