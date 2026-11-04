# jarvis-voice: bus dispatches to 17 agents spend the run, then lose the output (staged by ANVIL, 2026-11-04)

`jarvis-voice/` is owned by nobody (`py -3 -I os/registry.py who jarvis-voice` -> "owned by nobody"), so it sits
outside ANVIL's walls. This is a patch for Kenneth or JARVIS to apply. Same pattern as
`2026-10-27-jarvis-voice-ram-floor-patch.md`.

## The defect

`jarvis_voice/subagent_client.py` `_write_brief` (line 823) and `_append_state` (line 851) both do
`_BUSINESS_FOR[codename]`. They run after `claude -p` has returned, so an agent missing from the map
spends the full run and then raises `KeyError`. The response text is never written, and the bus logs the dispatch as failed.

Missing today: anvil, ballast, belfort, berkshire, clipper, gordon, hermes-mail, hunter, inbox-processor,
maverick, outcry, pirate, pitch-seat, prism, spotter, stark, torque. The list comes from diffing `.claude/agents/*.md`
against the map with an AST parse, not by hand.

## Live cost (jarvis-voice/runtime/jarvis.log)

- 11-01 20:08 -> 20:12 hunter, "NCRAM + Guidepoint both close TODAY Nov 1", KeyError 'hunter'
- 11-02 05:53 -> 05:55 hunter, "SIG Predictions Cup closes 11-04", KeyError 'hunter'
- 11-03 13:57 -> 14:00 hunter, "SIG Predictions Cup closes TOMORROW 11-04 (packet ready)", KeyError 'hunter'

All three were deadline walk-throughs, and none of them landed through the bus. The damage was narrower than it looks: OUTCRY
checked on 11-04 and found that hunter's own run wrote its role file (areas/career/roles/sig-predictions-cup-2026.md, 11-03
13:58) before the crash. What got lost was the bus brief, the state.md line and a successful dispatch_result. For an agent that
writes no file of its own, though, the whole response is lost. The fix stands.

## Patch (two parts; the second one is the fix that matters)

1. Map the agents that already have an area folder (each one checked on disk):

```python
    "hunter": "career",      # areas/career/hunter
    "berkshire": "personal", # areas/personal/berkshire
    "pirate": "network",     # areas/network/pirate
    "spotter": "auctus",     # areas/auctus/spotter
    "clipper": "learning",   # areas/learning/clipper
```

2. Make an unknown codename non-destructive. Add a helper and use it at both call sites, so a run that already
   finished is never thrown away:

```python
def _business_for(codename: str) -> str:
    biz = _BUSINESS_FOR.get(codename)
    if biz is None:
        log.warning("no _BUSINESS_FOR entry for %r; filing under areas/_chairman/unrouted", codename)
        return "_chairman/unrouted"
    return biz
```

   Replace `biz = _BUSINESS_FOR[codename]` at 823 and 851 with `biz = _business_for(codename)`.

## Test to add (jarvis-voice/tests)

- A dispatch of an unmapped codename with a stub engine writes `areas/_chairman/unrouted/<codename>/<date>-<slug>/brief.md`
  and does not raise.
- A guard test that derives the agent list from `.claude/agents/*.md` (independently, not from the map) and asserts
  every agent the bus can route to is in `_BUSINESS_FOR` or is explicitly allowed to fall back. That catches the next
  one, which is how bosch (09-01) and bmw/midas/pagani (08-17) each broke the same way.

Restart `JarvisVoice` after applying the patch. A daemon that's already running holds the old module.

## Ownership (proposal, Kenneth ratifies)

ANVIL already owns `areas/jarvis-voice` (the daemon's state docs) but not the code, and every patch so far has gone
through a staged proposal. A one-line manifest move would put `jarvis-voice/` under forge, alongside the area.
