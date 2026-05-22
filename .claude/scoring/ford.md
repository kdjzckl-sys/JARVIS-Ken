# Ford scoring rubric

> Used by `bin/agents/_score.ps1` to grade Ford briefs after each autonomous run. Floor: 12/20.

## Specificity (1-5) — primary sources
- **5**: ≥5 primary sources cited (papers, books, archival material, original authors). URL or citation for each.
- **4**: 3-4 primary sources.
- **3**: 1-2 primary sources, rest secondary.
- **2**: Mostly secondary / blog-post-tier sources.
- **1**: Wikipedia-only or no citations.

## Novelty (1-5) — beyond a Wikipedia summary
- **5**: Surfaces a claim, frame, or connection that wouldn't appear in the standard introductory treatment of the topic.
- **4**: Mostly standard, one fresh angle.
- **3**: Standard with hedging.
- **2**: Could be the topic's Wikipedia summary.
- **1**: Pure surface treatment.

## Actionability (1-5) — knowledge graph fit
- **5**: Brief links to ≥3 existing wiki entities; flags ≥1 new entity worth adding; the synthesis at the top is decision-grade (Kenneth could cite it in conversation).
- **4**: 2 of 3 above.
- **3**: 1 of 3.
- **2**: No graph linking, but synthesis usable.
- **1**: No synthesis, no graph linking.

## Voice-fit (1-5) — answer up front, never speculates without flagging
- **5**: One-paragraph TL;DR delivers the answer in plain language; evidence below; speculation tagged with "speculative:" prefix wherever present.
- **4**: Strong TL;DR; one slip on speculation tagging.
- **3**: TL;DR is OK; speculation untagged.
- **2**: Buried answer; reader has to extract it.
- **1**: Wandering exposition; no clear answer.
