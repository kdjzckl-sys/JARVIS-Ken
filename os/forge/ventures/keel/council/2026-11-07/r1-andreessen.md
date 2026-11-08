# Andreessen lens — round 1

**Restatement:** Keel is a phone-first assistant app for founders and executives: the founder talks one or more job-specific assistants into existence by voice (Pipeline first: lead memory, quiet-lead flags, calendar holds, call briefs), each gets a one-page charter he can edit, and each acts alone inside his own accounts while drafting anything addressed to another person for a one-tap send, at $20-50 per user per month.

## Through this lens

The frame comes from "The Only Thing That Matters" (pmarchive, 2007). Of team, product and market, market decides most. A great market pulls even an ordinary product out of a startup, and a poor market beats a great product. When product/market fit is happening, customers buy as fast as you can ship, and when it isn't, you can tell. For a re-pitch whose only change is the product (PITCH.md line 7), that narrows the question to one thing: did any market fact move?

**1. How many real customers are there, and what do they spend today?** Nobody has counted them. The only buyer count is still 100,000-200,000 founders without an EA, marked `UNSOURCED`, which gives $24M-120M/yr at 100% penetration (FACTS.md line 74). The clerk found no primary count of the buyer (line 78). That triggers this seat's first instant-PASS pattern, and nothing about it has changed since 10-29.

Money is spent on the job, though, and v2 moves Keel toward it. Founders already pay for Pipeline's job: HubSpot Sales Hub Pro at $90/seat plus $1,500 onboarding, Apollo at $49-99, Pipedrive at $14-79 and Attio at $35-99 (FACTS.md A2, lines 234-239). As a proxy for that budget line, HubSpot reports 311,704 customers at 2026-09-30, with average subscription revenue per customer of $12,038 (SEC 10-Q, search summary; those are businesses, not founders without an EA). But the tools holding that budget send follow-ups by themselves: HubSpot sequences "Automatically send an email", Apollo has automatic steps, and Pipedrive has "Send automatically" (lines 234, 235, 239).

On the assistant side, what people actually pay is low. Fyxer realizes about $7.9/user/mo against a $30-50 list price (line 76), and Claude Duet comes inside a $20 plan (line 11). The no-product substitute is "Gmail and copy paste into ChatGPT" (line 30), which costs the founder nothing extra.

**2. Is the market growing, flat or shrinking?** It is growing fast, and it is being claimed fast.
- Town went from a $55M Series A (a16z) to a $108M Series B at a $1B valuation within about four months (FACTS.md line 18; Gunderson client note, search result).
- Claude Duet launched 2026-10-21. It takes instructions by "text or voice" and has 6,000+ connectors (lines 11, 99).
- Microsoft, Google, OpenAI and Anthropic each let users build their own assistants (line 22; A1, lines 224-228).

Over the same period, entry got more expensive for a small app. Restricted Gmail scopes need a third-party security assessment every year (line 55), and since 2025-05-29 Slack limits non-Marketplace apps to 1 request per minute (line 70). Capital and distribution are flowing into this market, and that growth is going to other companies, not to Keel.

**3. If the product were good, would the market pull it?** There is no measurement of pull, and what readings exist point to pushing it out by hand.
- PITCH.md says there is "no new customer fact" (line 7) and lists what founders do today as `UNKNOWN` (line 20).
- The founder test stands at 0 of 10 (FACTS.md line 128). There is no waitlist and no inbound interest.
- Every channel in the record that reached founders returned zero (lines 138-142).

A market KILL was answered with a product change, which the essay ranks as the weaker lever.

A further point, which is my inference and not a sourced fact. The prototype's sample founder has "23 leads from 30 days of your sent mail" (activity strip). At that volume a founder can get by on Gmail and ChatGPT. At high volume he buys a sequencer that sends without a tap. The pitch chose the draft-only middle on purpose (PITCH.md line 26), and nothing yet shows which side of that squeeze the pull would come from.

**4. What would PMF look like here, concretely?** For Pipeline: founders who do their own outbound connect their own Gmail, approve drafts most weeks, pay $20+/mo, and sign-ups arrive without Kenneth doing the outbound himself.
- **First gate (idea stage):** the one already ratified, at least 3 of 10 named founders who aren't friends of the project ask to run it on their own inbox or offer $20+/mo by 2026-11-28 (FACTS.md line 129).
- **After that:** at least 40% of paying founders still approving drafts at week 8 (my number, unsourced), and inbound sign-ups outnumbering outbound ones.

**5. Is this a non-software industry about to be eaten by software, and is this the software that eats it?** The industry part is yes. A human EA costs a median $76,590 a year (BLS), and Athena charges $3,000/mo (FACTS.md line 75). That is exactly the kind of non-software job that "Why Software Is Eating the World" (WSJ, 2011) says software takes over. The second part is the problem: the software eating it at Keel's price already exists.
- Platform bundles: Duet inside a $20 plan, Gemini and ChatGPT Work (lines 11, 19, 20).
- A $1B Town (line 18).
- CRMs adding agents: HubSpot's Prospecting Agent and Outreach's AI agents (lines 234, 236).

