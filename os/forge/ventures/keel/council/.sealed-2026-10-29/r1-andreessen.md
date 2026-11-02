# Andreessen lens — round 1

**Restatement:** Keel is a $20–50/user/month prosumer SaaS that reads a founder's mail and calendar overnight, drafts the replies, calendar moves and nudges, and pushes them as an approve / hold / kill queue, for founders and solo execs who run several roles with no human EA.

Lens: market-first, per "The Only Thing That Matters" (pmarchive, 2007): of team, product and market, market decides; a great market pulls a merely working product out of a startup, and PMF is felt as customers buying faster than you can ship. Question 5 draws on "Why Software Is Eating the World" (WSJ, 2011).

## Through this lens

**1. How many real potential customers, and what do they spend today?** The pitched buyer has no count: "No primary count of 'founders and solo execs who run several roles with no human EA' … was found (`UNSOURCED`)" (FACTS §2a). The only bottom-up, $24M–$120M/yr at 100% penetration, is built on R9's 100,000–200,000 "greenfield" figure, which is itself `UNSOURCED` (FACTS §2b). The sourced spend is category spend. The category leader realizes about **$7.9/user/mo** (Fyxer: $17M ARR ÷ 180,000 users, FACTS §1a) against a $30–50 list price. The human substitute runs $1,350–3,600/mo (Prialto, Athena, FACTS §1c). What the pitched buyer does today is `UNKNOWN` (PITCH line 9; FACTS §1d).

**2. Growing, flat or shrinking?** Users are growing and price per user is shrinking. Volume is real: Fyxer went from $1M to $17M ARR in 7 months, Cora had a ~10,000-person waitlist, and Motion, Granola and Instinct raised large rounds (FACTS §1a, §4). Meanwhile the three owners of the mail and calendar data put the same behavior into seats buyers already pay for: ChatGPT Pulse (2025-09-25), Google CC (2025-12-16) and Copilot's agentic Outlook as a $21 add-on (from 2026-04-27) (FACTS §1b, §4). Shutdowns cluster at $12–50 (Jamie, Notion Mail; R4: "Every disclosed shutdown was $20–50/mo", FACTS §7). The driver is LLM drafting over mail and calendar connectors, and the dollars it creates are piling up with the leader and the bundles.

**3. Would the market pull a good Keel, or would it have to be pushed customer by customer?** The market is pulling inbox triage and drafting, and Fyxer's curve is what pull looks like. Nothing on record shows it pulling Keel's distinct claim (cross-role "tabs closed", one queue across fundraise, team, cash and hiring). No founder conversation is logged, the 10-23 carousel was never posted, and there is no waitlist (FACTS §5, §7). Keel's defining feature, "push, never prompt" (PITCH), is the one Pulse, CC, Copilot and Cora's twice-daily brief shipped over the last 13 months. So every sale has to argue for $20–50 on top of something the buyer already holds. That is push, not pull, and it matches Jamie's stated cause of death: too few users would pay and actively use it (FACTS §3).

