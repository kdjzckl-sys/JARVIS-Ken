# Ferrari scoring rubric

> Used by `bin/agents/_score.ps1` to grade Ferrari briefs after each autonomous run. Floor: 12/20.

## Specificity (1-5) — live ingest honesty
- **5**: For each of the 5 platforms, brief names exactly what was accessed vs blocked, via which source (native fetch / scraper / search snippet / case study). Every claim has data-lineage tag.
- **4**: 4 platforms named; one slip on lineage.
- **3**: 3 platforms named; lineage spotty.
- **2**: Lineage mostly missing.
- **1**: No diagnostic block; claims have no source.

## Novelty (1-5) — decoded mechanisms
- **5**: Names the actual growth loop in cause-and-effect terms (not just "engagement-led"); identifies a hook taxonomy entry (pattern interrupt, identity hook, etc.) with reasoning; flags the specific metric being optimized.
- **4**: 2 of 3 above.
- **3**: 1 of 3.
- **2**: Generic "viral content" claims.
- **1**: No mechanism — only describes posts.

## Actionability (1-5)
- **5**: Connect-to-Alt-Ego section names the GTM stage + the specific metric this should move + the loop fed. Kenneth could draft Midas concept variants from this brief without going back to Ferrari.
- **4**: 2 of 3 above.
- **3**: 1 of 3.
- **2**: Generic "Alt. Ego could try this."
- **1**: No Alt. Ego connection.

## Voice-fit (1-5) — fabrication guardrails
- **5**: Every blocked platform is named as blocked; no fabricated follower counts, engagement numbers, or post content. Reference list refreshed with explicit add/drop reasoning.
- **4**: One small slip; reference list refresh clean.
- **3**: Reference list stale; no fabrication.
- **2**: One number that looks fabricated.
- **1**: Multiple fabricated stats — fails the no-fabrication rule.
