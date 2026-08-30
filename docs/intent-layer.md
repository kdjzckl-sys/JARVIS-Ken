# The intent layer — how Apollo/Clay/Bombora get intent data, and how Auctus makes its own

**Status: LIVE 2026-08-22.** Code in `bin/intent/`. Store in `areas/auctus/intent/`.
Learning ledger in `areas/learning/intent/performance.jsonl`.
Companion to `bin/loops/LEARNING-SPEC.md` (Layer 0/1/2 architecture) and
`docs/enrichment-lane.md` (the same Class-C, no-model, file-as-boundary pattern).

---

## 0. The finding that started this

`deals.json` has carried a `qual.intent` field since the pipeline was built. It was
populated from `STAGE_INTENT[stage]` in `jarvis-ui/apps/web/lib/deals.ts` — a lookup
that converts *pipeline progress* into a number and calls it intent. Every one of the
860 leads read `intent: 0`.

Meanwhile BMW had been writing real buying triggers into the free-text `notes` field
for months — 789 of 860 leads carry a `Signal:` segment — and nothing had ever read
one. **The intent layer was not missing. It was unwired**, which is the same failure
class as `memory/project_ground_truth_seam_never_fired.md`: a seam that was made
*possible* rather than *automatic*.

So this build is mostly plumbing, and its first collector spends zero tokens and makes
zero network calls.

---

## 1. What the vendors actually sell

Strip the marketing and there are exactly four ways to know a company is in-market.
Every product below is a different mix of the same four.

| # | Mechanism | Who does it | Can Kenneth replicate it? |
|---|---|---|---|
| 1 | **Content-consumption co-op.** A JS tag on thousands of B2B publisher sites records who reads what, resolves the reader to a company by IP/cookie/hashed email, and flags an account whose research on a topic *spikes above its own baseline*. | **Bombora** — ~5,000-site co-op, 12,000+ topic clusters, "Company Surge". Apollo and ZoomInfo license it. | **No.** This needs a publisher network. It cannot be built solo, at any effort level. |
| 2 | **Public event feeds.** Funding, hiring, leadership changes, tech installs, SEC filings, earnings transcripts, news, review-site activity. | **Clay** (waterfall across many providers), Autobound, WhiteWhale, LeadSift. | **Yes, almost entirely free.** This is what `bin/intent/` builds. |
| 3 | **First-party de-anonymisation.** A pixel on *your own* site resolves anonymous visitors to companies (and, in the US, sometimes to people). | RB2B, Warmly, Apollo Visitor Insights, 6sense. | **Yes, for your own property** — and it is the strongest signal there is. Not yet wired; see §5. |
| 4 | **Your own engagement exhaust.** Who opened, clicked, replied, viewed the profile, watched the video. | Every sequencer. Usually thrown away. | **Yes, and Auctus already generates it** via cruise/apex/extro. Highest-value unclaimed signal in the stack. |

Two consequences worth being blunt about:

- **Apollo's intent is Bombora's intent.** Apollo resells it, account-level only, capped
  by plan tier (1 topic on free, 6–12 on paid). Paying Apollo for intent is paying for
  mechanism #1, which is the one thing you genuinely cannot build.
- **Clay is not a data source.** It is an orchestration layer over mechanism #2 plus a
  waterfall of paid enrichment vendors. Its intent product is public-event monitoring —
  the part that *is* replicable. What you'd actually be buying is the plumbing, and the
  plumbing is `bin/intent/`.

**Where that leaves Auctus:** mechanisms 2, 3 and 4 are all reachable for $0. Mechanism 1
is not reachable at all. Budget accordingly — the honest reason to ever pay Apollo or
Bombora is #1, not #2.

---

## 2. Signal tiers — the thing most home-made scores get wrong

A signal's worth is set by **whose property it happened on**, not by how exciting it sounds.

- **Tier 1 — first-party.** It happened on something Kenneth owns: a reply, a site visit,
  an email click. This is evidence, not inference. Weighted highest, decays fastest
  (a click is about *this week*).
- **Tier 2 — second-party.** A named counterparty's own property: the company's careers
  page, its press release. Directly attributable, no aggregation.
- **Tier 3 — third-party.** Inferred from public or aggregated sources: news, filings,
  ordinances. Cheapest, most plentiful, weakest — and the tier every free stack lives in.

`bin/intent/signals.json` carries `tier` on every signal type. Today the layer is almost
entirely tier 3, which is exactly why §5 (turn on the tier-1 sources) is the highest-value
remaining work — not adding a fourth tier-3 collector.

---

## 3. The engine

```
intent(lead) = clamp( surge × Σ_types min( cap_t , Σ_signals w_t · magnitude · 0.5^(age/halflife_t) · idf_t ) , 0 , 50 )
```

Four ideas, in the order they matter:

**Decay.** A signal is an observation with a date. A March hiring req is not the same fact
in August. Every contribution halves every `half_life_days`.

