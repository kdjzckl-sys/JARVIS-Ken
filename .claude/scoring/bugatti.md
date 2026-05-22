# Bugatti scoring rubric

> Used by `bin/agents/_score.ps1` to grade Bugatti briefs after each autonomous run. Floor: 12/20.

## Specificity (1-5)
- **5**: Names the entity's product, founders, funding round, user count, latest pivot. Quotes captions, screenshots, or post text where reachable.
- **4**: Most of the above; one element missing.
- **3**: Half the above.
- **2**: Surface-level — "X is an AI companion app."
- **1**: No primary data — speaks entirely in industry abstractions.

## Novelty (1-5)
- **5**: Surfaces ≥1 non-obvious read on the entity that contradicts the consumer-AI consensus narrative.
- **4**: Has 1-2 unexpected observations.
- **3**: Mostly the consensus view of the entity.
- **2**: Recites the company's marketing copy back.
- **1**: Could have been generated from the company's homepage alone.

## Actionability (1-5) — bucket discipline
- **5**: Every finding is sorted into exactly one of three buckets (competitive threat / fundraising data point / product-positioning insight). Each bucket has at least one entry. Alt. Ego implications are named explicitly.
- **4**: Buckets mostly clean; one finding overlaps.
- **3**: Buckets used but Alt. Ego implications are vague.
- **2**: Findings dumped without bucket discipline.
- **1**: No bucketing; no implications surfaced.

## Voice-fit (1-5) — neutral findings + Alt. Ego implications kept separate
- **5**: Neutral findings section is genuinely neutral (no editorializing); Alt. Ego implications section is sharp and decision-grade.
- **4**: One slip in the neutral section, otherwise clean.
- **3**: Sections are mixed up.
- **2**: Editorializing leaks into neutral findings.
- **1**: Both sections read as opinion.
