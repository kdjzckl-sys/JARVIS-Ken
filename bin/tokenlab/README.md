# tokenlab — the measurement layer under every routing argument

**Front door:** `python bin/tokenlab/extract.py && python bin/tokenlab/analyze.py`
**Class C.** Deterministic, no model, no keys, $0 to run. Check this before reaching
for a model — CLAUDE.md §8 says Class C is the cheapest route in the catalog.

---

## Why it exists

Three layers already decide which model runs what, and none of them could see the bill.

- **`routing/policy.json`** (the Routing Council) assigns a route and an effort level
  to 17 workloads. It reasons about class and capability. It had no token data.
- **`bin/modellab/`** benchmarks *quality* per Hermes seat. A bench score says which
  model is better, never what it costs to keep it there.
- **`runtime/agent-usage.log`** records `cost_usd`, `turns` and `duration_ms` for
  `_runner` dispatches only. It can tell you a run cost $1.47 and nothing about why —
  no tokens, no model, no effort, and nothing at all for interactive sessions.

Meanwhile Claude Code writes a full `usage` object to `~/.claude/projects/**/*.jsonl`
on every assistant message: model, effort, input / output / thinking tokens, and the
cache split by TTL. That is the substrate a routing decision actually needs, and it was
sitting unread. tokenlab reads it.

**Division of labour:** modellab answers *is this model any good*. tokenlab answers
*what is this costing and where*. The Routing Council still holds the pen — tokenlab
produces evidence, it does not write a route (`routing/apply.ps1` does, and only when
`ratified_by_kenneth` is true).

---

## The two traps it exists to not fall into

**1. Dedupe on `requestId`.** One API response is written to the JSONL once per content
block, each copy carrying the *same* usage object. Summing rows naively over-counts
spend by ~2.4x. Measured on the live corpus: 67,325 assistant rows → **28,645 real API
calls**, 38,680 duplicates collapsed. Any token analysis of these transcripts that
skips this step is wrong by more than any lever it could recommend.

**2. Days are ET, not UTC.** Same rule as `lib/day.mjs` (see the ET-day-clock memory) —
a UTC boundary reads $0 on a $151 evening.

Two more, in `analyze.py`:

- **A reprice is not a forecast.** `--reprice <model>` re-bills the *same measured
  tokens* at another model's rates. Token counts do not survive a model change — a
  weaker model usually needs more turns, which is exactly why cheaper-per-token and
  cheaper-per-completed-task diverge. Reprice output is printed as a **ceiling on the
  saving**, never as the saving.
- **Unpriced is not free.** Third-party free-lane calls (`openrouter/free`,
  `z-ai/glm-5.2`) and `<synthetic>` harness messages are counted in tokens and reported
  on their own line, so a `$0.00` can never be misread as free Anthropic work.

---

## Files

| File | What it is |
|---|---|
| `extract.py` | Walks `~/.claude/projects/**/*.jsonl`, dedupes on `requestId`, converts to ET, writes one row per API call to `runtime/tokenlab/calls.jsonl` + `meta.json`. |
| `analyze.py` | Prices those rows and prints the cuts: component, entrypoint, model, effort, model×effort, project, session, cache economics, the four levers, daily burn. |
| `pin-audit.py` | Scans every file that can name a model and grades the choice: `BARE ALIAS` / `DANGLING ROUTE` / `SUPERSEDED` / `UNKNOWN`. Exit 1 on any finding, so it can gate `/predeploy` or run on cron. Reports; never edits. |
| `prices.json` | USD/1M rates + cache multipliers, plus the bare-alias list and the supersession table `pin-audit` grades against. **A price is a perishable fact** — same discipline as a model pin. Re-check `as_of` before quoting a dollar figure into a decision. |

```
python bin/tokenlab/extract.py                          # refresh the corpus
python bin/tokenlab/analyze.py                          # full report
python bin/tokenlab/analyze.py --since 2026-08-15       # a window
python bin/tokenlab/analyze.py --project wow-sales      # one repo
python bin/tokenlab/analyze.py --reprice claude-sonnet-5   # ceiling only
python bin/tokenlab/pin-audit.py                        # grade every model pin
```

### Why `pin-audit.py` is separate from `routing/apply.ps1`

On 2026-08-30 the Routing Council ratified Sonnet 5 and `apply.ps1` wrote it into
`bin/loops/configs/*.loop.json`. Two days later tokenlab measured 6,565 live calls still
on `claude-sonnet-4-6`. The apply pass had not missed them — it *could not see* them:
they were chosen in `bin/agents/registry.ps1`, a watcher script, a voice client, and
four PowerShell parameter defaults, none of which `apply.ps1` writes.

**A model pin the apply pass cannot see is worse than a stale one — it never even goes
stale, it just sits.** `pin-audit` widens the aperture to every file that can name a
model. Two things it learned the hard way, both preserved in its comments: an audit
anchored on `=` cannot see a pin hiding in an `if/else` default, and an audit without
jurisdiction rules reports 353 findings (mostly Alt. Ego's FLUX image manifests) and
teaches you to ignore it.

---

## What the four levers are, and why they are in that order

`analyze.py` closes with four blocks. They are ordered so the biggest-*looking* lever
gets killed before it can be acted on.

1. **Is the 1-hour TTL right?** Simulates a 5-minute TTL per session, expiring an entry
   when the gap since the previous call exceeds 300s and re-writing what would have been
   read. The 1h premium is a large, tempting line item; the simulation is what tells you
   whether cutting it saves money or costs it.
2. **The context tax.** Cost per call by turn index. Every turn re-reads the whole
   conversation, so a long session pays more for the same unit of work — priced against
   the cheapest band, with the session-concentration curve underneath it.
3. **The standing preamble.** Measured, never estimated: it is the first cache write of
   each session. Reported as **dollars per 1,000 tokens of standing prompt**, so the size
   of `CLAUDE.md` or a memory index converts straight into a number. To attribute that
   total to specific files, measure them with `bin/loops/ledger-tokens.ps1`'s
   `count_tokens` path (free, needs `ANTHROPIC_API_KEY`) — do not divide bytes by four.
4. **What effort can win.** Thinking tokens billed at the output rate. That product is
   the entire ceiling on tuning effort down, and printing it stops effort from being
   argued about as though it were a cost lever when it is a quality lever.

## Standing conclusions (2026-09-01, 35-day window)

Re-derive these before citing them; they are measurements, not laws.

- **86% of the bill is prompt cache, 13.6% is output.** Model tier and effort act on the
  small half. Context size and session length act on the large one.
- **Effort's entire ceiling is 3.4%.** Do not tune effort for cost.
- **The 1h TTL is already correct** — 5m simulates $128 *worse*, because the 8.6% of
  calls arriving after a >5min gap would re-write at 12.5x a read.
- **The interactive lane (`cli`) is 63% of spend and is governed by nothing.** The
  Routing Council governs the 37% headless lane.
