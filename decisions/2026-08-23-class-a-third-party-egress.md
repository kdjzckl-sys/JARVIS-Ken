# Decision: Keep Class A on third-party providers, and guard the lane instead

Date: 2026-08-23
Status: active
Supersedes: nothing. First explicit ruling on the lane found in `routing/policy.json` →
`live_unmanaged_lanes` (flagged 2026-08-17, never resolved).

## What could not be resolved

**Whether the free tier is worth what it costs in exposure.** That is a judgment about Kenneth's
risk appetite for prospect and CRM data, and no amount of code settles it. What the work below
does is make the exposure smaller and visible; it does not make it zero. Anyone reading this
later should treat the residual as real, not as closed.

Second open item: the guard's shape rules (`identity.role`, `identity.orgshape`) **warn** rather
than block. A brand-new prospect, sourced minutes ago and not yet filed, still reaches a
third-party provider — it is merely recorded when it does. Promoting those to `block` is a
one-line change and a real trade: it will also stop legitimate Class B market commentary.

## The call

Hermes agents stay on NVIDIA / Gemini / Mistral. The CLAUDE.md §8 gate ("Class A never leaves
Anthropic") is **not** waived — it is enforced per-payload at dispatch time instead of per-agent
at config time.

## How this came up

Resolving the Ultron audit's open `no_go_trigger`: *"Confirmation that the per-agent provider map
in jarvis-voice/config.yaml:124-231 is LIVE rather than the dead block MEMORY records."*

Literal answer: **no**, that block is an allowlist; `provider`/`model` are documentation mirrors
(`subagent_client.py:321`). But the literal answer was misleading. Routing had migrated to Hermes
profiles, which **are** live: 16 profiles, keys present, 5 agents observed dispatching in a 5-day
window. So the ungoverned lane was not the two entries the audit listed — it was 16 profiles.

Two payloads confirmed on the wire to NVIDIA:

| Payload | Size | Contact-shaped fields | Last dispatched |
|---|---|---|---|
| `areas/auctus/lambo/state.md` | 41,165 B | ~94 | 2026-08-21 |
| `.../chairman/2026-08-23-executive-brief.md` | 7,053 B | 4 | 2026-08-23 10:29 |

`dispatch()` does not send the typed task — it sends the task **plus** inlined vault context
(`ObsidianContext.context_block`). The payload is routinely more sensitive than the request.

## Options considered

1. **Hermes + Anthropic everywhere** — chosen first, then reversed. All 16 profiles were migrated
   to `provider: anthropic` and verified reaching `api.anthropic.com`. Anthropic then refused on
   entitlement, not auth: HTTP 400, *"Third-party apps now draw from your extra usage, not your
   plan limits."* Hermes is a third-party app; the Claude plan will not fund it. Rolled back.
   The migrated configs are preserved per-profile as `config.yaml.anthropic-2026-08-23.ready` —
   re-applying is one command if credit or an API key is ever added.
2. **Anthropic API key** — rejected by Kenneth on cost. Would have worked; standard API billing,
   no third-party-app restriction.
3. **Add extra usage to the Claude plan** — rejected on cost.
4. **Invert: run all 33 agents on the claude engine** — rejected; loses Hermes tooling
   (midas/pagani Canva MCP, browser/skills, per-profile memories).
5. **Keep third-party, guard the payload** (chosen).

## What was decided

- The 16 profiles stay on their existing providers. Restored from backup; verified byte-identical.
- **The 17 profile-less agents were NOT migrated to Hermes.** With third-party retained, "all
  agents on Hermes" would have put chairman, rolls, maybach, hunter, berkshire and stark on
  third-party providers too — multiplying the exposure the migration was meant to shrink. They
  keep the claude engine, which is Anthropic on plan limits.
- **An egress guard now sits on the live lane** (`jarvis_voice/egress_guard.py` →
  `bin/revolver/guard-payload.mjs`). A payload that trips it is **rerouted to the claude engine**,
  not failed. The agent still runs; it runs where the payload is allowed to go.
- Both real payloads above now block and reroute. Verified, not asserted.

## Why rerouting rather than failing

A guard whose failure mode is "the fleet stops" is switched off within a day, and a guard that is
off catches nothing. Rerouting costs a more expensive model on the sensitive minority of calls and
keeps the free tier for the rest. Degraded states (node missing, shim error, timeout) also reroute
— fail-closed, but not fail-broken.

## The exposure that remains

- Anything the guard's rules do not model. It is regex over several decoded views, not
  comprehension.
- Unfiled prospects — warn, not block (see open item above).
- Historical payloads already sent. **Nothing here is retroactive.** Data delivered to NVIDIA,
  Google and Mistral before 2026-08-23 is delivered.
- `JARVIS_EGRESS_GUARD=off` disables screening. It logs loudly. It is a real hole if used.

## Kill condition

Any confirmed Class A payload reaching a third-party provider after 2026-08-23 — or a guard
false-positive rate high enough that someone reaches for the kill switch. Either falsifies
"guard the lane instead" and forces option 2 or 4.

**Kill check:** 2026-09-23

## Provenance

Decided in session with Kenneth, 2026-08-23, after he was shown options 1–4 with the exposure
of each stated. He selected rollback with the Class A consequence spelled out in the option text.
Per §9 this is recorded rather than applied as a silent table edit.
