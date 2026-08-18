# bin/revolver/

The free-tier LLM pool. One question: **can something other than Claude do this, and is it safe to send?**

Constitution: `routing/REVOLVER.md`. Read it before changing anything here.

```
chambers.json     the chamber catalog - endpoints, keys, jurisdiction, limits, model ids   <- the artifact
cli.mjs           status / route / fire / guard / doctor / ledger / selftest
revolver.ps1      PowerShell front door for the loop harness and gates
lib/guard.mjs     the egress guard. Deterministic, fail-closed, no LLM, no network
lib/revolver.mjs  class gate -> guard -> select -> fire -> fail over -> record
lib/select        (inside revolver.mjs) ordering, tier rotation, burst pacing
lib/state.mjs     per-chamber quota windows, cooldowns, last-used. Atomic writes, no BOM
lib/keys.mjs      key resolution. Out-of-repo store first - a repo restore eats the in-repo copy
lib/ledger.mjs    append-only usage.jsonl + estimated Claude spend avoided
eval.mjs          run the battery against every live chamber
evals/battery.json  public, synthetic tasks. Must pass the guard unmodified
judge.ps1         one anonymized Opus pass over the rubric tasks, from a neutral cwd
rank.mjs          fold evidence into a proposed firing order. Stages; --commit to apply
```

## Use

```powershell
node bin/revolver/cli.mjs status                 # which chambers are live, what quota is left
node bin/revolver/cli.mjs route rev-draft        # firing order, and why each skip was skipped
node bin/revolver/cli.mjs route rev-draft --class A   # exits 3 - the class gate, working
node bin/revolver/cli.mjs doctor                 # live probe every chamber/model
node bin/revolver/cli.mjs selftest               # guard fixtures, no network
node bin/revolver/cli.mjs guard --file payload.txt    # would this leave the box?
node bin/revolver/cli.mjs ledger --days 7

node bin/revolver/cli.mjs fire --route rev-classify --workload clipper:triage --prompt "..."
./bin/revolver/revolver.ps1 -Route rev-classify -Workload clipper:triage -Prompt $text
```

## Exit codes

| Code | Meaning |
|---|---|
| 0 | a chamber answered |
| 1 | bad input or config error |
| 2 | **BLOCKED** — class gate or egress guard. Nothing left the box. |
| 3 | no usable chamber for this route at this class |
| 4 | every eligible chamber was tried and failed |

Any non-zero means **do not use this output**. There is no fall-through to Claude — a dead pool has to be visible.

## The parts that will bite you

- **Class A never reaches a hosted chamber.** The only chamber with an `A` ceiling is `local-ollama` (nothing leaves the box) and it is not installed. `-Class A` returning exit 3 is the design, not a bug.
- **The guard is not skippable and credential rules are not allowlistable.** `--allow <rule.id>` downgrades a non-credential rule to a warning and writes the allowance to the ledger. There is no silent exception.
- **Keys live outside the repo first** — `%LOCALAPPDATA%\jarvis\revolver\keys.env`, then `%LOCALAPPDATA%\hermes\.env`, then `jarvis-voice/.env`, then the process environment. The 2026-07-28 restore deleted every gitignored file in the tree; the keys survived because they also lived outside it. Do not make the in-repo copy authoritative.
- **Reasoning models return HTTP 200 with empty content when `max_tokens` is small** — the cap goes to hidden reasoning before a word is written. `gpt-oss-120b` and the Nemotron reasoning variants both do this. The revolver reports that as `truncated`, not as an outage, and does not cool the chamber down for it. Give reasoning models 512+.
- **Documented rpm is not the binding limit.** Free tiers enforce a burst window. Cerebras returned `request_quota_exceeded` after 8 calls spaced 4s apart while nominally under rpm 30 — the real constraint is probably tokens-per-minute. Hence `min_interval_ms` per chamber, and hence the open item to run a ramp probe instead of paying 429s to find out.
- **A model id that worked last month is not evidence it works today.** Ids drift silently and a wrong id looks exactly like an outage. That is what `doctor` is for.
- **`state.json` and `chambers.json` are written UTF-8 with no BOM**, temp file then rename. A BOM breaks every Node-side JSON reader that touches them — that is the deals.json incident and it is not being reintroduced.
- **The saving number is an estimate and says so.** It prices tokens actually used against the route's `claude_equivalent`. It is not a measurement of a Claude call that never happened, and it must never be reported as one.

## Adding a chamber

1. Add it to `chambers.json` with `status: "needs_key"`, its real jurisdiction, its training policy, and `class_ceiling: "B"` (only a chamber where nothing leaves the box gets `"A"`).
2. Put the key in `%LOCALAPPDATA%\jarvis\revolver\keys.env`. Never in the repo.
3. Flip `status` to `live` and run `doctor` — it validates the key AND the model ids.
4. Run `eval.mjs`, then `judge.ps1`, then `rank.mjs`. Do not hand-place a new chamber above a measured one.
5. Ultron audits before it carries production traffic (`CLAUDE.md` §6).
