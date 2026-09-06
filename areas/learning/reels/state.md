# Reels learning layer — state

**Opened:** 2026-08-25
**Lane:** content production (Auctus + Alt. Ego reels)
**Class:** C — the audit is deterministic Python, no LLM, no keys, no network.

---

## What this layer is

`areas/learning/altego-ui/` learns what a *surface* should look like. This lane learns
what the *reel factory* actually produces and what the market does with it.

Two halves, and only one of them exists today:

| Half | Mechanism | State |
|---|---|---|
| **Measurement** — what did we produce? | `bin/reels/audit.py` → `corpus.jsonl` | **LIVE** as of 2026-08-25 |
| **Brand conformance** — is it on-brand? | `bin/reels/brand-audit.py` → `areas/learning/brand-reels/` | **LIVE** as of 2026-09-05 |
| **Outcome** — what did the market reward? | cockpit `mark_posted` → `areas/content/<brand>/performance.jsonl` → `reflect-gt.ps1` | **WIRED, NEVER FIRED** |

The outcome half is not broken for want of discipline. It had four independent
breaks in one chain (see `findings.md` §2), three of which no amount of posting
would have revealed, because nothing was ever posted.

---

> **2026-09-05 — this layer measured one dimension and its output was read as a ship list.**
> `ship-shortlist.md` called 37 of 41 Alt. Ego reels "copy-ready"; those same 37 were **0/37**
> against the brand's own format spec. A third audit now covers the brand rules
> (`areas/learning/brand-reels/`), and the outro scene — the last one still on a fixed duration —
> was floored by readability, which is what made the spec's mandated send-first CTA renderable
> at all. See that layer's `state.md`.

## The headline number

**209 reels produced over 59 days. 0 approved. 0 posted.**

Production is still running: 5 more reels were written into the queue on
2026-08-25, the morning this audit ran. The factory has never once been
connected to a distribution channel.

```
rendered            188   90.0%
render_failed        11    5.3%
changes_requested     5    2.4%
approved              0    0.0%   <-- NEVER FIRED
posted                0    0.0%   <-- NEVER FIRED
```

Everything downstream of that line — every ranking theory, every hook taxonomy,
every hashtag ladder in `areas/alt-ego/ig-format-spec.md` — is untested belief.
The spec is good. It has never met a viewer.

---

## Files

| File | What it holds |
|---|---|
| `corpus.jsonl` | One row per reel: hook, archetype, render metrics, tags, CTA. Regenerate with `python bin/reels/audit.py --json areas/learning/reels/corpus.jsonl` |
| `findings.md` | The measured audit, with the numbers and the four chain breaks |
| `ship-shortlist.md` | The 40 copy-ready reels (37 Alt. Ego, 3 Auctus), ranked. Regenerate with `python bin/reels/shortlist.py` |
| `build-spec.md` | Readability word budgets (enforced in code) + the Auctus format change |
| `playbook.md` | The corrected rules — 2026 IG mechanics + per-brand direction |
| `sources.md` | Citations for every external claim |

Producing code: `bin/reels/audit.py` (measurement), `jarvis-reels/` (renderer),
`jarvis-ui/apps/web/lib/performance.ts` (the `[GT]` write side).

---

## Changed on 2026-08-25

Three code defects found by this audit and fixed in the same pass. Each was a
rule that could not be satisfied by authoring, only by changing code.

1. **`jarvis-reels/src/shared.tsx` + `templates.tsx` — hook now resolves at frame 0.**
   `RisingText` staggered every word by 3 frames. The intro is 2.2s = 66 frames,
   so the last word of an N-word hook started at frame 3(N−1) and anything past
   ~22 words never appeared at all. 56% of Auctus hooks were being cut
   mid-sentence. `stagger` is now a prop and the hook passes `0`. (Body cards
   initially kept the flat 3 — the readability pass below then capped their
   total entrance instead, because the same stagger was eating their reading
   time.)

2. **`jarvis-ui/apps/web/lib/performance.ts` — `extractCtaKeyword` recognises the
   authored format.** It matched `reply "WORD"`, a pattern that appears in zero
   reels. The generators emit `(//workflow)`. Every reel would have logged an
   empty `cta_keyword`, and per `.claude/commands/posted.md` an empty keyword
   cannot be traced to a booked call. Now matches both forms, and rejects `//`
   inside URLs (an early version of the fix resolved `https://example.com` to
   the keyword `example` — caught by a unit case, not by inspection).

3. **`performance.ts` + `lib/reels.ts` — the keyword is read from where it is
   written.** It was extracted from the caption; it is authored in the outro
   (132/168 Auctus outros carry one, 4/209 captions do). `ReelRecord` now carries
   `outro`, and extraction tries caption first, then outro.

Both surfaces typecheck clean, non-incrementally (`tsc --noEmit --incremental false`,
275 files / 8 files, exit 0). Forced non-incremental deliberately — see
`project_false_green_gate_tsbuildinfo`.

### Readability pass — second round, same day

The first round fixed hook *truncation*. Measuring the reels that survived it
showed a second, quieter version of the same bug: the word stagger was eating
the reading time on body cards too. **0 of 209 reels were fully readable** —
median effective demand 735 wpm (Auctus) and 804 (Alt. Ego) against a ~250 wpm
ceiling; 29% and 42% of scenes gave under one second to read.

Six further changes, all in `jarvis-reels/src/` — full table in `build-spec.md`:
entrance capped at 0.40s regardless of word count; `INTRO_SECONDS` 2.2 → **3.0**
(the duration at which the spec's own ≤9-word hook rule is achievable — it never
was at 2.2s); `STAT_SECONDS` 3.8 → **4.8**; `readableSeconds()` floors every
scene at the time its text needs, capped at 8s; the image scrim rebuilt so its
strongest band sits where the centred text sits rather than its weakest; and the
chrome moved out from under Instagram's caption block and action rail, where it
had been rendering invisibly on every reel ever produced.

Result: **Alt. Ego 0/41 → 40/41 readable. Auctus 0/168 → 3/168.** Auctus is not
a code problem any more — 97.6% of its hooks remain over budget at 23 words
against a 9-word budget, and no renderer change fixes that. Verified by two
rendered stills, not only by typecheck.

**Not fixed, needs a generator change, see `playbook.md` §5:** 132 of 168 Auctus
reels share the single keyword `workflow`. Attribution is keyword-based, so one
keyword across 132 reels means a booked call can be traced to *the batch* and
never to *a reel*. This is a prompt-template change in the Auctus content goal,
not a code fix, so it is specified rather than silently applied.

---

## Open

- **Auctus follower count is unverified.** Alt. Ego is 7 (verified twice by
  Ferrari, 2026-07-30 and 08-06). Auctus is demonstrably small — 12 posts
  averaging 1.9 likes — but the number itself is not in the repo. It gates
  Trial Reels (1,000-follower floor), so it is worth a 30-second manual check.
- **No reel has ever been measured**, so every weight in this layer is a prior
  from published platform behaviour, not from Kenneth's own audience. The layer
  cannot become evidence-driven until the first ten reels post.
