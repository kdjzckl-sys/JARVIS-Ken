---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-14
scope: Recheck of FRIDAY P0-1 (Class A to trains-on-input providers) against stark's fix 76dfb91d. Every outbound call path in jarvis-friday/ traced, including fallbacks, retries, error paths and config defaults
p0_count: 0
p1_count: 1
p2_count: 0
p3_count: 2
vision_topics: 0
top_finding: P0-1 is CLOSED. Mistral and NVIDIA are gated out in code, fail closed. But the gate checks only the training term, not the class ceiling, so every fast-lane keypress still POSTs Class A transcript to Cerebras (ceiling B, no ratified exception). Today a 402 refuses it after the body has already arrived; once billing clears, Cerebras processes it.
---

# FRIDAY P0-1 recheck: security audit - 2026-10-14

**Verdict: PASS. P0-1 is closed.** No Class A content can reach a provider that trains on input: not on the primary path, a retry, a fallback, an error path, or a config default. The fix leaves one new **P1**. It is the same "an outage is the control" pattern, one provider over.

## Scope

**In scope:**

- commit `76dfb91d`: `fastbrain.py`, `session.py` and `selftest.py`, +169/-8
- every outbound network or process call in `jarvis-friday/friday/`
- the chamber record the gate reads (`bin/revolver/chambers.json`)
- the deep lane's MCP servers, where they could forward content onward

Original finding: [[2026-10-14-jarvis-friday]] P0-1.

**Access used:**

- Static read of the code.
- `selftest.py` run once, offline, with the jarvis-voice venv. 1577 MB was free and no network was used. Result: **168 passed, 0 failed, EXIT 0**, matching stark's claim. Afterwards nothing was listening on 8360 and no FRIDAY process was left.
- One in-process dump of the live gated chain. It constructs `FastBrain()` and makes no network call.
- No live session, no `--live` probe, no provider call.

**Drift:** `git diff 76dfb91d HEAD -- jarvis-friday bin/revolver/chambers.json` is empty. No changes since the fix.

## Threat model

The same as the parent brief.

- The real adversary is not a person. It is a provider whose terms let it absorb or keep the transcript, plus the drift that quietly widens which providers are reachable.
- A billing change, a "resolved" `trains_on_input` value, or a liveness repair like the one on 10-13 each reopen egress without anyone deciding to.
- The counterparty on the call is the data subject.

## What was verified (the P0 is closed)

**The gate (`fastbrain.py:50-61`, `:178-183`, `:208-212`):**

- `no_train_providers()` keeps a chamber only if `trains_on_input` starts with `no_` and `status != "blocked"`. A missing file, corrupt JSON, a non-dict `chambers`, a missing field or `unknown` all come out as an empty set. It fails closed.
- The filter applies to injected chains too.
- The per-call `if provider not in self._allowed` check stops a chain reassigned after `__init__`.

