# Decision: The voice lanes stop using third-party LLMs, and the 08-23 guard does not generalize to them

Date: 2026-09-01
**Status:** active
Extends (does not supersede): `decisions/2026-08-23-class-a-third-party-egress.md`

Convened as `/board` on the question *"where does the `/decide` + `/coach` voice composer route, given it is Class A and is currently down?"* The board answered a different and larger question, which is recorded here.

---

## What could not be resolved

**1. Whether the 2026-08-23 kill condition fired. It is not knowable from this box.**

That decision's condition is *"any confirmed Class A payload reaching a third-party provider after 2026-08-23."* The composer was pointed at cerebras on 08-23; cerebras returns HTTP 402 account-wide today, so calls fail and nothing lands. But:

- `jarvis-voice/config.yaml` is gitignored (`jarvis-voice/.gitignore:5`). The 08-23 flip date is attested only by a comment **inside the file it describes**. Self-attested, unfalsifiable.
- Voice log retention is ~4 days across four 2MB rotations, not the 14 the Bear seat believed. Anything before 2026-08-28 is gone.
- A session that errors on turn one writes no artifact (`briefs.py:210-213`, `orchestrator.py:490-503`), so "no converse artifacts" cannot distinguish *never attempted* from *attempted and failed*.

The honest finding is **unknowable, leaning not-fired** — and the reason it did not fire is worse than if it had. A vendor's billing state, not a control, is what has been enforcing Class A on this lane. The 09-23 kill check on the 08-23 decision must be scored knowing this, and **cannot be scored GREEN**.

**2. The egress guard is architecturally incompatible with the lanes that carry Kenneth's own speech. This is the open problem and it has no answer yet.**

Measured by the Fresh Eyes seat against the live shim: **8 of 8 real recall payloads BLOCK.**

- `bin/revolver/lib/guard.mjs:30-37` — `IDENTITY_TERMS_DEFAULT` contains `kenneth`, `jarvis`, `auctus`, `astra`, `alt ego`, `propsignal`, `seton hall`. `guard.mjs:95` makes `identity.term` **non-allowlistable** by construction.
- `secret.entropy` (`{32,}`) matches ordinary long slugs. `2026-08-23-class-a-third-party-egress` is 37 chars — **the citation path trips the guard before any note text does.**

Every payload on these lanes is, by definition, Kenneth talking about his own businesses. The guard blocks all of it. Fail-closed on the classifier would route every utterance to `_degraded_capture` (`orchestrator.py:377`) — the assistant stops understanding anything.

So *"guard the lane instead"* — the entire strategy of the 08-23 decision — **does not generalize from the agent-dispatch lane to the voice lanes.** It works where payloads are documents and fails where payloads are speech. Nothing in this decision solves that. It is the most important open question in the stack and it needs its own board.

**3. Whether a deterministic recall composer is good enough.** Unmeasured. It is the bet below.

---

## The call

**Stage all of the following. None is applied. Kenneth ratifies.**

1. **`converse.enabled: false` + a tombstone comment**, in the shape `intent_fallbacks` (`config.yaml:283-286`) already uses. NOT a `scan()` call in `briefs.py` — that would block 100% of turns and be the first thing deleted by whoever repairs the provider. The tombstone is what survives a reader who never sees this deliberation.
2. **Replace `_compose_grounded_answer`'s LLM call with an upgraded deterministic composer** (`orchestrator.py:980-991`, ~15 lines deleted). Top snippets, markdown stripped, joined into a spoken line, source named. Zero egress, zero latency, zero keys, and it **structurally cannot fabricate**. Do NOT add `egress_guard.scan()` here — it blocks 8/8 and is a disguised deletion wearing a security label.
3. **Reconcile `vault_path`.** `config.yaml:7` points at the repo ROOT while `obsidian_client.py:3-5` documents the inner vault. The config wins, so `compass.md`, `memory.md`, `decisions/`, `areas/` and `CLAUDE.md` are all in recall scope. Independent of any routing call.
4. **Delete `GROQ_API_KEY` from `jarvis-voice/.env` and rotate it.** Still live (HTTP 200, 2026-09-01), scrubbed from git history but never rotated, and nothing reads it. Rotate *or* delete — there is no reason to defer, and no reason to treat it as the emergency: it grants inference, not retrieval.
5. **Tune the wake threshold.** 18 `orchestrator <-` lines in 13 days of retained logs, mostly false-wake ambient speech and television, several written into `inbox.md` as though Kenneth had asked for something. This is a data-quality leak *into* the vault that also *generates* the third-party egress under deliberation. It is the only change that improves security and product at once.
6. **Do not repair the composer's provider.** Not now, not on any provider.

