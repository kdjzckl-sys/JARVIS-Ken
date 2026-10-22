---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-22
scope: commit da79cf2 (feat/funnel-friction-2026-10-21, on integ/beta-2026-10-20 @130c0eb) - guest run, save gate, guest claim in applyProfileToState, ?start=1 deep link, 2 new event names
p0_count: TBD
p1_count: TBD
p2_count: TBD
p3_count: TBD
vision_topics: TBD
top_finding: TBD
---

# Alt. Ego guest run: security gate, 2026-10-22

Status: IN PROGRESS (written incrementally; verdict lands above the findings as soon as it is known)

## Verdict

(pending)

## Scope

Commit da79cf2 only: alt-ego-app.html (+143), index.html (3 CTA hrefs), server/routes/events.js (+2 allowlisted names). Read against the surrounding code it calls into (applyProfileToState, onAltEgoSignedIn, the gate controller in markDemoMode, profile sync, server profile route owner checks). Read-only; nothing pushed or deployed.

## Findings

(confirmed findings are appended below as they are verified)
