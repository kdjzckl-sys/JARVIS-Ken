# Board deliberation — voice-lane egress and guard reach

Date: 2026-09-01
Decision: `decisions/2026-09-01-voice-lane-egress-and-guard-reach.md`
Mode: default (5 seats + Chair, Fresh Eyes, no debate round — see procedure note)

## The gate as convened

*"Where does the `/decide` + `/coach` voice composer route, given it is Class A and is currently down?"* Options (a) leave dead, (b) mistral, (c) Claude, (d) local.

## The gate as it turned out

The composer is the one path in the system currently leaking nothing — a 402 is a closed valve. Three sibling paths carrying the same data class, with the same absence of a guard, are open. The board's value was not answering the question asked.

## Grounding done before any seat was dispatched

Measured on this box, 2026-09-01:

| Check | Result |
|---|---|
| cerebras `/models` | HTTP 200 (listing) |
| cerebras `/chat/completions`, every listed model | **HTTP 402 account-wide** |
| mistral | HTTP 200, ~500ms |
| groq key (compromised, unrotated) | **HTTP 200 — still live** |
| groq `llama-3.3-70b-versatile` | HTTP 404 — decommissioned |
| `ANTHROPIC_API_KEY` / `ant` CLI | **absent / not installed** |
| `claude -p` round trip | 18.1s, then 15.8s |
| `egress_guard` call sites | **exactly one** — `subagent_client.py:37`, `:506` |

The last row is what reframed the gate. The 08-23 decision claims *"an egress guard now sits on the live lane."* True of the Hermes dispatch lane; false of the voice lanes.

## Restate gate (Step 0)

Folded into each seat's first line rather than run as a separate dispatch — agent runs on this box cost $12–62 each, and response ordering preserves the mechanism's purpose (commit to the question before rationalizing). All five restatements were materially identical. Gate passed.

## Independent positions (Step 1) — isolated, parallel

| Seat | Position | Confidence | Load-bearing evidence |
|---|---|---|---|
| `chairman` Operator | (c) w/ conditions | HIGH slice / MED option | Zero `/decide`+`/coach` hits across 20 daily notes, 11 goal files, worklog. 22 loops need attention; BHS proposal 12d overdue |
| `kenny` Capital | (c) `claude-sonnet-5` | HIGH / MED estimate | $0.03/session; ~$8/yr assumed; ceiling $177/yr = 0.48% of fleet spend |
| `berkshire` Bear | (a) w/ 4 conditions | HIGH | Zero composer failure lines in retained logs; `config.yaml` gitignored so flip date self-attested |
| `ultron` Adversary | (b) DO NOT PROCEED; (a) w/ conditions | HIGH exposure / MED (a) | Found 4 unguarded direct-SDK paths; recall lane is live |
| `rolls` Domain | (c), fallback (a); (b) hard no | HIGH ops / MED commercial | Composer does NOT inline vault context — no `ObsidianContext` on this path |

## Debate (Step 3) — not run, and why

Convergence was produced by measurements the Chair ran, not by seats persuading each other. Each (c)-backing seat had pre-committed to an explicit falsifier, and the evidence fired all three:

- Operator: *"if (c) is a real code change rather than a config line, I drop to DEFER."* → `_PROVIDER_DEFAULTS` has no Anthropic entry; `briefs.py:231` passes `temperature=0.4`, rejected by current Claude models.
- Capital: priced (c) assuming an API key. → No `ANTHROPIC_API_KEY` on the box; key path rejected on cost in the 08-23 decision.
- Adversary: *"I change position to (c) if someone measures `claude -p` under ~4s."* → 18.1s / 15.8s.

Honoring a pre-registered falsifier is not the same as the Chair overriding a seat. Recorded rather than silently applied.

## Fresh eyes (Step 4) — the seat that rewrote the call

`ford`, dispatched cold with the verdict only. It did the one thing nobody else did: **it ran the proposed fix.**

`egress_guard.scan()` on eight real recall payloads: **8 blocked, 0 passed.**

- `guard.mjs:30-37` `IDENTITY_TERMS_DEFAULT` contains `kenneth`, `jarvis`, `auctus`, `astra`, `alt ego`. `guard.mjs:95` makes `identity.term` non-allowlistable.
- `secret.entropy` `{32,}` matches long slugs — a 37-char decision filename trips it before any note text.
- One payload additionally fired `pii.email` and `pii.card`: a real email address was in flight to Mistral.

Consequence: the board's central remedy was a silent permanent deletion of the recall composer wearing a security label. Ford also found the board had named the wrong function — `_classify_with_failover` is **upstream** of recall and fires on every turn, not a subset — and that the guard cannot be applied there either, because fail-closed routes every utterance to `_degraded_capture`.

Additional findings from the cold seat:
- `vault_path` (`config.yaml:7`) points at the repo ROOT, not the inner vault the docstring describes. `compass.md`, `memory.md`, `decisions/`, `CLAUDE.md` are all in recall scope.
- Log retention is ~4 days, not 14 — the Bear's window claim was wrong.
- 18 orchestrator lines in 13 days, mostly false-wake ambient speech and television, several written into `inbox.md` as though Kenneth had asked something.
- *"This is a 30-minute config change being run as a tribunal."*

## The pattern the Bear named

Eight instances, one defect: **this stack verifies that a control is correct and never verifies that it is reached.**

`[GT]` seam at 0 bytes · RentCast guard fail-open on CI · revolver class gate as inverted denylist · PropSignal enricher with 0 call sites · WSOS cross-layer join at 0% · `buildQueue` never reading `deal.priority` · `phone_verified:false` read by nothing · egress guard with one call site.

Every one passed its own unit test. Prediction, falsifiable and cheap: whichever route is chosen will be verified by a curl returning 200, and nobody will confirm the guard is on the path.

## Rejected paths

(b) mistral — 5–0, unrecoverable failure mode (absorbed into weights, not merely delivered). (c) Claude — credentials and latency, not principle. (d) local — right destination, wrong lane to test on; test it on the classifier. `scan()` in `briefs.py` or recall — rejected on measurement, blocks 100%. Prompt caching — below minimum cacheable prefix, unsupported on the compat layer.

## Class A note

Every seat ran on Claude per `BOARD.md` §3. Diversity here is structural — different slices, isolation, adversarial role assignment — not cross-vendor. The (a)/(c) split was close enough that this is worth stating rather than glossing.
