# Kenny scoring rubric

> Used by `bin/agents/_score.ps1` to grade Kenny pre-market briefs after each daily autonomous run. Floor: 12/20.

## Specificity (1-5) — live data
- **5**: Names overnight moves with exact numbers (futures level, % change, vs prior close), cites the source per claim (Bloomberg / WSJ / Yahoo / Fed release), timestamps the pull.
- **4**: Numbers present; some sources missing.
- **3**: Approximate numbers; sources mostly absent.
- **2**: Directional only ("futures up").
- **1**: No live data — speaks from training data alone.

## Novelty (1-5) — beyond consensus
- **5**: Flags ≥1 data point or cross-asset signal not on the Bloomberg homepage that morning.
- **4**: Mostly consensus, one off-headline read.
- **3**: Pure consensus read.
- **2**: Generic macro framing.
- **1**: Could be any morning brief on any day.

## Actionability (1-5) — sensitivity flags
- **5**: Names ≥1 explicit sensitivity flag for the day (event, release, position implication for Kenneth's interests). Watchlist cross-reference is present if watchlist exists.
- **4**: 2-3 of above.
- **3**: Sensitivity flag named but vague.
- **2**: No sensitivity flag.
- **1**: No actionable read.

## Voice-fit (1-5) — quant + assumptions explicit
- **5**: Any quantitative claim names its assumptions explicitly; sensitivity drivers flagged. Reads like a trading floor brief, not a financial-blog post.
- **4**: Mostly tight; one assumption glossed.
- **3**: Several assumptions glossed.
- **2**: Soft financial-blog tone.
- **1**: Pop-finance voice; no quantitative discipline.
