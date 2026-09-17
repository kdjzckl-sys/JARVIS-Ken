# Tempo internal — demo-brokerage / re-listing

_2026-09-16. Not for the client. Read the confounds._

## Arrival

- events 1676 over 420 deals, 415 with a measurable dwell
- arm `ai_qualifier` on=184 off=236
- arm `direct_booking` on=171 off=249
- arm `launch_kit` on=176 off=244
- arm `speed_to_lead` on=192 off=228
- arm `tx_coordinator` on=182 off=238

## Learning layer

Gates: n >= 40 and exits >= 5 in both arms, alpha 0.05.

| intervention | tier | on n/exits | off n/exits | days removed | p | worst cohort imbalance |
|---|---|---|---|---:|---:|---:|
| speed-to-lead | measured | 192/115 | 228/139 | +3.0 | 0.00442 | 11% |
| attempt-cadence | starved | 0/0 | 0/0 | -- | -- | 0% |
| ai-qualifier | measured | 108/71 | 146/92 | +4.0 | 0.00036 | 11% |
| direct-booking | learning | 75/59 | 88/71 | +1.0 | 0.08032 | 10% |
| no-show-recovery | starved | 0/0 | 0/0 | -- | -- | 0% |
| pre-appointment-packet | starved | 0/0 | 0/0 | -- | -- | 0% |
| listing-launch-kit | starved | 25/24 | 36/36 | +0.0 | 0.41106 | 24% |
| price-drift-monitor | starved | 0/0 | 0/0 | -- | -- | 0% |
| transaction-coordinator | starved | 20/16 | 27/23 | +20.0 | 0.0 | 18% |
| clear-to-close-chaser | starved | 0/0 | 0/0 | -- | -- | 0% |
| db-reactivation | starved | 0/0 | 0/0 | -- | -- | 0% |

- `attempt-cadence` — need >=40 obs and >=5 exits per arm; have on 0/0, off 0/0
- `direct-booking` — gate cleared, p=0.08032 is not below 0.05
- `no-show-recovery` — need >=40 obs and >=5 exits per arm; have on 0/0, off 0/0
- `pre-appointment-packet` — need >=40 obs and >=5 exits per arm; have on 0/0, off 0/0
- `listing-launch-kit` — need >=40 obs and >=5 exits per arm; have on 25/24, off 36/36
- `price-drift-monitor` — need >=40 obs and >=5 exits per arm; have on 0/0, off 0/0
- `transaction-coordinator` — need >=40 obs and >=5 exits per arm; have on 20/16, off 27/23
- `clear-to-close-chaser` — need >=40 obs and >=5 exits per arm; have on 0/0, off 0/0
- `db-reactivation` — need >=40 obs and >=5 exits per arm; have on 0/0, off 0/0

Quotable to a client today: **speed-to-lead, ai-qualifier**

## Plan

- verdict **PARTIAL** — A 50% cut is not demonstrable from this data. The entitlement analysis supports 39%. Selling the difference means selling days the operation has never once hit.
- baseline 30d, committed -12d, projected 18d (39%)
- build 30 days, run $710/mo
- measured days 5d / prior days 7d

## Not selected

- `price-drift-monitor` at live — 3.2d, 4d build, outside the headline window
- `clear-to-close-chaser` at contingencies_cleared — 1.0d, 3d build, outside the headline window
- `transaction-coordinator` at offer_accepted — 0.8d, 7d build, outside the headline window