**The live result** (dumped in-process, not taken from the selftest's word):

```
allowed   ['cerebras', 'cloudflare-workers-ai', 'github-models', 'sambanova']
chain     [('cerebras', 'gpt-oss-120b', 'CEREBRAS_API_KEY')]
excluded  [('mistral','ministral-14b-latest'), ('mistral','mistral-small-latest'), ('nvidia','openai/gpt-oss-20b')]
```

Mistral (`yes_free_tier`) and NVIDIA (`yes_hosted_endpoints`) can no longer be reached from FRIDAY.

**Every outbound path, traced:**

| Path | Where it goes | Training-enabled reachable? |
|---|---|---|
| Fast lane, hotkey `ask` | `FastBrain.ask(fast_prompt)` → gated chain | No |
| Auto-assist (`kind="auto"`) | Same `_ask_blocking` → `fast_prompt` → gated chain | No |
| Fast retry / failover | Loops only over `self.chain` (gated) | No |
| Fast error, or `unverified` escalation | `self.brain.ask(prompt)` → `claude -p` (Anthropic) | No |
| Deep lane (`Ctrl+Alt+D`, `needs_lookup`) | `claude -p` | No |
| Recap | `recap_brain` → `claude -p` | No |
| Deep lane's MCP servers | calendar / calendly (local node → Google / Calendly APIs), `jarvis` (127.0.0.1:3333). I grepped the `jarvis` server: it makes no LLM or embedding calls | No |
| STT | Local `faster_whisper` only. `stt.py` has no remote backend | No |
| `selftest.py --live` | Probes `probe.chain` only (gated), with a synthetic prompt and `system="Answer in one word."`. It prints gated pins as "not probed" | No |
| Config override of the chain | None. `FastBrain()` is built with no args (`session.py:105`). `config.yaml` has no fast-chain key, and nothing outside jarvis-friday imports `FastBrain` | No |

**The calendar title is out of the fast prompt.** `fast_prompt = build_prompt(..., None)` is built at `session.py:346`, and `build_prompt` only emits `CALENDAR CONTEXT` when it gets a note. The deep lane and the deep fallback still receive the title. Both behaviours are covered by selftest checks, and I watched those checks pass.

**The selftest checks test what they claim.** A loopback HTTP stub records every hit. The yes_*, missing, unknown and blocked synthetic chambers produce zero hits. A chain of only training providers opens no socket. The live-record checks run against the real `chambers.json`.

## Findings

### P0 - fix before next deploy

None. P0-1 is closed.

### P1 - fix this week

#### [P1-1] The gate checks training terms, not class ceiling, so Class A still leaves Anthropic to Cerebras on every fast-lane keypress
- **Where:**
  - `jarvis-friday/friday/fastbrain.py:58-61`: the gate predicate has no `class_ceiling` term.
  - `DEFAULT_CHAIN` (`:99`).
  - `bin/revolver/chambers.json` → `chambers.cerebras` (`trains_on_input: no_per_docs`, `class_ceiling: "B"`, `status: live`).
- **What:**
  - Cerebras passes the gate and has a key, so it is the live chain. Every fast-lane turn POSTs `FAST_SYSTEM` (Kenneth, Auctus, Alt. Ego) plus up to 6,000 chars of two-sided transcript to `api.cerebras.ai`.
  - Today Cerebras answers 402 `payment_required`. The request body has already been sent by then, so the payload reaches a third-party edge and is refused for billing. Then the deep lane answers.
  - The commit message says the lane "reports down … until a no-training provider is live. That is the /board's call." The code does not wait for the board. The moment the 402 clears, Cerebras starts processing Class A meeting data with no ruling. That could happen through a card attached for the revolver or rev-engine (same key, same account) or through a free-tier change.
  - That is the pattern Berkshire named on 09-01 ("an outage wearing a control's clothes, and 402s reverse without notice"), moved from Mistral to Cerebras.
- **Why it matters:**
  - CLAUDE.md §8: "Class A never leaves Anthropic." The revolver's own rule is that Class A only reaches a ceiling-A chamber. Cerebras is ceiling B.
  - The only ratified Class A third-party exception is `decisions/2026-08-23-class-a-third-party-egress.md`, and it covers the Hermes fleet. `decisions/2026-09-01-…:146` says FRIDAY is "not covered by this decision". `routing/policy.json` still lists `friday:fast-lane` as a live unmanaged Class A lane for `/board`.
  - Cerebras's no-training term is `no_per_docs` and was never verified in the account. Retention and logging terms are not recorded at all.
  - This is not P0 for two reasons. Cerebras's recorded terms say it does not train, so the unrecoverable one-way door the P0 was about is not open. And `jarvis-friday/sessions/` is still empty, so no real meeting has been sent.
  - It is P1 because the condition that turns it into full processing is a billing event that someone may already plan for another reason. Even before then, the payload already leaves the box on every keypress.
- **Fix (XS):** Require a ceiling-A chamber or an exception tied to a decision file, in code.
  ```python
  # fastbrain.py
  # Class A never leaves Anthropic without a ratified exception (CLAUDE.md §8).
  # Add a provider ONLY together with the decisions/ file that ratifies it.
  RATIFIED_CLASS_A_EXCEPTIONS: dict[str, str] = {}   # provider -> "decisions/YYYY-MM-DD-slug.md"

  def no_train_providers(path: Path | None = None) -> set[str]:
      ...
      return {name for name, c in ch.items()
              if isinstance(c, dict)
              and str(c.get("trains_on_input") or "").startswith("no_")
              and c.get("status") != "blocked"
              and (c.get("class_ceiling") == "A"
                   or (name in RATIFIED_CLASS_A_EXCEPTIONS
                       and (REPO / RATIFIED_CLASS_A_EXCEPTIONS[name]).is_file()))}
  ```
  - **Effect today:** the chain is empty (local-ollama is the only ceiling-A chamber, and it is uninstalled and not in `BASE_URLS`). The fast lane returns the "no-training gate" error without opening a socket, and the deep lane answers. The user sees the same thing, minus a wasted 402 round-trip.
  - **Selftest:** give the synthetic `nokey`/`st429`/`stok` chambers `"class_ceiling": "A"`. Add one `"stceilb": {"trains_on_input": "no_per_docs", "status": "live", "class_ceiling": "B"}` and assert zero hits on it. Add `check("cerebras (ceiling B, no ratified exception) is out of the live chain", ...)`.
  - **Expected red check:** `"a fast provider has a key"` (`selftest.py:123`) will go red, because it asserts a property policy now forbids. Replace it with a check that the live chain is either keyed or reports gated. Do not delete it silently. Name it in the commit so it doesn't read as weakening a gate.
  - The real decision is still the `/board`. A Cerebras card plus a verified zero-retention term is one option to put to it. This change makes sure a billing event can't make that decision instead.

### P2 - fix this month

None.

### P3 - backlog

#### [P3-1] The gate trusts an unratified, agent-editable file, and "re-checked per call" re-checks a boot-time snapshot
- **Where:** `fastbrain.py:181` (`_allowed` frozen at `__init__`), `bin/revolver/chambers.json` (`ratified_by_kenneth: false`, no `ratified_digest`).
- **What:**
  - The revolver's own `fire()` refuses to run on an unratified or digest-mismatched file. FRIDAY reads the same file raw. So one agent edit that "resolves" `nvidia: yes_hosted_endpoints` to some `no_*` value reopens FRIDAY on its next start, with no ratification step.
  - Separately, a provider flagged `yes_*` while FRIDAY is running stays allowed until restart. `sambanova` passes on `no_per_vendor_claim`, a weaker term than `no_per_docs`. That is moot today, because it has no `BASE_URLS` entry.
  - P1-1's fix shrinks all three. Flipping a hosted chamber to ceiling A is a much louder edit than flipping one training string.
- **Fix:** After P1-1, either re-read the record per `ask()` (it's small, a sub-millisecond JSON read) or check `ratified_digest` the way `cli.mjs:267` does.
- **Effort:** XS

#### [P3-2] A tracked backup of the pre-fix fast lane sits next to the live module
- **Where:** `jarvis-friday/friday/fastbrain.py.pre-p1-4.bak` (tracked in git).
- **What:** It can't be imported, so it is inert. It is a copy of an ungated chain that a "restore from .bak" could bring back. Git history already keeps it.
- **Fix:** `git rm jarvis-friday/friday/fastbrain.py.pre-p1-4.bak`.
- **Effort:** XS

## Not checked

- **The Anthropic account's training setting.** Because of the fix, the deep lane (`claude -p` on Kenneth's subscription login) now answers every FRIDAY question. Consumer Claude accounts have a model-improvement toggle. I can't see it from the box. If it is on, the one remaining lane sends Class A to a provider that may train on it. This takes one minute in claude.ai → Settings → Privacy. It is Kenneth's to confirm.
- **Cerebras's actual data terms** (training, retention, logging of rejected requests). I relied on the `no_per_docs` record.
- The ledger asked for **a live fast-lane keypress showing the HUD source as deep**. I did not run one: no live session was allowed under the RAM and no-dev-server constraint. The offline selftest exercises the same path (gated-empty → deep answers, no socket to a training provider) and passed. The live chain dump above confirms which providers are reachable. What it doesn't confirm is how the HUD renders it.
- The parent brief's P2-1 (deep-lane read scope), P2-2 (calendar title into `inbox.md`), P3-1 and P3-2 were out of this recheck's scope and are still open.

## For Vision (knowledge-gap topics)

None new. P1-1 comes from the root already queued from the parent audit (enforcing a data-classification egress rule in code from one policy record, and how provider data terms differ). Here the gate was keyed on the data-use term (training) instead of the authorization term (class ceiling). That is the same topic, so no second entry.

## Next pass

1. After stark lands P1-1: re-run the selftest and the live-chain dump. Expect `chain []` and `excluded` to include cerebras.
2. Then `/board` the `friday:fast-lane` row in `routing/policy.json`. The options are a ratified no-train, zero-retention exception with a kill condition, local-ollama, or deep-only. Until it rules, deep-only is the correct and safe state.
