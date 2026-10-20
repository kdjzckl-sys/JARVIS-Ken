# AI Adoption Pulse — Tri-State operators, Q4 2026

Owner: TORQUE (auctus). Opened 2026-10-20 on Kenneth's instruction ("ask them to help us with our research project: does the company use AI, how do they use it").

This is the instrument behind the "research" email angle. It exists so that angle is TRUE. Anyone who answers gets the results back. If we never publish, we stop using the angle.

## The three questions (the email asks these, nothing more)

1. Is anyone at the firm using AI at work today? Which tools, for what?
2. What one task eats the most hours every week?
3. Have you tried AI on something that didn't stick? What happened?

A reply can be one line per question. A call is offered, never required.

## Promise made to every respondent

- They get the summary when it's written (target: 25 answers or 2026-11-20, whichever first).
- Aggregates only. No firm or person named in anything published without written permission.
- Published as a Bottleneck issue + a one-page PDF sent to respondents.

## Where answers go

lambo owns every reply (OS hard rule). When a reply answers the pulse, lambo appends one row to `os/auctus/research/pulse-answers.jsonl`:
`{"date","deal_id","industry","state","uses_ai":"yes|no|tried","tools":[],"top_hour_sink":"","didnt_stick":"","wants_call":true|false}`
Industry + state only travel into the published summary. deal_id stays internal.

## Kill / publish check

Publish by 2026-11-20 with whatever n we have, stating n. Under 8 answers by then: publish nothing, drop the angle, and say so in MEMORY.md.
