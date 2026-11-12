# Read test: the 62 value-rewritten drafts (2026-11-12)

Kenneth: "backtest this emails to see how these emails read across to a person".

## 1. Real backtest data (what exists)
- **SHU Outlook history: 0.** `backtest_history.ps1` matched all 311 pipeline addresses against SHU Sent Items and found no Auctus cold email ever sent from this account. Past Auctus emails went out from another account, so there is no reply data here to fit against.
- **Recorded baseline (connect path layer):**
  - Cold email: 0 calls from 66 sends.
  - LinkedIn threads Kenneth opened: 89 of 213 (42%).
  - Pipeline north star: 2 meetings from 244 contacted (2026-09-16).
- **What that means:** past cold email converted at zero, so there's no winning template to backtest against. This read test checks how a recipient would take each email; it doesn't predict a reply rate.

## 2. Deterministic checks (Class C)
- human_voice per-message checks: 62/62 pass. Body is 82-118 words, the subject is 7 words or fewer, with no dashes, no markdown and no slop vocabulary.
- **Length:** these run longer than the 77-word median of real drafts. The value sentence is a ~30-word run-on joined with "and".
- **Repeated phrases:**
  - "that is the work we hand to AI" appears in about 20 emails (the merger, move, fund and growth types). The uncontracted "that is" reads stiff, and the same phrase across a batch reads as template.
  - 57 of 62 open the signal sentence with "I saw".

## 3. Recipient read, one by one (TORQUE's own judgment, not a model-free check)
How a busy owner reads it: does the subject earn the open, is the first line about me, is the value line about my job, and how big is the ask?

**Reads well (about 40):**
- **Wins the open:** subjects where the news is about the reader and the reader owns the decision. "Your first months as CFO" (Blue Wolf), "Your first months as COO" (Modera), "Before you hire the bookkeeper" (KRS), "Before you hire for order entry" (Two Rivers), "Platform six in Fund 8" (Kinderhook), "24 robots, then the office" (O'Neill), "Gallagher Flynn, three months in" (BST), "After the AI Intensive" (Cuddy & Feder, Thalle).
- **Value line fits:**
  - Merger to a managing partner or CEO: two file systems and re-keying is a real, felt pain.
  - Hiring line to the owner or managing partner of a small firm.
  - Fund line to a CFO, COO or CAO at a PE firm.

**Wrong recipient for the value line (fix or re-target, 5):**
- **North Star Title:** this goes to Dave, but the news is that Jana Segarra was named GM. "Most new leaders inherit..." talks to the wrong person. Either send it to Segarra, or reframe it as "with a new GM in place".
- **Archer & Greiner:** this goes to an IP and data attorney, but the news is admin hiring, which she doesn't own. Re-target to the office administrator or managing partner, or drop.
- **Kislak:** this goes to a Hudson County sales agent, but the news is the firm's new headquarters. He doesn't own back-office decisions. Re-target to leadership (CEO Jason Pucci is quoted in the release) or drop.
- **E.F. Hutton:** this goes to the CEO, but the news is the new COO, and the exec line reads as if he's the new leader. Reframe it as "with Geoffrey Liddy building out ops".
- **Chasan:** this goes to a long-time managing partner, and "Most new leaders inherit..." doesn't fit him. Reframe it around the co-managing structure.

**Could land badly (Kenneth's call, 4):**
- **Two lapsed HPD registrations / 58 buildings, two lapsed registrations / One lapsed HPD registration** (Kaled, Gumley Haft, Blue Owl). These are accurate public data and the subjects will get opened, but they read like a compliance notice from a stranger. Some readers take it as a gotcha. A softer version: "Keeping 52 HPD registrations current".
- **Calls that go to voicemail** (Lanzo). The opener points at customer complaints, so it reads as criticism. A softer version: "Catching calls while you're on a job".

**Weak or cryptic subjects (5):**
- "KZA in Westchester", "Latham, and the next practice", "CallTower and the next one", "TRX and the next deal", "Modlin and Knight Frank". They're accurate but give no reason to open.

**Ask friction (all 62):** every email asks a stranger for a 20-minute call at a named time. That ask has produced 0 of 66 before. A lower-friction close that carries the value would be: "Want me to send the two or three I'd start with?" The reply then becomes the yes, and the call comes second. It's worth an A/B split: half meeting ask, half offer.

## 4. Recommended fixes (not applied; waiting on Kenneth)
1. Contract and vary the value lines ("that's", plus 3 different wordings of "the work we hand to AI").
2. Fix the 5 role mismatches above (reframe 3; re-target or drop 2).
3. Soften the 4 risky subjects, or keep them as a deliberate test.
4. Sharpen the 5 weak subjects.
5. A/B the close: about 31 with the meeting ask, about 31 with the "send you the list" offer.
