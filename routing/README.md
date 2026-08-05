# routing/

The model/provider routing layer. One question: **which model runs this workload, and why.**

```
COUNCIL.md     the constitution - seats, the sensitivity gate, the decision procedure
catalog.json   what routes exist (Claude tiers live; OmniRoute lanes staged, inert)
policy.json    the standing workload -> route table  <- the only artifact that matters
lib.ps1        shared gate logic - ONE implementation, dot-sourced by both scripts
resolve.ps1    workload id -> route. Fail-closed. Callers treat non-zero as "do not dispatch"
apply.ps1      write policy.json into bin/loops/configs/*.loop.json. Dry-run by default
backups/       timestamped config backups, written before every commit
```

## Flow

```
/council  ->  policy.json  ->  apply.ps1 -Commit  ->  bin/loops/configs/*.loop.json  ->  agent-loop.ps1
  (advise)      (staged)         (Kenneth)                  (live)                        (dispatch)
```

The council never touches the live configs. `apply.ps1` refuses to commit while `ratified_by_kenneth` is false.

## Use

```powershell
# what is everything routed to right now
./routing/resolve.ps1 -All

# one workload, full route
./routing/resolve.ps1 -Workload loop:ultron

# just the model, for scripting
./routing/resolve.ps1 -Workload loop:bmw -Field model

# see what applying the policy would change
./routing/apply.ps1

# apply it (requires ratified_by_kenneth: true, or -Force)
./routing/apply.ps1 -Commit
./routing/apply.ps1 -Commit -Only loop:ultron
```

## Exit codes (resolve.ps1)

| Code | Meaning |
|---|---|
| 0 | route is clear |
| 1 | bad input or config error |
| 2 | **BLOCKED** by the sensitivity gate — Class A on a non-Claude lane |
| 3 | **BLOCKED** — lane is not live |

An **unknown workload is not an error**: it inherits the defaults (Class A, sonnet-5). Falling back to Claude is always safe; falling back to a cheap lane is not.

## The gate

Class A = the prompt or output can contain client/prospect PII, Kenneth-identifying personal data, credentials or auth surfaces, or proprietary source. **Class A never leaves Anthropic.** It is the default, it is not overridable, and `-Force` does not touch it.

As of the 2026-08-04 session, **all 13 production loops are Class A.** OmniRoute unlocks none of them. See `policy.json` → `headline`.

## Notes

- `apply.ps1` writes UTF-8 **without BOM** via .NET and re-parses before swapping the file in. PS 5.1's `Out-File`/`Set-Content` add a BOM that breaks the Node-side JSON readers — this is the deals.json incident, don't reintroduce it.
- Writes go to a temp file in the same directory then `Move -Force`, so a loop polling the config can never observe a partial write.
- The gate lives in `lib.ps1` once. If you find yourself writing a second copy, stop.
