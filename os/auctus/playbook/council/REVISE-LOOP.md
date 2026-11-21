# Revision loop brief (2026-11-21)

**Kenneth:** "ok now keep testing it until we get 50/50 to yes and maybe".
- **Target:** at least 15 of 30 isolated reader seats say YES to booking the free 20-minute call, and none say NO.
- **Each round:** you revise one industry; the same three personas grade it again, in isolation.

## Read first

- `os/auctus/playbook/DECK-SPEC.md` (format).
- `council/RUBRIC.md` (what readers score).
- Your seats' feedback from the last round, given in your prompt.

## Real buyers first (added 2026-11-21: "create them where real prospects will say yes to")

Before you write, read two evidence files, if they exist:
- `council/evidence/<your slug>.md`: what REAL operators in this industry say about these problems, vendors, AI and taking a first call;
- `council/evidence/_own-calls.md`: what real prospects said to Kenneth on his calls, anonymized.

When the simulated seats and the real evidence disagree, the real evidence wins:
- **Wording:** use their words for the leaks.
- **Objections:** answer the objections real buyers actually raise.
- **The call offer:** shape it to what real buyers say makes them take a call.

Cite the evidence file in your report for each change it drove.

## What you may change (deck AND playbook edition)

1. **The data line.** Kenneth approved it on 11-21. Put ONE line next to the "before the call, send us X" ask, written for your industry. Example:
   "Strip the client names first, we only need the dates. NDA if you want one. We delete it after the call."
   Keep it to one line, never a section.
2. **The pre-call ask.** Make it smaller and safer. A summary export, masked names or the minimum columns are all fine. A "no file at all" fallback is fine too: "or just bring three numbers to the call".
3. **Who we are.** One line, true facts only:
   "Kenneth Lionel, founder of Auctus Systems & Ops in Hoboken, NJ. We build the follow-up and status systems in this deck."
   No clients, no years of experience, no results.
4. **Industry accuracy.** Every correction a seat gave that you can verify. Use WebSearch for any rule or fact you add, and cite it in the edition.
5. **Money.** Put a cost on every leak the seats asked about. Use the worksheet's own letters, label the example invented, and carry it to margin.
6. **The call itself.** Say plainly what happens in the 20 minutes and what they leave with. The deck's closing slide renders the `precall` frontmatter line, so don't duplicate it with your own slide.

## What you may NOT change

- No invented proof: no clients, results, case studies, testimonials or statistics. If a seat says "I'd book if you showed results", the honest answer is the diagnostic itself. Say what it measures; never fake a result.
- No price in writing. The fee is quoted on the call and credited to the build.
- No full data section: one line only.
- Kenneth's voice: plain and conversational, not salesy. No em dashes, no AI stock words.
- The deck stays at 18-26 slides in DECK-SPEC layouts.
- Every compliance line in the wealth edition stays.

## Finish

Run `py -3 -I bin/slop/score.py` on both files, then `py -3 -I os/auctus/playbook/test_render.py`; it must pass.

Report in under 80 words: what you changed, and any fix you rejected and why.
