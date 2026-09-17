# Tempo internal — auctus-re / auctus-re

_2026-09-16. Not for the client. Read the confounds._

## Arrival

- events 1428 over 1172 deals, 247 with a measurable dwell
- arm `channel_cruise` on=48 off=1124
- arm `intent_hot` on=353 off=819
- arm `phone_verified` on=859 off=313

## Learning layer

Gates: n >= 40 and exits >= 5 in both arms, alpha 0.05.

| intervention | tier | on n/exits | off n/exits | days removed | p | worst cohort imbalance |
|---|---|---|---|---:|---:|---:|
| phone-verified | starved | 859/158 | 313/0 | +73.7 | 0.0 | 21% |
| channel-cruise | starved | 48/2 | 1124/156 | -39.6 | 0.03965 | 23% |
| intent-hot | confounded | 353/102 | 819/56 | +101.0 | 0.0 | 100% |

- `phone-verified` — need >=40 obs and >=5 exits per arm; have on 859/158, off 313/0
- `channel-cruise` — need >=40 obs and >=5 exits per arm; have on 48/2, off 1124/156
- `intent-hot` — perfectly collinear with cohort band -- the arm and that cohort are the same variable, so this measures nothing. Split the arm from the cohort definition or drop one of them.

Quotable to a client today: **nothing**

## Plan

- verdict **NO BASELINE** — There is no cycle time to halve yet. insufficient follow-up: 1169 of 1172 never left the stage and the survival curve is still at 1.00 at the 365d horizon, so the median is not merely large, it is unobserved Until the curve descends, any percentage quoted against it is a percentage of the observation horizon, not of a cycle. The first deliverable is follow-up, not software.
- baseline 364d, committed -0d, projected 364d (0%)
- build 0 days, run $0/mo
- measured days 0d / prior days 0d

## Not selected