**Explicitly deferred to its own board:** `_classify_with_failover` (`orchestrator.py:787`) ships every post-wake utterance to mistral → Gemini → NVIDIA (`config.yaml:265-284`), unguarded, and is **upstream of recall** — recall fires on a subset of turns, the classifier fires on all of them. It is the largest unguarded Class A lane in the system. It is deferred, not dismissed, because the existing guard cannot be reused there (see Unresolved #2) and no remedy is yet known.

---

## Vote

| Seat | Agent | Position as filed | Confidence | After measurement |
|---|---|---|---|---|
| Operator | `chairman` | PROCEED WITH CONDITIONS — (c) Claude | HIGH on slice / MEDIUM on option | **DEFER** — its own falsifier fired |
| Capital | `kenny` | PROCEED WITH CONDITIONS — (c) `claude-sonnet-5` | HIGH on conclusion / MEDIUM on estimate | **Premise failed** — no API key exists |
| Bear | `berkshire` | PROCEED WITH CONDITIONS — (a) leave dead | HIGH | Holds |
| Adversary | `ultron` | DO NOT PROCEED on (b); CONDITIONS on (a) | HIGH on exposure / MEDIUM on (a) | Holds; own falsifier did not fire |
| Domain (Auctus) | `rolls` | PROCEED WITH CONDITIONS — (c), fallback (a) | HIGH ops / MEDIUM commercial | **Falls to (a)** by its own condition |
| Fresh Eyes | `ford` | Rejects the board's remedy for recall | — | Rewrote the call |
| Chair | JARVIS | no vote | — | — |

**(b) Mistral: rejected 5–0.** The only unanimous line in the room.

**Three seats backed (c) and all three wrote falsifiers that fired.** Operator: *"if (c) is a real code change rather than a config line, I drop to DEFER"* — it is (no Anthropic entry in `_PROVIDER_DEFAULTS`; `briefs.py:231` passes `temperature=0.4`, which current Claude models reject). Capital priced it at ~$8/yr assuming an API key — **no `ANTHROPIC_API_KEY` exists on this box, no `ant` CLI, and the 08-23 decision records Kenneth rejecting an API key on cost.** Adversary set its falsifier at `claude -p` under ~4s; measured 18.1s and 15.8s.

**Chair's note on procedure.** The Step 0 restatement was folded into each seat's first line rather than run as a separate dispatch (agent runs on this box cost $12–62 each). Restatements were checked for divergence and none was material. The Step 3 debate round was **not** run: convergence was driven by measurements the Chair performed, not by seats persuading each other, and each (c)-backing seat had pre-committed to a falsifier that the evidence fired. Fresh Eyes was **not** skipped, and it is the reason this call differs from the one the board reached.

---

## Protected dissent

Verbatim and attributed, per `board/BOARD.md` §7.

**`kenny` (Capital) — the money is not what this decision is about, and the productization warning:**

> "on this workload **cost does not discriminate between any of the four options**, so the choice belongs entirely to the seats that own exposure and quality. (b)'s only argument is money, and the money is ~$8/yr. I am telling the board that the Capital seat abstains from defending (b)."

> "If the composer is ever reused as the Alt. Ego mentor voice at beta scale, the arithmetic inverts completely: 1,000 users × 1 session/wk × $0.030 = **$1,560/yr**; 10,000 users = **$15,600/yr** on Sonnet 5 ... **The verdict for Kenneth's personal voice surface must not be inherited by a productized one.** Different gate, different math, re-convene."

**`ultron` (Adversary) — arguing against its own position:**

> "MEDIUM on (a) for one honest reason: **I am arguing for a dead feature, and dead features have a way of staying dead.** If `/decide` sits dark for three months, the practical outcome is that Kenneth stops making decisions out loud, which was the point of the feature. That's a real cost I can't price, and it's the strongest argument against my own position. I'd rather be told I'm wrong about it than have it quietly rot."

**`berkshire` (Bear) — on why passing the kill check is the bad outcome:**

> "kill condition not fired. And that is the worst possible way to pass a kill check. It did not hold because the guard worked — the guard was never on this path. It held because the feature is unused and the vendor is broken. A 402 from a free tier is currently the only thing enforcing Class A on this lane. That is not a control. It is an outage wearing a control's clothes, and 402s reverse without notice."

> "**this stack verifies that a control is correct and never verifies that it is reached.** Every one of these passed its own test. Every one had zero or insufficient call sites."

**`chairman` (Operator) — outside its slice, and it was right:**

> "nine days of a dead lane with nothing surfacing it is the same failure class as the 22 loops and the 08-26 NVIDIA EOL found four days late. The fleet has no liveness check on its own lanes. That is worth more than this composer decision."

**`rolls` (Domain) — refusing the overstated version of its own case:**

> "**On contractual exposure — the common version of this argument is overstated, and I won't make it.** Auctus has **one** closed client at $3,000 and no MSA, NDA, or DPA anywhere in `areas/auctus/`. ... **There is no live breach available today.**"

**`ford` (Fresh Eyes) — the finding that rewrote the call:**

> "**Headline: conclusion 4's proposed fix does not do what it says.** I ran it. It blocks 8/8 real recall payloads. It is not a guard on recall — it is a silent permanent deletion of the recall composer, wearing a security label."

> "**This is a 30-minute config change being run as a tribunal** — which is the framing problem you asked about."

---

**Kill condition:** Kenneth reports reaching for /decide, /coach or recall and finding it unusable, OR retained voice logs show zero successful recall answers in the 30 days after the deterministic composer ships.
**Kill check:** 2026-10-01

---

## What was rejected, and why

- **(b) Mistral — removed, not deferred.** `bin/revolver/chambers.json` sets `block_if_trains_on_input: true` naming mistral as one of the two chambers that setting exists to block. It is the only option in the set with an unrecoverable failure mode: every other exposure is *delivered*, this one is *absorbed into weights*. **Caveat that must travel with this rejection:** `intent_provider: mistral` (`config.yaml:265`) is receiving every utterance **right now**. Holding mistral to a stricter standard for the dead feature than the live one is incoherent — the principle binds on the classifier or it binds nowhere. That is Unresolved #2's problem, not a reason to soften this rejection.
- **(c) Claude — rejected on credentials and latency, not on principle.** No API key exists; the key path was rejected on cost on 08-23; `claude -p` measures ~16s/turn. Note the measurement is spawn-dominated cold start, so do not bank the number as a measurement of Claude — `jarvis-friday` split into fast/deep lanes for exactly this reason. It does not rescue converse, which is dead for better reasons.
- **(d) Local — right destination, wrong path to test it on.** No model installed, no GPU. If local is ever tested, test it on the **classifier** — one 6-way JSON label in ~500ms is the smallest task in the repo and the thing a small local model is genuinely good at — not on a 12-turn coaching dialogue.
- **Adding `egress_guard.scan()` to `briefs.py` or to recall — rejected on measurement.** Blocks 100% of turns. See Unresolved #2.
- **Prompt caching on the composer — rejected.** ~9k-token sessions sit below the minimum cacheable prefix, and the OpenAI-compat layer does not support caching. Engineering hours to save cents.

## Provenance

Convened 2026-09-01 by Kenneth ("fold the composer question in"). Five seats dispatched in parallel and isolated; Fresh Eyes dispatched cold on the synthesized verdict with no transcript. Every seat ran on Claude per `BOARD.md` §3 — structural diversity only, which is weaker than cross-vendor diversity, and this verdict was close enough on (a) vs (c) that it is worth saying so.

The board was convened on the composer and found the composer was the one path leaking nothing.

## Ratification

**Ratified by Kenneth 2026-09-01** ("ratify it"). Applied the same session:

| # | Change | File |
|---|---|---|
| 1 | `converse.enabled: false` + tombstone; composer provider/model/key nulled with the groq→cerebras history kept inline | `jarvis-voice/config.yaml` |
| 2 | Recall composer is deterministic — provider call deleted, `_compose_from_snippets` added (markdown stripped, cross-note dupes collapsed, source named, 420-char budget) | `jarvis_voice/orchestrator.py` |
| 3 | `vault_path` → inner vault, matching `obsidian_client.py`'s docstring | `jarvis-voice/config.yaml` |
| 4 | `GROQ_API_KEY` line deleted + tombstoned. **Rotation at console.groq.com is still outstanding and is Kenneth's** — deleting the line does not invalidate the credential | `jarvis-voice/.env` |
| 5 | Wake threshold 0.50 → 0.60 | `jarvis-voice/config.yaml` |

**Found while applying, and fixed:** `_require_provider()` ran **unconditionally**, so disabling converse and nulling its provider would have raised `ProviderNotConfigured` at config load and taken down the entire voice daemon — not just converse. Its own error text has always said *"set it explicitly, or disable converse.composer"*; that second branch was never implemented. Now gated on `enabled` (`config.py`). This is the same defect class the decision above catalogues: a control whose behaviour was never checked at the path that would exercise it.

**Verified, not asserted:** `py_compile` clean on both modules; `load_config()` returns `converse.enabled=False` with empty provider and no raise; the composer returns correct output across empty / markdown-noise / duplicate / junk-only inputs and respects its budget; zero provider-call tokens remain inside `_compose_grounded_answer`; recall returns identical hits under the new `vault_path`.

**Consequence accepted:** `compass.md`, `memory.md`, `decisions/` and `areas/` are now outside recall's search scope. That is the documented intent of the inner-vault split (CLAUDE.md §4a) and is one line to reverse.

**Not covered by this decision, still open:** `jarvis-friday/friday/fastbrain.py` carries live meeting transcripts on a `cerebras → mistral-large-latest → nvidia` chain, and the same cerebras 402 silently promotes mistral to primary. FRIDAY has never been run (`jarvis-friday/sessions/` is empty), so it is an armed trap rather than an active leak — but it was outside the call above and needs its own pass before FRIDAY's first real session.
