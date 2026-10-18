---
agent: ultron
mode: audit
surface: other
date: 2026-10-15
scope: Wall Street OS feat/accounts-connectors (aaccf29 vs master) — multi-tenant accounts, admission, tenancy, OAuth connector grants + vault, import/export, CSRF; 3 P1 fixes committed locally as 844c45e
p0_count: 0
p1_count: 5
p2_count: 6
p3_count: 7
vision_topics: 4
top_finding: Any workspace owner can silently pull an existing user into their workspace on that user's next sign-in, then read the user's imports and synced mailbox replies (open, needs a product decision)
---

# Wall Street OS accounts + connectors: security audit, 2026-10-15

## Verdict

**CONDITIONAL GO.** Fine for the single operator plus trusted admins in `invite` mode, on one long-lived non-Windows instance, once Next.js is on the patched 15.5.x line. **NO-GO for `WSO_SIGNUP_MODE=open`, or for inviting anyone you would later remove,** until P1-4 (invites) is fixed.

Three P1s were fixed on the branch as **844c45e**. Each has a regression test, and the tenancy tests were confirmed to fail against the old code. The commit is local only and was not pushed.

## Scope

The scope was `git diff master...feat/accounts-connectors` (69 files, +4790/−240), read in full on these paths: admission (`lib/accounts/policy.ts`, `lib/auth/config.ts`, `session.ts`, `requireAuth.ts`, `middleware.ts`), the account service and docstore, tenancy (`lib/db/store.ts`, the `localStore`/`pgStore` diff, migrations 0005/0006), connectors (`vault`, `oauth`, `http`, `providers`, `store`, `sync`, `mime`, `catalog`, all `app/api/integrations/**`), data in/out (`import`, `export`, `export/cloud`, `xlsx.ts`, `tabular.ts`, `importMap.ts`), workspace routes, `sameOrigin.ts`, and every pre-existing mutating route.

Measured, not just read: the zip-bomb and regex DoS were run against the real reader, before and after the fix. `npm audit --omit=dev` was run read-only. GitHub alerts were checked: Dependabot, code scanning and secret scanning are all **disabled** on `kdjzckl-sys/wall-street-os`.

No credentials were used, nothing ran against a live server, nothing was pushed, and nobody was contacted.

## Threat model

1. **The removed insider.** Today's typical case is an intern or analyst Kenneth adds and later removes. Removal does not remove them from the platform. It makes them **owner** of a personal desk that holds a copy of the market book. This is the adversary for P1-2 and P1-4.
2. **The open-signup stranger.** Once `WSO_SIGNUP_MODE=open`, any verified Google or Microsoft account becomes an owner of its own workspace. This person is after the operator's deal lists (P1-1) or wants to take the shared instance down (P1-3).
3. **Opportunistic scanners** hitting `/_next/*` on a self-hosted Next 15.5.19 (P1-5).

## Findings

### P0: none

### P1: fix before multi-user use

#### [P1-1] FIXED: Every new workspace received a copy of the operator's private spreadsheet imports
- **Where:** `lib/db/localStore.ts` `cloneMarketBook` (was :147-161)
- **What:** A new workspace is seeded from the primary book on first load. The comment calls that book "all public records", but `importRecords` writes the operator's own spreadsheets into the same book: `co_imp_*` companies with the revenue and EBITDA figures from the file, and `source:"import"` contacts with name, email and phone. Each contact's `evidence` string also carries the operator's email.
- **Exploit:** Kenneth imports a client deal list into the operator desk. Every workspace created afterwards gets a permanent copy, and on the local backend that is every open sign-up and every *removed member* (removal creates a fresh personal desk). The smoke test's "import isolation" only checked that an import into workspace B stays out of A. It never checked primary → new workspace.
- **Fix (shipped):** the clone drops `co_imp_*` companies plus their signals, scores and matches, and drops every `source==="import"` contact, including one merged onto a public company. Five assertions were added to `check:accounts`, and three of them fail on the old code.
- **Not changed (product call):** contacts verified through the paid verify seam (`emailVerified:true`) are still copied to every tenant. Decide whether paid data is shared.
- **Effort:** XS

#### [P1-2] FIXED: A de-adminned user kept OWNER of the primary workspace indefinitely
- **Where:** `lib/accounts/index.ts` `contextForEmail` (:125-143); the lapse existed only in `upsertOnSignIn` (:98-101)
- **What:** `session.ts` promises that revoking an admin "takes effect on their very next request". It did not. The `via:"admin"` membership was pruned only at the *next sign-in*, and the Auth.js JWT rolls forward on use, so that sign-in may never happen. `isAdmin` went false, but `role:"owner"` on primary survived.
- **Exploit:** after removal from `WSO_ADMIN_EMAILS`, the ex-admin still reads and exports the whole operator book, removes members, and **creates `via:"invite"` seats for outsiders in primary**. Those seats do not lapse, so access stays even after the ex-admin's own session finally ends.
- **Fix (shipped):** `if (m.via === "admin" && !isAdminEmail(user.email)) return null;`. The next request gets a 401 or `NoWorkspaceError`, and re-sign-in moves them to a personal desk. Regression test added.
- **Effort:** XS

