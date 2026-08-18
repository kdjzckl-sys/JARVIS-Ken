# The LLM Revolver

A rotating pool of **free-tier inference endpoints** for work that does not need Claude, so Claude tokens are spent only where Claude actually earns them.

The Routing Council (`COUNCIL.md`) decides **which model runs a workload**. This document covers the case where the answer is "none of them — a free chamber can do this," and the machinery that makes that answer safe to act on.

Implementation: `bin/revolver/`. Catalog: `bin/revolver/chambers.json`. Lane entry: `routing/catalog.json → lanes.revolver`.

---

## 1. What it is

A **chamber** is one free-tier OpenAI-compatible endpoint plus one model on it. A **route** is a fit-shaped request (`rev-classify`, `rev-draft`, `rev-code`, …) with an ordered list of chambers behind it. Firing a route walks that list until one answers.

Three mechanics do the work:

- **Failover.** A 429 or a timeout is not an error, it's the next chamber's turn. The caller sees one answer or one honest failure, never a provider outage.
- **Rotation.** Chambers grouped in the same tier rotate least-recently-used-first. This is the revolver: it spreads a fixed free quota across the pool instead of burning the favourite's daily allowance by 9am.
- **Pacing.** Free tiers enforce a *burst* window, not just a per-minute count. The revolver waits out the gap rather than paying a 429 to discover it.

It is **not** a gateway. There is no `ANTHROPIC_BASE_URL`, no local proxy, no third party in the path. The Claude CLI, every `claude -p` dispatch, and every scheduled task are untouched — which is the whole reason OmniRoute and Headroom were rejected (`CLAUDE.md` §7).

---

## 2. The two gates (not up for a vote)

Both fail closed. Both run before a socket opens.

### Gate 1 — class

`COUNCIL.md` §2 assigns every workload a class. The revolver enforces it as an **allowlist that defaults to deny**: `normalizeClass()` maps anything absent, unknown, or malformed to **Class A**, and a Class A workload can only reach a chamber whose `class_ceiling` is A.

Today exactly one chamber has an A ceiling — `local-ollama`, which is not installed. So Class A cannot leave this box through the revolver at all. `./bin/revolver/revolver.ps1 -Route rev-draft -Class A` exits 3 with an empty firing list. That is the design working, not a bug.

> **This is the paragraph the 2026-08-17 audit rewrote.** It used to claim the gate held *"by construction rather than by care."* It did not: the check restricted only the literal string `'A'` and both entry points defaulted to `'B'`, so `fire({route, prompt})` with no class at all reached a hosted chamber, as did `'a'`, `''`, `{}`, `0`, and a bare `--class` flag. That was **P0-1**. It is now an allowlist, every default is `'A'`, and ten selftest fixtures assert the refusals. Re-read this paragraph as a warning about how easily a denylist reads like a gate.

### Gate 2 — the egress guard

Class is a claim about a *workload*. The guard is a fact about a *string* — but only about the shapes it knows, and that scope is the thing to keep honest.

`bin/revolver/lib/guard.mjs` **normalizes first** (NFKC, zero-width and bidi strip, dash fold) and then scans **three views** of the payload — literal, URL-decoded, and base64-decoded — for emails, phone numbers, API keys and tokens, inline bearers, high-entropy strings, private keys, connection strings with inline credentials, street addresses, card-shaped numbers, home-directory paths, and an identity denylist. Any hit blocks the call. No request is made.

The normalization pass exists because without it every rule was defeated by ordinary copy-paste: `A<zero-width>uctus`, a Cyrillic homoglyph, an en-dash phone number and `ops%40acme.com` all walked through (**P1-2**). The security ledger records that same class as already found and fixed once in this repo — `network-parse.mjs`, 2026-08-02. The fix existed in-tree and was not carried across. That is a mental-model gap, not a slip, and it is worth remembering the next time a filter gets written here.

**Known remaining gap (P1-1, tracked):** the guard is strong on *contact identifiers* and weaker on *identity*. `Summarize the ops gaps at Bergen Dental Group for owner Maria Santos` passes — a company plus an owner's name, with no email and no phone, is Class A by §2's own words. The static term list has been widened and `identity.term` is no longer allowlistable, but the real fix is to build the denylist at scan time from `areas/network/` and the pipeline store. **That must land before the first Auctus-adjacent workload is promoted.** `clipper:triage`, whose input is a published article, is the candidate that can go first.

