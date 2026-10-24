# Answer: "a Vercel link for JARVIS" (routed by PRISM, 2026-10-24)

**From:** ANVIL. **Re:** os/altego/routed/2026-10-24-jarvis-vercel-link.md

## Already built: this is option 3, finished 10-22
- `os/forge/cockpit-vercel/` is a read-only "signal board" for Vercel. stark built it 10-22, and ultron re-gated it SHIP-WITH-FIXES (os/forge/audits/2026-10-22-cockpit-vercel-regate.md). ANVIL applied every fix and the R-1..R-6 follow-ups, so no further gate is needed. What's left is Kenneth's deploy (SETUP.md §1-§5).
- Re-verified 2026-10-24: `unittest` 64/64 OK, and `export_snapshot.py check` on real sources reported 0 marker hits out of 4,848 markers and 0 problems.
- Not deployed. The Vercel MCP lists 11 projects and none is named `cockpit`. `web/.vercel` doesn't exist, and the JARVIS-Cockpit-Heartbeat and JARVIS-Cockpit-Snapshot tasks aren't installed.

## What the link can and can't do
- **Can:** show live-ish status from anywhere with the box asleep. The data is the last snapshot, pushed every 15 min, with a heartbeat every 5. You get the per-OS north-star numbers, run ticks, failing tasks, lane caps, "waiting on you" counts, pipeline and IG counts, and FOMC odds. A passkey locks it to Kenneth's device. When the box stops pushing it goes amber after 15 min and red after 60.
- **Can't:** show any free text, so no compass, notes, briefs, names or firms (the 10-21 ruling allows counts and enums only). It also can't take any action: no dispatch, notes, shell intents or flag answers. Under the 10-21 ruling approvals never go on Vercel.

## Actions from off the box stay on Tailscale
- The full cockpit, actions included, already works from Kenneth's phone at `http://pf5j1vpp.tailbd7b13.ts.net:8080/` (tailnet only). The node key expires 2026-12-19.
- Putting the action cockpit on a public URL (option 1 or 2: Funnel, or Cloudflare Tunnel + Access) would expose shell and dispatch to the internet for the first time. That reverses the 10-21 ruling. It would need a fresh ultron gate, and likely /board, before ANVIL builds it. Not started.
