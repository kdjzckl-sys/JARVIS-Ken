# FOMC — the Fed reaction-function engine

**Owner:** `career` OS (the S&T lane). **Class C** — deterministic, no model calls, no spend.
**Front door:** `/fed`. **Dashboard:** `jarvis-ui` → `/fed`.

A learning layer on 36 years of FOMC decisions, and a predictor that reads the
next meeting off it. Everything is derived from primary sources at run time —
FRED/ALFRED for the macro data, federalreserve.gov for the meeting calendar, and
the CME ZQ fed funds futures strip for what the market had actually priced.
Nothing is hand-typed, so nothing rots silently and nothing is remembered wrong.

---

## What it does

```
python cli.py all          # fetch -> build -> train -> backtest -> predict
python cli.py predict      # the next scheduled meeting
python cli.py backtest     # walk-forward validation (the only honest score)
python cli.py tune         # does macro beat what the market already priced?
python cli.py coefficients # the fitted reaction function, signed
python cli.py provenance   # where genuine vintage data starts, per series

python cli.py backtest --no-futures   # the same run without the futures block
```

`--no-futures` drops the fed funds futures columns back to the Treasury-spread
proxy the engine used before them, and writes to `*.noff` artefacts so it can
never overwrite the published ones. The claim that futures help is checkable in
one command rather than asserted in this file.

---

## The three things that make it honest

Most Fed-prediction accuracy numbers are inflated by one of three leaks. All
three are closed here, and closing them *lowers* the headline number — that is
the point.

**1. Point-in-time data.** Macro data is revised. Backtesting on today's revised
CPI hands a 1994 meeting numbers that did not exist until 1996. Every revisable
series is pulled through ALFRED's initial-release record, stamped with its real
publication date, and every lookup filters on `published <= meeting date`
(`fred.py`). Where ALFRED's vintage record does not reach back far enough — it
starts around 1997 for CPI, 2000 for core PCE, 2014 for Case-Shiller — the older
segment falls back to revised values stamped with that series' own *measured*
median publication lag. Timing stays honest; early values are slightly cleaner
than the Committee's were. `cli.py provenance` prints the split date per series.

**2. Walk-forward validation.** To predict meeting *i*, the model may use
meetings `0..i-1` and nothing else — scaler, imputation medians, cutpoints and
coefficients are all refit at each step (`backtest.py`). No single fit scored on
a held-out tail, no full-sample standardisation leaking the future in sideways.

**3. Baselines stated before the result.** The Fed holds ~71% of scheduled
meetings, so any headline accuracy has to be read against *always say hold*,
against *repeat the last action*, and above all against *what the market had
already priced*. The backtest prints all three next to the model.

---

## Where the labels come from

FRED carries the policy target as a daily series — `DFEDTAR` (single target,
1982–2008) spliced to `DFEDTARU` (upper bound of the range, 2008–). Every change
in that series is a policy action, dated to the day it took effect. Join those
changes to the scraped meeting calendar and the full labelled record falls out
with no hand entry (`dataset.py`).

Classes are **ordered**, because the Committee's choice set is:

| class | move |
|---|---|
| `cut50+` | ≤ −50bp |
| `cut25` | −25bp |
| `hold` | no change |
| `hike25` | +25bp |
| `hike50+` | ≥ +50bp |

360 meetings labelled, 1990-02 → 2026-09. 293 scheduled, 67 unscheduled
(the 1998, 2001, 2008 and 2020 intermeeting actions). **Unscheduled meetings are
excluded from training by default** — an emergency cut is a different
data-generating process and mixing it in teaches nothing about the next
scheduled decision. `--with-unscheduled` includes them.

---

## The model

**Ordered logistic regression (proportional odds)**, pure Python, no
dependencies (`model.py`).

`P(y ≤ k) = σ(θ_k − x·β)`, with four ordered cutpoints. Every meeting sits on one
latent "policy pressure" axis, sliced into 25bp increments — which is the actual
shape of the thing being modelled. A multinomial classifier throws the ordering
away; a boosted tree on 293 observations describes the past and tells you nothing.

What this buys, beyond a point or two of accuracy:

- **One signed coefficient per feature.** The fitted model reads as a reaction
  function you can check against what a desk believes, and every prediction
  decomposes exactly into `β_j · z_j` per feature — the attribution in
  `cli.py predict` is arithmetic, not an approximation.