Turning spoken setup into an editable charter appears to be new; the clerk found no product that does it (line 28). But that is a setup screen, not a market.

As for "It's Time to Build" (2020): the will to build isn't the bottleneck here. v1.3 passes 312/312 tests, and the ultron gate closed with "A hosted build is not demand" (FACTS.md lines 131, 137).

## The deciding reason

My 10-29 PASS was a market PASS. The buyer was unsized, nothing showed pull toward Keel rather than Fyxer and the platforms, and the leader realized about $7.9 per user per month. v2 changed the product and nothing else: there is no customer fact (PITCH.md line 7), the buyer count is still `UNSOURCED` (FACTS.md line 78), and the founder test is 0 of 10 (line 128). Moving to Pipeline puts Keel near a real budget line, but buyers already pay that budget to tools that do the job and send on their own. Meanwhile, building an assistant by voice is now shipped inside a $20 platform plan (Duet). Under the market-first rule, a better product in a market that has shown no pull toward Keel is not a reason to put time in.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "Keel is a phone-first assistant app for founders and executives: the founder talks one or more job-specific assistants into existence by voice (Pipeline first: lead memory, quiet-lead flags, calendar holds, call briefs), each gets a one-page charter he can edit, and each acts alone inside his own accounts while drafting anything addressed to another person for a one-tap send, at $20-50 per user per month.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md line 7: 'the product changed. There is no new customer fact.'",
    "PITCH.md line 20: 'What they do today. UNKNOWN. No founder conversation is logged.'",
    "FACTS.md section 4, line 74: 100,000-200,000 founders without an EA (UNSOURCED) x $240-600/yr = $24M-120M/yr at 100% penetration",
    "FACTS.md section 4, line 78: 'No primary count of the pitched buyer exists (UNSOURCED).'",
    "FACTS.md section 7, line 128: founder test 0/10, TEST.md has 10 blank rows and a blank score",
    "FACTS.md section 1, lines 11 and 25: Claude Duet takes instructions by 'text or voice', has 6,000+ connectors and is included in Pro/Max/Ultra; it is the only product checked that names voice as a way to instruct the assistant",
    "FACTS.md A2, lines 234-239: HubSpot sequences 'Automatically send an email' (Pro $90/seat), Apollo has automatic email steps, Pipedrive has a 'Send automatically' toggle",
    "FACTS.md section 4, line 76: Fyxer realizes about $7.9/user/mo against $30-50 list",
    "FACTS.md section 1, line 30: 'Right now I just use Gmail and copy paste into ChatGPT'",
    "FACTS.md section 1, line 18: Town, $55M Series A from a16z, then a $108M Series B at $1B on 2026-10-19",
    "prototype (PROTOTYPE-SNAPSHOT.html): Pipeline's activity strip says 'Logged 23 leads from 30 days of your sent mail'; 6 drafts each 'opens in your mail app only if you approve it'; HubSpot shows 'Not connected'; Calendar and Investors are only 'Suggested next'; 'Adding a fourth isn't part of this prototype'",
    "https://www.sec.gov/Archives/edgar/data/0001404655/000119312526447363/hubs-20260930.htm (search summary: HubSpot 311,704 customers at 2026-09-30, average subscription revenue per customer $12,038)",
    "https://www.gunder.com/en/news-insights/client-news/town-raises-dollar108-million-series-b-at-a-dollar1-billion-valuation (search result: Town $108M Series B at a $1B valuation)"
  ],
  "falsifier": "By 2026-11-24, at least 3 of 10 named founders with no human EA who do their own sales (not friends of the project), shown PROTOTYPE-SNAPSHOT.html, ask to run Pipeline on their own Gmail or commit $20+/mo; or a page priced at $29/mo converts at least 5% of 200+ targeted founder visitors to an email signup. Either one is market pull toward Keel, which this vote says doesn't exist.",
  "kill_condition": "By 2026-11-28 (the registry kill check), fewer than 3 of 10 named founders or solo execs with no human EA (not friends of the project), shown the v2 prototype, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo. Also dead if 6 or more of those 10 say they already get follow-ups from a tool they pay for (HubSpot, Apollo, Pipedrive) or an assistant inside a plan they already pay for (Duet, ChatGPT, Gemini), and wouldn't add $20+/mo for Keel.",
  "test": "Over 14 days, Kenneth (not this seat) makes a priced pilot offer to 20 named founders who run their own outbound and aren't friends of the project. He shows the snapshot, offers Pipeline on their own Gmail at $29/mo with the first month paid up front and refundable, and logs what each one pays today for follow-ups and what they use. Pass: 3 or more of 20 pay or hand over a card. Kill: 0 or 1 of 20.",
  "changed": false,
  "new_evidence": ""
}
```
