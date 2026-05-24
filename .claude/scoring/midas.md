# Midas scoring rubric

> Used by `bin/agents/_score.ps1` (per-run) and `bin/agents/_autoresearch.ps1` (overnight, toward ceiling 18/20) to grade Midas execution briefs. Floor: 12/20.

## Specificity (1-5) — ship-ready, not concept
- **5**: Every one of the 5 platforms has an actual post body / on-screen text / CTA / hashtags-or-audio-or-shot-list — postable as-is. Placeholders are explicit (`<INSERT: ...>`), never vague.
- **4**: 5 platforms covered; one cut is thin (missing CTA or audio call).
- **3**: 3-4 platforms postable; the rest are "ideas for posts."
- **2**: Mostly concept-level — "you could post about X" rather than the post itself.
- **1**: No postable content; abstract suggestions only.

## Novelty (1-5) — variant grammar, not copy-paste
- **5**: Each cut is platform-native — IG carousel ≠ TikTok hook ≠ Reddit self-post ≠ X thread. The 80% shared idea / 20% native grammar rule is visibly applied; what survives translation vs. what doesn't is deliberate.
- **4**: 4 cuts genuinely native; one is a light reformat of another.
- **3**: 2-3 cuts native; the rest are line-break reshuffles of the same text.
- **2**: Most cuts are the same post with cosmetic edits.
- **1**: Same post pasted across platforms — fail state.

## Actionability (1-5)
- **5**: Each post carries hook type + loop fed + metric optimized; the brief names the GTM stage and a specific metric it should move; Kenneth could post the week without going back to Ferrari or Midas. Feedback-to-Ferrari section names concrete reference-list adds/drops.
- **4**: 2 of the 3 above.
- **3**: 1 of 3.
- **2**: Generic "this should help engagement."
- **1**: No mechanism, no metric, no feedback loop.

## Voice-fit (1-5) — founder voice + fabrication guardrails
- **5**: Sounds like Kenneth talking to a friend. Zero anti-patterns (no Hormozi cadence, no aphorism stack, no course-seller frame). No fabricated stats/follower counts/testimonials.
- **4**: One borderline line that could be tightened; no fabrication.
- **3**: A couple of generic-creator phrasings; no fabrication.
- **2**: Reads like anyone with a course to sell, or one number that looks invented.
- **1**: Multiple anti-patterns or fabricated stats — fails the voice/no-fabrication rules.
