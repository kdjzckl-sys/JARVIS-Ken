# Outreach lab — the S&T cold-outreach learning layer

**Owner:** `career` OS (the S&T lane). **Class C** — deterministic, offline, no
model calls, no keys, no spend. **Front door:** `/pitch`.

A measurement layer on what Kenneth sends, and on what everybody else sends.
It answers one question — *is this message distinguishable from the 10,000 other
emails this person gets from students* — and it answers it with numbers, not
taste.

```
py -3 cli.py status       # the queue against the level model
py -3 cli.py queue        # score the live S&T outbox
py -3 cli.py templates    # every level template, scored against its own gate
py -3 cli.py levels       # what each seat can actually do, in work order
py -3 cli.py freeze       # snapshot scores before sending (join key for learning)
py -3 cli.py learn        # what the outcome ledger knows. Honest about zero.
py -3 cli.py followups    # due at +5 / +10 business days, and what must stop
py -3 cli.py check        # lexicon citations + template gate
py -3 test_outreach.py    # 39 tests, no network
```

---

## The honest frame, first

**This lane has sent zero emails since it was instrumented.** 256 contact files,
170 in the S&T lane, 8 drafts queued, and **five** first touches on record
(2025-09, 2025-11, 2025-12, 2026-03, 2026-04) that all predate the outcome
ledger and cannot be honestly backfilled — no message body was kept, so no
features can be recovered. The ledger itself does not exist yet. So:

- **Nothing here predicts a reply.** Not one weight was fitted against an
  outcome. `learn.py` prints zeros and says so, and will keep saying so until
  the ledger disagrees.
- **What IS measurable today** is similarity: how close a message sits to the
  published corpus every finance student reads, and how much of it is shared
  with the other seven people who got the same batch. That needs no outcomes.
- **The level model is evidence, not prediction.** What an analyst can do for a
  sophomore is a fact about bank process, sourced in `corpus/level-evidence.md`.
  It is not a claim about what gets replies.

Those three sentences are the whole epistemic position. Do not let a dashboard,
a summary or a future agent quietly upgrade "distance from the corpus" into
"more likely to work."

---

## The two numbers

**MASS (0–100, lower is better)** — how much of this is what everyone sends.

| component | weight | source |
|---|---|---|
| cliché density | 0.40 | `mass.json`, weighted by how many independent publishers teach the line |
| **boilerplate share** | 0.35 | the % of this message's 5-grams that also appear in its own batch |
| structural conformity | 0.15 | the canonical four beats: flattery, self-intro-first, thanks-in-advance, résumé attached |
| self-opening | 0.10 | how much of the first 40 words is *I/my* rather than *you/your* |

**SIGNAL (0–100, higher is better)** — how much of this only works on this person.

| component | weight |
|---|---|
| level fit (is the ask inside what this seat can do) | 0.30 |
| anchor (a retrieved fact true only of them) | 0.25 |
| ask cost in minutes of *their* time | 0.15 |
| a falsifiable detail | 0.10 |
| reciprocity — you give something | 0.10 |
| an explicit release | 0.05 |
| length inside the band | 0.05 |

They are separate on purpose, the same way `bin/slop` splits SLOP from
WORDINESS. An original email that asks an MD for a referral is original and
still dead; merging the numbers would let clean prose buy back a fatal ask.

### Boilerplate share is the honest half

It needs no external corpus. It is measured on Kenneth's own tape, and it is
exactly the comparison eight recipients could make if they ever compared notes.
A 5-gram is the right window: at n=3 the idiom "at Seton Hall" flags, at n=7 a
lightly reworded clause escapes, and at n=5 a shared hit is a shared sentence
fragment.

### Three hard fails that no score can buy back

1. **A fatal compliance line** — asking a markets professional to move to text,
   WhatsApp, personal email or a cell number.
2. **Boilerplate share ≥ 25%.**
3. **Over the word cap** for the level.

---

## The evidence under it