- **Calibrated probabilities.** The output is a distribution. "68% hold /
  27% cut25" is the usable answer; `argmax` is not.

Guards against overfitting 53 features on 293 meetings: L2 on all coefficients
(cutpoints unpenalised), expanding-window standardisation, a recency half-life
so the Volcker era informs shape without outvoting the last decade, and the fact
that every reported number is walk-forward.

---

## The features

57 columns in six blocks (`features.py`), all computed as of the morning the
meeting opens.

| block | what it carries |
|---|---|
| **policy** | level, ex-ante real rate, balanced-approach Taylor gap, 12m cumulative change, months since last move, direction and length of the current run, ZLB flag |
| **inflation** | core PCE (level, gap to 2%, 3m annualised, acceleration), core CPI, headline CPI, 5y breakeven, 10y TIPS real |
| **labour** | unemployment, gap to CBO natural rate, 6m change, **Sahm gap**, 3m payroll pace and its change, claims YoY, vacancies-per-unemployed, participation |
| **growth** | real GDP QoQ, industrial production, real retail sales, consumer sentiment and its change |
| **housing** | starts (YoY, 3m annualised), permits and permits-minus-starts, new-home sales, **months' supply**, Case-Shiller, mortgage spread to 10y, 6m change in the mortgage rate |
| **markets** | 3m/1y/2y Treasury minus effective funds, 10y−2y and 10y−3m, intermeeting 2y move, Baa credit spread and its 3m change, VIX, Chicago Fed NFCI, equity 3m return and 1y drawdown, oil YoY, **the fed funds futures expected move in bp**, and **option-implied P(cut) / P(hike)** |

**On housing specifically** (it was the block the request singled out): housing is
the transmission mechanism, not a coincident indicator. Policy reaches households
through the 30-year mortgage; builders respond in permits; permits lead starts
lead sales lead prices. It turns 2–4 quarters before the cycle does, which is why
permits and months' supply earn columns rather than being folded into "growth".

**The known weakness, stated plainly:** fed funds futures are not in here. CME's
FedWatch is the proper market-implied probability and would dominate at short
horizons; it has no free historical API, so `DGS1 − EFFR` and `DGS3MO − EFFR`
stand in for it. That substitution is the single biggest limitation of this
feature set. Wiring real futures data is the highest-value upgrade available.

---

## How to read the output

`cli.py predict` gives a distribution, an expected move in basis points, the
implied target, and the features pushing each way. Read the **probability**, not
the argmax. The model's job is to tell you 30% when it is 30%, and the
calibration table in the backtest is where you check whether it does.

`cli.py path` runs the next N meetings — but every meeting past the first is
scored on **today's** data. It is "what would the Fed do at that meeting if
nothing changed", a read on how much pressure is already in the data. It is not
a rate-path forecast and must not be quoted as one.

---

## What it cannot do

- **It has no text.** Statement language, dot plots, speeches and the Chair's
  press conference are often the whole story at a meeting where the data is
  ambiguous. None of it is in here.
- **It cannot see a shock.** March 2020 is in the training data as a label;
  nothing in the feature set would have called it on March 1st.
- **It is weakest exactly where it matters most** — at turning points, where
  the market is also wrong and where there is the least historical precedent.
- **Regime change breaks it.** A reaction function fitted through 2026 assumes
  the 2027 Committee reacts like the 2020s one. A new Chair, a framework review,
  or a change in the inflation target invalidates it, and the half-life only
  softens that, it does not solve it.

---

## Files

```
fred.py          FRED/ALFRED client: vintages, splicing, point-in-time lookups
calendar_fed.py  meeting calendar scraped from federalreserve.gov
dataset.py       decisions derived from the target series, labelled
features.py      the reaction function as 54 point-in-time columns
matrix.py        design matrix + expanding-window imputation and scaling
model.py         ordered logit, pure Python
backtest.py      walk-forward validation and baselines
tune.py          hyperparameter sweep + feature-block ablation
predict.py       train the production model; forecast with attribution
cli.py           front door
data/            cached series, calendar, labelled decisions, design matrix
models/          current.json (trained), backtest.json, tuning.json
```

Data and model artefacts rebuild from scratch with `python cli.py all`. The only
secret is `FRED_API_KEY`, already in `jarvis-ui/apps/web/.env.local`.
