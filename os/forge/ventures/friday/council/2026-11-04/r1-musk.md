# Elon Musk lens — round 1

**Restatement:** FRIDAY is a Windows desktop overlay, hidden from screen share, that transcribes both sides of a live call, answers on a keypress through Claude (a ~1.5 s warm lane and a 22-67 s connector lane) and writes a recap when the call ends. The pitch asks whether to turn it from Kenneth's personal tool into a product for people who run back-to-back calls across several roles.

Lens sources: first-principles reasoning as he described it in public interviews (TED 2013, pricing a battery pack from its commodity inputs); "the algorithm" and the idiot index, both as Walter Isaacson reports them in *Elon Musk* (2023). Paraphrased, not quoted.

## Through this lens

**1. What does the incumbent cost, what does it cost at the floor, and what is the idiot index?**
Incumbent prices: Cluely Pro costs $19.99/mo, and its only screen-share-hidden tier costs $149.99/mo (FACTS §1 row 1). Zoom AI Companion is included at no extra cost with paid Zoom licenses (row 5). Pluely, Glass and Natively ship the same overlay pattern free under MIT or GPL (row 8).

The floor, priced from the prototype's own parts:
- Speech-to-text is local faster-whisper on the user's CPU, so $0 at the margin (config.yaml `whisper`).
- Capture-hiding is a free Windows API, available since 2020 (FACTS §4).
- Answers are Haiku and Sonnet turns. My arithmetic is below.

For a heavy user, that puts the raw-material cost at roughly $8-29/mo. Cluely's $149.99 tier therefore has an idiot index of about 5-19x, but the premium is paid for a component whose raw-material cost is zero, and the free clones and Zoom's bundling have already collapsed it. An idiot index someone else has already collapsed is not an opening.