**4. What would PMF look like here, concretely?** At this tier PMF is visible fast. The bar is Fyxer's 180,000 users in 7 months (FACTS §1a), not a slow climb. For Keel the numbers that would count: realized revenue at or above $20/user/mo, so clearly above the leader's ~$7.9; the push opened at least 5 of 7 mornings by week four (R4's own Phase-1 bar, FACTS §5); and inbound signups at the stated price without hand-selling. None of these has a reading yet. The prototype shows no price and no signup (FACTS §6), so even the demo collects no market signal.

**5. Is a non-software industry being eaten by software, and is this the software that eats it?** Yes, the industry is being eaten: 502,800 US executive assistants at a $70,310 median wage, plus EA-as-a-service at $1,350–3,600/mo (FACTS §1c). But at $20–50, Keel is priced against the app, not the human. That breaks the repo's own rule, "Price against the human, not the app," and drops the third load-bearing claim, "It knows one vertical deeply. Horizontal assistants compete with free" (FACTS §7). The version that did price against the human, at $1,750–2,500/mo for title agencies, went 0 of 12 at its gate (FACTS §3 item 6). At this price, the software doing the eating is the platforms' and Fyxer's. Nothing in the evidence says it is Keel's.

**Prototype, read for the market:** the persona, Rae Calder, is a funded founder with a board, a live fundraise, AR and a hiring pipeline. That is R9's pre-Series B "greenfield" segment, the one whose size is `UNSOURCED`. The invoice card also needs an accounting connector the pitch doesn't name (FACTS §6). The prototype makes a clear case for the moment, but it doesn't size or test the buyer.

## The deciding reason

This is a real, sourced, fast-growing category, and that is exactly why the pitch has to show the market pulling *Keel* rather than Fyxer and the platforms. It doesn't. The pitched buyer has no count. The bottom-up rests on `UNSOURCED` inputs, which is this seat's first instant-PASS pattern. The category leader realizes ~$7.9/user/mo against Keel's $20–50. And the "push, not prompt" feature that defines Keel was shipped by Microsoft, Google and OpenAI into seats buyers already pay for. With zero product-specific pull signs (no waitlist, no conversation, no posted test), the market here pulls the product out of someone else.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "Keel is a $20-50/user/month prosumer SaaS that reads a founder's mail and calendar overnight, drafts replies, calendar moves and nudges, and pushes them as an approve/hold/kill queue, for founders and solo execs with no human EA.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "FACTS.md §2a: No primary count of 'founders and solo execs who run several roles with no human EA' (the pitch's buyer) was found (UNSOURCED)",
    "FACTS.md §2b: 100,000 x $240 = $24M/yr to 200,000 x $600 = $120M/yr at 100% penetration; the input population has no primary source",
    "FACTS.md §1a: Fyxer $17M ARR / 180,000 users / 12 = ~$7.9/user/mo realized against $30-50 list",
    "FACTS.md §4: ChatGPT Pulse (2025-09-25, Pro), Google CC (2025-12-16, AI Ultra), Copilot agentic Outlook (from 2026-04-27, $21 Copilot Business add-on) shipped proactive push briefs",
    "FACTS.md §3: Pragmatic Jamie ($12/mo) shut down; stated reason: too few users would pay for it and actively use it",
    "FACTS.md §7: Any conversation with a founder or solo exec about this version: none is logged; the 10-23 Keel carousel has no posted date or response",
    "FACTS.md §7: R4 'Every disclosed shutdown was $20-50/mo' and 'Price against the human, not the app'; R1 prices at $20-50/user/mo",
    "PITCH.md: 'What they do today. UNKNOWN' and 'Why now. UNKNOWN'",
    "prototype: no price, no signup, no connector; persona is a funded founder with a board, fundraise and hiring pipeline (R9's greenfield segment, count UNSOURCED)"
  ],
  "falsifier": "At least 3 of 20 targeted founders with no human EA (not friends, not JARVIS users) commit money to Keel at >= $20/mo (card on file or signed paid pilot) within 14 days; or a primary-sourced count of the pitched segment >= 300,000 paired with evidence that it realizes >= $20/user/mo on a comparable product.",
  "kill_condition": "By 2026-11-28 (the kill-check date already on Keel in projects/keel.md), fewer than 3 of 20 targeted no-EA founders have committed money at >= $20/mo, or a priced landing page shown to >= 200 targeted founder visitors has captured < 2% emails at the stated price.",
  "test": "14 days: put the prototype's approve/hold/kill demo behind a landing page with a stated $30/mo founding price and a card-on-file or pre-order button, drive >= 200 targeted visitors from the founder/solo-exec segment, and make a priced pilot offer (>= $20/mo) to 20 named founders with no human EA. Pass: >= 3 of 20 commit money, or >= 5% of targeted visitors leave an email at the stated price. Kill: 0-1 of 20 and < 2% capture.",
  "changed": false,
  "new_evidence": ""
}
```
