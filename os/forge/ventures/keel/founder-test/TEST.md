# Keel founder test (Kenneth runs it; ANVIL keeps score)

**Why:** Pitch Council KILL 0-7 (council/2026-10-29/VERDICT.md). Kenneth chose 2026-11-01 to hold the park and test first.
v1 is frozen after phase 2 until this test passes.
**Kill check: 2026-11-28.** Aim to finish by 2026-11-15 (graham's 14 days).
**Pass:** at least **3 of 10** do one of these: ask to keep using it, ask to run it on their own inbox, or offer to pay $20+/mo.
**Kill:** fewer than 3 of 10, or the 10 names aren't written down by 11-28.

## Instrument check (ANVIL, 2026-11-01)
The prototype was first rendered 11-01, in headless Chrome at 1280x800 and 390x844. Results:
- Renders in ~1.3 s. No errors (two expected CDN dev notices only), no failed requests.
- Approve, H and K all work, and the queue drains to "Clear until tomorrow".
- Buttons are 48 px tall; no sideways scroll on a phone.

Two things to know before a call:
- It needs internet (React, Tailwind and framer-motion load from pinned CDNs).
- On a laptop screen the drafted reply sits below the fold, so watch whether they scroll to read it before deciding. Not reading it is a finding too.

## Before the first call (graham: write the list BEFORE day 1, so you can't pick friendly faces after the fact)
Fill all 10 rows of the log's `who` column now: founders or solo execs with **no human EA**, **not friends of the project**, and not JARVIS users.

## The link (Kenneth chose 2026-11-01: a private link so founders drive it themselves)
**https://claude.ai/artifact/HRhy8J7MtUWLo4zToJYeGF**: the prototype, unchanged, hosted privately. **Nobody can open it until you share it** from the page's
Share menu, so share it per call or with one link for the test. Then they open it on their own phone or laptop while sharing their screen with you.
ANVIL deletes it after the 2026-11-28 kill check unless you say keep it. The local file is the fallback: `os/forge/ventures/keel/prototype/index.html`.

## Each call, about 15 minutes. They drive the link; you watch their screen.
1. **Ask first, show nothing yet:** "What do you do today for email and calendar?" Write down their tools (Fyxer, Cora, Superhuman, Copilot,
   Gemini, a VA, nothing). This fills PITCH.md's "what they do today" UNKNOWN (bezos).
2. **Hand it over and say nothing while they use it** (jobs). Note whether they reach the approve/hold/kill ledger without help.
3. **Then one open question:** "What would this replace for you, if anything?" Don't pitch, and don't explain features they missed.
   **Added 2026-11-07 from the use-case research** (`research/use-cases/USE-CASE-RESEARCH.md` §5). After step 3, if there's time, ask two or three of these. Each one can kill a top-3 assistant:
   - "Walk me through the last lead or investor thread that went quiet. How did you notice, and what did it cost?" (Pipeline)
   - "How many follow-ups do you send a week? Would you tap each one?" (This tests the draft rule against approval fatigue.)
   - "When did you last send an investor update, how long did it take, and with what?" (Investors)
   - "Before your last outside meeting, what did you look up, and where?" (Meeting Brief)
   - "Would you connect read-only Gmail and Stripe for this? What is that worth a month?" (the $20+ bar)
   Optional last two minutes: the voice prototype (https://claude.ai/artifact/KbUZvifSRJ1GVQRNgPHJph, private until you share it). Show its lead queue first, then the setup, because the queue needs no voice (graham, round 2). This doesn't change what counts in step 4.
4. **Log the outcome the same day.** Only an ask THEY make counts. "Cool" doesn't.

## Log (one row per person; this file stays in the repo and isn't shared anywhere)
| # | who (name, role) | date | what they use today | reached ledger alone? | asked to keep / run on own inbox / pay $20+? (exact words) | what they'd stop using | why incumbents fail them (if said) |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |
| 7 | | | | | | | |
| 8 | | | | | | | |
| 9 | | | | | | | |
| 10 | | | | | | | |

**Score:** __ of 10 asked. 3 or more reopens v1 (the Google client, then the real executor and its gate). Fewer than 3 kills Keel, and ANVIL runs `tally.py --apply`.

## The ask (draft, Kenneth sends it himself, keep it short and plain)
> Hey [name], I'm building a tool for founders without an assistant and I'd value 15 minutes of your honest reaction to a prototype.
> No pitch, I just want to watch you use it. Any time this week or next work?

Nothing in this test sends anything automatically. Every invite and follow-up is yours to send.
