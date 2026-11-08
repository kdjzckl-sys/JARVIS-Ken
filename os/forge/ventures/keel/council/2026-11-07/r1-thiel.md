# Peter Thiel lens — round 1

**Restatement:** Keel is a phone-first app for founders and executives. The founder talks one or more named assistants into existence by voice (Pipeline, for lead follow-up, comes first), and Keel writes each one's charter as an editable one-page document. Each assistant tracks and remembers inside the founder's own accounts and drafts anything addressed to another person for a one-tap send, at $20–50 per user per month.

Lens sources: *Zero to One* (Thiel with Blake Masters, 2014), ch. 13 "Seeing Green" for the seven questions, and ch. 3–5 for the four monopoly sources and the last-mover argument. Also "Competition Is for Losers" (*Wall Street Journal*, 2014). Everything here is paraphrase. Nothing is quoted from either work.

## Does v2 answer what killed it?

On 10-29 this seat voted PASS at HIGH confidence for three reasons: no secret, no small market to own, and none of the four monopoly sources (2026-10-29 VERDICT.md §4). v2 changes how setup works (voice, then a charter) and how wide the product is: a single queue becomes a roster of up to ten assistant types (USE-CASES.md L18–31). Neither change addresses any of those three reasons. The wider scope also moves away from the small-market requirement.

## Through this lens

**1. What is the secret?** The pitch doesn't state one. It says "Why now. UNKNOWN." (PITCH L31) and "What they do today. UNKNOWN." (L20). Its "why him" is that the pattern worked for Kenneth, and whether it transfers is "UNKNOWN" (L35). The closest thing to a secret is the rule that the assistant acts alone inside the founder's accounts and drafts anything that reaches a person (USE-CASES L11–14). Keel's own model supplier already publishes that rule as its default: Claude Duet "asks you before sensitive operations like sending messages or paying" (https://claude.com/product/claude-duet, read 2026-11-07; FACTS A1 L227). Per *Zero to One* ch. 13, a secret is an important truth that few agree with. A premise the category's largest supplier ships as standard is consensus.

**2. What is the smallest market it can dominate first, and who is in it?** The pitch names "founders and executives" (PITCH L18), and USE-CASES lists ten assistants, from Pipeline to Admin (L22–31). That is a horizontal tool for a broad buyer. Its only size estimate is 100,000–200,000 founders without an EA, and that figure is itself `UNSOURCED` (FACTS L74).

The prototype points at a narrower wedge: founders who do their own cold outreach and lose leads after the first email (snapshot SEGMENTS, t=0). That segment is the home ground of sales-sequencing tools. HubSpot sequences send on their own and unenroll a contact who replies or books (FACTS L234). Pipedrive has a "Send automatically" toggle, and with it off each step becomes a draft (FACTS L239). A drafts-only Pipeline is Pipedrive with that toggle off, so Keel doesn't start with a big share of anything.

**3. Which of the four monopoly sources does it build, and how fast?** None of them (*Zero to One* ch. 5).
- **Proprietary technology:** none is built. FACTS found no shipped product that turns a spoken setup into an editable list of rules (L28). That is exactly the step the prototype fakes. Setup is a script played at 8x, and typed text is sorted by a keyword regex that "doesn't read for meaning" (snapshot `classify()` L1162–1170, L1189). Built for real, it would be a prompt to Anthropic's API (FACTS L47), which any competitor can call at the same price.
- **Network effects:** none. Each charter and each memory belongs to one founder. Nothing improves for user B when user A joins.
- **Economies of scale:** reversed. A third party pays for Google's annual security assessment to use restricted Gmail scopes (FACTS L55), and Slack caps non-Marketplace apps at 1 request a minute (FACTS L70). The platform owners face neither.
- **Branding:** the proposed line, "Keel never writes to anyone without your tap" (USE-CASES L37), restates Duet's default.
- **Lead memory, the one possible lock-in, is undone by Keel's own demo.** Pipeline "Read 30 days of your sent mail. Logged 23 leads" in a single step (snapshot L615), so a rival with the same Gmail scope rebuilds that memory just as fast. The charter is a plain-text page the founder can paste into Claude Projects or a Gem (FACTS L225–226). Making it legible also makes it portable.

**4. Is it 10x better at something that matters, or 20% better at many things?** At most it is about 20% better, and only at setup. Lindy already takes a job described in conversation (FACTS L228). Claude Projects, Gems and custom GPTs already hold several named assistants, each with its own instructions (FACTS L224–226). Phone dictation already puts speech into any of those text boxes (FACTS L40; L48 is `UNSOURCED`). Kenneth's own example job is follow-ups and booking (PITCH L12). On that job Keel does less than the tools that already serve it, because they send and Keel drafts.

**5. Will the position hold in 2036, and what erodes it?** Keel rents its substrate from its competitors:
- the model, from Anthropic, which includes Duet in its Pro, Max and Ultra plans (FACTS L11, L47);
- the mailbox, from Google, which has Gemini and Spark (FACTS L19);
- the connector gates, from Google, Slack and Stripe (FACTS §3).

Per *Zero to One*'s last-mover argument, the last great development in this market most likely comes from whoever owns the model and the inbox. The pitch makes no durability case at all, not even "we'll move faster."

**Scored against the seven questions (*Zero to One* ch. 13)**

