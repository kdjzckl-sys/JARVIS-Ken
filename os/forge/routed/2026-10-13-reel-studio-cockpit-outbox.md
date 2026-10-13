# Routed brief: show Reel Studio packets in the cockpit /reels pane (the phone surface)

From: ANVIL (forge), 2026-10-13. For: Kenneth / JARVIS. `registry.py who jarvis-ui` says "owned by nobody", so the owner has to be named before anyone edits it; ANVIL can build it once it is, and stark would do the build.

## Why

Kenneth's ask: the publish step should take under a minute and be delivered where he will see it on his phone. The candidate surface is the cockpit `/reels` pane over Tailscale (`http://pf5j1vpp.tailbd7b13.ts.net:8080/`). Today it reads ONE root, `jarvis-ui/apps/web/lib/reels.ts` `getQueueDir()` = `areas/reels/queue`, so it cannot see a studio packet in `os/forge/reel-studio/outbox/<id>/`.

What exists now, without this patch:
- `os/forge/reel-studio/outbox/index.html`, rebuilt on every packet: video, keyword, caption and first comment with copy buttons, the register line. It opens from the box, and ANVIL published the verification copy as a private claude.ai artifact, which opens in the Claude app on the phone.
- The artifact cannot hand the mp4 to the phone's camera roll (the viewer blocks downloads), so posting from the phone still needs the file. That is the gap this patch closes.

## The change (read-only, additive)

1. `lib/reels.ts`: a second, fixed root `STUDIO_OUTBOX = <vault>/os/forge/reel-studio/outbox` (never from request input, same rule as REELS_DIR). A `listStudioPackets()` that reads `*/packet.json` (fields: id, brand, lane, platform, hook, keyword, caption, first_comment, register, posted, gates.passed/total) and skips any folder whose name fails `^[a-z0-9][a-z0-9-]{2,90}$`.
2. `app/api/reels/route.ts`: `?source=studio` returns those packets. `app/api/reels/[id]/video/route.ts`: `?source=studio` streams `outbox/<id>/reel.mp4` (and `cover.jpg`) with the same id validation and path-containment check the queue route uses, and `Content-Disposition: attachment` on a `?download=1` variant so the phone can save it.
3. The pane: a "Studio" tab listing unposted packets first, each with the video, Download, Copy caption, Copy first comment, the keyword, and the register line. No write action at all: posted state comes from `packet.py sync`, which reads the real performance stores.

## Gate

The new file-serving path goes to ultron before it is built into the prod cockpit (path traversal on `[id]`, symlink escape out of the outbox). Then one `next build` of the :3001 cockpit (dev builds `.next-dev`; a torn `.next` 500s `/api/status`).
