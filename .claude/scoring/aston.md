# Aston scoring rubric

> Used by `bin/agents/_score.ps1` to grade Aston briefs after each autonomous run. Floor: 12/20.

## Specificity (1-5)
- **5**: Each draft references the actual Mercedes gap by name, names a buyer title and an industry vertical, and quotes a concrete pain.
- **4**: Strong specifics; one element generic.
- **3**: Buyer named in category; pain described in industry-jargon level.
- **2**: Draft is portable to any industry — no anchor.
- **1**: Pure platitude ("AI is changing the workplace").

## Novelty (1-5) — "no AI tells"
- **5**: Zero AI tells. No "in today's fast-paced world," no "leverage," no "unlock," no em-dash overuse. Reads like a human ops-buyer wrote it.
- **4**: One AI tell slipped through.
- **3**: 2-3 AI tells.
- **2**: Reads as ChatGPT default — bullet rhythm, transition phrases, vibe-words.
- **1**: Fully AI-flavored; would not pass a human writer's bar.

## Actionability (1-5)
- **5**: Two outreach variants (conservative + assertive) are genuinely different in stance, not just word-swaps; both are sendable as-is.
- **4**: Variants are sendable but feel close in stance.
- **3**: One variant is strong, one is filler.
- **2**: Neither variant is sendable without rewriting.
- **1**: No variants, or variants are stylistic only.

## Voice-fit (1-5) — founder/ops-buyer voice
- **5**: Direct, quantitative, no fluff — sounds like a founder talking to another founder/ops exec. Skips "great question" / "happy to share" / soft-sell ladders.
- **4**: Mostly tight; one or two soft moments.
- **3**: Some founder voice, some marketer voice.
- **2**: Marketer voice dominant.
- **1**: Reads like a SaaS landing page.
