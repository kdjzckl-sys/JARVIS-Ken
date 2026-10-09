# Mercedes scoring rubric

> Used by `bin/agents/_score.ps1` to grade Mercedes briefs after each autonomous run. Floor: 12/20.

## Specificity (1-5)
- **5**: Names ≥10 actual companies in the industry, ≥5 specific workflows, ≥3 concrete numbers (cost, headcount, market size).
- **4**: 5+ companies, 3+ workflows, 1-2 numbers.
- **3**: 2-4 companies, generic workflow names, no numbers.
- **2**: One company referenced, workflows described in categories ("billing process").
- **1**: No company names; speaks entirely in categories.

## Novelty (1-5)
- **5**: At least 3 gaps that wouldn't appear in a generic "AI for <industry>" Google search; flags one trend the industry itself hasn't priced yet.
- **4**: 1-2 non-obvious gaps; mostly known with one or two contrarian reads.
- **3**: Reasonable gaps but mostly the consensus view.
- **2**: Could be the abstract of a McKinsey article.
- **1**: Pure consensus / commodity insight.

## Actionability (1-5)
- **5**: Kenneth could book a sales meeting tomorrow off this brief; specific buyer titles, named target accounts, concrete pain → solution → measurable outcome chain.
- **4**: Strong shape — buyer titles + accounts named, outcome implied.
- **3**: Names a buyer category but no accounts.
- **2**: Generic "ops teams should adopt AI" — no buyer hook.
- **1**: Pure exposition, no sales angle.

## Voice-fit (1-5) — "fits Auctus" callout
If the brief's frontmatter says `mode: consultant`, score Voice-fit on whether the answer-first recommendation is specific to the named business and decision-ready. Consultant mode forbids the Auctus-fit callout (`.claude/agents/mercedes.md:139`), so a missing callout is not a 1.

- **5**: The Auctus-fit callout names a specific gap that maps cleanly to Auctus's current scope (AI infrastructure for SMB/mid-market ops); the why-Auctus reasoning is tight.
- **4**: Strong fit, but reasoning could be sharper.
- **3**: Fit is plausible but feels stretched.
- **2**: Fit is a stretch — the gap doesn't actually map to Auctus's scope.
- **1**: No Auctus-fit callout, or the callout is generic ("Auctus could help").
