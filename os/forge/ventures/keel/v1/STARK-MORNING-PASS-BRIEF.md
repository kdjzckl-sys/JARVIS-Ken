# stark brief: Keel v1 morning pass (2026-11-07)

Kenneth approved this pass on 2026-11-07 ("yes" to: the P2 fix, the four P3s, the Vercel Schedules switch, ultron re-check after).
Source of every fix spec: `os/forge/audits/2026-11-07-keel-phone-deploy-gate.md` (§Findings, lines 164-270). Read it first; the
code there is ultron's suggested shape, not a paste-in. You build it, test it and pin it. You do NOT certify it: ultron re-gates.

## Scope, in order

1. **P2-1 (blocks DEPLOY-READY step 3).** `scripts/publish-repo.mjs`:
   - `parseRemote` parses the three host-anchored GitHub forms only; `kdjzckl-sys/keel-app` is the one allowed repo,
     `kdjzckl-sys/keel` is refused by name.
   - Check EVERY URL git will use: `get-url origin` plus `get-url --push --all origin`. Refuse unless all pass.
   - A target that exists, is not a repo and is not empty: stop. After `git add -A`, the index must equal the tracked file
     list or nothing is committed.
   - `secretPath`: `*.env`, `.env.*` (not `.env.example`), `.dev.vars*`, any `.wrangler/` part.
   - `CONTENT_RULES`: `GOCSPX-`, postgres URL with a password, `npg_`.
   - `keel/v1/.gitignore`: `.env.*`, `!.env.example`, `*.env`, `.dev.vars*`, `.wrangler/`. Confirm with `git check-ignore`
     (read-only) that `keel-prod.env`, `deploy/cron-worker/.dev.vars` and `.wrangler/x` are ignored.
   - Tests for each case (evil-host URL, notgithub.com, file:// lookalike, a pushurl to `kdjzckl-sys/keel`, non-empty non-repo
     target, keel-prod.env, .dev.vars, GOCSPX-, npg_, postgres-with-password). One mutant each for the host anchor, the
     push-URL check, the non-empty-target stop and the staged-index check.
2. **P3-1.** `Console.tsx` poll: skip the 30 s interval check after 10 min with no `pointerdown`/`keydown`/`touchstart`.
   Focus and visibilitychange still check at once (G3 must still hold: re-run the phone-sync tests). Test + mutant.
3. **P3-2.** `POST /api/auth/signout-all` (same-origin, session-checked, revokes every live session for the user, clears
   the cookie) + a "Sign out everywhere" control in Settings > Devices. Remove copy becomes honest: "...until that device
   opens Settings again. Lost the phone? Sign out everywhere." Tests: cross-origin refused, no session refused, other user's
   sessions untouched (RLS / user_id scoping), cookie cleared. Mutants on the user_id predicate and the origin check.
4. **Vercel Schedules replaces the Cloudflare Worker as the 15-minute trigger.**
   - **Verify first.** Before writing any config, confirm the exact `vercel.json` field names, the Hobby limits and the auth
     header behaviour against Vercel's current docs (WebFetch vercel.com/docs only). ANVIL's 11-07 research said: a
     `schedules` block, `*/15` allowed on Hobby with up to 15 min jitter, 5,000 runs per period, the Bearer CRON_SECRET header
     sent on each run. If the docs disagree, the docs win; write what you found in BUILDLOG and stop on item 4 if Hobby
     can't do `*/15`.
   - `/api/cron/worker` keeps its Bearer check and its maxDuration 60. It answers the scheduler `{ ok }` only (no counts):
     this also closes the privacy half of P3-3.
   - `deploy/cron-worker/` stays in the repo as an UNDEPLOYED fallback. README says so at the top. Raise its abort from 55 s
     to 70 s so it outlives the route's 60 s.
   - `privacy.md`: drop Cloudflare as a processor (it receives nothing now). If the Worker is ever deployed, the line comes
     back with "a status code, never mail, names or addresses".
   - Tests: the route still 401s without the bearer, returns `{ ok }` with it, and leaks no count fields. Mutant on the bearer
     check (already exists: confirm it is still RED).
5. **P3-3 (rest).** DEPLOY-READY: step 8 says mark every Vercel variable Sensitive; the step that last reads `keel-prod.env`
   ends with "delete keel-prod.env". Step 10 (wrangler) is rewritten as "confirm the schedule in the Vercel dashboard and one
   logged run", with the Worker steps moved to an appendix marked fallback. prod-env.mjs prints the delete reminder.
6. **P3-4.** prod-env.mjs writes the ISRG Root X1 + X2 bundle, both SHA-256 fingerprints checked, `PEM_CERT_RE` still
   passes. Add "TLS error on connect = check Neon's chain first" to the DEPLOY-READY section 5 runbook. Test: a bundle with a
   wrong fingerprint is refused.

## Box rules (same as WF1)

- `py -3 -I os/forge/bench/preflight.py --json` before every heavy step. Exit 4 = HOLD: stop and report the numbers.
- Take the shared lock (`mkdir "$LOCALAPPDATA/jarvis/heavy.lock"`) for tsc / vitest / next build / mutation runs, release it
  after. Heavy steps in chunks of 8 minutes or less. Never touch the render agent's PAUSE file.
- No `npm install`. No git writes (read-only git like check-ignore is fine). No network to Neon, Vercel, Cloudflare, Google or
  GitHub (WebFetch of vercel.com/docs for item 4 is the one exception). Never print a secret value.
- Never run wrangler. Never create an env file inside the JARVIS keel folder.
- Mutants run on temp copies only, with `scripts/mutation-check.mjs --baseline`.
- Write only inside `os/forge/ventures/keel/v1/`.

## Done means

tsc 0 · vitest all green (was 312/312; report the new count) · next build green · mutation-check --baseline: every mutant
caught (was 186/186) · bundle scan clean · phone-sync tests green · one BUILDLOG entry with the numbers and what you could not
verify. Then hand back to ANVIL for ultron's re-gate. Do not call any of this secure.
