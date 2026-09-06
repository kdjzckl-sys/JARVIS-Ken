# The slop layer — a deterministic writing gate, and what it can actually learn

**Built:** 2026-09-05. **Location:** `bin/slop/`. **Front door:** `/slop`.
**Class C — no LLM, no keys, no network.** Every number in this document was
measured on this repo, not estimated.

---

## 0. The one-line version

Six MIT-licensed GitHub projects publish lists of the tells that make writing
read as machine-generated. This layer vendors their data (628 rules), adds 11
structural features, calibrates every threshold against **918 of the fleet's own
briefs**, and scores a draft in ~0.2s for $0. It can score today. It can learn
almost nothing today, and those are different states — §5 is honest about which
is which.

---

## 1. Why this is worth having at all

`bin/loops/rubrics/aston-content.rubric.json` has scored copy on a `voice`
criterion since it was written. The guide reads, verbatim:

> `"voice"` — Kenneth's founder tone: direct, quantitative, no filler, no
> apologies, no "great question", no emoji spam, no AI tells. **30=reads
> AI-generated.**

That judgment costs a model call every time. Roughly half of it — "does this
contain 'delve', a pile of em dashes, a 'not just X, but Y' antithesis, a
`[INSERT COMPANY]` placeholder" — is a lookup, not a judgment.
`docs/token-optimization.md`'s routing law says to check "does this need an LLM
at all" **first**, because Class C is the cheapest route in the catalog. This is
that check, applied to the one criterion in the stack that is most obviously
mechanical.

The fleet writes in Kenneth's name across LinkedIn drafts, the newsletter, cold
email and the wiki. A $0 pass that runs before the judge does is worth having
even if it only catches the obvious.

---

## 2. Where the data came from

Six upstream projects, **all MIT**, all vendored under `bin/slop/upstream/` with
their LICENSE text in `upstream/licenses/`.

