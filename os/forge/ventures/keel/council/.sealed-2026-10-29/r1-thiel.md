# Thiel lens, round 1

**Restatement:** Keel is a push-first AI assistant for founders and solo execs with no human EA. Overnight it reads their mail and calendar, then presents a morning queue of already-drafted actions (replies, calendar moves, invoice nudges) that they approve, hold or kill. Price: $20–50/user/month.

Lens sources: *Zero to One* (Thiel with Masters, 2014): ch. 3–5 on monopoly versus competition, the four monopoly sources and "start small and monopolize"; ch. 8 on secrets; ch. 13 for the seven questions. Also the essay "Competition Is for Losers" (WSJ, 2014). The analysis below paraphrases these works and quotes none of them. No web searches were run, because FACTS.md settles every fact this vote depends on.

## Through this lens

**1. What is the secret?** The pitch's core belief is "Every assistant waits for you to ask. I'm building one that doesn't" (PITCH.md). Per *Zero to One* ch. 8, a secret is a true thing that most people disagree with. This belief is the opposite: the funded incumbents and the platform owners already hold it and have shipped it.
- Cora sells a twice-daily brief with drafted replies as "your $150,000 chief of staff for $20/month" (FACTS §1a).
- Fyxer drafts replies for 180,000+ users (FACTS §1a).
- Google CC emails a daily "Your Day Ahead" brief and drafts emails (FACTS §1b).
- ChatGPT Pulse pushes overnight cards (FACTS §1b).
- Copilot in Outlook triages the inbox in the background and reschedules conflicts (FACTS §1b).

The "nothing goes out without you" gate isn't a secret either: R8 reports Microsoft kept a human approving the final step (FACTS §1b).

The repo did hold one secret-shaped claim: "It knows one vertical deeply. Horizontal assistants compete with free." The pitch drops it (FACTS §7).

**2. What is the smallest market it can dominate first, and who is in it?** None is named. The pitch's buyer is "founders and solo execs who run several roles with no human EA." There is no primary count of that group (FACTS §2a, `UNSOURCED`), and no conversation with anyone in it is logged (FACTS §7). That is a horizontal category, not a small market with edges. The one tight starting market that was tried, NJ title agencies, failed its Phase-0 gate 0 of 12 (FACTS §3 item 6). The pitch responds by widening the market instead of finding a sharper one. That reverses ch. 5's "start small and monopolize."

**3. Which of the four monopoly sources does it build, and how fast?** None yet. Taking the four sources from ch. 5 in turn:
- **Proprietary technology:** the prototype shows a review UI (the role tabs, the approve/hold/kill bar, the ledger). Draft generation, connectors and accuracy are all outside it (FACTS §6).
- **Network effects:** none. This is a single-player tool.
- **Economies of scale:** they run backwards. The precursor costs about $1,970/mo for one user against a $20–50 price (FACTS §2c). Gmail send scopes also carry a fixed annual CASA assessment (FACTS §2c).
- **Branding:** "Keel" collides with at least two existing software products (FACTS §1e).

The closest thing to a compounding asset is the learned per-user judgment the prototype hints at ("You turned down the last two speaking invites that landed on board days"). Google and Microsoft hold years more of exactly that mail.

**4. Is it 10x better at something that matters, or 20% better at many things?** It is 20% better at most, and only on presentation. Organizing drafts by role tab rather than by inbox, and showing a clear "If you approve:" effect line, is good interface work (prototype). It is not an order of magnitude past Fyxer's or Cora's drafted replies, and any of them could ship it in a sprint. The invoice card implies a cross-system action (accounting) that could differentiate, but the pitch names only mail and calendar connectors (PITCH.md; FACTS §6).

**5. Will this position hold in 2036? What erodes it?** No. The product runs on Gmail and Outlook data that Google and Microsoft own. Both already ship the same push brief (FACTS §1b), and Google also gates third-party access through restricted-scope review (FACTS §2c). Per ch. 5's last-mover argument, the last great development in this market will most likely come from whoever owns the inbox. The pitch names no durability mechanism at all, not even "we'll move faster."

**The seven questions (ch. 13), scored plainly**

