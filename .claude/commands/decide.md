---
description: Walk a decision. The call, options, costs, the choice, what would change our mind.
---

# /decide [topic]

The topic is whatever Kenneth passed in. If empty, ask: "What's the call?"

## Read

- `compass.md` — every decision is judged against the bet.
- The relevant `areas/<area>/state.md` if obvious.
- Recent `decisions/` files if the topic relates to a prior call.
- Before framing the call as open, grep the owning area's `state.md` (its "Kenneth decisions captured" section where one exists), its directives and any flag replies for a prior answer to the same question. If one exists, show it with its stated reasoning beside the new evidence, and frame the call as a reversal.

## Walk the decision

Drive this conversationally, but cover all of:

1. **The call.** State it in one sentence. If Kenneth's framing is fuzzy, sharpen it before anything else.
2. **Options.** At least two. If only one option is on the table, that's not a decision — push back.
3. **For each option:** what it costs (time, money, optionality, identity), what it buys.
4. **Kenneth's gut.** Ask him: "Before we reason about this, what's your gut?" Write it down.
5. **Your gut.** State your own view. Founder-tone. If you disagree with his gut, say so and why.
6. **The choice.** Land it.
7. **What would change our mind.** What evidence, in what timeframe, would flip this? If "nothing would change my mind" is the answer, that's a values call — name it as such.

## Write

Save to `decisions/YYYY-MM-DD-slug.md`. Slug from the topic. Format:

```markdown
# [Topic]

- Date: YYYY-MM-DD
- Status: decided | provisional

## The call
## Options considered
## Costs / buys
## Gut (Kenneth) vs gut (JARVIS)
## The choice
## What would change our mind
```

Never edit an existing decision file. If this supersedes a prior decision, link to it and explain why.
