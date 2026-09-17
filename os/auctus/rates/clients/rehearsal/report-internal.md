# INTERNAL — rehearsal

Read this before the client document. Nothing here is for the client.

---

## The gate

**CLOSED**

No admissible market baseline -- and on the evidence we do have, the curve wins. The engine has never been scored against fed funds futures. The one curve proxy on file calls move direction 91.7% against the engine's 65.3%, so the honest reading is not 'unproven' but 'losing'. We will not sell a Fed call. Exposure and calibrated scenarios only.

| | |
|---|---|
| headline direction | 83.3% |
| on moves | 65.3% |
| momentum, on moves | 66.7% |
| always-hold | 69.1% |
| edge vs momentum | -1.4 pts |
| real market baseline on file | NO |

- Headline direction accuracy is 83.3%, but ~69% of meetings are holds and always-hold alone scores 69.1%. The headline mostly measures that the engine predicts holds well.
- On the 72 meetings where rates actually MOVED, direction accuracy is 65.3% and exact size 54.2%. A rate-exposure client is exposed to moves, so that is the number this gate reads.
- Recomputed on those 72 moves alone, momentum calls direction 66.7% and the free 1y-minus-funds spread calls it 91.7%, against the engine's 65.3%. The client can do that subtraction in a spreadsheet.
- `baseline_market_direction` is NOT admissible: 1y Treasury minus fed funds with a +-15bp deadband. It is a PROXY for the curve, not fed funds futures, so beating it is not the same as beating CME FedWatch. Note what it is NOT: it is not weak. Measured on the move subset it calls direction correctly 91.7% of the time -- far better than this engine's 65.3%. Its poor all-meeting score (65.7%, below always-hold) is entirely false alarms on holds. A baseline that loses on the full set and wins decisively on the subset the client is actually exposed to is the most dangerous kind to wave away.

---

## What we assumed on their behalf

- **repricing frequency** (3 facilities): fully exposed for the next 12 months (share = 1.0). Affects repricing inside 12mo, and every figure in the ladder. A debt schedule almost never carries a reset date. Assuming full exposure OVERSTATES the number rather than flattering it -- confirm the real reset dates and this falls.
- **caps and floors** (3 facilities): none, i.e. the hike column is unbounded. Affects the hike25 and hike50+ rows. Caps usually live in a rider or an ISDA, not the schedule. Absence of a cap column is NOT evidence of no cap -- if any of these are capped, the worst case falls.

---

## Exposure

- total $8,080,000, floating $3,980,000, exposed 12mo $3,980,000
- ladder range $39,800, weighted $3,279
- 3 uncapped floating, 0 capped, 1 unparsed rows

---

## Before this is sent

- [ ] every CONTESTED field in intake.json settled with the client
- [ ] as_of confirmed and frozen
- [ ] repricing frequency confirmed per floating facility
- [ ] caps and floors confirmed (absence of a column is not absence of a cap)
- [ ] unparsed rows resolved or explicitly accepted
- [ ] Ultron audit on the client directory (Class A, third-party PII)