| # | Question | Score | Basis |
|---|---|---|---|
| 1 | Engineering (10x) | Weak | It is a UI layer over drafting that competitors already ship (Q4 above). |
| 2 | Timing | Weak | Models and connectors have matured, but they did so for everyone. Platforms shipped push briefs from 2025-09 to 2026-04, and the money arrived in the same window (Fyxer $30M, Instinct $250M) (FACTS §4). The pitch says "Why now: UNKNOWN." |
| 3 | Monopoly | Weak | No small market is named (Q2). |
| 4 | People | Weak | He built and uses the precursor, but its attention layer saw 1 of 43 daily notes used and 0 weekly reviews (FACTS §5). Hours for Keel are UNKNOWN, alongside Alt. Ego, Auctus, school and S&T recruiting (FACTS §5). |
| 5 | Distribution | Weak | The Keel carousel was never confirmed posted. Founder-account distribution for two other ventures logged 0 impressions (FACTS §5). |
| 6 | Durability | Weak | The platform owners hold the substrate (Q5). |
| 7 | Secret | Weak | The core belief is consensus (Q1). |

That is zero strong answers out of seven. This seat needs five to carry an INVEST.

## The deciding reason

There is no secret here, and no small market to own. "Push, don't wait to be asked," with a human approving each send, is the stated thesis of well-funded companies already selling to this exact buyer at this exact price (Cora at $20, Fyxer at $30–50 with 180,000+ users). It is also the thesis of the three companies that own the inbox and calendar. That makes Keel the "crowded category competing on features or price" instant-PASS pattern from "Competition Is for Losers." It also sits in the $20–50 band where, by the repo's own count, every disclosed shutdown sat (FACTS §1c, §3). The one contrarian claim the repo had, that horizontal assistants compete with free, is the one this pitch dropped.

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "Keel is a push-first AI assistant for founders and solo execs with no human EA that reads their mail and calendar overnight and presents a morning queue of already-drafted actions (replies, calendar moves, invoice nudges) to approve, hold or kill, at $20-50/user/month.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1a: Cora, twice-daily brief and drafted replies, marketed as 'your $150,000 chief of staff for $20/month'",
    "FACTS.md §1a: Fyxer, drafted replies, $30-50/user/mo list, $17M-25M ARR, 180,000+ users, $40.5-43M raised; realized ~$7.9/user/mo",
    "FACTS.md §1b: Google CC daily 'Your Day Ahead' brief that drafts emails (2025-12-16); ChatGPT Pulse overnight push cards (2025-09-25); Copilot in Outlook background triage and conflict rescheduling (2026-04-27), with a human approving the final step per R8[59]",
    "FACTS.md §7: R4's load-bearing claim 'It knows one vertical deeply. Horizontal assistants compete with free.' is not carried into PITCH.md",
    "FACTS.md §1c / PITCH.md: R4 'Every disclosed shutdown was $20-50/mo'; the pitch prices at $20-50/user/mo",
    "FACTS.md §3: Pragmatic 'Jamie', a CC-on-email assistant at $12/mo, shut down because too few users would pay for it and actively use it",
    "FACTS.md §2a: no primary count of the pitched buyer (UNSOURCED); FACTS.md §3 item 6: the one tight wedge tried (NJ title) failed Phase-0 0 of 12",
    "FACTS.md §2c: precursor cost ~$1,970/mo for one user vs a $20-50 price; Gmail restricted scopes require an annual CASA assessment",
    "prototype: approve/hold/kill queue over five drafted items with role tabs and an 'If you approve:' effect line; no connector, no draft generation, no data asset shown",
    "PITCH.md: 'What they do today' UNKNOWN; 'Why now' UNKNOWN"
  ],
  "falsifier": "A named, countable segment of 20-50 founders who have tried Fyxer, Cora, Superhuman, Copilot or Gemini and say, in their own words, that those tools fail them on a point the inbox owners structurally cannot fix (for example, cross-system actions into accounting, CRM or cap-table tools), plus a mechanism Keel accrues that compounds (a proprietary data asset or a network effect) and that Google and Microsoft cannot copy by shipping a feature.",
  "kill_condition": "By 2026-11-28 (the existing projects/keel.md kill check), the idea is dead if Kenneth cannot name a starting segment of 20-50 identifiable founders and show at least 5 of them, in their own words, holding the premise and naming why the incumbent AI inbox tools fail them.",
  "test": "List 30 named founders or solo execs with no human EA from networks Kenneth already has and hold 10 discovery calls within 14 days. Pass: at least 5 of 10 say, unprompted, that unattended roles cost them, AND that they tried or rejected an existing AI inbox tool (Fyxer, Cora, Superhuman, Copilot, Gemini) for a specific reason Keel's design fixes. Kill: 2 or fewer, or the majority report an incumbent already does it well enough.",
  "changed": false,
  "new_evidence": ""
}
```
