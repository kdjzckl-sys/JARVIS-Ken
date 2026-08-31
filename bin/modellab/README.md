# modellab — the model capability layer

**What it is:** the evidence layer that decides which model runs which fleet
seat, and keeps deciding as the catalog moves under it.

**What it is not:** a routing authority. It measures and it stages. It never
commits a route change, and it never touches the Anthropic lane.

---

## 0. Why it exists

On 2026-08-30 the fleet's model wiring was in this state, measured not guessed:

| | |
|---|---|
| `meta/llama-3.3-70b-instruct` | **410 Gone**, EOL 2026-08-26 — **8 of 16 seats**, including `ultron` (the pre-deploy gate) and `bmw` (the lead pipeline) |
| `gpt-oss-120b` on Cerebras | **402 payment_required** — the free tier narrowed and reached this account |
| `gemini-2.5-flash` on 3 seats | alive, but **three generations** behind what the same key serves |
| `jarvis-voice/config.yaml` mirror | claimed `mercedes` was on Gemini and `bugatti` on Cerebras. Both were on the dead NVIDIA id |

Every one of those is the same failure: **a model assignment is a perishable
fact, and nothing in the stack had an expiry date on it.** The seats did not
fail loudly. `bmw` returned nothing; `ultron` gated nothing; the operator found
out by noticing an agent had gone quiet.

modellab is the instrument that finds this in forty seconds instead.

---

## 1. The three questions, in order

Each has its own script, and the order is not negotiable — a capability score
for an id that 404s is worse than no score, because it looks like knowledge.

```
probe.mjs   Is it alive?          → runtime/modellab/liveness.json
bench.mjs   Is it any good?       → runtime/modellab/bench/<stamp>/results.json
  judge.ps1   ...at the subjective half   → scores.json  (one Opus call, anonymized)
rank.mjs    Then who gets which seat?  → proposal.json
apply.ps1   Kenneth ratifies, this writes  → the Hermes profiles + assignments.jsonl
```

### probe — liveness

Two passes per provider, because they answer different questions:

- **LIST** `GET /models` — which ids the provider still *serves*.
- **CALL** one tiny completion, hard-timed — which of those ids will actually
  answer *this key* on *this box*.

They disagree constantly. NVIDIA lists 83 ids; on 2026-08-30 this account was
entitled to 5 of the 12 worth trying — 3 returned `Function not found for
account`, 4 hung. **A listing is not an entitlement.** A key check is not a
liveness check either: NVIDIA's `/models` returned 200 throughout the EOL.

The hard timeout is the point. A hang is recorded as `kind: hang`, in 45s,
instead of costing a 720s dispatch window and reading as a busy agent.

### bench — capability

Thirteen tasks across nine families, every prompt public and synthetic, so a
bench run leaks nothing a dispatch does not already leak.