`corpus/mass-evidence.md` — 22 published sources read (7 more logged as *not*
retrieved, including Reddit, which this box cannot fetch). Fragments of ≤12
words with a URL each; no template reproduced whole.

`corpus/level-evidence.md` — what each seat can actually do, sourced to FINRA,
the SEC, NACE, bank careers pages.

Four findings do most of the work:

- **There is no S&T-native template corpus.** What students send S&T
  professionals is the IB template with "trading" swapped in. That *is* the mass
  baseline.
- **Across 22 sources, zero templates address a campus recruiter or career
  services.** The published mass routes around the only seats that own the
  process. That absence is the largest arbitrage in the lane.
- **The compliance polarity is backwards in student folklore.** Corporate email
  is the *safe* channel for the recipient — already captured under FINRA
  3110(b)(4) and SEC 17a-4, and a reply to a student is not a retail
  communication under 2210. LinkedIn DMs are often the *most* restricted channel,
  so LinkedIn silence carries near-zero signal.
- **One measured dataset exists** (n=6,337 student cold emails): reply rate falls
  monotonically with length — <100 words 11.9%, 100–200 1.9%, 200–300 0.3%. The
  vendor sells the tool it measured and its own overall figure is 1.3% tracked /
  4–7% projected, so **the direction is usable and the level is not.** Every
  word band here is capped at 100 words on the strength of the direction alone.

Everything else in circulation — alumni reply rates of 40–60%, insight programs
"5–10x", M&I's 5–10%, Wall Street Prep's 25–45% — has no stated method or sample
size. `mass.json → corpus_findings.response_rates` says so, and nothing in this
layer cites them.

---

## The level model

`levels.json` ranks the seats by **what they can change for a sophomore at a
non-target**, not by how senior they sound:

```
career_services · recruiter · alumni · vp · analyst · faculty · associate · md
```

The current outbox — 6 MDs and 2 VPs, nothing in the top three — is the exact
inversion of that order.

Per level it fixes the allowed ask, the forbidden ask, the word band, and the
opening move. Three asks are forbidden at **every** level on a first cold touch —
referral, résumé read, job — not because they are rude but because they are
unanswerable: the only honest reply is "I don't know you." Each unlocks after a
reply.

---

## How it learns (the seam, and why it is automatic)

```
st_line queue ──► cli.py freeze ──► scores.jsonl   (features, frozen, hashed)
                                          │
Kenneth sends by hand in Gmail            │ joined on the contact slug
                                          ▼
mark_sent.py ──────────────────────► outcomes.jsonl (sent_at, replied_at, tier)
                                          │
                                    cli.py learn
```

`bin/network/mark_sent.py` calls `snapshot.ensure()` while it records a send, so
a send cannot land in the outcome ledger without its features. That is
deliberate: the last ground-truth store in this repo sat at 0 bytes for months
because registration was *possible* rather than *automatic*
(`memory/project_ground_truth_seam_never_fired.md`). A snapshot failure never
blocks the send record — a missing snapshot costs one row of learning, a missing
outcome costs the denominator.

**The score is frozen, never recomputed.** A score recomputed later is a score
of a different message: drafts get edited, and boilerplate share is defined
against whichever cohort was in the queue at the time. Recomputing would quietly
rewrite history so that whatever got replies looks like it scored well.

### The confound that would ruin the first batch

All 8 queued messages go to **constructed** addresses
(`bin/network/email_patterns.py` — explicitly labelled HYPOTHESIS, never
observed). A non-reply to a guessed address may be a bounce, not a rejection.
`learn.py` splits outcomes by address tier and draws copy conclusions **only**
from verified addresses.

### And the arithmetic nobody wants to hear

`cli.py learn --power`: at a 10% baseline, separating a 10-point difference from
noise takes a few hundred sends per arm. This lane has **170 contacts total**.
So the honest design is not an A/B test between templates — it is a gate on the
one thing measurable at n=170 (did they reply at all), plus per-message
diagnosis. Anyone proposing a template A/B here should be shown the power table
first.

