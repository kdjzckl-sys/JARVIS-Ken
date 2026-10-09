# AI-native trading firm (forge incubation)

Opened 2026-10-09 from `/scout`. **Stage: parked.** The Pitch Council voted KILL 0-7 on 2026-10-09
(`council/2026-10-09/VERDICT.md`): no to building a firm or raising outside capital. Every seat left
the $0 research habit alone: the lab, the paper ledger and the 2027-04-09 gate keep running with no
build hours. It re-opens only on new evidence: pull from someone other than Kenneth, a lawful written
capital commitment, or a non-published signal that beats 60/40 (customer-signal window ends 2026-10-23).
Operating map: https://claude.ai/artifact/4TWiUNQPduQKzsF1Jxnr2t (rebuild with `prototype/build_page.py`).
No live capital, no outside capital.

**Thesis.** A small account can't out-forecast the Fed; the futures strip already prices it,
and Kenneth's own FOMC Engine lost to a free curve proxy, 65.3% vs 91.7% on move direction.
What it can do is collect documented risk premia (trend, bond carry, uncertainty) with rules
written down before the data was seen. The AI-native part is the research and record-keeping
loop, plus a forward-only news layer. LLM headline signals can't be backtested honestly, so
that clock starts now.

## Map

| path | what |
|---|---|
| `research/2026-10-09-algo-research-dossier.md` | ~20 papers: base rates, macro/rates, news sentiment, PDT change, the legal line on raising money |
| `lab/PREREGISTRATION.md` | the 7 trials, their parameters, the verdict rubric and the real-money gate. Fixed. |
| `lab/` | stdlib-Python backtest + paper ledger (`python run.py backtest / today / mark / verify`) |
| `lab/results/RESULTS.md` | the scored backtest, with every trial including failures |
| `lab/paper/ledger.jsonl` | hash-chained forward record. Append-only, never edit. |
| `lab/news/collect.py` | forward-only headline archive (point-in-time) |
| deck | https://claude.ai/artifact/H9FUxFtePwixZWh6UCfMBP (private until Kenneth shares it) |

## Standing rules

- **Signals only.** Kenneth places every order. No broker API, no keys. Adding one means
  ultron audits it first (secrets surface).
- **Nothing trades real money on a backtest.** The gate is 6 months of forward paper record
  (PREREGISTRATION.md). Kenneth's own capital goes first.
- **Outside money is a securities question before it's a pitch.** Under Reves (1990) and
  Stoiber v. SEC (D.C. Cir. 1998), a note funding his own trading account is presumed to be a
  security. The deck stays draft-only and goes to no one outside family before securities
  counsel reads it. The send is Kenneth's.
- **Trading Floor** (forge venture, `C:/Users/lionelke/Downloads/trading-floor`, :3043) trains
  execution and microstructure. It does not generate direction.
- A change to any strategy rule is a new trial: log it in `lab/results/trials.jsonl` and
  re-deflate.

## Next

1. Run `python run.py today` + `mark` daily after the close. The Class C scheduled task is
   proposed in `os/forge/proposals/2026-10-09-trading-lab-daily-task.md`, not installed
   (installing one needs Kenneth).
1a. v1 (2026-10-09): only S1-LF reached GO-PAPER (`lab/results/RESULTS.md`).
    v2 (same day, `lab/PREREGISTRATION-v2.md`, sealed at ledger line 10): S1-U, the unlevered
    trend strategy, and BOOK-EW, the equal-weight blend, both reached GO-PAPER. S6 (FOMC even
    weeks) died after publication. The paper book is now S1-U, BOOK-EW and S1-LF; S1-LF clears
    at N=10 by 0.0008. Nothing beat SPY's post-publication Sharpe (`lab/results/RESULTS-v2.md`).
    The real-money candidate at the 2027-04-09 gate is S1-U.
1b. Open methodology decisions before v3:
    - Count near-duplicate trials by cluster. Adding S1-U and BOOK-EW LOWERED the cross-trial
      variance, which softened the DSR bar.
    - Fix the fill timing for the calendar strategies (S2, S6). The forward record runs one
      session behind the backtest.
    - Hash the code at process start.
2. Month 1 (2026-11-09): first one-page report off the ledger.
3. Month 6 (2027-04-09): gate review against PREREGISTRATION.md.
4. Optional: `/greenlight ai-trading-firm` for the Pitch Council's read.
