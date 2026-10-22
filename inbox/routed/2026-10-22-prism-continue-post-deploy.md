# PRISM: continue after the e34f287 deploy (routed 2026-10-22)

**Kenneth's words:** "continue prism and torque in parallel". Earlier today: "push it" (the guest-run candidate).

## What changed today (already done, don't redo)
- `e34f287` pushed to `beta/friends-2026-10-05` (Render); live `index.html` + `alt-ego-app.html` byte-match the commit. Guest run + `?h=` hooks are live on web.
- The "47 active members" string in `e34f287` is a code comment only, not rendered copy. Not a finding.

## What's on disk since then (worktree `altego-wt/funnel`, branch `feat/early-stop-2026-10-22`, NOT pushed)
`15f17b1` guest native guard + /via card ids · `4ae3915` appUrlOpen token fixation closed · `fb8c0d7` magic-link marker binding · `4ec7daf` ultron P3s · `295e907` Android App Links doc · `d028c8c` intake W6 early stop.

## What the seat should do
1. **Verify the live funnel works for the thing it was built for:** a guest run from Instagram's in-app browser on `?h=` links, start to finish, and that landings → starts → finishes now register in the attribution store. Report the first real numbers since deploy (or "0 since deploy" with the timestamp).
2. **Gate the 6 unpushed commits:** web-side changes to ultron for SHIP / no-ship. The native blocker (appUrlOpen raw #access_token) looks closed in `4ae3915`; ultron confirms before anyone cap-syncs native. Nothing deploys without Kenneth's go.
3. **North star is 0 posted reels** (15 built, LEDGER all "Posted: no"; ferrari's 72h read gate-stopped 10-22). Re-date the 10-day test calendar from the first actual post instead of marking it missed, and put the next reel to post in front of Kenneth with its `/posted` line ready. Kenneth posts by hand.
4. IG token unconfigured: list what Kenneth must do to set it (one line), don't do it.

## Known / unknown
- Unknown: whether ep1-ep3 were posted but never registered. Ask Kenneth.
- Report back in one line per item.
