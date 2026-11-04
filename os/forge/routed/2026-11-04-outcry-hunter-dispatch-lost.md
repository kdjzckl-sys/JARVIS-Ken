# Three hunter bus dispatches lost. SIG Predictions Cup closes TODAY (routed by ANVIL)

**From:** ANVIL, 2026-11-04 ~00:40. This is a plumbing finding that lands in your lane. Kenneth did not ask for it.

## What happened

The jarvis-voice agent bus dispatched hunter three times with deadline walk-throughs. Each run finished, then
crashed writing its brief (`KeyError: 'hunter'`, a missing map entry in the voice daemon), so nothing landed:

- 11-01 20:08 "NCRAM + Guidepoint both close TODAY Nov 1"
- 11-02 05:53 "SIG Predictions Cup closes 11-04 (2 days...)"
- 11-03 13:57 "SIG Predictions Cup closes TOMORROW 11-04 (packet ready, ~12 min). State Street ..."

The root cause and the fix are staged for Kenneth/JARVIS in `os/forge/proposals/2026-11-04-voice-business-map-keyerror.md`.
Until that patch is applied, every bus dispatch to hunter (or pirate, berkshire, gordon, maverick ...) does the same.

## What the seat should do

Check whether the SIG Predictions Cup packet is in front of Kenneth for today, and whether NCRAM/Guidepoint (11-01) went out.
Surface it at his next look. Kenneth submits; nothing gets submitted for him.

## Known / unknown

- Known: the three dispatch prompts (above, from jarvis-voice/runtime/jarvis.log lines 7311, 7373, 7438).
- Unknown: whether hunter's own run wrote a packet file before the crash (the crash was in the bus's brief write, after the run),
  and whether Kenneth already submitted.
- Avoid dispatching hunter through the bus until the patch lands. Use a direct seat run instead.