#### [P1-3] FIXED: Any authenticated user could hang or crash the whole instance with a tiny .xlsx
- **Where:** `lib/files/xlsx.ts` `unzip` (was :84-118) and `readXlsx` (was :270-303)
- **What (measured):**
  - (a) The 50 MB cap applied *per part*, and every part was inflated. The central directory can list 65,535 entries that all point at one 51 KB deflate stream. That file is 3.46 MB, under the 5 MB limit, and asks for ~3.3 TB of inflation. Eight entries measured 869 ms and 419 MB retained, so the process runs out of memory within seconds.
  - (b) Lazy `[\s\S]*?` regexes on unclosed elements are quadratic. A **494-byte** upload (40k unclosed `<row>`) took 4.8 s, the time quadruples each time the input doubles, and a 50 MB part never finishes. Inflation and parsing are synchronous, so every tenant stalls.
- **Fix (shipped):** an 80 MB budget across the whole archive on the bytes actually produced, a 4,096-entry cap, inflation of `.xml`/`.rels` parts only, duplicate names skipped, and an `indexOf` forward-only element and attribute scanner replacing every regex scan (also covers `firstSheetPath`). After the fix the bomb is refused in about 100 ms and the 40k-row case runs in 2 ms. Four assertions were added, including a shared-strings, rich-text and column-gap read, so real Excel files are covered and not only the writer's own output.
- **Effort:** S

#### [P1-4] OPEN: Invites let any workspace owner hijack users, and in invite mode removed members can admit anyone
- **Where:** `lib/accounts/index.ts` `createInvite` :196-197, `upsertOnSignIn` :103-111; `renameWorkspace` :242-251
- **What:** Three behaviours combine:
  - (1) `createInvite` revokes every open invite for that email **across all workspaces** ("newest wins"), so any owner can cancel Kenneth's pending invite and replace it with their own.
  - (2) On sign-in, an **existing** user with a pending invite is silently moved into the inviting workspace. There is no accept step.
  - (3) Owners can rename their workspace to anything, including "Operator Desk".
- **Exploit:** Kenneth removes Bob, who now owns a personal desk. Bob renames it "Operator Desk", imports a sheet of Kenneth's client contact emails, and invites Alice, Kenneth's analyst. On Alice's next sign-in she lands in Bob's workspace and sees a familiar name. Her imports and outreach go into Bob's book. When she reconnects Gmail there (grants are scoped per workspace) and runs reply sync, **every email from those client addresses (subject plus a 280-character snippet) is logged into Bob's timeline.** That is mailbox exfiltration with no access to Alice's account. In invite mode the same mechanism means any personal-desk owner can admit arbitrary emails to a "fail-closed" platform.
- **Fix:**
  - (a) Never move an existing user on sign-in. Show pending invites in Settings with an explicit **Join** button and confirm the workspace owner's email.
  - (b) Scope the newest-wins revocation to the inviting workspace: `if (i.email === email && i.workspaceId === ctx.workspaceId && ...)`.
  - (c) In invite mode, only admins (or primary-workspace owners) may create invites.
  - (d) Reserve "Operator Desk" and show the owner's email next to the workspace name.

  Not applied here because (a) changes product behaviour: inviting an existing user stops working until the Join UI exists.
- **Effort:** S–M