**Inverse prevalence (`idf`).** 36% of this pipeline carries the same FARE Act regulatory
trigger. A signal everybody shares is *market timing*, not lead discrimination — it cannot
tell you who to call. Effective weight scales by `log(N/(1+n))/log(N)`, floored at 0.25.
This is the single correction that separates a working home-made intent score from
"fit plus a constant". Measured effect: `regulatory` runs at 0.25×, `hiring_ops` at 0.45×.

**Surge.** Bombora's real product is not the signal, it is the **baseline**. A lead that
always makes noise is not in-market; a lead that just *started* is. Recent activity is
compared against that lead's own trailing rate, multiplier clamped to 1.0–1.5.

> Only signals carrying their **own event date** move surge. A signal stamped with the
> date BMW wrote it down is telling you about the note, not the company — without that
> guard a routine re-ingest spikes the whole pipeline's intent at once. The store records
> this as `dated: true|false`; today 763 of 834 mined signals are `dated: false`.

**Caps**, per type and overall, so ten news mentions can never outrank one reply.

### Why a sidecar and not `deals.json`

`deals.ts` treats a non-zero stored `qual.intent` as *"Kenneth qualified this deal
himself"* and stops refreshing fit / BANT / notes for it. A scorer writing into the store
would silently freeze BMW's enrichment on all 608 leads it touched. So the score lives in
`areas/auctus/intent/scores.json` and is overlaid on the **display read path only** —
`readDealsWithActivity()` in the UI, `overlay_intent()` in `bin/lambo-board.py` — exactly
like `touchpoints` and `segment`. It is never persisted. **A human-set intent always wins.**

---

## 4. The collectors

| Collector | Source | Cost | Coverage measured on this pipeline |
|---|---|---|---|
| `collect_replies.py` | `areas/auctus/lambo/log.csv` stage-changes to `replied` | $0, offline, no model | **The only tier-1 collector.** 2 signals on 2 leads (Stanton 2026-06-12, Coldwell Banker Hoboken 2026-06-20) — every reply the business has ever received. |
| `collect_notes.py` | BMW's existing `notes` prose | $0, offline, no model | **834 signals on 608 leads.** The whole first activation. |
| `collect_news.py` | Google News RSS per company | $0, no key | 38 signals on 11 of 169 contacted leads (~7%) |
| `collect_jobs.py` | each company's own `/careers` page | $0, robots-respecting | **Low yield for this ICP** — 1 of 12 hosts served a page, 0 ops reqs |

**On `collect_replies.py`, and why it is first:** `inbound_reply` is weighted 20 —
the highest in the taxonomy, and the only signal `signals.json` describes as *"not an
inference"* — and it had **never fired** until 2026-08-30. `docs/learning-layers-audit.md`
called wiring it the highest-value single change in the stack. It reads the append-only
activity ledger, never `deals.json.stage`: that column is mutable current-state, and both
known replies have since been moved out of `replied`, so the deal store would report zero.

It deliberately does **not** collect stage advancement to `meeting`/`proposal`/`won` —
that is the label `reweight.py` scores against, and feeding it back as a feature is label
leakage that would manufacture a spectacular, meaningless lift. It also does not collect
`/dial` connects: a connect is *reach*, a reply is *intent*. Whether `connected` and
`callback` deserve their own tier-1 type is deferred past **2026-09-12** — a mid-flight
taxonomy change invalidates the `regulatory` arm split that produces the layer's first
measured number.

Two rows will never clear the 40/arm gate. The point is the seam, not the statistics:
before this, the scorer reserved 45% of its declared weight for evidence with no
ingestion path at all. That is now 31%, and every future reply flows automatically.

**On `collect_jobs.py`, honestly:** every "build your own intent data" guide points at
Greenhouse/Lever/Ashby public boards. Those are the wrong tool here — boutique NJ/NY
brokerages with 5–100 staff don't run an ATS, they put "Join Our Team" on their own site.
So this collector goes to the domain on file. It is kept because it costs nothing to run
nightly, but it is **third** in value, not first. Also note only 253 of 860 leads have any
email at all, so its ceiling is 29% of the pipeline regardless.

### The precision guards, and why there are five

Free feeds match loosely, and a wrong signal is worse than no signal — it puts the wrong
company at the top of the call list. `collect_news.py` therefore requires:

1. the query is the **quoted** company name;
2. the returned headline must **still contain** that name;
3. the item is inside `--max-age-days` (default 730);
4. the headline is **not about a listed security** (`NYSE:`, price target, dividend, REIT…);
5. one lead returning **>20 matched headlines is rejected as a name collision**, not
   celebrated as a busy month.

