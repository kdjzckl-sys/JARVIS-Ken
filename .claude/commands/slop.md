---
description: Score a draft for AI-slop tells — deterministic, $0, no model call. Also the front door to the slop layer's calibration and learning loop.
---

# /slop [path] [--fix] [--max N] | calibrate | check | learn

Deterministic writing gate. 628 rules from six MIT-licensed sources plus 11
structural features, every threshold calibrated against 918 of the fleet's own
briefs. **Class C — no LLM, no keys, no network.** Full doc: `docs/slop-layer.md`.

## Default — score something

No argument: score the most recently modified draft under `areas/content/**/drafts/`.

```
python bin/slop/score.py <path> --fix
```

`--fix` prints a rewrite checklist. `--max N` makes it a gate (non-zero exit
above N). `--stdin` scores piped text.

Report back:
- the score, the band, and **the fleet percentile** — "sloppier than 62% of what
  the fleet writes" is actionable; "71.0" is not
- the top firing families with their actual matched text
- which structural features fired
- **WORDINESS separately.** It is never part of the slop number, and saying so
  matters: wordiness is not evidence a machine wrote something.

Then say what you would cut, in Kenneth's voice, concretely. Do not paraphrase
the tool's output back at him — he can read a table. Name the sentences.

## `calibrate` — re-measure the thresholds

```
python bin/slop/calibrate.py --propose
```

Writes `bin/slop/lexicon.proposed.json`. **Never apply it yourself.** The layer
stages, Kenneth ratifies — same contract as `routing/apply.ps1`. Report what
moved and by how much; a threshold shifting a lot means the corpus changed, and
that is the interesting fact, not the new number.

Takes ~3 minutes over the full corpus. Use `--limit 300` for a fast read.

## `check` — the dead-rule assertion

```
python bin/slop/seam_check.py --strict
```

Reports rules the layer claims to use that have never once matched. Transplanted
from `docs/learning-layers-audit.md` §3.2. A dead family is not automatically a
bug — an upstream chatbot-artifact list *should* be silent in a repo of finance
briefs — but reporting it as coverage is. Surface the count; do not "fix" it by
deleting families without asking.

## `learn` — the outcome loop

```
python bin/slop/observe.py status
python bin/slop/observe.py record --draft <d> --final <f>
python bin/slop/observe.py propose
```

The label is: **did Kenneth delete this tell before publishing?** Record an edit
whenever he rewrites a draft you produced. Below the sample gate (25
observations, 5 per arm) `propose` correctly refuses and reports INSUFFICIENT —
**that is the right output, not a failure**, and it should be reported as such.

## Hard rules

- **Never call this an AI detector.** It measures the density of named style
  tells. It cannot establish authorship.
- **Never run it on someone else's writing as evidence about them.** Documented
  bias: Liang et al. (arXiv:2304.02819) found detectors flagged 61.3% of TOEFL
  essays as AI vs 5.1% of native-speaker essays, via exactly the low-variance
  features this tool uses.
- **Never hand-edit `lexicon.json`.** It is generated. Local rules go in
  `LOCAL_RULES`, overrides in `LOCAL_DISABLE`, then
  `python bin/slop/build_lexicon.py --write`.
- A high score is a prompt to reread, not a verdict. Kenneth's own hand-written
  drafts sit near the fleet median, because the fleet writes like him on purpose.
