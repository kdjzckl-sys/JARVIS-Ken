# Tempo internal — demo-brokerage / re-listing

_2026-09-16. Not for the client. Read the confounds._

## Arrival

- events 1796 over 420 deals, 417 with a measurable dwell
- arm `ai_qualifier` on=183 off=237
- arm `cadence_enforced` on=197 off=223
- arm `ctc_chaser` on=159 off=261
- arm `db_reactivation` on=175 off=245
- arm `direct_booking` on=180 off=240
- arm `launch_kit` on=154 off=266
- arm `no_show_recovery` on=168 off=252
- arm `pre_appt_packet` on=174 off=246
- arm `price_monitor` on=174 off=246
- arm `speed_to_lead` on=163 off=257
- arm `tx_coordinator` on=162 off=258

## Learning layer

Gates: n >= 40 and exits >= 5 in both arms, alpha 0.05.

| intervention | tier | on n/exits | off n/exits | days removed | p | worst cohort imbalance |
|---|---|---|---|---:|---:|---:|
| speed-to-lead | learning | 163/88 | 257/162 | +0.0 | 0.165 | 10% |
| attempt-cadence | learning | 197/116 | 223/134 | +0.0 | 0.34863 | 11% |
| ai-qualifier | measured | 105/86 | 145/93 | +7.0 | 0.0 | 15% |
| direct-booking | measured | 71/59 | 108/87 | +2.0 | 0.00398 | 13% |
| no-show-recovery | learning | 57/51 | 89/81 | +0.0 | 0.6979 | 12% |
| pre-appointment-packet | learning | 53/31 | 79/50 | -1.0 | 0.80499 | 14% |
| listing-launch-kit | starved | 27/25 | 54/52 | +5.0 | 0.00108 | 17% |
| price-drift-monitor | starved | 27/22 | 50/38 | -2.0 | 0.68762 | 14% |
| transaction-coordinator | starved | 21/20 | 39/36 | +18.0 | 0.0 | 14% |
| clear-to-close-chaser | starved | 21/18 | 35/34 | -2.0 | 0.646 | 17% |
| db-reactivation | learning | 175/110 | 245/140 | +1.0 | 0.16868 | 10% |

- `speed-to-lead` — gate cleared, p=0.165 is not below 0.05
- `attempt-cadence` — gate cleared, p=0.34863 is not below 0.05
- `no-show-recovery` — gate cleared, p=0.6979 is not below 0.05
- `pre-appointment-packet` — gate cleared, p=0.80499 is not below 0.05
- `listing-launch-kit` — need >=40 obs and >=5 exits per arm; have on 27/25, off 54/52
- `price-drift-monitor` — need >=40 obs and >=5 exits per arm; have on 27/22, off 50/38
- `transaction-coordinator` — need >=40 obs and >=5 exits per arm; have on 21/20, off 39/36
- `clear-to-close-chaser` — need >=40 obs and >=5 exits per arm; have on 21/18, off 35/34
- `db-reactivation` — gate cleared, p=0.16868 is not below 0.05

Quotable to a client today: **ai-qualifier, direct-booking**

## Plan

- verdict **PARTIAL** — A 50% cut is not demonstrable from this data. The entitlement analysis supports 41%. Selling the difference means selling days the operation has never once hit.
- baseline 31d, committed -13d, projected 18d (41%)
- build 30 days, run $710/mo
- measured days 5d / prior days 8d

## Not selected

- `price-drift-monitor` at live — 4.5d, 4d build, outside the headline window
- `clear-to-close-chaser` at contingencies_cleared — 1.0d, 3d build, outside the headline window
- `transaction-coordinator` at offer_accepted — 1.2d, 7d build, outside the headline window
