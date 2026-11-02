# Musk lens — round 1

**Restatement:** Keel is a $20–50/month web app that reads a founder's mail and calendars overnight and pushes a short queue of already-drafted replies, calendar moves and nudges, which the user approves, holds or kills. It is for founders and solo execs who have no human EA.

Frameworks used: first-principles reasoning (his public interviews, e.g. TED 2013), "the algorithm" and the idiot index (Walter Isaacson, *Elon Musk*, 2023). These are paraphrased, not quoted. Model prices come from one web check (finout.io, below). The token counts per user are this seat's own assumptions, built on the prototype's "214 new emails and three calendars". They are not facts from FACTS.md.

## Through this lens

**1. What the incumbent costs, what the floor is, and the idiot index.** The human incumbent costs about $88–98K a year fully loaded, roughly $7,300–8,200 a month. EA-as-a-service runs $1,350–3,600 a month (FACTS §1c). Keel's raw material is model tokens. At list prices (Haiku $1/$5 and Sonnet $3/$15 per million tokens), triaging 214 emails and drafting 5 decisions costs about **$4–17 per user per month**. The low end assumes header-only triage, a full read of only about 30 candidates, and the batch discount. The high end assumes a naive full read of every email. Against the human that is an idiot index of roughly 100–2,000x, which is a real opening. But Fyxer ($30–50), Cora ($20), Copilot Business ($21 add-on) and Google CC (bundled) already sell into that opening at the pitch's own $20–50 (FACTS §1a–b). Against those products the index is about 1–5x, so nothing is left to collapse. Kenneth's own build points the other way: JARVIS measures **$1,970 per user per month** (FACTS §2c). That is about 40–100x the price and about 100–500x the floor.

**2. Which requirements are assumed, and who owns them.**
- "Every assistant waits for you to ask" (PITCH, product) is contradicted by FACTS §4. ChatGPT Pulse, Google CC and Copilot in Outlook all push, and Copilot also keeps a human approval step (FACTS §1b).
- "$20–50 is what this buyer pays" is Kenneth's (2026-10-29). But realized revenue in the category is about $7.9 per user per month (Fyxer, FACTS §1a), and the repo's own record says every disclosed shutdown sat at $20–50 (FACTS §1c).
- "Founders act on a push that a planner couldn't get them to" rests on n=1, and that one case cuts against it: 621 pushed briefs produced 1 human-written note out of 43 (FACTS §1d).
- The invoice card needs an accounting connector that nobody owns, since the pitch names only mail and calendar (FACTS §6).

**3. What v1 can delete.** Apply Isaacson's step 2 and delete:
- the name, which collides with two other Keels (FACTS §1e), and the brand;
- the role tabs;
- calendar writes, invoices and hiring;
- the send scope: Keel drafts into the user's own Drafts folder and the user sends.

What survives is one loop: read one inbox, draft the few replies that need a yes, push them each morning. That is the core of Fyxer, of Cora, and of Google CC's emailed daily brief (FACTS §1a–b). The leftover has no difference from what already ships. So v1 would be polishing a layer the platforms are already absorbing, which matches the reason Notion gave for shutting Notion Mail (FACTS §3, item 2).