---

## Rules

- **Fix the template, never the gate.** `cli.py templates` scores all 10
  templates against the same thresholds the live queue faces; a template that
  fails its own gate teaches the thing the gate exists to stop.
- **A rule needs a citation.** `build_mass.py --check` fails on any rule whose
  URL is not literally in `corpus/mass-evidence.md`, and on any rule that flags
  one of the control phrases that are the *right* move.
- **Never fabricate an anchor.** The anchor test passes on a retrieved fact. A
  slot left unfilled is not a message.
- **Nothing sends.** Same hard rule as the rest of the lane.
- `ratified_by_kenneth: false` in both `mass.json` and `levels.json` until he
  says otherwise.

## Where the gate actually sits

```
contact files  --(st_line queue)-->  st-emails.json
                                          |
                                     THE GATE  (st_line gmail)
                                          |
                        cleared ----------+---------- held back
                            |                              |
                    CDP drafter                 st-emails.blocked.json
                            |                    (ids + scores + fixes)
                      Gmail Drafts
                            |
                  Kenneth sends by hand
```

The gate is `gate.py` here; `bin/network/st_line.py gmail` is a 26-line call
into it. It lives in the lab because st_line only runs under the `py` launcher
(openpyxl), so anything inside it is unreachable from this suite — the code
deciding what reaches the mailbox had no tests at all while it sat there.

It runs at `gmail`, not at `queue`, because that is the last point at which a
message is still only a file. Once it is in the Drafts folder it carries
no score with it — the eight drafts created on 2026-09-15 were the pre-gate copy
and nothing in the mailbox said so. **A scorer that does not sit on the path to
the mailbox is a report, not a gate.**

Held-back messages are written to `st-emails.blocked.json` with their scores and
fix lists, and `st-emails.json` is rewritten to the cleared subset. Nothing is
lost: the queue is derived, and `st_line.py queue` regenerates all of it from the
contact files, which are the source of truth. `--dry-run` writes nothing.
`--no-gate` bypasses the whole thing and says so loudly.

It is **fail-closed on the messages and fail-open on the tool**: if the lab
cannot be imported, the batch proceeds with a warning. A scoring bug must not be
able to stop a send Kenneth has decided to make.

## Limits

- The lexicon is 17 rules from one research pass. It will miss clichés it has
  never seen; a low MASS is evidence of nothing beyond "not these 17 lines."
- **The anchor test measures that a retrieved fact is *present*, not that it is
  *interesting*.** It was weaker than this until 2026-09-17, when three defects
  came out of using it on real drafts: the bare word "Sales" passed as research
  inside a sales-and-trading contact book (fixed — distinctiveness is now
  document frequency *within the lane*, since "Sales" reads as rare across the
  whole 254-contact book and is water inside the 150-contact S&T lane); the role
  "ED" matched inside the word "priced" (fixed — word boundaries, five-character
  minimum, and a rank is never a fact about a person); and a missing anchor was
  only 25% of a weighted score, so a strong claim bought it back (fixed — hard
  fail when there are facts on file to judge against, a score when there are
  none). It can still be satisfied by pasting the desk name.
- **A lane's own vocabulary moves.** The distinctiveness filter is a frequency
  over the CRM as it stands. Source thirty securitized-product contacts and
  "Securitized" stops being an anchor — correctly, but the threshold
  (`GENERIC_DF = 0.08`) has never been calibrated against anything.
- Reddit is absent from the corpus (unfetchable here), and WSO required a
  browser. The practitioner layer is thinner than the publisher layer.
- **A typo in a contact file presents as a copy problem.** One contact's desk was
  transcribed as "Insitutional Sales & Trading"; the email spelled it correctly,
  the anchor match failed, and the message read as having no retrieved fact in
  it. The gate cannot tell a data-entry error from a generic draft.
- No part of this has seen a reply.
