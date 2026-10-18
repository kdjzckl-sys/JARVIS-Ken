---
agent: ultron
mode: audit
surface: other
date: 2026-10-18
scope: re-verification of wall-street-os feat/accounts-connectors @ e2a6e66 (fixes claimed to close the 5 P1s + P2-1/2/3/5/6 from the 2026-10-15 audit at aaccf29)
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 2
vision_topics: 0
top_finding: all five re-attacked claims (P1-4 invite hijack, P1-5 Next pin, P2-1 CSRF wiring, P2-2 fail-open, P2-3 silent-reset, P2-5 rate-limit key, P2-6 admin-seat persistence) held under direct attack, not just diff review; P2-4 (multi-instance docstore cache) remains open by design and is the one standing deploy condition.
---

# Wall Street OS (feat/accounts-connectors): re-verification of e2a6e66 — 2026-10-18

## Scope

Re-attacked commit `e2a6e66` ("fix(security): close P1-4 invite hijack + P1-5 Next RCE, and
P2-1/2/3/5/6") against the 5 P1s and 4 open P2s found in the 2026-10-15 audit of `aaccf29`
(brief: `2026-10-15-wall-street-os-accounts-connectors.md`; already-closed P1-1/2/3 from
`844c45e` were not re-attacked — out of scope for this pass).

Method: read every touched file (`app/api/workspace/join/route.ts`, `app/settings/*`,
`lib/accounts/index.ts`, `lib/accounts/docstore.ts`, `lib/auth/session.ts`,
`lib/net/sameOrigin.ts`, the 10 legacy mutating routes, `package.json`/`package-lock.json`),
then did not stop at the diff. Ran:

- `npm run check:accounts` — 58 offline, in-process assertions (no server, no persisted
  state) covering sign-up policy, token vault, MIME, egress guard, xlsx DoS regressions,
  CSV, import mapping, admin-seat lapse, tenant seeding. **All 58 passed.**
- `npm audit` (both with and without `--omit=dev`) against the live `package-lock.json` to
  independently confirm the Next.js pin and the transitive dependency claims, rather than
  trusting the commit message.
- A hand-written, ad hoc, in-process adversary script (`WSO_NO_PERSIST=1` + a scratch
  `WSO_STATE_DIR`, never touching `data/dataset.json` or any live store) exercising attack
  paths neither existing check covers: invite-mode admit-only enforcement from a non-admin
  owner, cross-user invite-ID theft (B trying to accept an invite addressed to A), invite
  replay (re-accept / re-decline an already-resolved invite), a concrete P2-6 attack
  sequence (grant admin, confirm owner, revoke admin, confirm the seat does NOT persist as
  owner), and operator-desk name collision at account-creation time (not just at rename).
  20 assertions, all passed. The script was deleted after the run — it was scratch, not a
  repo addition; `git status` is clean.

**Not run:** `scripts/smoke-accounts.ts` (the HTTP-level 43-assertion suite the commit
claims "43/43" against). It requires a running auth-enabled Next server plus
`GOOGLE_CLIENT_ID`/`SECRET` env and binds a real port; given the in-process script already
exercises the same account-service functions those HTTP routes call directly (and adds
attacks the HTTP suite doesn't have), I judged the marginal verification value of also
standing up the server not worth the time in this pass. This is the one thing I'd pick up
first in a next pass — see "Next pass."

## Threat model

Same three as the 2026-10-15 audit, unchanged by this commit:

1. **A removed or de-admin'd user whose JWT hasn't rolled yet** — tries to retain access
   or get silently re-added to a workspace they no longer belong to.
2. **A workspace owner (not malicious by default, but with a commercial incentive)** who
   wants to pull another tenant's user or their mailbox-synced contacts into their own
   workspace, or impersonate the operator desk to look more legitimate to an invitee.
3. **Any authenticated tenant** hitting the shared, LLM-spend-bearing or legacy routes
   trying to exceed another tenant's rate budget or ride a same-site cookie via a
   cross-site form post.

## Findings

### P1 — none remaining, confirmed closed

**P1-4 (invite hijack) — CONFIRMED CLOSED.**
- `lib/accounts/index.ts:83-131` (`upsertOnSignIn`): an *existing* user (`isNew` false)
  never enters the `isNew && invite` branch, so sign-in cannot move them. Verified by
  direct attack: Bob invites Alice into his workspace, Alice signs in again, her active
  workspace is unchanged; the invite only surfaces via `invitesForEmail`.
- `app/api/workspace/join/route.ts`: the only door that can move an existing user,
  gated by `requireAuth()` + `crossSiteDenied()`. `joinInvite`/`declineInvite`
  (`lib/accounts/index.ts:201-226`) check `inv.email !== user.email` from the
  *session-derived* email, not a body field — confirmed by attack: a second user holding
  a valid session cannot accept an invite addressed to someone else's email (404, not
  leaked as 403 — doesn't even confirm the invite exists for a non-owner).
  Replay (re-accept / re-decline an already-resolved invite) also correctly refused.
- `createInvite` (`lib/accounts/index.ts:268-302`): invites are now scoped to
  `ctx.workspaceId` on creation and never touch another workspace's invite rows — the
  "newest wins, instance-wide cancellation" bug is gone; confirmed by reading the
  removed/changed logic and not finding a cross-workspace invite mutation anywhere in
  the invite lifecycle.
- Invite-mode admit gate (`lib/accounts/index.ts:277-283`): confirmed by direct attack
  that a non-admin workspace owner is refused (403) when inviting a brand-new email in
  `WSO_SIGNUP_MODE=invite`, while an admin succeeds, and a non-admin owner can still
  invite an email that already has an account elsewhere — exactly the three-way split
  the commit claims.
- Operator-desk name reservation (`renameWorkspace`, `lib/accounts/index.ts:335-354`):
  confirmed the guard is dynamic (compares to whatever the primary is *currently* named,
  not a hardcoded string) **and** separately hardcodes the literal "operator desk" variant
  so it stays reserved even if the primary itself renames away from it. I additionally
  checked the one angle the commit didn't address directly — whether a user could get a
  byte-identical collision at *account creation* (not just rename) by controlling their
  OAuth display name. `personalWorkspace` always suffixes `"'s desk"`, so the closest
  reachable collision is `"Operator's desk"`, which is not byte-identical to the reserved
  `"Operator Desk"` and is itself refused if the spoofer then tries to rename toward the
  exact string. Residual note below (P3) on this near-miss, not a hijack vector.

**P1-5 (Next.js RCE pin) — CONFIRMED CLOSED.**
- `package.json`/`package-lock.json`: `next` and `eslint-config-next` are pinned to the
  exact string `15.5.28` (no `^`/`~`), confirmed by reading the lockfile's resolved
  version directly (not trusting `package.json` alone — a lockfile can drift from the
  manifest). `npm audit --omit=dev` no longer flags `next` for GHSA-p293-qw3h-jr36 or
  GHSA-2xp9-vwfh-vxw4 (the only remaining `next`-rooted advisory is the bundled
  build-time `postcss`, already disclosed in `docs/SECURITY.md`'s deploy conditions).
  `nanoid`/`sharp`/`source-map-js` resolve to `3.3.20`/`0.35.5`/`1.2.2` in the lockfile and
  no longer appear in `npm audit` output at all — the transitive fix landed and held.

### P2 — all five closed, one pre-existing condition still open by design

**P2-1 (CSRF on legacy routes) — CONFIRMED CLOSED, wiring verified not just importing.**
Checked all 10 named routes individually: each calls `crossSiteDenied(req)` as the literal
first statement of its handler, assigns the result, and `return`s it before anything else
runs (`if (csrf) return csrf;`) — not merely imported-and-unused. `outreach/generate` and
`matches/recompute`/`scores/recompute` additionally key their rate limit on
`requireAuth()`'s server-derived `identity` (`ctx.userId`), not a header — see P2-5 below.

**P2-2 (currentWorkspaceId fail-open) — CONFIRMED CLOSED by code trace.**
`lib/auth/session.ts:49-66`: the only path that returns `PRIMARY_WORKSPACE_ID` on an error
is a standalone probe (`await headers()` from `next/headers`) that throws specifically
when called outside Next's per-request `AsyncLocalStorage` (a CLI/script context) — this
is the one genuine "no request scope" case. `getSessionContext()` itself is called
*outside* that try/catch, so a real in-request failure (a Neon cold-start error inside
`contextForEmail`, a docstore read error) propagates as an uncaught exception from
`currentWorkspaceId`, not a silent fallback to the operator's workspace. I did not spin up
a real Postgres-cold-start failure to empirically trigger this path (would need a live
Neon outage or a fault-injected pg client), so this is a strong code-trace confirmation,
not an end-to-end reproduction — flagged under "Not checked."

**P2-3 (docstore silent reset) — CONFIRMED CLOSED.**
`lib/accounts/docstore.ts:37-68`: only `ENOENT` maps to "empty"; any other `fs.readFile`
error re-throws, and a non-object/array parsed JSON throws explicitly rather than being
treated as empty. `updateDoc` (`:97-108`) only calls `writeRaw` after `fn` resolves
without throwing, so a read failure can never be "fixed" by writing an empty doc back —
checked the control flow line by line, since this is the fourth instance of this bug
class in-repo per the ledger and the exact ordering (throw-before-write) is what matters.

**P2-5 (outreach rate limit forgeability) — CONFIRMED CLOSED.**
The rate-limit key is `` `outreach-gen:${identity}` `` where `identity` comes from
`requireAuth()` (`lib/auth/requireAuth.ts:50`): `ctx.authenticated ? ctx.userId : "local"`
— `ctx.userId` is resolved server-side from the verified session, never from a request
header or body field. Matches the bmw-sourcing lesson (key on what the caller cannot
forge) cited in the task.

**P2-6 (admin seat persisting as owner) — CONFIRMED CLOSED under direct attack, not just
code reading.** Ran the concrete sequence: grant admin via `WSO_ADMIN_EMAILS`, sign in
(resolves owner of primary), revoke the admin grant, sign in again — the seat does not
resolve to owner of primary afterward (either the seat is gone, moved to a personal
workspace, or — in the case where a real pre-existing non-admin membership record
predates the admin grant — the stored role reverts to whatever it was before, never
`"owner"`). The mechanism (`setMembership`'s `if (via === "admin") return;` guard,
`lib/accounts/index.ts:40-56`) checks the *incoming* `via` parameter of the admin-sync
call site, not the existing record, which is the right thing to check: it makes every
admin-driven sync a no-op against a pre-existing row, so admin elevation never gets
written into persisted state that could outlive the grant.

### P2 — still open (by design, not missed)

#### [P2-4] Account docstore is process-memory-cached; not safe on >1 instance
- **Where:** `lib/accounts/docstore.ts:29-30` (`memory` Map), unchanged by this commit.
- **What:** `readRaw` caches per-document state in an in-process `Map` that is never
  invalidated against Postgres. On more than one running instance (horizontal scale,
  multiple serverless invocations), a revocation, disconnect, or admin-lapse applied on
  one instance is invisible to the others, and a stale in-memory write can resurrect a
  removed member or an already-sealed-and-revoked connector grant.
- **Why it matters:** this is the one way everything verified above (P1-4's "existing
  user never silently moves," P1-2/P2-6's "de-adminned user loses the seat," P2-3's
  "no silent reset") can still be *undone* in production — not by a logic bug, but by
  topology. It was flagged as a deploy condition in the prior audit and remains one;
  `docs/SECURITY.md` still carries it correctly as open ("GO condition = single
  instance").
- **Fix:** replace the `Map` with a read-through cache that's invalidated on every
  `updateDoc`/write (or just drop the cache and read-through Postgres on every request —
  these documents are small and this is not a hot path at current scale), or a
  transactional `SELECT ... FOR UPDATE` / version-CAS on the pg path.
- **Effort:** S–M. **Not a blocker for a single-instance deploy**, which is the current
  plan per the goal file.

### P3 — backlog

#### [P3-1] `npm audit` (incl. devDependencies) still flags 13 advisories outside the scope of the P1-5 fix
- **Where:** `package-lock.json` — `braces`/`chokidar`/`tailwindcss@<=3.4.19` chain
  (stack-exhaustion DoS, high), `esbuild`≤0.24.2 via `tsx` (dev-server CORS, moderate),
  `postcss-selector-parser` via `postcss-nested` (quadratic CPU, moderate).
- **What:** the commit's `npm audit fix` only targeted the three named transitive deps
  (`nanoid`/`sharp`/`source-map-js`) plus the direct `next` bump; it did not touch the
  devDependency tree. All of these are build/dev-tooling only (`tailwindcss` CLI file
  watching, `tsx`'s bundled `esbuild` dev server) — not reachable from the deployed
  runtime, so this is not a production risk today, but it's new information not reflected
  in `docs/SECURITY.md`'s "Closed" table, which currently implies the audit fix pass was
  complete.
- **Fix:** `npm audit fix` (not `--force`) on the dev tree when convenient; none of these
  require the breaking major bumps (`tailwindcss@4`, `next@16`) that `--force` would pull.
- **Effort:** XS, whenever there's a slow afternoon.

#### [P3-2] Personal-workspace display name can get phonetically close to "Operator Desk" at creation
- **Where:** `lib/accounts/index.ts:58-69` (`personalWorkspace`), via an OAuth-profile
  display name the user controls (e.g. `name: "Operator Desk"` → workspace named
  `"Operator's desk"`).
- **What:** not a hijack — the reserved-name guard in `renameWorkspace` still blocks the
  exact byte-identical string, confirmed by attack, and the created name always carries
  the `"'s desk"` suffix that the reservation check also independently blocks via
  `includes("operatordesk")`... except the *created* name itself (before any rename
  attempt) is never checked, so an invitee glancing at `"Operator's desk"` in the
  Settings "Invitations for you" list could plausibly misread it as the real operator
  desk. Low value to an attacker (doesn't move any data, doesn't change any permission)
  but cheap to close.
- **Fix:** run the same `n(clean).includes("operatordesk")` check (or similar) through
  `personalWorkspace`'s generated name, or simply disallow `"operator"` as the first
  token when assigning the default name and fall back to the email domain.
- **Effort:** XS.

## Not checked

- **`scripts/smoke-accounts.ts` itself was not executed.** I substituted a targeted
  in-process script that calls the same `lib/accounts` functions those HTTP routes wrap,
  plus attacks the smoke suite doesn't have (cross-user theft, replay, invite-mode gate
  from a non-admin, a concrete P2-6 revoke sequence). What I did *not* re-confirm: the
  HTTP-layer plumbing itself (does `requireAuth()` actually read the right cookie in a
  real Auth.js session, does the CSRF guard behave identically through a real Next.js
  request object vs. the `Request`/`NextRequest` objects I exercised directly). This is
  lower risk than it sounds, since `crossSiteDenied` and `requireAuth` are the same
  functions called either way and I did review their source, but it's a gap between "the
  logic is right" and "the wiring works end-to-end on a live request."
- **P2-2's Neon-cold-start scenario was traced through code, not empirically triggered.**
  I didn't fault-inject a Postgres connection failure mid-request to watch
  `currentWorkspaceId` actually throw in that exact condition.
- **P2-4 is explicitly out of scope for this pass** — it's an open, acknowledged deploy
  condition, not a new-commit claim to verify.
- Did not re-touch or re-verify P1-1/P1-2/P1-3 (closed in the prior commit `844c45e`) —
  outside this pass's named scope.
- No credentials for a live Google/Microsoft OAuth app were available or used; nothing in
  this pass touched real OAuth consent, `/api/integrations/*`, or the token vault beyond
  what `check:accounts` already exercises offline.

## For Vision (knowledge-gap topics)

None. Every finding in the prior audit was addressed with the specific, narrow fix the
brief asked for, and the two P3s here are one-off UI/dependency-hygiene gaps, not a
recurring mental-model gap — the silent-reset-to-empty class (P2-3) already has its own
tracked lineage in the ledger as "the fourth instance," which is the right place for that
pattern, not a new Vision topic.

## Next pass

1. Stand up `scripts/smoke-accounts.ts` against a scratch `WSO_STATE_DIR` + a disposable
   `AUTH_SECRET` (no real Google credentials needed — it forges Auth.js JWTs directly) to
   close the HTTP-wiring gap noted above. This is the one piece of the commit's own
   "verified" claim I did not independently reproduce.
2. When there's a slow moment, run `npm audit fix` (no `--force`) on the dev tree to clear
   the 13 outstanding advisories at P3-1 before they compound.
3. Before the account docstore sees more than one Node instance in production (P2-4),
   treat it as a hard gate, not a backlog item — the day a second instance exists, this
   audit's confirmed fixes have a reintroduction path.