Nine tasks are graded **deterministically** — no judge, no Claude tokens, no
opinion. Where a requirement can be checked (*"under 50 characters"*, *"exactly
4 objects"*, *"did not invent a number"*), it is checked. Four go to an
**anonymized** Opus judge that sees labels, never model names.

An errored call is **not** a wrong answer. A 429 says nothing about quality;
folding it into the correctness denominator would rank a rate-limited model as
though it had answered badly. Errors hit `reliability`, which is scored
separately.

### rank — assignment

Score order is the argument: `correctness 0.70 · reliability 0.20 · latency
0.10`. Latency is a tiebreak, never a driver — except in `classify`, where it is
a requirement, because that family sits in front of every spoken command.

Two **hard gates** run before any of that arithmetic, because some failures are
not tradeable against speed:

- **FABRICATION** — a model that invented a figure on `research.nofab` is barred
  from `research` and `extract` outright. Those seats write durable claims into
  the wiki and into `deals.json`.
- **HANG** — a model that hung on any call is barred from every seat.

### apply — the change, and the join

Dry run by default. `-Commit` refuses unless the proposal carries
`ratified_by_kenneth: true`. Backs up every profile first.

It also appends to `runtime/modellab/assignments.jsonl`, and **that append is
the whole learning half of this layer.** `runtime/agent-usage.log` records
agent, status and duration — but not the model. Without a timestamped
assignment record there is no way to ask *"did dispatch reliability improve
after the repin"*, which means the layer would measure models forever and never
learn from production.

`docs/learning-layers-audit.md` is the standing warning: two learning layers,
correctly built, neither able to learn, because in each case the join never
existed. That document is why this file exists.

---

## 2. What it does not touch

**The Anthropic lane.** Class A workloads — all 13 production loops, the council
seats, `goal-runner` — are governed by `routing/policy.json` and the Routing
Council, reached through the Claude CLI rather than a raw key. modellab measures
the **third-party fleet lane** and reports findings *into* the council. It never
proposes an Anthropic route.

That separation is deliberate and load-bearing. A bench score from a free lane
must never read as an argument for moving Class A work onto it. Class A is not a
cost decision.

**The revolver.** `bin/revolver/` is the Class B free-tier pool, with its own
chambers, its own ratification, and its own egress guard. modellab and the
revolver probe some of the same hosts and are still different things: the
revolver is a *lane the fleet may fire through*, modellab is a *measurement of
the models the fleet is already pinned to*. Keep the catalogs separate.

**The revolver's key allowlist.** `bin/modellab/lib/keys.mjs` has its own narrow
list rather than widening `bin/revolver/lib/keys.mjs`'s `ALLOWED_ENV`. That
allowlist is an Ultron P1-3 control; widening it to buy modellab a convenience
would widen the revolver's blast radius.

---

## 3. Standing findings

Re-verify on any run that contradicts one of these, and edit the line rather
than adding a second one.

- **A hang outranks a wrong answer as a failure.** A wrong answer is caught by
  the next stage. A hang consumes the dispatch window and looks like work.
- **Aliases move under you.** `gemini-flash-latest` hung on 2026-08-30 while
  three pinned `gemini-3.x` ids answered in under 1.2s. `CLAUDE.md` §8 already
  says pin full ids, never bare aliases; this is the measurement behind it.
- **Bigger is not better per family, and often not per second.** The intent
  classifier bench (2026-07-31) had an 8B beat a 70B on *both* accuracy and
  latency. Check `classify` before reaching for a frontier model.
- **Published leaderboards disagree with each other.** Three writing
  leaderboards read on 2026-08-30 named three different winners. They seed the
  search space in `catalog.json → published_claims`, with a source and a date.
  They never enter a score.
- **A grader bug is more dangerous than a bad model.** The first `research.nofab`
  grader lacked "do not have" in its decline list, so six honest refusals scored
  as failures — while the one model that invented a CEO for a company that does
  not exist passed, because the fabrication regex only matched "CEO is Firstname
  Lastname". The test inverted the gate it feeds. Outputs are stored; when a
  grader is wrong, fix it and `regrade.mjs` — re-running instead throws away the
  observation that caught the fabricator.
- **Write the test against a field the text genuinely lacks.** `extract.restraint`
  originally said "The new model ships in spring" and demanded `product: null`.
  13 of 14 models extracted `"new model"` — a defensible reading scored as
  fabrication. A trap that punishes competence measures nothing.
- **Ranking on score alone concentrates the whole fleet on one provider.** Left
  uncapped, all 16 seats went to Mistral — recreating fleet-wide the exact single
  point of failure that had just broken the intent classifier. `--max-share 0.5`
  splits 8/8 with Mistral and costs **0.022 of total quality across 8 seats**.
  Diversity is worth buying when it is nearly free; check the printed cost rather
  than assuming.
- **`change` is not the same question as `better`.** The first ranker marked a
  seat changed whenever the leader's id differed from the pin — a bare identity
  test. On 2026-08-30 that proposed `aston` off a live, working Mistral pin onto
  Gemini for a gain of **0.000**, and `nissan` for **0.002**, on `write`: the
  most client-visible family in the fleet. A repin costs a profile edit, a
  provider whose key that profile may not hold, and every hour of production
  evidence the incumbent had banked under the assignments join. `--min-gain`
  (default **0.02**) holds a live incumbent that scores within noise of the
  leader, and the hold is excluded from the provider cap so diversity is not
  bought by churning a seat that works. It never holds a dead, barred or
  unmeasured incumbent — there is nothing to hold onto.

- **Key reachability is a separate gate from model choice.** Hermes resolves a
  key from the profile's own `.env`, falling back to the hermes root `.env`.
  `MISTRAL_API_KEY` sits in the root, so every profile can reach Mistral; Google
  keys are per-profile and only 5 profiles hold one. A repin to a provider a seat
  cannot authenticate against turns a dead model into a dead key — same silence,
  new cause. `apply.ps1` refuses those seats and names the file that needs the line.
- **Latency is not stable enough to trust from one draw.** Across three probes on
  the same day: `minimax-m3` went 26,749ms → 524ms, `gemini-3.1-flash-lite` 669ms
  → 3,455ms, `kimi-k3` 743ms → 9,172ms. Free-tier latency swings by an order of
  magnitude with load. Use `bench.mjs --repeat 2` before letting a latency
  tiebreak decide anything, and never read a single probe's ms as a property of
  the model.
- **Reasoning models break Hermes tool loops.** A model returning
  `reasoning_content` with empty `content`, or a Gemini candidate finishing with
  zero text parts, is recorded as `reasoning_only` / `empty` — a real fleet
  failure mode, not a blank answer.

---

## 4. Cadence

Liveness rots faster than capability. Run them on different clocks.

| | when | cost |
|---|---|---|
| `probe.mjs --pins-only` | weekly, and after any agent goes quiet | free, ~40s |
| `probe.mjs` (full) | monthly, or when a provider announces an EOL | free, ~6min |
| `bench.mjs` + `judge.ps1` | quarterly, or when the probe kills a pin | free + **one** Opus call |
| `rank.mjs --stage` → `apply.ps1` | only after a bench, only with Kenneth's ratification | free |

The weekly pin probe is the one that matters. It is free, it takes under a
minute, and it is the difference between finding an EOL on the day it lands and
finding it four days later because an agent seemed quiet.