This exists because of the Council's own verdict on the open lane:

> "Every one of these is conditional on the specific prompt, not the agent. That makes an automated open lane hard to enforce and easy to leak through."
> — `routing/policy.json → open_lane_candidates.verdict`

That objection is correct and it is why the lane was never built before. The guard is the answer to it: a workload can be mislabelled Class B by a tired human at 1am, and the payload still has to get past a regex that does not care whose judgement it was.

**`secret.*` and `identity.term` are never allowlistable.** `identity.term` is on that list because the audit measured that on real repo content it was the rule doing *all* the blocking — allowing it was a one-flag defeat of the guard's real-world catch rate. Other rules can be downgraded to a warning with `--allow <rule.id>`; every allowance and every *refused* allowance is written to the ledger, on the failure paths as well as the success path. There is no silent exception.

Verify it yourself: `node bin/revolver/cli.mjs selftest` (21 fixtures, no network — 11 guard, 10 class gate) and `node bin/revolver/cli.mjs guard --file <payload>`.

### Gate 0 — ratification

`fire()` refuses to run unless `chambers.json` carries `ratified_by_kenneth: true` **and** a `ratified_digest` matching a sha256 over the security-relevant subtree (`base_url`, `class_ceiling`, `status`, `key_env`, `jurisdiction`, `request_extra`, `url_vars`, `host`). The pool is cold until Kenneth runs `node bin/revolver/cli.mjs ratify --commit`.

`status`, `route` and `guard` keep working on an unratified file — that is how the pool gets inspected while cold. The digest deliberately excludes `routes[*].order`, so re-ranking never invalidates ratification, but changing where bytes go or which class may go there does.

This exists because `ratified_by_kenneth` was previously read by nothing — a comment with the shape of a control (**P2-2**).

---

## 3. What the revolver does NOT unlock

**All 13 production loops are Class A.** The revolver routes none of them. That was true of OmniRoute and it is equally true here — the constraint was never the gateway, it was the data.

The honest arithmetic: the fleet's spend is in the loops, the loops are Class A, and a free hosted chamber can never carry Class A. So the revolver's ceiling on *today's* workload is small. It pays for itself in three places instead:

1. **New Class B work** — public-web research, generic drafting from a sanitized brief, mechanical classification of public text. See `policy.json → revolver.candidates`.
2. **Consolidating free lanes that already exist and are ungoverned** (§5). This is the immediate win.
3. **The strategic chamber.** `local-ollama` has an A ceiling because nothing leaves the machine. It is the *only* free route that could ever carry a production loop. It is blocked on installation and on this box having no GPU — not on policy. If free-tier routing is ever going to touch the 13 loops, that is the door, and no hosted provider is.

Anyone proposing the revolver as a way to cut the loop bill should read that paragraph twice.

---

## 4. How the council picks a chamber

Evidence, not impressions. `COUNCIL.md` §3: *"A downgrade needs evidence, not a hunch."*

```
node bin/revolver/eval.mjs                                  # battery -> every live chamber
./bin/revolver/judge.ps1 -EvalDir runtime/revolver/evals/<stamp>
node bin/revolver/rank.mjs --eval-dir <same>                # staged proposal
node bin/revolver/rank.mjs --eval-dir <same> --commit       # Kenneth ratifies
```

- **`evals/battery.json`** is public, synthetic, and must pass the guard unmodified. An eval that needs an allowlist to run is an eval that teaches you to allowlist.
- **Most tasks are graded deterministically** — string and JSON comparison, no judge, no Claude tokens. The judge is only for tasks with a rubric.
- **The judge is anonymized.** It sees labels A/B/C, never chamber names — the same mechanism the Decision Board uses for its cross-read (`board/BOARD.md`). A judge that knows the brand scores the brand.
- **The judge runs from a neutral `cwd`.** Measured on this box: a one-word Sonnet reply costs $0.299 from the repo root and $0.131 from `%TEMP%`, because `CLAUDE.md` and every MCP tool definition load into every headless call (`docs/token-optimization.md` §F.10).
- **Scoring:** correctness 70%, reliability 20%, latency 10%. Latency is a tiebreak, never a driver — a fast wrong answer is worse than no answer, because it looks like work.
- **An errored call is not a wrong answer.** A 429 says nothing about quality; it hits reliability, not correctness. A chamber that *only* errors scores 0, not "unknown" — unusable is a finding.
- **`rank.mjs` stages; it does not commit.** Same discipline as `apply.ps1`. No agent commits a route change.

