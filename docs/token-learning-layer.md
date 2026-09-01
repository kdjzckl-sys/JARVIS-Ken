# Token learning layer — what JARVIS actually spends, and on what

**Run:** `python bin/tokenlab/extract.py && python bin/tokenlab/analyze.py`
**Window measured:** 2026-07-24 → 2026-09-01, 35 ET days, **28,645 API calls**.
**Snapshot taken 2026-09-01 14:30 ET** — the corpus is live, so a re-run will read
slightly higher. Every figure below is reproducible from the command above.
**Prices:** Anthropic first-party, `as_of` 2026-06-24 (`bin/tokenlab/prices.json`).
**Companion docs:** `docs/token-optimization.md` (the rules), `docs/jarvis-usage-control.md`
(the ceiling), `routing/README.md` (who decides), `bin/modellab/README.md` (which model is good).
This doc is the evidence layer under all four.

---

## The headline

**$4,117.57 over 35 days — $117.64/day mean, $77.35 median, $345.98 worst.**

And the number that reframes every routing conversation in this repo:

| Billed component | Cost | Share |
|---|---:|---:|
| Cache read | $2,083.82 | **50.6%** |
| Cache write (1h TTL) | $1,465.35 | **35.6%** |
| Output | $560.15 | 13.6% |
| Uncached input | $5.75 | 0.1% |
| Cache write (5m TTL) | $2.49 | 0.1% |

**86.2% of the bill is re-sending context. 13.6% is the model producing anything.**

Every routing lever the repo currently owns — model tier, effort level, the Routing
Council's whole table — acts on the per-token *rate* and on *output*. The thing being
billed is *volume of context, re-sent per call*. That is the finding this layer exists
to surface, and it inverts the usual instinct.

---

## The answer to the effort question

Effort levels were the starting question. Measured:

| Effort | Calls | Cost | Share | $/call | out/call | think/call |
|---|---:|---:|---:|---:|---:|---:|
| `medium` | 4,120 | $440.98 | 10.7% | $0.1070 | 809 | 0 |
| `high` | 24,022 | $3,647.16 | 88.6% | $0.1518 | 908 | 266 |
| `xhigh` | 17 | $9.35 | 0.2% | $0.5502 | 331 | — |

On Opus 5 specifically, holding the model constant: **`high` = $0.1707/call,
`medium` = $0.1583/call.** A 7% difference, and output per call is identical
(901 vs 904 tokens) — the gap is thinking tokens, not work.

**All thinking tokens across the whole corpus cost $138.98 — 3.4% of the bill.**

That is the entire ceiling on tuning effort. Dropping every call in JARVIS to the
lowest effort could not recover more than 3.4%, and would buy that with quality on
exactly the workloads (judge, verify, security, long-horizon agentic) where CLAUDE.md
§8 already says effort earns its cost.

**Conclusion: effort is a quality lever in this stack, not a cost lever. Stop tuning
it for money.** Keep §8's routing law as written — it is right for the reason it
states (capability), not for a cost reason it never claimed.

---

## Where the money actually is

### The lane nobody governs

| Entrypoint | Calls | Cost | Share | $/call | read/call |
|---|---:|---:|---:|---:|---:|
| `cli` — Kenneth at the keyboard | 15,657 | $2,596.69 | **63.1%** | $0.1658 | 211,271 |
| `sdk-cli` — the headless fleet | 12,974 | $1,519.82 | 36.9% | $0.1171 | 90,204 |
| `claude-vscode` | 14 | $1.07 | 0.0% | $0.0762 | 53,329 |

The Routing Council, `routing/policy.json`, `routing/apply.ps1`, all 13 loops, every
model-pin argument in this repo — governs the **37%** lane. The 63% lane is Kenneth's
own interactive sessions, all Opus 5, and no policy touches it.

That is not an argument to govern it. It is an argument that any statement of the form
"we cut JARVIS's token spend by changing routing" is currently talking about a third of
the bill.

### The context tax

Cost per call rises with turn index, because every turn re-reads the whole conversation:

| Band | Calls | read/call | $/call |
|---|---:|---:|---:|
| turns 1–10 | 9,362 | 74,699 | $0.1504 |
| turns 11–25 | 6,396 | 121,555 | **$0.0951** |
| turns 26–50 | 3,709 | 165,842 | $0.1301 |
| turns 51–100 | 3,598 | 219,814 | $0.1566 |
| turns 101–200 | 3,458 | 296,213 | $0.1929 |
| turns 200+ | 1,882 | 303,836 | $0.2064 |

The curve is U-shaped: the first band pays cold-start cache writes, then it bottoms out,
then context re-reads take over and it more than doubles.

**Total context tax: $898.96 — 21.8% of the bill**, being the cost of every call after
the cheapest band, above that band's rate, for the same unit of work.

And it is concentrated in very few places:

- Sessions over **50** calls: 96 of 1,741 (5.5%) → **$2,275.26, 55.3% of spend**
- Sessions over **100** calls: 52 (3.0%) → $1,797.65, 43.7%
- Sessions over **200** calls: 20 (1.1%) → $1,053.12, 25.6%

**Twenty sessions are a quarter of the bill.**

### The standing preamble

Measured from the first cache write of each session (not estimated from bytes):

- **p25 32,532 | median 42,218 | p75 54,312 | p95 91,035 tokens**
- **$24.05 per 1,000 tokens of standing prompt** over this window — $0.69/day per 1k.
- The **first call of every session costs $625.57 total, 15.2% of the bill**, averaging
  **$0.3593** — which independently confirms the ~$0.30/call preamble floor already
  recorded in the usage-control memory.

The preamble is the system prompt + `CLAUDE.md` + the memory index + tool definitions +
the skills listing. It is written once per session at the 1h rate (2× input) and then
read back on every subsequent call. At $24.05/1k tokens/35 days, a 6,000-token memory
index is roughly **$144 per 35 days, ~$4/day, standing**.

> `MEMORY.md` currently trips its own size warning (25.3KB against a 24.4KB limit, only
> partially loaded). That is not just hygiene — it is a line item.

**Before cutting anything here, measure it.** `bin/loops/ledger-tokens.ps1` already has
the free `count_tokens` path and already refuses to substitute a chars/4 estimate. Use
it. Do not divide bytes by four and call the result measured.

---

## The lever that looked biggest and is already correct

99.8% of cache writes use the 1-hour TTL, at the 2.0× premium instead of 5m's 1.25×.
That premium is **$549.51 — 13.3% of the bill**, and it looks like free money.

It is not. Median gap between consecutive calls in a session is **16.5 seconds**, and
97.3% of calls arrive within 5 minutes — but simulating a 5-minute TTL per session
(expiring on any gap over 300s, re-writing what would have been read):

```
measured, 1h TTL   $4,117.57
simulated, 5m TTL  $4,245.69
verdict            COSTS $128.12 more on 5m
                   2,448 calls (8.6%) go cold, re-writing 135,421,549 tokens at 12.5x a read
```

The rare long gaps carry enormous read volume, and a cold miss costs 12.5× a read. **The
1-hour TTL is the right setting. Do not touch it.** Recorded here so the $549.51 does not
get "recovered" by someone reading the premium line without the simulation.

---

## Staged changes

Per CLAUDE.md §8 and §9 — **the council stages, Kenneth ratifies.** None of this is applied.

### 1. Twenty live pins are a generation behind or unpinned — free win, no quality trade

`claude-sonnet-4-6` is still live: **6,565 calls, $538.93, 13.1% of the bill, running
today** (74 calls on 2026-09-01), entirely on the `sdk-cli` lane. Sonnet 4.6 costs
**$3/$15 per MTok; Sonnet 5 costs $2/$10** — the newer model is also the cheaper one, so
this is overpay with no capability argument on the other side.

Repricing the identical measured tokens at `claude-sonnet-5`: **$538.93 → $359.29,
saving $179.64 (33% of that lane, ~$5.13/day).**

Why it survived the Routing Council's 2026-08-30 apply: `routing/apply.ps1` writes
`bin/loops/configs/*.loop.json` and nothing else. It migrated the loops (the
`.pre-sonnet5.bak` files prove it) and could not see a model chosen in a PowerShell
parameter default.

