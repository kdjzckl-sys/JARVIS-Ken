# Proposal: a daily Class C task for the trading lab's forward record

**From:** ANVIL, 2026-10-09. **Needs:** Kenneth to install it. ANVIL doesn't register scheduled tasks.

## Why

The six-month gate in `os/forge/ventures/ai-trading-firm/lab/PREREGISTRATION.md` (review on
2027-04-09) needs a forward record. It only exists if `run.py today` and `run.py mark` run
after each close. The headline collector only builds its point-in-time archive if it runs too.
None of this is scheduled yet, so right now the clock advances only when someone runs it by hand.

## What

A Windows scheduled task, `JARVIS-Forge-TradingLab`, weekdays at 16:45 ET. No LLM, no keys,
no network beyond the public sources the lab already reads (Yahoo chart API, FRED CSV, the
SF Fed xlsx, the Fed and Yahoo RSS feeds). Cost is $0.

```
cd C:\Users\lionelke\Downloads\JARVIS\os\forge\ventures\ai-trading-firm\lab
python run.py today
python run.py mark
python run.py verify
python news\collect.py
```

- `today` and `mark` are idempotent per (date, strategy), so a re-run or catch-up start
  appends nothing twice.
- `verify` exits non-zero on a broken chain. The task should surface that, and not keep
  appending to a broken ledger. `paper.py` already refuses to extend a broken chain.
- A missed day isn't fatal. S1-LF rebalances monthly, and `mark` marks to the latest
  closes. Missed days do show up as gaps in the record.

## Known risk

The box has been dying overnight on battery (MEMORY 2026-10-09: ~2.5 h on battery). 16:45 is a
daytime slot on purpose. Turn on "run as soon as possible after a missed start".

## Not in scope

Orders, broker APIs, keys. Signals only; Kenneth places every trade. Anything that touches a
broker goes to ultron first.
