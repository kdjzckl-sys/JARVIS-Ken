# Paul Graham lens — round 1

**Restatement:** Keel is a phone-first app where a founder or executive with no human EA talks one or more assistants into existence by voice, one per job (Pipeline, Calendar, Investors and so on). Each assistant gets a one-page charter he can edit. The assistants track, remember and hold time inside his own accounts without asking him, and anything written to another person waits as a draft for his tap. Price: $20-50 per user per month.

## Through this lens

I judged the prototype file on disk at `prototype/voice/index.html`, which is the v2 build. The user picks a "Your assistants" roster, holds to talk, and plays invented founder Rae Calder's 2:20 setup at 8x. A Pipeline charter fills in as she talks (Name, Job, Watches, Does on its own, Drafts for you, a locked Never section, How it sounds, Remembers). A held voice change moves the quiet-lead line from 7 to 5 days and adds drafts. Then "Pipeline is running" shows an activity strip and a draft queue with Approve, Hold and Kill. FACTS.md §8 describes an earlier build at the same path (rules, a recruiter change, the Ines Halvorsen card).

1. **Organic or sitcom?** The origin is organic, which is the one point that improved since 10-29. Kenneth built this pattern for himself (PITCH "Why him": JARVIS plus five chartered assistants). Other executives noticed the same need on their own and hand-built Claude Code chiefs of staff; one public template has 487 stars and 96 forks (github.com/mimurchison/claude-chief-of-staff). "How to Get Startup Ideas" (2012) names three traits of the best ideas: the founders want it, they can build it, and few others see it's worth doing. Keel fails the third. Duet is bundled into Claude Pro, Town is valued at $1B, and Lindy ships (FACTS §1, A1). Kenneth also wants JARVIS, not Keel, and his own engagement with JARVIS is 1 of 43 daily notes with human writing, at about $1,970/mo (FACTS §7).
2. **Who is the user, and do they want it urgently?** The pitch names a category, not a person: "founders and AI executives" (PITCH). The prototype's founder is invented. No founder conversation is logged, and the 10-row founder-test log is blank (FACTS §7). So the pitch shows no one wanting this, urgently or at all. v2 also widens instead of narrowing. USE-CASES.md lists ten assistant types covering nearly every founder job, none of them validated. That is the broad, shallow shape the 2012 essay warns against.
3. **What do they use today, and why switch?** The pitch says UNKNOWN. The desk quotes are "Gmail and copy paste into ChatGPT" (FACTS §1). For the job the pitch leads with, follow-ups after cold outreach, the existing substitutes already go further. HubSpot, Apollo and Pipedrive sequences send follow-ups automatically and stop when the lead replies, at roughly $39-90 a seat (FACTS A2). In the prototype, every follow-up is a tap, and then "Approve opens it in your mail app to send." For setup by conversation, Duet takes text or voice and waits for approval before sending, inside a plan the user may already pay for (FACTS A1). Nothing in the pitch says why anyone would switch from either.
4. **A schlep that scares others off?** The schlep is real: Google's Restricted Gmail scopes need a yearly third-party assessment once data sits on servers, Slack caps non-Marketplace apps at 1 request per minute, and Stripe has closed Connect extensions to new builds (FACTS §3). Per "Schlep Blindness" (2012) that would normally count for the idea. Here it doesn't, for two reasons. The platforms best placed to do the schlep already have (Duet lists 6,000+ connectors). And the first 10 users fit inside Google's Testing-mode cap of 100 users (FACTS §3), so the schlep doesn't stand between Kenneth and the evidence he's missing. It's neutral at this stage.
5. **Can he get the first 10 by hand in two weeks? Name the route.** The pitch doesn't name them. The founder test is 0/10 with blank rows, six days after the 11-01 hold (FACTS §7). His channels pointed at founders all read zero: cold email 0/66, 53 connects with 0 booked, and 0 rows from the WARRANT/MUSTER founder launch. The one channel that converts, LinkedIn-opened conversations at 89/213, has only been used for S&T recruiting (FACTS §7). A route exists on paper: that LinkedIn path plus the executives publicly hand-building chiefs of staff. "Do Things That Don't Scale" (2013) is about actually making those calls, though. Since the hold, the hours went into v1.3 (312 tests, 142 E2E runs) and a second prototype (FACTS §7).
6. **Weekly growth metric?** None is named. At this stage the metric should be the number of non-Kenneth founders who act on at least one Keel draft on 5 or more days of 7. Per "Startup = Growth" (2012), a 5-7% weekly rate only means something once that count is above zero. Today it is zero, with no one in line.

