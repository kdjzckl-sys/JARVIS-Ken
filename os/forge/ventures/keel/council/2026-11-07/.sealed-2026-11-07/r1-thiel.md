# Thiel lens — round 1

**Restatement:** Keel is a phone-first assistant for founders and solo execs with no human EA. The founder talks through a 2-3 minute setup, and can later change a rule by voice. Keel turns that into plain-text rules he can read and edit, then works across Gmail, Calendar and any connectors it adds (Stripe, Slack): it queues decisions with the drafts already written, he approves, holds or kills each one, and nothing goes out without his tap. Price: $20-50/user/month.

Lens: *Zero to One* (Thiel with Masters, 2014): ch. 13's seven questions, ch. 3 and ch. 5 on monopoly and last-mover advantage, ch. 8 on secrets. Also "Competition Is for Losers" (WSJ, 2014). These are paraphrases, not quotes.

## Through this lens

**1. What is the secret, in one sentence most smart people would disagree with?**
The pitch doesn't state one. It describes a feature: voice setup, readable rules and wider scope (PITCH.md lines 5, 13). It doesn't state a belief. The nearest thing to a secret in the prototype is that founders will only hand work to rules they can read and edit, not to an assistant that learns silently. A few incumbents do bet the other way: Duet works "with no prompts or setup", Fyxer "learns from your corrections" and Town "Learns how you work" (FACTS.md lines 11, 17, 18). Ch. 8 says a secret is a truth that is important and unknown, and this one is neither. Readable rules written in plain language already ship: Shortwave's AI filters are "scripts you write in plain English", Superhuman builds Auto Labels from "short AI prompts", Lindy builds work "from a sentence", and Town has a "Describe your own" box (FACTS.md lines 13-15, 18). No founder has said the premise in their own words, because the founder test stands at 0 of 10 (FACTS.md line 128). What does Kenneth believe about this market that the incumbents get wrong? He hasn't said, so this is **unknown**.

**2. What is the smallest market it can dominate first, and who exactly is in it?**
None is named. The buyer is still "Founders and solo execs with no human EA" (PITCH.md line 9). That segment is unsized at 100,000-200,000 (`UNSOURCED`), worth $24M-120M only at 100% penetration (FACTS.md line 74). The pivot also moves the wrong way for ch. 5's rule to start small and monopolize. "Its whole job," including work beyond mail (PITCH.md line 5), widens the market and the set of competitors at the same time. The last vertical cut, NJ title & settlement, failed 0 of 12 (FACTS.md line 88), and no new one replaced it.

**3. Which of the four monopoly sources does it build, and how fast?**
None of them.
- **Proprietary technology:** the prototype's own typed path "doesn't read for meaning" and sorts by keyword. It doesn't show how speech becomes rules (FACTS.md lines 150, 165; prototype `classify()`). Speech capture is a commodity, available from the browser, the OS keyboard or a speech-to-text vendor (FACTS.md lines 36-43).
- **Network effects:** none. Each founder's rules serve only that founder, and nothing about the product improves when the next founder joins.
- **Scale economies:** they run against Keel. Restricted Gmail scopes need a third-party assessment every 12 months once data sits on servers (FACTS.md line 55). Slack throttles apps that aren't on its Marketplace to 1 request per minute on the very methods the #support rule uses (FACTS.md line 70). Stripe no longer accepts new Connect extensions (FACTS.md line 64).
- **Branding:** none. It has zero users and isn't deployed (FACTS.md line 132).