#### [P1-5] OPEN: next 15.5.19 is below the fix line for two critical RCE advisories (per npm audit)
- **Where:** `package.json` `"next": "15.5.19"`
- **What:** `npm audit` lists GHSA-p293-qw3h-jr36 (unauthenticated RCE on **Windows-hosted** servers, fixed in 15.5.24), GHSA-2xp9-vwfh-vxw4 (RCE in the Image Optimization API with AVIF, fixed in 15.5.24), and SSG/ISR cache poisoning plus several Server Action and rewrite issues fixed by 15.5.27/15.5.28. These advisories are newer than my reference knowledge, so I am relying on npm's database and have not verified exploitability myself.
- **Reachability:** `/_next/image` is excluded from the middleware matcher, so it is unauthenticated. There is no `public/` directory, no `next/image` usage and no `remotePatterns`, so the AVIF path looks unreachable. The Windows RCE is **P0 if the production host is Windows** (Kenneth's dev box is).
- **Fix:** `"next": "15.5.28"` (patch line, no major bump), then re-run build, `check`, `check:accounts` and the smoke test. I did not run `npm audit fix`, because that needs Kenneth's go-ahead.
- **Effort:** S

### P2: fix this month

#### [P2-1] Ten pre-existing mutating routes still have no Origin check
- **Where:** `pipeline/move`, `pipeline/activity`, `learn/outcome`, `outreach/generate/[id]`, `scores/recompute`, `matches/recompute`, `sourcing/run`, `buyers/source`, `mail/enqueue`, `advisory/*` (flag-off)
- **What:** All of these use `req.json()`, which ignores Content-Type, so a cross-site `<form enctype="text/plain">` can produce a valid body. Today **SameSite=Lax on the Auth.js cookie is the only control.** It holds against other sites but not against a same-site origin, such as a compromised or user-content sibling subdomain of the production domain.
- **Impact:** moving stages, poisoning outcome labels in the calibration layer, LLM spend, and admin-only SEC calls.
- **Fix:** change `crossSiteDenied(req: NextRequest)` to accept a plain `Request` (it only reads `url` and `headers`) and add `const csrf = crossSiteDenied(req); if (csrf) return csrf;` as the first line of each POST. The smoke test needs its Origin header on those calls.
- **Effort:** XS

#### [P2-2] `currentWorkspaceId()` fails open to the operator's book
- **Where:** `lib/auth/session.ts:239-244`
- **What:** `catch { return PRIMARY_WORKSPACE_ID; }` exists to cover "CLI, no request scope", but it catches every error. On the pg backend, a Neon error on a cold instance's first `readAccounts()`, or any throw from `auth()`, renders the **operator's book** to a non-admin. Every pre-existing route and page that calls `getStore()` with no argument goes through this path.
- **Fix:** detect request scope explicitly: `try { await headers(); } catch { return PRIMARY_WORKSPACE_ID; }`, then call `getSessionContext()` *outside* the try. All pages are `force-dynamic` today, so the static-prerender variant of this bug is not live, but this change also removes it.
- **Effort:** XS

#### [P2-3] Docstore treats any read error as an empty document, then persists it
- **Where:** `lib/accounts/docstore.ts:374-380`
- **What:** On Windows, EPERM or EBUSY from antivirus or OneDrive becomes `accounts = {}` or `connections = {}`. The next sign-in writes that back, which deletes all users, workspaces, invites and grants.
- **History:** this is the **fourth** in-repo instance of the "silent reset to {}" class (deals.json BOM, writeDeals, the /network cockpit).
- **Fix:** only `ENOENT` maps to empty; anything else throws.
- **Effort:** XS

#### [P2-4] Process-lifetime docstore cache: P1 if WSO ever runs on more than one instance
- **Where:** `docstore.ts:357-383`
- **What:** On the pg backend, `memory` is never invalidated, and `updateDoc` writes this instance's stale snapshot over whatever is in the database.
- **Impact on multiple instances or serverless:** member removal, invite revocation, de-admin and connector disconnect do not reach warm instances. A stale write can **restore a revoked membership or a disconnected grant's sealed refresh token.** New users also get 401 on an instance that has not seen them.
- **Fix:** on pg, drop the cache and do the read-modify-write in one transaction (`SELECT … FOR UPDATE`), or add a version column with compare-and-swap. Until then, deploy as one instance (this is a GO condition).
- **Effort:** S

#### [P2-5] `outreach/generate` has no rate limit and is now reachable by every tenant
- **Where:** `app/api/outreach/generate/[companyId]/route.ts`
- **What:** Each call can be an LLM call through the provider failover chain. `outreach/draft` is limited to 30 per minute, but this route has no limit at all. In open mode, one script can drain the LLM quota or bill shared by all tenants.
- **Fix:** `checkRateLimit(\`outreach-gen:${identity}\`, 20, 60_000)`.
- **Effort:** XS

#### [P2-6] An invited member promoted to admin keeps OWNER after de-admin
- **Where:** `setMembership` :47-51
- **What:** An admin sign-in upgrades `role` to owner but keeps `via:"invite"`, so the P1-2 lapse never applies to that seat.
- **Fix:** derive admin ownership at read time (`role = isAdmin && ws==="primary" ? "owner" : m.role`) instead of persisting the upgrade.
- **Effort:** XS

### P3: backlog

- **[P3-1] The send ban can be bypassed through batch endpoints.** `http.ts` checks the outer path only, so `www.googleapis.com/batch/gmail/v1` and Graph `/$batch` (both on allowlisted hosts) can wrap `messages/send` or `/sendMail`. **Nothing reachable sends today:** every URL is a hardcoded constant, and the only interpolated values (message and spreadsheet ids) come from provider responses. Also add `/(\$)?batch(\/|$)/i` to `SEND_PATTERNS`.
- **[P3-2] The Microsoft connector does not check granted scopes.** Only Google is checked (`callback/route.ts:50-55`). A Microsoft token also carries any scope already consented on the app registration, so keep Mail.Send off the registration; the path ban covers it if not.
- **[P3-3] `orgIdFor` race.** Two concurrent first requests insert two `orgs` rows, and rows written under the losing one are orphaned. Fix with `INSERT … ON CONFLICT` keyed on the workspace id, or a lock.
- **[P3-4] Reflected text on `/connectors?error=`.** The value is escaped, so this is content spoofing only. Show it only when it is a known key.
- **[P3-5] The vault key defaults to HKDF(AUTH_SECRET).** The construction is sound, but set `WSO_VAULT_KEY` in production for key separation and so that rotating AUTH_SECRET doesn't disconnect every user.
- **[P3-6] Open mode enqueues an onboarding draft per sign-up with no cap.** The mail queue grows without bound. Separately, legacy `WSO_ALLOWED_EMAILS` now grants **admin**, so check the production env before deploying.
- **[P3-7] Small loose ends.** `.env.example` points to `docs/SETUP-ACCOUNTS.md`, which does not exist. Transitive `nanoid`, `postcss` and `source-map-js` advisories are build-time only.

### What held up (checked, no finding)

The OAuth callback binds state, the PKCE verifier, the user, the provider-to-connector match, the 10-minute expiry and Google's granted scopes. The grant cookie is sealed with AES-GCM, httpOnly, and path-scoped. There is no open redirect: Auth.js `redirect` is same-origin and the callback redirects only to `/connectors`. The vault uses AES-256-GCM with a random 96-bit IV, AAD of `userId:connector`, and fails closed. Grants are keyed by (user, workspace) and never returned to the client.

`gmail.compose`: no code path sends. Drafts go to `POST /drafts` and `POST /me/messages`, sends are banned by path, and `redirect:"error"`. MIME headers have CR/LF stripped, addresses are validated, and the body is base64. Gmail `q` injection is blocked by `isPlainAddress` and the post-filter on `byEmail`. Unverified email is refused in every mode. Entra trusts `email` only for a GUID-pinned tenant or with `xms_edov` (the nOAuth class is closed).

Workspace dataset paths are regex-pinned (`ws_[0-9a-f]{16}`), so there is no traversal. All new pg queries carry `org_id`. `wso_docs` has RLS on, no policies, and anon/authenticated revoked. The CSV formula guard covers `= + - @ \t \r`. The xlsx writer uses typed inline strings, and Sheets uses `valueInputOption=RAW`. State files are gitignored, and there are no secrets in the diff.

## Not checked

- No live server run. I did not re-run `smoke-accounts.ts`, so the regressions are offline only.
- The pg path was not executed (no `DATABASE_URL`), so P2-4 and P3-3 come from reading the code.
- The production host OS and instance count are unknown, and both decide P1-5 and P2-4.
- The real Entra app registration's consented scopes are unknown (P3-2).
- The Next.js advisories come from npm's database only.
- GitHub Dependabot, code scanning and secret scanning are disabled on the repo, so no alert data exists.
- The UI components (`SettingsClient`, `ConnectorsClient`, `ImportClient`) were only checked for HTML-injection sinks (none found), not reviewed line by line.

## For Vision (knowledge-gap topics)

- Seeding new tenants from a shared reference dataset: separating operator-owned data from public reference data by provenance, and testing the boundary in the direction it leaks (primary → new tenant), not only tenant → tenant  [ultron wall-street-os 2026-10-15 P1]
- Revocation under rolling JWT sessions: re-deriving authorization from current state on every request (seat provenance, role, env-granted privilege) instead of relying on state written at sign-in  [ultron wall-street-os 2026-10-15 P1]
- Denial of service in hand-rolled file parsers: overlapping-entry zip bombs, archive-wide versus per-part budgets, and quadratic lazy-regex scanning on unclosed elements  [ultron wall-street-os 2026-10-15 P1]
- Multi-tenant invitation design: consent-to-join, collisions between invites from different tenants, forced tenant switching, and tenant-name impersonation  [ultron wall-street-os 2026-10-15 P1]

## Next pass

1. Once P1-4 and P1-5 land, re-run `smoke-accounts.ts` against a live server with the new assertions (the bomb upload through `/api/import`, the de-admin request, and the new-workspace clone), on the **pg backend** with two instances to confirm P2-4.
2. Audit the Settings, Connectors and Import client components and the login flow UI, and add a CSP. The 2026-08-06 P2 is still open, and LLM drafts plus inbound email snippets now render in the UI.
