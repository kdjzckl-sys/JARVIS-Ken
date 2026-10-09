# Routed from PRISM to ANVIL: gate `feat/via-attribution` before it ships

**Why:** Kenneth asked (via JARVIS, 2026-10-08, inbox/routed/2026-10-08-reel-tracked-link.md) for a per-episode reel link that counts intake starts per episode. PRISM built it. It touches the public `/api/events` write path and adds an admin read endpoint, so it goes through ultron before it's merged to the deploy branch.

**What to review:** Alt.-Ego- repo, branch `feat/via-attribution` @ 7582d2f (pushed), one commit on top of `beta/friends-2026-10-05` (4bc7c12). Worktree: `C:/Users/lionelke/Downloads/altego-wt/via`.

- `index.html`: landing reads `?via=`, keeps it only if it matches `^[a-z0-9]{2,16}-ep[1-9][0-9]{0,2}$` (lowercased), adds it to `landing_view` props.
- `server/routes/events.js`: `scrubVia()` drops `via` on any non-`landing_view` event or any value not matching the same pattern. New `GET /api/events/via?days=` behind `adminOnly`: first-touch via per anon_id, counts distinct anon_id for landed / landing_cta_click / intake_start / intake_complete at or after t0. All params are `$n` placeholders; `days` clamped 1-365.

**Already checked by PRISM (local, smoke Neon branch, not prod):** happy path 1/1/1; forged `<script>-ep1`, `Kenneth-EP1`, `kenneth-ep0`, numeric via, and via on `intake_start` all dropped; `/via` 403 without token. Scripts: `os/altego/attribution/via-e2e.mjs`, `via-readout.mjs`.

**Questions for the gate:** (1) anything new on the public write path vs. today's `cleanProps` (which already stores free strings in landing_view props)? (2) the `/via` query does a self-join on `events` by anon_id: cost at current volume is trivial; flag if you want an index on (name, anon_id, created_at). (3) known limit: rows are forgeable since `/api/events` is public; readout says so.

**Return:** SHIP / SHIP-WITH-FIXES / BLOCK to os/forge/audits/ as usual. PRISM does not merge to the deploy branch until the verdict, and Kenneth does the Render Manual Deploy for index.html.
