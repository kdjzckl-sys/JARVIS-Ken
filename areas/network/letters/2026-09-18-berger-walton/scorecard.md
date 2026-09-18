# The measurement pass

Every draft scored on `bin/slop/score.py` — 628 rules from six MIT-licensed sources plus 11 structural features. **Class C: deterministic, no model call, no keys, no network, $0.**

| Version | SLOP | Band | Fleet %ile | Words | What was firing |
|---|---:|---|---:|---:|---|
| `00-original.md` — Berger's draft | **80.6** | heavy | **p72** | 531 | tricolon 5.65 (thr 2.0) · sentence_length_cv 0.398 (want >0.45) |
| `01-draft-v1.md` — first rewrite | **94.2** | heavy | **p85** | 446 | em_dash 11.2 · anaphora 2.24 |
| `02-letter.md` | 0.0 | clean | p5 | 494 | — |
| `03-letter-v3.md` — post-research rewrite | 0.0 | clean | p5 | 550 | — |
| **`04-letter-final.md`** | **0.0** | **clean** | **p5** | **501** | **none** |

**80.6 → 0.0. p72 → p5.** The original was sloppier than 72% of what the fleet writes; the final is cleaner than 95% of it.

---

## What the original was actually doing wrong

**Tricolons at 5.65 per thousand words**, nearly three times the threshold. The draft ran on stacked single-word triads:

- "art, science, nature, wonder, and human well-being"
- "inspire, educate, heal, and connect us"
- "crystals, minerals, fossils, and natural formations"
- "experience the collection, hear the story behind it, and explore together"

Pleasant once. A tic at volume — and the tell that most reliably marks a passage as generated. Each of those triads is also a place where an abstraction was substituted for a fact.

**Sentence-length CV at 0.398**, under the 0.45 floor. Every sentence in the original is roughly 22 words. That metronome is the auditory signature of machine prose; human letters lurch between four words and forty. The final averages 17.9 with real variance — "There is no artist." sits next to a 38-word sentence.

**"Extraordinary" appeared four times** in 531 words, plus "remarkable," "significant," "powerful." Adjectives doing work that specifics should do. The final does not use the word once.

---

## The detour worth recording

Draft v1 scored **worse than the original** — 94.2, p85. Fixing tricolons and sentence rhythm introduced two new tells: em-dashes at 11.2/1k and anaphora at 2.24/1k (stacked parallel sentence openings — "You need not… You need not…", "If any… If a catalogue… And if…"). Rhetoric I put there on purpose, which is exactly the point: **deliberate rhetorical patterning and decoding artifacts look identical to the detector, and increasingly identical to a reader.**

A caveat that matters, from `docs/slop-layer.md`: these thresholds are marked `[thr:conv]` — convention, not measured. The repo's own calibration run puts the fleet's median em-dash rate at **25.9/1k** against a convention threshold of 3.0, so the em-dash feature is roughly an order of magnitude miscalibrated and fires on nearly everything. **Read the fleet percentile, not the raw score.** I cut the em-dashes anyway — not because 3.0 is the right number, but because the em-dash is the loudest single tell a 2026 reader pattern-matches on, and this letter cannot afford to read as generated.

---

## What this is not

The slop layer measures the density of named, published style tells. It cannot tell you who or what wrote a passage, and it must never be used as evidence about a person. Liang et al., *GPT detectors are biased against non-native English writers* (arXiv:2304.02819), found detectors flagged 61.3% of TOEFL essays against 5.1% of native-speaker essays using exactly these low-variance features.

`WORDINESS` is reported separately and carries zero points by design. The final letter shows 9 wordiness hits — mostly "there is" and "it is." Those are not evidence a machine wrote anything. In a letter written to sound like a man talking, they are load-bearing: *"There is no artist. There is only a thing that took a hundred million years, sitting on a table."*

Reproduce: `python bin/slop/score.py areas/network/letters/2026-09-18-berger-walton/04-letter-final.md --fix`