| Site | Current | Problem |
|---|---|---|
| `bin/clipping-watcher.ps1:34` | `"claude-sonnet-4-6"` | Explicit pin, a generation behind. The wiki-ingest phase-2 writer, running continuously. |
| `bin/loops/reflect.ps1:64` | `"sonnet"` | **Bare alias.** §8 forbids these — "an alias that shifts under a Class A workload is a silent re-route." It currently resolves to 4.6. |
| `bin/loops/reflect-gt.ps1:25` | `"sonnet"` | Bare alias, same. |
| `bin/loops/gates/eval-gate.ps1:30` | `"sonnet"` | Bare alias, same. Judge model for the eval gate. |

**How firm each half of this is.** The $538.93 is measured: it is what calls tagged
`claude-sonnet-4-6` cost, and the repricing is arithmetic on those same tokens. The
*attribution* to these four sites is inference — the transcripts record the model, not
the calling script, so the sites were found by auditing every model choice on the
dispatch surface rather than by tracing a call. Both suspects are live scheduled tasks
(`JARVIS-ClippingWatcher`, `JARVIS-Reflect-All`), and no other sonnet-4-6 pin exists in
the repo, so the set is complete even if the split between them is not known.

Proposed: pin all four to `claude-sonnet-5`. The three aliases are a §8 violation
independent of the money — an unpinned alias on a Class A lane is the defect, and the
$179.64 is just what it happened to cost this month.

**Also proposed:** extend `routing/apply.ps1`'s surface, or add a check to
`bin/modellab/pin-check.ps1`, so a bare alias or an off-table model id anywhere in
`bin/**/*.ps1` gets caught the way a dead pin does. A model pin is a perishable fact;
a model pin the apply pass cannot see is worse — it never even goes stale, it just sits.

### 2. Cap session length — the largest recoverable number in the corpus

If every call past turn 50 had run at the blended rate of a session that never exceeds
50 turns ($0.1284/call), **and** paying honestly for the 230 extra cold starts that
splitting would require at $0.3593 each:

```
gross saving   $471.65
extra cold starts (230)  -$82.65
NET            $389.00   (9.4% of the bill, $11.11/day)
```

This is an estimate, not a measurement — it assumes the same work fits in shorter
sessions. Some of it will not. But it is the only lever in this data worth more than
everything the routing table can reach, and it costs nothing but habit:

- `/compact`, or start a fresh session, at natural task boundaries — not when the
  context bar turns red.
- Split a marathon build into per-surface sessions rather than one 200-turn thread.
- **Use the Agent tool for fan-out reads.** `isSidechain` is `false` on all 28,645 calls
  — subagents are not being used at all in this corpus. Delegating a broad search returns
  a conclusion instead of dumping every file into the main thread, where those tokens are
  then re-read on every subsequent turn for the life of the session. This is the single
  highest-leverage habit available, and the harness already supports it.

### 3. Trim the standing preamble — measure first

$24.05 per 1,000 tokens per 35 days. `MEMORY.md` is over its own limit. `CLAUDE.md` is
17.6KB. Both ride in every one of 28,645 calls.

Run `bin/loops/ledger-tokens.ps1` against them to get real counts before cutting, then
decide what earns its place. Do not estimate.

### 4. Not recommended

- **Do not switch to the 5m cache TTL** — measured $128.12 worse.
- **Do not tune effort down for cost** — 3.4% ceiling, real quality cost.
- **Downgrading the interactive lane is available but is a real trade.** Repricing the
  `cli` lane's measured tokens: Sonnet 5 → $1,038.67 (ceiling saving $1,558.01, 60%);
  Haiku 4.5 → $519.34 (ceiling saving $2,077.35, 80%). **These are ceilings, not
  forecasts** — the same tokens are assumed, and a weaker model on Kenneth's hardest
  interactive work will need more turns, which is the exact mechanism that makes cost per
  *completed task* diverge from cost per token. Judge it per completed task or not at all.
  Kenneth's call, not the council's.

---

## Kill condition

**Kill condition:** if a full re-run of `analyze.py` after the staged changes land shows
the sonnet-4-6 lane still non-zero, or shows sessions >50 calls still carrying more than
50% of spend, the changes did not take and the diagnosis needs re-opening rather than
re-applying.
**Kill check:** 2026-10-01.
