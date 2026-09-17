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
| intent-hot | measured | 353/102 | 819/56 | +101.0 | 0.0 | 100% |

- `phone-verified` — need >=40 obs and >=5 exits per arm; have on 859/158, off 313/0
- `channel-cruise` — need >=40 obs and >=5 exits per arm; have on 48/2, off 1124/156

Quotable to a client today: **intent-hot**

## Plan

- verdict **REACHABLE** — The firm's own best quartile demonstrates 226d of removable internal days against a 364d cycle.
- baseline 364d, committed -226d, projected 138d (62%)
- build 0 days, run $0/mo
- measured days 101d / prior days 125d

## Not selected

- `channel-cruise` at sourced — 62.4d, 0d build
