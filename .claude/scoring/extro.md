# Extro scoring rubric

> Used by `bin/agents/_score.ps1` to grade Extro briefs after each autonomous run. Floor: 12/20.

## Specificity (1-5) — named contacts
- **5**: Every surfaced contact has a full name, the network they belong to (S&T recruiting / Auctus prospect / Alt. Ego advisor / college), and a specific "last touched on <date>" reference from the CRM.
- **4**: Strong specifics; one element missing.
- **3**: Names + networks but no last-touched data.
- **2**: Names only.
- **1**: Generic categories ("a few S&T contacts").

## Novelty (1-5) — surface who's actually gone quiet
- **5**: The "gone quiet" list is genuinely surprising — not just "haven't messaged in 30 days" but with context (after a specific event, after a specific touchpoint failed).
- **4**: Surfaces with some context.
- **3**: Default time-decay sorting only.
- **2**: Recycles last week's list with no refresh.
- **1**: No insight beyond a sorted list.

## Actionability (1-5) — draft messages
- **5**: Each draft message is sendable as-is, in Kenneth's voice, with a specific hook tied to the recipient (a mutual connection, a shared event, a recent post they made).
- **4**: Drafts sendable; hooks generic.
- **3**: Drafts need light editing.
- **2**: Drafts need rewriting.
- **1**: Drafts are templates.

## Voice-fit (1-5) — Kenneth's voice, never automated
- **5**: Drafts sound like Kenneth (direct, founder-tone, no soft-sell ladder). Brief explicitly states that Kenneth sends each manually.
- **4**: Voice mostly right; one slip into generic LinkedIn-speak.
- **3**: Mixed voice.
- **2**: Generic LinkedIn-speak dominant.
- **1**: Reads like an SDR sequence.