**4. Is it 10x better at something that matters, or 20% better at many things?**
At most it's somewhat better at a one-time step. A spoken setup saves a few minutes of typing rules once. The value that repeats, a drafted decision behind an approve tap, is the same queue v1 already offers (PITCH.md line 13), and the 10-29 verdict found that queue already shipping to the same buyer (VERDICT.md line 26). Voice as the way to instruct an assistant isn't 10x over the closest substitute, because that substitute already takes voice. Duet accepts "text or voice", reaches "more than 6,000 connectors and plugins", drafts replies for approval, asks before it sends, and is included in Pro (FACTS.md line 11; confirmed on the page, https://claude.com/product/claude-duet).

**5. Will this position hold in 2036, and what erodes it?**
It doesn't hold. Each connector added for "its whole job" is a permission rented from Google, Slack or Stripe, and the platform owners are shipping their own agents: Duet (Anthropic), Gemini Spark (Google), Autopilot (Microsoft) and ChatGPT Work (FACTS.md lines 11, 19, 20, 22). A list of rules the user can read and edit takes an incumbent days to build: Shortwave or Superhuman would add a mic to a plain-language rule box they already have. FACTS.md line 28 found no shipped product that turns a spoken setup into an editable rule list. That points to an unclaimed screen, not a lasting position. Ch. 5's idea of the last mover runs the other way here: the platform owners are the likely last movers.

**Ch. 13's seven questions, scored:**
| Question | Score | Line |
|---|---|---|
| Engineering | Weak | The voice-to-rules step isn't demonstrated, and its inputs are commodities (FACTS.md line 165) |
| Timing | Weak | "Why now. UNKNOWN." (PITCH.md line 17). The 24-month changes are platforms adopting voice and plain-language instruction (FACTS.md lines 98-102), which helps them, not an entrant |
| Monopoly | Weak | No small market is named, and the scope got wider (PITCH.md lines 5, 9) |
| People | Weak | Kenneth built JARVIS and is its first user. Whether that transfers is UNKNOWN (PITCH.md line 21), and the founder test is at 0 of 10 (FACTS.md line 128) |
| Distribution | Weak | Every founder channel on record returned zero (FACTS.md lines 138-142) |
| Durability | Weak | Platform bundling, and permissions held by the gatekeepers (FACTS.md lines 11, 55, 63-70) |
| Secret | Weak | Never stated, never evidenced, and readable plain-language rules already ship (FACTS.md lines 13-18) |

That's 0 of 7 strong. The lens needs five or more to carry an INVEST.

**Does the change answer what killed it?** This seat's 10-29 reasons were: no secret, no small market to own, none of the four monopoly sources, and the same product already shipping to the same buyer at the same price (VERDICT.md line 26). The changed product answers none of them. Voice setup is a feature that the closest substitute already has, and "its whole job" makes the market bigger and more contested. "Competition Is for Losers" describes exactly that move: into the space where Anthropic, Google, Microsoft, OpenAI and a $1B Town (FACTS.md line 18) all compete.

## The deciding reason

The re-pitch changes the product and leaves the thesis where it was, so there is still no secret. Speaking a setup into readable rules is a new screen on top of a category the platform owners are already shipping. Duet takes voice, reaches 6,000+ connectors and asks before it sends, all inside a $20 plan, and plain-language rule boxes already exist at Shortwave, Superhuman, Lindy and Town. "Its whole job" pushes Keel away from a small market it could own and into the most crowded part of the category. The pitch names no monopoly mechanism there, and its connectors are rented from rivals.

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "Keel is a phone-first assistant for founders and solo execs with no human EA: the founder talks through a 2-3 minute setup, and can change a rule by voice later; Keel turns that into plain-text rules he can read and edit, then works across Gmail, Calendar and added connectors (Stripe, Slack), queueing decisions with drafts already written for approve, hold or kill, with nothing sent without his tap, at $20-50/user/month.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md line 11: Claude Duet takes instructions by 'text or voice with no prompts or setup', reaches 'more than 6,000 connectors and plugins', and is included in Pro, Max and Ultra",
    "https://claude.com/product/claude-duet: Duet drafts replies for approval and asks before sensitive operations such as sending messages or paying (checked 2026-11-07)",
    "FACTS.md lines 13-15, 18: readable plain-language rules already ship: Shortwave AI filters are 'scripts you write in plain English', Superhuman builds Auto Labels from 'short AI prompts', Lindy builds work 'from a sentence', Town has a 'Describe your own' box",
    "FACTS.md line 74: the buyer segment is 100,000-200,000 (UNSOURCED), $24M-120M at 100% penetration; no tight starting market is named",
    "PITCH.md line 5: the scope widens to 'its whole job', including work beyond mail; PITCH.md line 17: 'Why now. UNKNOWN.'",
    "FACTS.md lines 55, 63-70: connectors are gatekept: an annual third-party assessment for restricted Gmail scopes on servers, Slack non-Marketplace apps limited to 1 request/min, no new Stripe Connect extensions",
    "prototype: the typed path 'doesn't read for meaning' and sorts by keyword; the setup is a scripted playback; the step that turns speech into rules is not shown (FACTS.md line 165)",
    "FACTS.md line 128: founder test 0 of 10; no founder has stated the premise in their own words"
  ],
  "falsifier": "At least 5 of 20 named founders or solo execs with no human EA, all in one tight segment I could name (for example, seed-stage founders in the middle of a raise), say unprompted on a call that they tried and dropped Duet, Fyxer, Superhuman or Shortwave because it learned behavior they couldn't see or correct. Plus a desk check confirming none of those four shows the user a readable, editable list of the rules it follows. That would be a secret held by a small market the incumbents don't serve.",
  "kill_condition": "By 2026-11-28 (the standing registry kill check): fewer than 3 of 10 named founders with no human EA, not friends of the project, ask to run Keel on their own inbox or offer $20+/mo; or fewer than 5 of 20 name opaque or uneditable assistant behavior as the reason they don't use an existing assistant today.",
  "test": "In 14 days, name 20 founders in one segment (for example, seed founders in the middle of a raise, with no EA). On 15-minute calls, before showing anything, ask what they use for mail triage today and why they stopped or never started with Duet, Fyxer, Superhuman or Shortwave. Then show the voice prototype. Pass: at least 5 of 20 give opaque or uneditable rules as their reason, in their own words, and at least 3 of those 5 ask to run it on their own inbox.",
  "changed": false,
  "new_evidence": ""
}
```