This seat asks Kenneth directly: would you use Keel this week instead of JARVIS, and who are the ten? The repo answers neither.

## The deciding reason

On 10-29 this seat voted PASS because no named user wants Keel urgently. v2 answers with a different product, and PITCH.md says in its own words that "There is no new customer fact." A product change can't answer a question about users. v2 also spreads across ten jobs while the user is still a category, the founder test is still at 0/10, and the days since the hold went to building rather than calls. One thing is new and in its favor: other executives hand-build the same thing, so the need is real. But those people already have a working version of their own, and Anthropic is shipping the productized one into a plan they already pay for. Nothing yet shows anyone who would put up with a broken v1 from Kenneth.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "Keel is a phone-first app where a founder or executive with no human EA talks one or more job-specific assistants (Pipeline, Calendar, Investors and so on) into existence by voice, edits each one's one-page charter, and lets them track, remember and hold time inside his own accounts on their own while anything written to another person waits as a draft for his tap, at $20-50 per user per month.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'What changed since the KILL: the product changed. There is no new customer fact.'",
    "PITCH.md: 'What they do today. UNKNOWN. No founder conversation is logged.' Who has it: 'founders and AI executives', a category with no named person",
    "FACTS.md §7: founder test 0/10; the TEST.md log has 10 blank rows and a blank score (R8); registry target moved to 10 calls by 11-24",
    "FACTS.md §7 channel record: cold email 0/66, Auctus calls 53 connects 0 booked, WARRANT/MUSTER founder launch 0 rows; LinkedIn-opened 89/213 were S&T, not founders",
    "FACTS.md §7: JARVIS, 1 of 43 daily notes had human writing, about $1,970/mo for one user",
    "FACTS.md A1: Claude Duet takes setup 'through text or voice', has 6,000+ connectors, waits for approval before it sends, and is included in Pro, Max and Ultra",
    "FACTS.md A2: HubSpot sequences auto-send and unenroll on reply; Apollo automatic email steps; Pipedrive 'Send automatically' toggle",
    "FACTS.md §1: Town $108M Series B at $1B on 2026-10-19",
    "USE-CASES.md: ten assistant types (Pipeline, Calendar, Investors, Inbox, Customers, Money, Hiring, Meetings, Relationships, Admin); 'no founder has validated any of it'",
    "prototype: invented founder Rae Calder talks a Pipeline charter into existence at 8x; a voice change moves the quiet-lead line from 7 to 5 days and adds drafts; 'Approve opens it in your mail app to send'; Calendar and Investors sit on the roster as 'Suggested next'",
    "https://github.com/mimurchison/claude-chief-of-staff: 487 stars, 96 forks; a free, hand-configured Claude Code chief of staff (CLAUDE.md, goals.yaml, Gmail and Calendar MCP)",
    "https://build-your-agent-sf.vercel.app/: a founder's March 2026 walkthrough of hand-building his own personal agent"
  ],
  "falsifier": "3 or more of 10 named founders with no human EA, not friends of the project, shown the voice prototype, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo; or 3 or more of 10 executives who hand-built their own Claude Code chief of staff say they would replace it with Keel.",
  "kill_condition": "By 2026-11-28 (the registry kill check), fewer than 3 of 10 named founders with no human EA, not friends of the project, each shown the prototype, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo. Earlier tripwire: fewer than 5 of the 10 calls booked by 2026-11-21 means Kenneth cannot reach the user, which is the same death.",
  "test": "By 2026-11-21, hand-deliver the voice prototype on live calls to 10 named founders who do their own outbound and have no EA, drawn from two named pools: executives publicly hand-building Claude Code chiefs of staff, and founders reached through the LinkedIn connect path that opened 89 of 213 S&T conversations. Ask first what they use for follow-ups today, then have each one talk his own Pipeline charter. Pass: 3 or more of 10 ask to keep using it, ask to run it on their own inbox, or offer $20+/mo. Kill signal inside the test: 5 or more of 10 name a sequencer or a DIY setup they are content with.",
  "changed": false,
  "new_evidence": ""
}
```