| Question | Answer | Line it rests on |
|---|---|---|
| Engineering | Weak | Converting speech to a charter isn't built (snapshot L1162). v1.3 has "no voice, no charters, no lead memory, a single assistant" (PITCH L29) |
| Timing | Weak | "Why now. UNKNOWN." (PITCH L31). The 24-month changes favor platforms: Duet on 10-21, Slack throttling, Stripe closing new extensions (FACTS §6) |
| Monopoly | Weak | Broad buyer, with an `UNSOURCED` size (FACTS L74) |
| People | Unknown | Transfer to other founders is "UNKNOWN" (PITCH L35); founder test 0/10 (FACTS L128) |
| Distribution | Weak | 0 calls logged; every founder-facing channel so far returned zero (FACTS L138–142) |
| Durability | Weak | Rests on suppliers that are also competitors (FACTS L11, L47) |
| Secret | None | None stated, and the boundary is already Duet's default |

None of the seven is strong. This lens needs five to carry an INVEST.

**What the pitch genuinely has.** There are two real gaps. FACTS found no shipped product that turns a spoken setup into an editable list of rules (L28). Duet's page describes a single agent and says nothing about multiple assistants (fetched today). Duet is also only a US research preview with a waitlist (FACTS L11), so it isn't yet universal. Both gaps are features a platform can close in one release. Neither is a truth about the market that incumbents have wrong. Two of the three roster cards in the snapshot are "Suggested next" placeholders, and adding a fourth "isn't part of this prototype" (snapshot L659–662, L360).

## The deciding reason

v2 changed how setup works and widened the product, but it still has no secret. Its defining rule is to act alone inside the founder's accounts and draft anything that reaches a person. That is the published default of Claude Duet, from Keel's own model supplier, inside plans the buyer may already pay for. And its Pipeline job is a sales sequencer with auto-send turned off. The one new step, turning speech into an editable charter, isn't built, and it would be a prompt on an API every competitor can call. So it builds none of the four monopoly sources. The move from one queue to ten assistants for "founders and executives" heads away from a small market Kenneth could own. Competing on setup convenience against the companies that own the model and the inbox is exactly the competition this lens says to escape.

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "Keel is a phone-first app where a founder or executive talks one or more named assistants (Pipeline first) into existence by voice; Keel writes each one's charter as an editable page, and each assistant tracks and remembers inside the founder's own accounts while drafting anything to another person for a one-tap send, at $20-50/user/mo.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md L31: 'Why now. UNKNOWN.'; L20: 'What they do today. UNKNOWN.'; L35: whether JARVIS transfers to other founders is 'UNKNOWN'. No secret is stated",
    "PITCH.md L18 and USE-CASES.md L22-31: the buyer is 'founders and executives' across ten assistant types, a horizontal market rather than a small one to own",
    "FACTS.md L74: the only size is 100,000-200,000 founders without an EA, marked UNSOURCED",
    "FACTS.md A1 L227 and https://claude.com/product/claude-duet (read 2026-11-07): Duet takes 'text or voice' and 'asks you before sensitive operations like sending messages or paying', the same boundary as USE-CASES.md L11-14, from Keel's own model supplier (FACTS.md L47)",
    "FACTS.md L234, L239: HubSpot sequences auto-send and unenroll on reply or booking; Pipedrive's 'Send automatically' toggle off makes each step a draft, so drafts-only Pipeline equals an existing toggle",
    "FACTS.md L224-226, L228: custom GPTs, Gems and Claude Projects already hold several named assistants with instructions; Lindy already sets up a job by conversation",
    "FACTS.md L55, L70: Google's annual assessment for restricted Gmail scopes and Slack's 1 request/min cap on non-Marketplace apps tax a third party and not the platform owners",
    "prototype (PROTOTYPE-SNAPSHOT.html L1162-1170, L1189): turning setup into a charter is a keyword regex that 'doesn't read for meaning'; the one step FACTS.md L28 found unshipped is the step the prototype fakes",
    "prototype (PROTOTYPE-SNAPSHOT.html L615): Pipeline 'Read 30 days of your sent mail. Logged 23 leads' in one step, so lead memory is rebuildable by any rival with the same scope, which means no switching-cost moat",
    "FACTS.md L128-129: founder test 0/10, kill check 2026-11-28; PITCH.md L7: 'There is no new customer fact.'"
  ],
  "falsifier": "Two things would flip this to INVEST together, and either alone moves it to MEDIUM. First, a named starting market of no more than about 50 identifiable buyers, of whom at least 5 say in their own words on a call that the sequencers and assistant platforms get something wrong that a spoken charter plus drafts-only fixes. Second, a mechanism that compounds and that a rival holding the same Gmail scope could not copy, such as data that crosses users, a network effect, or a distribution lock.",
  "kill_condition": "By 2026-11-28 (the registry kill check), fewer than 3 of 10 named founders with no EA, not friends of the project, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo. Or no call produces a founder who names, unprompted, a failure of the incumbents (HubSpot/Pipedrive/Apollo sequences, Duet, Lindy, Gmail plus ChatGPT) that the charter-plus-drafts model fixes.",
  "test": "By 2026-11-21, name 20 founders who do their own cold outreach and have no EA or SDR, none of them friends of the project. On each call, first ask open questions about what they have tried for follow-ups and why it stopped, before showing anything, then walk them through PROTOTYPE-SNAPSHOT.html. Pass: at least 5 of 20 say in their own words that a sequencer or AI assistant failed them for a reason the spoken charter plus drafts-only fixes, and at least 3 of those 5 ask to run Pipeline on their own inbox or offer $20+/mo. Fewer than 5 means the premise isn't a secret, because the incumbents already serve these founders.",
  "changed": false,
  "new_evidence": ""
}
```
