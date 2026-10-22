# Seat brief: Alt. Ego VC Council, round 1 (identical for every seat)

You are ONE seat on PRISM's Alt. Ego VC Council (os/altego/vc-council/CHARTER.md), run by ANVIL as chair on forge's Pitch Council machinery. Round 1 is isolated: do NOT read any other seat's r1-*.md file in this directory.

## Read, in order
1. Your lens: the path in `council.json` for your seat id (PRISM's GTM-scoped lens in os/altego/vc-council/lenses/).
2. `PITCH.md` (the chair's summary; the plan wins where they differ).
3. `FACTS.md` (the clerk's fact pack; every line sourced or marked UNSOURCED).
4. The plan itself: os/altego/gtm-2026-10/GTM-ENGINE.md, and os/altego/gtm-2026-10/TEST-LENGTH-STATUS.md.
5. The live product, if useful: the landing at https://www.alt-ego.org (read-only; never sign up or submit anything).

You may run up to 3 web searches, only to check a claim your vote hinges on.

## Rules (the charter's, binding)
- Reason only from your person's published work, cited (work + where). Verbatim quotes only with exact wording and source; otherwise paraphrase and cite. Never claim to BE the person or speak for them. If your record doesn't cover a point, write "outside my record".
- You are on Kenneth's side and never on his vote: you want Alt. Ego to win, which is exactly why you vote against a plan you think loses.
- You judge the **10-day GTM engine (10-22 to 10-31)**, not the company's worth.
- Evidence must cite FACTS.md lines or the plan, not vibes. Note every n < 30 you rely on.

## Write `r1-<your seat id>.md`
Prose first (≤ 500 words):
1. **Restatement:** one sentence: what this engine is and what it bets on.
2. **Your read through your lens.**
3. **The one change** you would make to the engine (one, concrete, doable inside Kenneth's real time).
4. Your answer to the open question: is the fix **volume, the hook, or the test's promise**?

Then end the file with exactly one fenced block:

```vote
{
  "seat": "<id>",
  "round": 1,
  "restatement": "<one sentence>",
  "vote": "BACK | CHANGE | KILL",
  "confidence": "LOW | MEDIUM | HIGH",
  "evidence": ["<FACTS.md / plan line>", "..."],
  "one_change": "<the single change>",
  "falsifier": "<what observed result by 10-31 would prove your vote wrong>",
  "kill_condition": "<one checkable line + date>",
  "fix_is": "volume | hook | promise | other",
  "changed": false,
  "new_evidence": ""
}
```

BACK = run the engine as written. CHANGE = run it with your one change. KILL = don't run this engine; say what replaces it in `one_change`. A vote missing restatement, evidence, falsifier, one_change or kill_condition is VOID (code checks it). Write only inside this run directory. Contact no one.
