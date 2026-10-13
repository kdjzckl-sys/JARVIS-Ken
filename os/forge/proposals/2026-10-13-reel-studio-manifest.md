# Proposal: register the Reel Studio in the forge manifest

From: ANVIL, 2026-10-13. For: Kenneth / JARVIS. `os/forge/os.json` and `os/registry.py` are outside ANVIL's walls (`walls.settings.json` denies both), so the manifest edit is staged here, not made.

`python os/registry.py check --strict` exits 0 today without this change: everything the studio added sits under paths forge already claims (`os/forge/`, `bin/agents/`, `bin/loops/`). The edit makes the product visible in `/anvil` and declares the one new ledger lane before `os/test_health.py` (30-day window) flags it as unowned.

## 1. `products_incubating` (append)

```json
{
  "id": "reel-studio",
  "what": "One reel-production setup for both brands, driven by the learning layer: evidence ([MKT] bridge) -> concept/spec (ferrari+midas / aston via the runner) -> one guarded render (shared mutex) -> four gates on exit codes (readability, motion, brand + unique CTA keyword, sourcing pre-pass + judge) -> a one-minute publish packet -> /posted + [GT]. Capped at what gets posted. os/forge/reel-studio/",
  "graduates_when": "Kenneth has posted 10 studio packets and the [GT] store holds 2 winners and 2 duds for one brand, so reflect-gt can write its first [GT] lesson from a studio reel"
}
```

## 2. `dispatch_lanes` (append)

```json
{
  "id": "reel-studio-judge",
  "what": "Reel Studio gate 4: the one-criterion sourcing judge (bin/loops/rubrics/reel-sourcing.rubric.json), one call per reel that already passed the Class C pre-pass.",
  "runner": "os/forge/reel-studio/gates.py -> bin/loops/gates/eval-gate.ps1 -Agent reel-studio-judge"
}
```

## 3. `scheduled_tasks`

Nothing yet. If Kenneth approves `os/forge/proposals/2026-10-13-reel-studio-install.md` after ultron's audit, add `"JARVIS-Forge-ReelStudio-Auctus"`.

The two concept lanes run as existing agents (`aston`, `midas`) through `bin/agents/_runner.ps1`, so they need no new agent or lane entry: their ledger rows read `agent=aston` / `agent=midas`.