### What the first run found (2026-08-17)

| Route | Winner | The finding |
|---|---|---|
| `rev-classify` | `nvidia:meta/llama-3.1-8b-instruct` | 3/3 and the fastest thing in the pool |
| `rev-extract` | `cerebras:gpt-oss-120b` | **The only chamber that did not fabricate.** Given "pricing has not been announced" and told to use `null`, mistral-small, nvidia-8b and nemotron all invented a product value. Cerebras left it null. |
| `rev-draft` | `mistral:mistral-large-latest` | 9.5 vs cerebras 8.0 on the rubric |
| `rev-reason` | `nvidia:...nemotron-super-49b` | correct, but 15.7s — slow enough to matter |
| `rev-code` | `cerebras:gpt-oss-120b` | 10.0 on the rubric |

The extraction result is the one to keep. It is exactly the failure Rev Engine's deterministic evidence gate exists to backstop, reproduced under controlled conditions — and it says a free chamber is fine for extraction **only** when a deterministic gate checks its output. Never take an unverified extracted field from this pool.

---

## 5. The finding that matters more than the build

**Free-tier routing is already live on this box, ungoverned, carrying Class A content.**

- `jarvis-friday/friday/fastbrain.py` sends **live meeting transcripts** to Cerebras / Groq / Mistral / NVIDIA on every fast-lane turn.
- The voice intent classifier (`jarvis-voice`, `config.yaml → orchestrator.intent_*` plus `intent_fallbacks`) sends **Kenneth's spoken commands** to the same providers.

Both predate this work and both were deliberate engineering choices for latency. Neither passes an egress guard, neither is in `policy.json`, and by `COUNCIL.md` §2's own definition their payloads are Class A: a meeting transcript names clients, and a voice command routinely names a prospect and a business.

`docs/jarvis-usage-control.md` already records these as "off-budget," which is true about *money* and silent about *data*.

This is not a reason to rip them out — the latency argument is real and Kenneth made it knowingly. It is a reason to **decide** rather than inherit. The revolver gives the instrument to decide with: run either payload through `node bin/revolver/cli.mjs guard --file <payload>` and read the verdict.

Three options, all defensible, none of them "leave it undocumented":

1. Route both through the revolver's guard and accept the blocks (kills the feature for transcripts — the guard will block nearly every real one).
2. Move both to `local-ollama` once installed. Nothing leaves the box, the latency argument survives intact, and the class problem disappears.
3. Classify them explicitly as an accepted exception in `policy.json`, with the reason written down and a kill condition.

**This belongs at `/board`, not `/council`** — it is a hard-rule question (does the sensitivity gate bind a latency-critical local feature?), not a table edit.

---

## 6. Hard rules

- **The class gate is absolute.** Class A never reaches a hosted chamber. Not overridable, no `--force`.
- **The guard runs on every call.** Not skippable. Credential rules are not allowlistable.
- **No global base-URL override, ever.** Per-workload, opt-in, direct HTTPS. `COUNCIL.md` §4 unchanged.
- **Ultron audits the lane before it carries production traffic** — same gate as any new MCP or plugin (`CLAUDE.md` §6). Until then `lanes.revolver.status` stays `staged`.
- **No silent fallback to Claude.** All chambers empty means the call fails, loudly. A silent fallback would erase the saving and hide a dead pool at the same time.
- **The revolver routes; it does not send.** Draft-only and never-send rules are properties of the agents, not the route, and survive every routing decision unchanged.
- **Never report an estimated saving as a measurement.** The ledger prices tokens actually used against the route's `claude_equivalent`. It is an estimate of a call that was never made, and it says so everywhere it is shown.
- **Chamber quality is measured, not assumed.** A model id that worked last month is not evidence it works today — `doctor` exists because model ids drift silently and a wrong id looks exactly like an outage.

---

## 7. Cadence

Re-run the eval and re-rank:

- **Monthly**, alongside the Routing Council.
- When `doctor` fails — a model id, a key, or a free tier changed.
- When a new chamber gets a key, or an existing one changes its free-tier terms.
- Before promoting any workload to a revolver route.

Every session writes the eval directory under `runtime/revolver/evals/<stamp>/` — results, the anonymized judge input, the scores, and the staged order. That directory is the evidence. A ranking with no eval directory behind it is a hunch.