Guards 4 and 5 exist because of a real miss caught in build: the lead **EXR** (a Brooklyn
brokerage) collected 81 signals and scored **49/50 — top of the entire pipeline** — off
headlines about *EXR, the NYSE ticker for Extra Space Storage*. Names too short or
single-token to disambiguate (`EXR`, `SPiRALNY`, `REAL New York`, `Level Group`) are now
skipped and reported rather than guessed at. **An intent layer that confidently ranks the
wrong company first is worse than no intent layer.**

---

## 5. What is NOT wired yet — and it's the valuable half

Everything above is tier 3. The four tier-1 signal types are defined in the taxonomy,
weighted highest, and **receiving nothing**:

| Signal | Weight | What it needs | Where it would come from |
|---|---|---|---|
| `inbound_reply` | 20 | lambo emitting a signal row on reply intake | lambo is already the reply front door |
| `site_visit` | 18 | a first-party pixel on the Auctus site / portal | `auctus-portal` (Neon) can log this with no third party |
| `email_engagement` | 11 | open/click events out of the cruise sequencer | needs the sending path live |
| `content_engagement` | 6 | profile views / post engagement | apex + extro already see these by hand |

**`inbound_reply` is the cheapest and the most valuable.** It is one write in a path that
already exists, and it is the only signal in the taxonomy that is not an inference. It is
also what makes the learning loop (§6) mean something: the outcome proxy today is
"did the stage advance", and a reply *is* the stage advancing.

Do this before adding a fourth tier-3 collector.

---

## 6. The learning loop — `reweight.py`

The weights in `signals.json` are **Kenneth's priors**, not answers. "Does an open ops req
actually predict a reply?" is an empirical question, and the pipeline's own history can
answer it.

```
resolve   every performance.jsonl row holds the intent score at decision time and the
          lead's stage then. Walk forward: did it advance? Rows younger than the 21-day
          maturity window stay pending.
propose   per signal type, lift = P(advance | present) / P(advance | absent)
          new weight = old × clamp(lift, 0.5, 2.0) -> signals.proposed.json
```

**It never applies itself.** Same contract as `routing/apply.ps1`: the loop stages,
Kenneth ratifies. `--apply` refuses while `ratified_by_kenneth: false`.

**The sample gate is the whole safety story.** Below 40 resolved rows and 5 advances *per
arm*, a type reports `INSUFFICIENT` and its weight is not touched. A lift computed on four
leads is noise wearing a decimal point, and acting on it bakes one lucky week into the
engine permanently. As of today **every type reports INSUFFICIENT** — 608 rows tracked,
0 resolved, all inside the maturity window. That is the correct output on day one, and it
is the same discipline `LEARNING-SPEC.md` §0 demands: *a curator with no outcomes writes
confident fiction.*

Read the outcome with its label on: `outcome_source: stage-advance` is a **proxy**. It is
better than a rubric and weaker than a booked call.

---

## 7. Running it

```bash
# activation / nightly, in order
python bin/intent/collect_notes.py --apply            # offline, instant
python bin/intent/collect_news.py  --all --apply      # ~15 min at 1 req/s, 7-day cache
python bin/intent/collect_jobs.py  --all --apply      # robots-respecting, 14-day cache
python bin/intent/score.py                            # sidecar + Layer-0 rows

# inspection
python bin/intent/score.py --top 40
python bin/intent/score.py --explain <lead-id>        # the full evidence trail
python bin/intent/reweight.py                         # lift table, writes nothing

# when outcomes have accumulated
python bin/intent/reweight.py --resolve --propose     # stage a new weight table
python bin/intent/reweight.py --apply                 # needs ratified_by_kenneth:true
```

`collect_notes.py --rebuild` drops and regenerates its own rows (it is deterministic over
`deals.json`); signals from other sources are untouched.

### Token model

**The entire layer is Class C — deterministic, zero tokens, no model, no keys**
(`CLAUDE.md` §8: the cheapest route in the catalog is the one that needs no LLM, and it is
checked first). Classification is regex against a fixed taxonomy, not an LLM call. That is
deliberate and worth defending: an LLM classifier over 860 leads × N signals, re-run
nightly, would be the single largest recurring spend in the fleet and would buy accuracy
the guards in §4 matter far more than.

### Class

**Class A.** The store holds named companies, named decision-makers, and Auctus's own
pipeline position on each. It never leaves Anthropic, and it never routes to the revolver.

---

## 8. Ratification checklist

Before `ratified_by_kenneth: true` goes into `signals.json`:

- [ ] Spot-check `--explain` on the top 10. Every component should be a fact about *that*
      company. This is where a name collision shows up.
- [ ] Confirm the weight ordering matches how Kenneth actually triages a call list.
- [ ] Wire `inbound_reply` (§5) — the layer is guessing until one tier-1 source is live.
- [ ] Let `reweight.py` clear the sample gate on at least one type before touching weights.
- [ ] Ultron audit before any collector runs on a schedule: it makes outbound HTTP requests
      to third-party hosts from a Class A context, which is a new egress surface.