**4. Unit economics at 100 and at 10,000** (seat arithmetic). Assumptions: $20/mo list (Cora's price), compute of $4–22 per user per month (the 1:30 pm second push in the prototype adds about $2–5), and Gmail's CASA security assessment at $540–75,000 a year, which is $45–6,250 a month (FACTS §2c).

| | Revenue/mo | Compute/mo | CASA/mo | Contribution/mo |
|---|---|---|---|---|
| 100 users at $20 | $2,000 | $400–2,200 | $45–6,250 | about −$6,450 to +$1,555 |
| 10,000 users at $20 | $200,000 | $40,000–220,000 | small at this scale | about −$20,000 to +$160,000 |
| 10,000 users at Fyxer's realized ~$7.9 | $79,000 | $40,000–220,000 | small at this scale | about −$141,000 to +$39,000 |

Contribution is before hosting, support, payment fees and any of Kenneth's hours. It turns reliably positive only on the delete-first design, at list price, at scale. The pitch names no path to 10,000 users: founder-account distribution so far is 0 impressions and 0 signups (FACTS §5). That belongs to another seat and is noted here only because the math depends on scale.

**5. Is it important enough for his hours?** The outcome, a founder's background tabs closed, is real but modest when sold as $20–50 SaaS. FACTS prices the odds: 13 direct products, four platform features, Fyxer with $40M+ raised, Instinct with $350M (FACTS §1, §4). Kenneth has about 3.5 hours a day against plans asking for 5.5–7 (FACTS §5). Keel is not in compass, and both compass bets sit at zero on their north stars (FACTS §5). A modest outcome at poor odds fails the importance-over-odds test.

## The deciding reason

On first principles, Keel has no cost advantage over the incumbent it would actually face.

The large idiot index in this market is real: a $1,350–8,200/mo human EA against about $4–17/mo of tokens. But funded products already sell that gap at $20–50, and Google, Microsoft and OpenAI bundle it. At the pitched price, Keel enters at parity: the same models, the same Gmail APIs, the same CASA bill. Meanwhile the only measured cost of the system it productizes is $1,970 per user per month, and there is no priced plan to close the gap.

That is "Fyxer, but push" with an unpriced cost floor, which matches two of this seat's instant-PASS patterns. The one opening this lens would back is pricing against the human, R4's own rule, and this pitch walked away from it.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "Keel is a $20-50/month web app that reads a founder's mail and calendars overnight and pushes a short queue of already-drafted replies, calendar moves and nudges that the user approves, holds or kills, for founders and solo execs with no human EA.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §2c: JARVIS, the system Keel productizes, measured at $2,036.45 over 31 days, about $1,970/mo for one user; the $5-15 target is UNSOURCED",
    "FACTS.md §1a: Fyxer realized revenue about $7.9/user/mo ($17M ARR / 180,000 users) against a $30-50 list price",
    "FACTS.md §1a-1b: Fyxer $30-50, Cora $20, Superhuman $33-40, Copilot Business $21 add-on, Google CC bundled; the pitch prices at the same $20-50",
    "FACTS.md §4: ChatGPT Pulse, Google CC and Copilot in Outlook already push proactive briefs and drafts, which contradicts 'every assistant waits for you to ask'",
    "FACTS.md §1c: human EA about $88-98K/yr loaded; Prialto $1,350/mo; R4: 'Every disclosed shutdown was $20-50/mo'",
    "FACTS.md §2c: Gmail restricted-scope CASA assessment reported at $540 to $15,000-75,000/yr, a fixed cost before user one pays",
    "prototype: 'Overnight, Keel read 214 new emails and three calendars and drafted the five that need a yes from you'; plus a second push at 1:30 pm. This sets the per-user compute volume priced here",
    "prototype: the invoice-nudge card implies an accounting connector the pitch does not include (FACTS.md §6)",
    "https://finout.io/blog/anthropic-api-pricing (Haiku 4.5 $1/$5, Sonnet $3/$15 per MTok; batch -50%), the basis for the seat's $4-17/user/mo compute-floor estimate"
  ],
  "falsifier": "Either of two would flip this vote. (1) A measured cost-to-serve at or under $10/user/mo on 3 real non-Kenneth inboxes over 14 days, plus a named cost or capability advantage over Fyxer, Cora and Google CC at the same price. (2) A re-priced pitch against EA-as-a-service (at least $300/mo) where 3 founders commit and the measured delivered cost, including Kenneth's minutes, is under 30% of the price.",
  "kill_condition": "Keel is dead if, by 2026-11-28 (the existing projects/keel.md kill-check date), fewer than 3 non-Kenneth founders have run the queue for at least 10 of 14 mornings with measured cost-to-serve at or under $10/user/mo, and at least 1 of them paying $20/mo or more.",
  "test": "Concierge, 14 days, 3 founders with no human EA, read-only with their consent. Each morning Kenneth runs the delete-first pipeline (header-only triage, full read of the candidates only, 5 drafts) and sends the drafts as one plain email; the founder approves each by reply and sends it themselves. Log tokens, dollars and Kenneth's minutes per user-morning. Pass: at least 2 of 3 founders act on the queue on 10 or more of 14 mornings; at least 60% of drafts are approved with no or light edits; compute is at or under $0.33/user/day ($10/mo); Kenneth's week-2 average is 5 min/user/day or less; and at least 1 of 3 pays $20 or more for month two. Any single miss means the measured cost does not fit under the price.",
  "changed": false,
  "new_evidence": ""
}
```
