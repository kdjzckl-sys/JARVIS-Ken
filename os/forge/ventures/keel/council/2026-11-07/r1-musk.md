# Elon Musk lens — round 1

**Restatement:** Keel is a phone-first app for founders and executives with no human EA. The founder talks each assistant (Pipeline, Calendar, Investors and so on) into existence, and Keel writes it a one-page charter he can edit. The assistant then tracks leads and holds time inside his own accounts by itself, and drafts anything addressed to another person for a one-tap send, at $20–50/user/mo.

Lens sources, paraphrased: first-principles reasoning (public interviews, e.g. TED 2013: price the raw inputs, then ask why the finished thing costs so much more); "the algorithm" and the idiot index (Walter Isaacson, *Elon Musk*, 2023: question each requirement and name its owner, delete before you optimize, automate last); importance over odds (public interviews). Judged against the frozen `PROTOTYPE-SNAPSHOT.html`, not FACTS §8.

## Through this lens

**1. What does the incumbent cost, what is the floor, and what is the idiot index?**
The human incumbent costs about $6,380/mo (BLS median EA wage $76,590/yr) or $3,000/mo (Athena) (FACTS §4). The raw inputs for software are inference, which Cora reports at under $5/user/mo (FACTS §4), and speech-to-text. Speech-to-text runs about $0.003–0.017/min (secondary, search summary: https://costbench.com/stats/ai-transcription-apis-pricing-2026/), so the snapshot's 2:20 setup costs one to four cents. Against that floor the human EA's idiot index is roughly 1,000x, but that gap was closed before Keel arrived. Software already sells this job at $0–50: Claude Projects free/$20, Cora $20, Lindy from $29.99, Fyxer at $37–49 list but about $7.9 realized, Pipedrive at $14–79 with draft-mode sequences (FACTS §1, §4, A1, A2). Today's software price sits only about 1.6–4x above the floor ($7.9 or $20 against under $5), which leaves little for Keel to collapse.

**2. Which requirements are assumed, and who owns each?**
- **Voice setup.** Owner: Kenneth (PITCH, 11-07). It assumes founders want to talk for two or three minutes, but no founder has been asked (FACTS §7: 0/10). A free substitute already ships, phone keyboard dictation (FACTS §2, W24; that it reaches a web page as typed text is marked UNSOURCED).
- **Several assistants.** Owner: Kenneth. The snapshot builds one. Calendar and Investors are "Suggested next" cards, and its own sheet says "Adding a fourth isn't part of this prototype."
- **"Acts alone inside his accounts."** Owner: the chair's line from Kenneth's rule (USE-CASES.md). It holds only inside Keel's own memory:
  - The snapshot's calendar holds need `calendar.events`, which v1.3 doesn't hold, and the API warns that "some emails might still be sent" (FACTS A3).
  - Labelling mail needs `gmail.modify`, which is Restricted and counted as able to send (FACTS A3).
- **HubSpot, Stripe, Slack, ATS and bank connectors.** These come from the chair's draft (USE-CASES.md), with no Kenneth line behind them, so nobody owns them. Each has its own gate (FACTS §3):
  - Slack limits apps outside its Marketplace to 1 request per minute.
  - Stripe Apps grant permissions per object.
  - Gmail needs a CASA assessment every 12 months.
- **$20–50/mo.** Owner: Kenneth (10-29). No cost figure supports it.
- **Hours per week.** UNKNOWN, and nobody owns it (PITCH).

**3. What can v1 delete? Is the pitch optimizing something that shouldn't exist?**
Applying the deletion step strips most of v2:
- Voice goes: keyboard dictation does it for $0.
- The roster goes: keep one assistant.
- HubSpot goes: the snapshot itself says "Until then, Pipeline keeps its own list of leads from your mail."
- Calendar write goes: keep read-only.
- The send scope is already gone: Approve "opens it in your mail app to send."

What survives is v1.3 plus a lead memory and a quiet-lead rule. Its unit is one drafted follow-up to a lead who has gone quiet for N days. That unit already exists elsewhere (FACTS A2, §1): it is a Pipedrive sequence step with "Send automatically" off, a HubSpot manual email task, and a Cora or Fyxer draft. v2 runs the algorithm backwards. It adds five requirements to the product the council killed (voice, charters, lead memory, roster, connectors beyond Google; PITCH "What exists") and deletes none of them. It also polishes the one-time setup while the recurring unit, the daily draft, carries the cost and the value. Duet's page sells "no prompts or setup" (FACTS §1, W1), so the incumbent has already deleted the step Keel is building.

**4. What are the unit economics at 100 and at 10,000 users?**
Inputs:
- List price $20–50 (PITCH). The category's realized price is about $7.9 (Fyxer, FACTS §4).
- Inference under $5/user/mo per assistant (Cora, FACTS §4). Keel's own cost is unmeasured: v1.3 is "Nothing deployed or pushed" (FACTS §7) and no real inbox has run through it (10-29 VERDICT §1 item 3). The only measured cost in the lineage is JARVIS at about $1,970/mo for one user (FACTS §7).
- Speech-to-text: about $0 per user.
- CASA: reported between $540 and $15,000–75,000 per year (FACTS §3).

At **100 users**:
- Revenue: $2,000–5,000/mo at list, or $790 at the realized benchmark.
- Inference: $500/mo with one assistant, up to about $1,500 with three assistants that each read mail separately (my extrapolation, not sourced).
- CASA: $45/mo at the low quote, $1,250–6,250/mo at the high.
- Gross margin: about 65% in the best case ($20 list, one assistant, cheap CASA). It is negative at the realized price with three assistants or with the high CASA quote.
- 100 is exactly Google's Testing-mode user cap (FACTS §3), so verification has to be finished by the time this volume is reached.

At **10,000 users**:
- Revenue: $200k–500k/mo at list, or $79k at realized.
- Inference: $50k–150k/mo. Fixed costs round to nothing.
- Margin: positive at list price, near zero or negative at realized price with three assistants.

The structural problem: Class A pins Keel's inference to Anthropic ("user mail never leaves Anthropic", FACTS §2, R17). Anthropic sells Duet, which takes "text or voice", has 6,000+ connectors and waits for approval before sending, inside its $20 Pro plan (FACTS §1 W1, A1; N3). Keel's cost floor is therefore its competitor's retail price. Keel can match that price only by giving up margin, and it can never undercut it on the same input. Duet is a US-only research preview with a waitlist (W1), so part of this pressure is still to come. Lindy and Claude Projects ship today.

**5. Is the outcome important enough for Kenneth's hours?**
The outcome is a convenience layer in a field where Town raised $108M at a $1B valuation and the model vendors bundle the job (FACTS §1). That is a modest outcome at poor odds, not the case the lens credits, where something important is worth doing against the odds. On the other side of the ledger (FACTS §7):
- compass doesn't name Keel.
- Alt. Ego is halted, and Auctus is on its 13th straight miss.
- Kenneth wrote "Decided against a third company" on 08-28.
- The founder test reads 0/10, three weeks before its 11-28 kill check.

Hours per week: UNKNOWN.

## The deciding reason

The product changed its interface, not its cost structure. My 10-29 reason had three parts: no cost advantage at $20–50, the human-EA price gap already taken, and no measured cost. v2 answers none of them:
- The new part, voice that becomes a charter, costs about a cent per setup to provide. It can't be a cost edge, and it is the cheapest thing for an incumbent to copy.
- The vendor Keel must buy inference from under Class A already sells a voice-instructed, approval-gated assistant inside a $20 plan.
- v2 adds requirements to a killed product instead of deleting any. The one unit that survives deletion is a drafted follow-up, which CRMs and inbox tools already produce at $0–50, and Keel still has no measured cost for it.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "Keel is a phone-first app for founders and executives with no human EA: he talks each assistant (Pipeline, Calendar, Investors) into existence, Keel writes it a one-page editable charter, and the assistant tracks leads and holds time inside his own accounts on its own while drafting anything to another person for a one-tap send, at $20-50/user/mo.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'There is no new customer fact.' and 'Revenue. $20-50 per user per month (Kenneth, 10-29)' with no cost line under it",
    "PITCH.md 'What exists': v1.3 has 'no voice, no charters, no lead memory, a single assistant, and no connectors beyond Google', so v2 adds five requirements and deletes none",
    "FACTS.md §1 / A1: Claude Duet takes 'text or voice', has 6,000+ connectors, waits for approval before it sends, included in Pro/Max/Ultra (W1); Pro is $20/mo (N3)",
    "FACTS.md §2: 'Anthropic models (Class A: user mail never leaves Anthropic)' (R17), so Keel's inference floor is its competitor's retail API price",
    "FACTS.md §4: Fyxer realizes about $7.9/user/mo against $30-50 list; Cora's inference cost fell to under $5 per user/mo",
    "FACTS.md §3: gmail.readonly is Restricted; CASA assessment repeated every 12 months, reported $540 to $15,000-75,000/yr; Testing mode capped at 100 users with 7-day refresh tokens",
    "FACTS.md §3: Slack apps outside the Marketplace limited to 1 request per minute and 15 objects on conversations.history",
    "FACTS.md A2: Pipedrive sequence steps have a 'Send automatically' toggle (off = draft), $14-79/seat; HubSpot Sequences auto-send on Professional, $90/seat",
    "FACTS.md A3: calendar holds need calendar.events, which v1.3 does not hold; events.insert warns 'some emails might still be sent'; labelling needs gmail.modify (Restricted)",
    "FACTS.md §7: JARVIS costs about $1,970/mo for one user; v1.3 'Nothing deployed or pushed'; founder test 0/10; compass does not name Keel",
    "USE-CASES.md: the Customers, Money and Hiring assistants need Slack, Stripe, bank/accounting and ATS reads, none owned by a Kenneth line",
    "prototype: roster shows one built assistant; Calendar and Investors are 'Suggested next' and 'Adding a fourth isn't part of this prototype'",
    "prototype: HubSpot line reads 'Not connected... Until then, Pipeline keeps its own list of leads from your mail', so the connector is deletable",
    "prototype: Approve 'opens it in your mail app to send'; the recurring unit is one drafted follow-up to a lead quiet N days",
    "https://costbench.com/stats/ai-transcription-apis-pricing-2026/ (search summary, secondary): speech-to-text about $0.003-0.017/min, so a 2:20 voice setup costs about one to four cents"
  ],
  "falsifier": "A measured variable cost at or under $10/user/mo on 3 or more non-Kenneth inboxes, together with at least 2 of those 3 founders paying $20+/mo while knowing a $20 Claude plan or Lindy does a similar job. That would prove the price holds above the bundle on a cost Keel controls. Or a source showing a Keel cost component that runs below Anthropic's API price while staying inside Class A.",
  "kill_condition": "By 2026-11-28 (the ratified kill check): fewer than 3 of 10 named no-EA founders ask to keep using it, ask to run it on their own inbox, or offer $20+/mo; or no per-user cost has been measured on any non-Kenneth inbox; or the measured variable cost is above $10/user/mo.",
  "test": "14 days, 2026-11-08 to 2026-11-22: run v1.3 as already built (gmail.readonly, drafts only) in Google Testing mode on 3 non-Kenneth founders' inboxes, with one quiet-lead rule each founder writes by phone keyboard dictation. Build no Keel voice, no roster and no new connectors. Log tokens per user per day and Kenneth's hands-on hours per user. Pass: median variable cost at or under $10/user/mo extrapolated, at most 1 hour per user per week of Kenneth's time, AND at least 2 of 3 founders commit in writing to $20+/mo after being told Claude Pro/Duet and Lindy are the alternatives. Missing any one of the three means the price-over-cost gap isn't there.",
  "changed": false,
  "new_evidence": ""
}
```