| Source | Stars | What it gave us |
|---|---:|---|
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | ~4.1k | 179 regex tells **and its `ISSUE_WEIGHTS` table**, which became our family-weight priors |
| [awnist/slop-cop](https://github.com/awnist/slop-cop) | ~160 | 224 word/phrase rules across 13 named categories |
| [hwajongpark/slop-gate](https://github.com/hwajongpark/slop-gate) | ~3 | 39 tight vocabulary regexes with rewrite hints |
| [retextjs/retext-simplify](https://github.com/retextjs/retext-simplify) | ~98 | 118 wordiness patterns — **clarity, not AI tells** (§4) |
| [t0ddharris/slopster](https://github.com/t0ddharris/slopster) | ~2 | 58 Vale-style banned phrases and negation regexes |
| [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | ~7.2k | prose skill; 2 extractable phrases, **1 of them since disabled** (§6a) |

Plus 8 local rules from `CLAUDE.md` §2 that no upstream source could know —
"great question", "excited to share", grind-posting, and `AI-powered`, which is
the one thing a real AI practitioner never has to say.

### Deliberately excluded

- **[sam-paech/slop-score](https://github.com/sam-paech/slop-score)** — the
  best-known dataset in this space (the word/bigram/trigram lists behind the
  EQ-Bench Slop Score leaderboard). **No LICENSE file.**
- **[jalaalrd/anti-ai-slop-writing](https://github.com/jalaalrd/anti-ai-slop-writing)**
  (~441 stars) — **No LICENSE file.**

An unlicensed public repo is all-rights-reserved, not public domain. Both stay
out until their authors state a licence. `test_slop.py` asserts neither ever
appears in the lexicon, so a future re-fetch cannot quietly pull them in.

Wikipedia's *Signs of AI writing* (CC BY-SA) is the common ancestor of nearly
every list above. It is cited as taxonomy influence; no text is copied, so the
share-alike obligation is not triggered.

**Posture: read the data, do not install the code.** Same rule
`bin/loops/LEARNING-SPEC.md` applies to `ace-agent/ace`. Nothing here executes
upstream code, so there is no supply-chain surface and no Ultron gate needed —
the CLAUDE.md §6 concern is licensing, and that is handled above.

---

## 3. What it measures

**628 lexical rules** in 54 families, each family carrying a weight (prior from
avoid-ai-writing's own table where one exists) and a **cap**, so no single
family can dominate a score.

**11 structural features**, computed rather than looked up. The three that carry
the most weight, with their honest provenance:

- `em_dash_rate` — the most-cited single tell. The corpus-level trend is real
  and measured: em-dash prevalence went **4.23% → 11.58%** pre/post-ChatGPT
  (arXiv 2606.29540). The **per-document** heuristic is *not* validated — human
  judges using "too many em-dashes" score near chance. So it is one weighted
  feature among eleven and never a verdict.
- `sentence_length_cv` — **this is not burstiness.** Burstiness as defined by
  GPTZero is the variance of per-sentence *perplexity*, which needs a scoring
  language model. This is the length-only Tier-0 proxy: related, cheaper,
  weaker. Calling it burstiness would borrow credibility it has not earned.
- `mattr` — Moving-Average Type-Token Ratio (Covington & McFall 2010), **not**
  raw TTR. Raw TTR falls mechanically with document length, so a plain
  types/tokens ratio compares document *size*, not vocabulary.

**Measured and reported, never scored:** Flesch-Kincaid grade and distinct-2.
Readability indices were built to estimate reading difficulty and have no
published threshold separating human from machine text; n-gram repetition is
non-monotonic (machine text runs both unusually high and unusually low depending
on decoding temperature), so it mostly reports a sampler setting. Both are
useful context for an editor and worthless as evidence, so they print and are
excluded from the number.

---

## 4. Two numbers, never one

**SLOP** is machine-style evidence. **WORDINESS** is prose bloat — "utilize",
"in order to", "a number of".

They never merge. avoid-ai-writing draws the same line in its own weight table
("Wordiness, not an AI-frequency marker"), and it matters: penalising "utilize"
as evidence that a machine wrote something is how a scorer starts lying
fluently. Clarity families carry a hard `points: 0.0` rather than points the
scorer remembers not to add, so no future dashboard or gate can sum them back
in by accident.

---

## 5. What it can learn, and what it cannot

`docs/learning-layers-audit.md` §3.4 says plainly: **don't build a third
learning layer.** "There are now two, both correct, both starved. A third would
be starved too. The binding constraint across the whole stack is outcome
density, not modelling."

That rule is right, and this layer is built to respect it rather than dodge it.

**The features are dense today.** 918 agent-written documents exist right now,
and `calibrate.py` has already measured every threshold against them — which is
more than either existing layer could do on the day it was built. That is the
whole argument for building this one.

**The labels are starved, exactly as the audit predicts.** `observe.py status`
reports `0 rows` and refuses to propose anything. It will keep refusing until 25
observations with 5 per arm exist.

### The calibration result that justified the whole exercise

The convention thresholds were not close:

| feature | shipped guess | fleet median (n=918) | measured threshold |
|---|---:|---:|---:|
| `em_dash_rate` | 3.0 /1k | **25.9 /1k** | 34.4 |
| `sentence_length_cv` | 0.45 | 0.72 | 0.64 |
| `mattr` | 0.72 | 0.86 | 0.84 |

`em_dash_rate` was wrong by **an order of magnitude**. It fired on essentially
every document, and one feature accounted for a document's entire score. A gate
that wrong is worse than no gate — which is why the first calibration was
applied at build time rather than staged. **From here on, `calibrate.py
--propose` stages and Kenneth ratifies**, the same contract as
`routing/apply.ps1` and `bin/intent/reweight.py`. `observe.py apply` refuses
while `lexicon.ratified_by_kenneth` is false.

### The label, when it arrives

Not engagement — `areas/content/*/performance.jsonl` already owns that, with a
much longer feedback loop. The label here is narrower and far denser:

> **Did Kenneth delete this tell before publishing?**

For every rule that fired on the draft, check whether it still fires on the
final. Survived = the flag was ignorable. Removed = the flag was worth raising.
It needs no engagement data and it arrives the moment he edits — the one moment
in this stack that already happens reliably.

---

## 6. The seam check

`seam_check.py` is the transplant of `docs/learning-layers-audit.md` §3.2, which
calls that assertion the most reusable artifact in the stack:

> *Assert that what the system CLAIMS to score matches what it has ever
> OBSERVED. Fail the run. Do not log.*

A lexicon declaring 628 rules where 200 never match is not scoring 628 tells —
it is scoring 200 and reserving weight for evidence that has never existed. The
scorer returns a clean, plausible, green result either way. That is the exact
shape of PropSignal's empty `lead_signals`, the 0-byte ground-truth store, and
the four intent signals that have never fired.

`--strict` exits non-zero. A check that only prints is the same as no check.

**Current findings are real, not decorative:** ~23 families have never matched
anything. That is not automatically a bug — an upstream list of chatbot
artifacts *should* be silent in a repo of finance briefs. It **is** a bug to
keep reporting it as coverage.

One correctness note worth keeping: reach is measured as the **union across all
corpora**, not just the agent one. Measuring it on `agents` alone reported
`chatbot_artifacts` as dead while it was firing on Kenneth's actually-published
Instagram posts — which would have argued for deleting a rule that works.

---

## 6a. The editor layer — `bin/style/`

The scorer says a rule fired. That is only useful if it also says what to do
instead, and only honest if it is not flagging the repo's own vocabulary.
Two tools, both Class C, both measured on this repo.

### Coverage: what fraction of flags can this stack actually answer?

`coverage.py` measures coverage **by hit**, not by rule. 210 of 628 rules carry
a prescription — 33% by rule count, which flatters it. Weighted by how often
they actually fire on the fleet's own corpus, **hit coverage is 29%**. Seven in
ten flags an editor reads have nothing to say beyond "this fired." The printed
list of loudest-uncovered rules is the work queue.

### Exemption: can statistics tell vocabulary from tic?

`exempt_propose.py` asks whether `signal`, `drift`, `north-star` and `lands` are
hedges or this repo's nouns. **Three deterministic discriminators were built.
All three are confident, plausible, and wrong in different directions:**

| discriminator | idea | measured failure |
|---|---|---|
| presence | Kenneth wrote it, so it is vocabulary | exempts `genuinely` and `clearly` — on the evidence that he writes English |
| global lift | canon rate ÷ fleet rate | measures **topic**: `signal` scores 0.53 against the whole canon and **1.47** against ratified docs that are *about* lead scoring |
| conditional lift | same ratio, only over docs that use the term | exempts **`delve`** — `docs/slop-layer.md` *names* the tells, and a citation reads as usage to every counter here |

A fourth idea, collocation concentration ("a term of art lives in fixed
phrases"), was measured and discarded: `clearly` concentrates at 67% and
`signal` at 28%, so it ranks the filler adverb as more idiomatic than the
domain noun.

**So there is no corpus-shape discriminator that separates vocabulary from tic
without a label.** §5 already names the label — *did Kenneth delete this tell
before publishing?* — and `observe.py` reports 0 rows. The tool therefore does
not recommend. It runs all three and routes on unanimity:

```
UNANIMOUS EXEMPT  11 rules,  281 hits    79 ai_tell   202 clarity    67% of SLOP
UNDECIDABLE        6 rules,  614 hits     0 ai_tell   614 clarity     0% of SLOP
UNANIMOUS KEEP    12 rules,   79 hits    39 ai_tell    40 clarity    33% of SLOP
```

A split vote says which two discriminators share a confound, not which one is
right, so it resolves to **undecidable** and waits for Kenneth. `test_style.py`
pins all three failure modes; if one starts passing, the reason for the
unanimity rule has evaporated and somebody should notice.

### The volume claim that did not survive §4

The first version of the proposer led with "`signal` — 417 hits, **33.6% of all
firing volume**." That number silently summed SLOP and WORDINESS, which §4
forbids. `signal` is a `weakwords` rule, `category: clarity`, `points: 0.0`.

**Of 1,167 firing hits, only 118 are `ai_tell`.** The other 90% move the slop
score by nothing at all. Exempting `signal` would have quieted a third of what
an editor sees and changed no score — and it would have silenced the loudest
rule in the repo on a topic confound. Every share-of-volume figure in this
layer now splits on category.

### What the undecidable set turned out to be

Splitting on category collapsed the standing decision from nine rules to **two**
— `deep` and `north-star`, the only `ai_tell` entries in the set. The other
seven are clarity: whichever way they go, no score moves, so they are a
preference about how noisy the wordiness number should be, not a ratification.

Reading the 88 matches settled both, and neither was a judgment call:

- **`north star`** — 14 of its 15 hits are **North Star Title Agency LLC**, a
  live Auctus prospect with a logged phone number. Precision 1/15. Replaced by
  a local `north-star-metric` that requires the possessive or the metric noun
  and refuses a following proper noun: **7 hits, 7 true positives.** Measured
  first that proper-noun collisions are *not* systemic — 6% of `ai_tell` hits
  repo-wide — so no entity guard went into the scorer for 22 hits.
- **`deep`** — a bare single word extracted from a *prose skill* rather than a
  phrase list. It fires on `deep-map` (a bugatti artifact), `deep link`, the
  `/deep` command: 73 hits, no tells. `deep dive` and `deeply` already ship as
  their own correctly-scoped rules, so it added noise and no reach. Disabled,
  same class as slopster's `sharp\w*` hitting the Sharpe ratio.

**UNDECIDABLE is now 0% of the evidence.** The remaining six splits are all
clarity. Nothing on the evidence side is waiting on a human — which is the
answer the unanimity rule was built to surface, and it took reading 88 matches
rather than choosing a favourite statistic.

---

## 7. What this is NOT

Printed on every run, and not as a disclaimer — as the operating envelope.

**It is not an AI detector.** It measures the density of named, published style
tells. It cannot tell you who or what wrote a passage, and it must never be used
to accuse anyone of anything.

**The bias is documented and this tool inherits it.** Liang et al., *GPT
detectors are biased against non-native English writers* (arXiv:2304.02819):
seven commercial detectors flagged **61.3% of TOEFL essays** as AI versus
**5.1%** of native-speaker essays. The mechanism is precisely the features used
here — L2 English genuinely has lower lexical and syntactic variance,
independent of authorship. Every low-variance feature in this lexicon inherits
that failure mode. Use it on your own drafts. Never on someone else's writing as
evidence about them.

---

## 8. Commands

```
python bin/slop/score.py <file> [--fix] [--json] [--max N]   # score / gate
python bin/slop/calibrate.py [--write] [--propose]           # measure thresholds
python bin/slop/seam_check.py [--strict]                     # dead-rule assertion
python bin/slop/observe.py record --draft d.md --final f.md  # record an edit
python bin/slop/observe.py status | propose | apply          # the learning loop
python bin/slop/build_lexicon.py --write                     # regenerate from upstream
python bin/slop/test_slop.py                                 # 34 offline tests
python bin/style/coverage.py [--json] [--min-coverage N]     # can we answer the flags?
python bin/style/exempt_propose.py [--write]                 # stage exemptions (~45s)
python bin/style/test_style.py                               # 13 offline tests
```

`--max N` is gate mode: non-zero exit when anything scores above N.

### Updating from upstream

Re-fetch into `bin/slop/upstream/`, then
`python bin/slop/upstream/extract.py && python bin/slop/build_lexicon.py --write
&& python bin/slop/calibrate.py --propose`. Local additions live in
`LOCAL_RULES` in the builder and local overrides in `LOCAL_DISABLE` — **never
hand-edit `lexicon.json`**, or the next re-fetch silently reverts you.

`LOCAL_DISABLE` currently overrides five upstream rules, each with a stated
reason. The one worth knowing: slopster ships `sharp\w*`, which fires on the
**Sharpe ratio**.

---

## 9. Open questions

- **The 6 remaining undecidable rules are all clarity — 0% of the evidence.**
  `signal` / `lands` / `landed` / `drift` / `shift` / `quietly` change no slop
  score whichever way they go. The open question is not "are they tells" but
  "should the WORDINESS number nag about the repo's own nouns" — a preference,
  and a cheap one to reverse. It does not need `observe.py`.

- **23 dead families.** Keep as tripwires for LinkedIn drafts, or drop them from
  the build? Keeping them is defensible; reporting them as coverage is not.
- **The `human` corpus is empty, and that is the honest state.** There is no
  verified human-written corpus in this repo — everything in `areas/content` was
  agent-drafted, including the pieces Kenneth posted. Until
  `bin/slop/corpus/human/` has entries, no number this layer produces is a
  human-vs-machine result, and `calibrate.py` refuses to print one.
- **The `posted` corpus is 2 documents, not 18.** 16 of the 18 archived posts
  fall under the 80-word calibration floor — most of what Kenneth has actually
  published is an Instagram caption. So the corpus that best represents his
  output is the one this layer can say least about, and any per-corpus
  comparison against `posted` is n=2 and should not be quoted. Fixing it means
  publishing longer pieces, not lowering the floor.

- **Should `/predeploy` or the content gates hard-fail on a slop score?** The
  hook exists — a rubric may declare `slop_max` and `eval-gate.ps1` will run the
  Class C pre-pass before the judge, failing early and saving the model call.
  **No rubric declares it yet, deliberately.** Turning it on before the learning
  half has data would be enforcing a threshold nobody has validated against an
  outcome, which is the thing this whole document is a warning about.

**Kill condition:** if `observe.py status` still reports 0 recorded edits on
**2026-12-05**, the learning half is decoration — keep `score.py` as a linter
and delete `observe.py` and `reweight` rather than maintaining a loop nothing
feeds.