**2. Which requirements are assumed rather than true, and who owns each?**
| Requirement | Owner | Status |
|---|---|---|
| Hidden from screen share | No named owner | Free since 2020, and the market is moving against it: Google and McKinsey brought back in-person rounds (FACTS §4). |
| Live answer in 1.5 s | No named owner | Never used in a real meeting. inbox.md L207's P0 still says not to run it in one (FACTS §5). |
| Reaches the whole connector fleet | Kenneth only | Nobody else has his fleet. Granola now ships an MCP server and APIs (FACTS §4). |
| Runs on the user's own Claude subscription | Assumed | Not true. config.yaml L4-5 relies on "the `claude` CLI already authorized on this box". Anthropic's Agent SDK docs say third-party developers may not offer claude.ai login or rate limits in their products without prior approval, and should use API keys ([code.claude.com](https://code.claude.com/docs/en/agent-sdk/overview)). So the $0-COGS path is closed, and Kenneth would carry inference cost himself. |
| Any device via Vercel | Kenneth (10-21) | Conflicts with physics. The TORQUE brief itself notes that iOS Safari can't capture the other party and a browser tab can't hide from screen share (os/auctus/routed/2026-10-21-friday-web-vercel.md L18, L21). |
| Recap of what was decided, for follow-ups | Kenneth through TORQUE, 2026-10-21 (FACTS §5) | The only requirement with a named owner and a recorded need. Its recap.json seam is STAGED, not applied. |

**3. What can v1 delete?**
Run the algorithm's delete step on that list. The stealth overlay goes, along with the warm lane, the gated third-party lane, the hotkeys, auto-assist and voice-arming. None of them has an owner with a recorded need.

What survives is transcript plus structured recap feeding Auctus follow-ups. That is the core feature of Otter, Fireflies, Granola and Zoom's bundle (FACTS §1). The 239 selftests, three answer lanes and egress gates were optimization spent on the component that should have been deleted first (steps 2 and 3 run in the wrong order).

**4. Unit economics at 100 and at 10,000 customers.**
The pitch names no price (PITCH L15), so I use Cluely Pro's $19.99 as the reference. All of this is my arithmetic.

Per-meeting inputs:
- Prices come from third-party aggregators ([nOps](https://www.nops.io/blog/anthropic-api-pricing/), [developersdigest](https://www.developersdigest.tech/models/speech/deepgram)). Haiku 5.5's own price wasn't found, so Haiku 4.5 stands in.
- **Warm lane:** the context is capped at 6,000 chars plus history re-sent until the recycle (config.yaml L70-71, L127). I assume about 8k input and 150 output tokens per question at $1/$5 per million, which is about $0.009 a question. Ten questions come to about $0.09.
- **Deep lane:** two lookups plus the recap, about 75k input and 2k output tokens at $3/$15 per million, which is about $0.26.
- **LLM total:** about $0.10-0.35 a meeting, depending on prompt caching.
- **Hosted speech-to-text** (the Vercel version Kenneth asked for): 2 channels × 45 min × $0.0077/min, which is about $0.69.

The pitch's own user, a back-to-back caller at about 84 meetings/mo:

| | Desktop | Hosted |
|---|---|---|
| COGS per user per month | $8-29 | $66-87 |
| Gross per user at $19.99 | -$9 to +$11 | -$46 to -$67 |
| 100 customers ($2.0k MRR) | -$0.9k to +$1.2k a month | about -$5k to -$7k a month |

The 100-customer figures come before support costs. The product is Windows-only, needs a VB-Cable or Stereo Mix setup, and has no installer, auth or billing (FACTS §6).

At 10,000 customers × $19.99 the revenue is $200k MRR. That is about 46% of Cluely's entire disclosed $5.2M ARR, reached with $20.3M raised (FACTS §1). FACTS §5 records "No channel to outside meeting-copilot users exists for FRIDAY." The economics only work at a scale that has no path to it.

**5. Is the outcome important enough for Kenneth's hours?**
FRIDAY is absent from compass.md. Both compass bets face dated kill checks: Alt. Ego on 11-06 and Auctus on 12-01 (FACTS §5).

On importance against odds, the importance is low and the odds are poor. The pitch is a second Cluely-style overlay in a category that has a $20M-funded leader, a $1.5B Granola and a free bundle in Zoom. The ambition doesn't justify the odds.

## The deciding reason

There is no cost structure here that beats the incumbents on first principles. The raw materials are local Whisper, a few cents of model calls per meeting and a free 2020 Windows API. Free clones and Zoom's bundle already sell at that floor, so Kenneth would enter at a price of zero with no cost edge. He would also carry the COGS himself, because Anthropic bars third-party products from riding users' claude.ai subscriptions without approval.

Run the delete step and the only requirement with a named owner is Kenneth's own post-call recap for Auctus follow-ups. That is an internal tool, already sold as a commodity, not a product.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "FRIDAY is a Windows desktop overlay, hidden from screen share, that transcribes both sides of a live call, answers on a keypress via Claude and writes a recap at the end; the pitch asks whether to productize it for people who run back-to-back calls across several roles.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1 row 8: Pluely (MIT), Glass (GPL-3.0) and Natively ship the same hidden-overlay pattern free",
    "FACTS.md §1 row 5: Zoom AI Companion in-meeting AI is included at no extra cost with paid Zoom licenses",
    "FACTS.md §1 row 1: Cluely Pro is $19.99/mo; only the $149.99/mo tier is hidden from screen share",
    "FACTS.md §4: WDA_EXCLUDEFROMCAPTURE has been a free Windows API since Windows 10 2004 (2020)",
    "https://code.claude.com/docs/en/agent-sdk/overview: unless previously approved, third-party developers may not offer claude.ai login or rate limits in their products; API keys instead",
    "prototype: config.yaml L4-5 and brain.cli: answers run through 'the claude CLI already authorized on this box', i.e. Kenneth's own subscription, which a product can't reuse",
    "FACTS.md §5: the only recorded pull is post-call context for Auctus follow-ups (os/auctus/routed/2026-10-21-friday-web-vercel.md L7); the recap.json seam is STAGED",
    "FACTS.md §5: no repo evidence of a real-meeting session; inbox.md L207 P0 says not to run it in a real meeting",
    "FACTS.md §5: 'No channel to outside meeting-copilot users exists for FRIDAY'",
    "https://www.developersdigest.tech/models/speech/deepgram: Nova-3 streaming about $0.0077/min, so the hosted lane is about $0.69 per 45-min two-channel meeting before any LLM cost"
  ],
  "falsifier": "Outside buyers who already pay for Cluely, Otter or Granola paying at least $30/mo specifically for connector-aware answers or recaps that their current tool can't produce, with a measured API cost per user per month at or below 40% of that price; or written Anthropic approval to run on end users' claude.ai subscriptions, which would take COGS to zero.",
  "kill_condition": "If by 2026-11-18 no person outside Kenneth's own setup has paid or pre-paid at least $20/mo for FRIDAY, the product idea is dead; only the internal recap seam for Auctus follow-ups survives, as a tool, not a venture.",
  "test": "In 14 days, hand-deliver FRIDAY's core unit to 3 outside people who take 10+ external calls a week and already use a notetaker: for 5 of their calls each (all-party consent), Kenneth produces the recap plus a context-aware follow-up draft from their own calendar/CRM notes, logging API dollars and his minutes per meeting. Pass: at least 2 of 3 pay or pre-pay $30/mo or more AND logged API cost times their monthly call volume is $12 or less per user (60%+ gross margin). Anything less confirms the PASS.",
  "changed": false,
  "new_evidence": ""
}
```
