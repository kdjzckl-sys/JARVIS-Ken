# JARVIS · Floor

A 3D office you can watch the fleet work in. Every agent in `.claude/agents/` is a
character on the floor, and what each one is doing is read off disk — not simulated,
not guessed.

Adapted from [the-delegation](https://github.com/arturitu/the-delegation) by Arturo
Paracuellos. See **Provenance** below.

```
npm install
npm start            # feed + UI on http://localhost:3040
npm run dev          # feed on 3040, hot-reloading UI on 3041
```

Requires a WebGPU browser (Chrome/Edge current). No API keys — nothing here calls
a model.

## What you're looking at

| On the floor | Means | Read from |
|---|---|---|
| Sitting at its own desk, working | A live process holds the agent's lock | `runtime/locks/<agent>-<pid>.lock`, PID verified alive |
| Standing on its area's floor | Dispatched on the bus, hasn't reported back | `runtime/agent-bus.jsonl` |
| In the boardroom, listening | Blocked on a question only Kenneth can answer | `runtime/pending-questions/*.json` |
| In the boardroom, dejected | Died holding its lock, or its last run failed | stale lock / `runtime/agent-usage.log` |
| Walking back to its desk, pleased | Delivered a brief in the last 10 minutes | `runtime/agent-usage.log` |
| Milling around its area | Idle, cached, or skipped — nothing to report | — |

Click any character (or any name in the left rail) for its last run: result, cost,
turns, duration, brief path, and its recent bus traffic. Click an **area heading**
in the rail to park the camera over that wing.

## The floor plan

Six working areas around the authored room, which is now the commons. Where an
agent stands tells you which business it works for before you read a single name.

| Area | Who | Accent |
|---|---|---|
| **Auctus** | mercedes bmw aston lambo dyno cruise apex paddock spark rolls spotter | blue |
| **Alt. Ego** | bugatti ferrari midas pagani maybach | red |
| **Markets** | kenny berkshire belfort | green |
| **Network** | extro pirate hunter | amber |
| **Build & Security** | ultron vision stark | violet |
| **Personal** | chairman ford nissan structuro bolt clipper hermes-mail inbox-processor | slate |
| *Commons* | shared — canteen, sofa, board, boardroom, four hot desks | — |

Membership follows the `business` field in the cockpit registry, with three
overrides in `src/data/zones.ts`: Ultron, Vision and Stark are filed "personal"
there so they land on the personal dashboard, but on a floor they're one bench.

Every agent owns a desk keyed to its character index, so bmw is always in the same
chair. Areas face outward — desks along the outer edge, circulation on the commons
side — which is both how real floors work and why an orbiting camera sees people
at work rather than the backs of monitors.

`npm run check:floor` asserts the three properties the floor depends on and that
nothing on screen can tell you about: the walkable surface is exactly **one**
pathfinding group, every POI sits inside a polygon, and a path exists from the
commons to all 33 desks. Miss any of those and an agent simply never walks
somewhere, silently.

## Why the state comes from where it does

`status.json` is **not** the state source, deliberately. It has lied in both
directions before — phantom errors from disk fossils, and silence during real work.
The lock files and the usage log are the things that only exist when something
actually happened, so those are what the floor trusts.

Lock files get the same skepticism. A crashed run leaves its lock behind, so every
lock is checked against its PID (`process.kill(pid, 0)`) and aged out after 6 hours.
A dead lock with nothing logged after it renders as **stalled** rather than as
someone happily typing — that's the silent-loop-death case, and it should look wrong
on screen.

## Layout

```
server.mjs              the only thing that knows JARVIS's paths; serves /api/office + dist/
src/jarvis/             feed types, poller, fleet store
src/data/agents.ts      roster → cast; assigns each agent its character index + area
src/data/zones.ts       the floor plan: six areas, desk-grid maths, membership
src/simulation/         the 3D engine, near-verbatim from upstream
src/simulation/world/zoneBuilder.ts   generates the floor, desks, signage, navmesh
src/ui/                 rail, floor overlay, inspector, bus log
scripts/check-floor.ts  headless assertion that the generated floor is walkable
```

Character index is the join key: the 3D layer addresses agents by integer slot in a
GPU buffer, JARVIS addresses them by codename. It's assigned once at boot from the
roster and never renumbered while mounted — a character that changed identity
mid-session would make every animation a lie.

## Known limits

- **The authored floor is hidden, not extended.** `static-floor` is a 10×10 slab with
  a half-metre knee wall; left visible it would run through the middle of the new
  floor and every agent crossing between the commons and a wing would clip it. The
  generated slab replaces it. Its furniture is untouched.
- **One navmesh, generated.** The authored navmesh is dropped rather than merged —
  two meshes are two pathfinding groups and three-pathfinding cannot route between
  groups, so the commons would be an island. See `check:floor`.
- **Read-only.** You can't dispatch or answer an agent from here. It's a window.
- **Local only.** The feed reads the repo off disk; it is not safe to expose.

## Provenance

Upstream is dual-licensed: **code MIT**, **3D assets CC BY-NC 4.0** (`LICENSE-upstream`).

`public/models/*.glb` are the upstream assets under the non-commercial terms — fine
for this internal cockpit, **not** fine in anything Auctus-facing or commercial. If
this view ever ships outside the box, the models have to be replaced.

What was removed from upstream: the Gemini brain (`core/`), the node-graph team
editor, BYOK/pricing/audit UI — the whole layer where agents were LLM-driven
fictions. What was kept: the simulation (pathfinding, character state machine,
GPU-instanced animation, POIs) and its design principle, which is why the port
worked at all — *the 3D layer is a reflex of state, never a source of it.*
