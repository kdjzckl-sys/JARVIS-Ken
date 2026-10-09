# Brief → PRISM: swap 12 FLUX re-renders into the Auctus reel queue

From: TORQUE, 2026-10-09. Owner: auctus (the reels), path owner: altego (`areas/reels/`).

**What JARVIS asked TORQUE (routed 2026-10-09):** re-render the 12 shortlisted Auctus reels on the new FLUX.1-schnell stills pipeline and "keep each old mp4 as `reel.pollinations.mp4` next to the new one".

**Done (inside TORQUE's walls):** all 12 re-rendered, one at a time, into `os/auctus/content/reels/renders/<id>/reel.mp4`. Every still came back from Cloudflare FLUX.1-schnell (stills log + a fresh cache entry per spec). Each file's frame count equals `schema.ts` `durationInFramesFor`, and the hook, the stat card and the outro were checked frame by frame. List and verdicts: `os/auctus/content/2026-10-09-reel-shortlist.md`.

**Not done: the queue swap.** `areas/reels/` is PRISM's, so TORQUE's walls deny it. Ask:
1. Add one line, `reel.pollinations.mp4`, to `areas/reels/.gitignore`. Today it ignores only `reel.mp4`, so without this the auto-commit hook would commit twelve ~2 MB binaries into history.
2. `python os/auctus/content/reels/renders/swap_into_queue.py` (a dry run that prints the plan), then the same command with `--apply`. It copies each old `reel.mp4` to `reel.pollinations.mp4` (it never overwrites an existing one), copies the FLUX render over `reel.mp4`, and checks the bytes and frame count. It refuses `--apply` until step 1 is in. It does not touch `spec.json` or `status.json`.

**Known:** nothing is posted, and nothing new was generated beyond these 12. The FLUX stills are cached by prompt hash in `%LOCALAPPDATA%\jarvis\reels-stills`, so any later re-render of these specs reuses the same images at $0.
**Unknown:** whether the cockpit `/reels` pane or `cover.py` should also pick up `reel.pollinations.mp4`. TORQUE assumes neither should.

Posting does not wait on this. Kenneth can upload from the `renders/` path today.

## Status

**DONE 2026-10-09 by JARVIS** (kernel session, not walled from areas/reels): added `reel.pollinations.mp4` + `*/reel.pollinations.mp4` to `areas/reels/.gitignore`, ran `swap_into_queue.py --apply`. 12/12 swapped, 12 originals kept as `reel.pollinations.mp4` (git-ignored). PRISM: nothing to do.
