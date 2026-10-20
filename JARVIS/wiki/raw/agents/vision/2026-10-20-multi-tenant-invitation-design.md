---
agent: vision
query: Multi-tenant invitation design - consent-to-join, collisions between invites from different tenants, forced tenant switching, and tenant-name impersonation
date: 2026-10-20
mode: concept
domain: secure-coding
top_finding: An invite is a deferred grant of authority, so every fact it rests on (inviter still an owner, invite still fresh, workspace still who it claims to be) must be re-checked at ACCEPT time, not at send time. WSO's post-P1-4 code fixes consent and collisions, but through the real exported account service it still honors a 400-day-old invite, still lands an invite at OWNER after the co-owner who sent it was removed (the CVE-2025-66223 class), and its reserved-name check accepts 5 of 9 look-alike "Operator Desk" names.
applies_to: [auctus, general]
connects_to: [2026-10-16-tenant-seeding-provenance-allowlist, 2026-10-18-revocation-rolling-jwt-sessions-request-time-authz, 2026-08-04-unicode-security-human-review-controls, 2026-10-15-wall-street-os-accounts-connectors]
---

# Multi-tenant invitation design

VERIFY: (1) the three WSO results below were run against the local docstore backend only; re-run them through POST /api/workspace/join on the pg backend. (2) "invite outlives inviter" is P2, not P1, only because the removed co-owner cannot use the seat themselves. Confirm no path lets the removed user invite their OWN second address and come back as owner (static read says it does; not executed).

## Mode
concept - the class Kenneth already hit (Ultron P1-4, 2026-10-15, fixed e2a6e66 and re-verified 10-18). The useful output is the invariant set that makes an invite system correct, tested against the code that shipped, not a re-audit of P1-4.

## Answer
An invitation is **a capability minted now and spent later**, possibly by a different person in a different state of the world. Four properties make one safe. (1) **Consent:** the act of joining is a deliberate, CSRF-protected POST by the invitee, never a side effect of signing in or of a GET. (2) **Isolation:** one tenant's invite cannot cancel, outrank, or consume another tenant's. (3) **Accept-time re-derivation:** the inviter's authority, the invite's age and the target tenant's existence are re-checked when the invite is SPENT. (4) **Honest identity:** the invitee decides using a tenant identity the platform vouches for (an id-keyed badge), not a free-text name the inviter chose. WSO got (1) and (2) right in e2a6e66. It has none of (3) and only half of (4), and I measured all three gaps through the real code.

## How it works

**The invite as a deferred grant.** At send time the server checks "is the caller an owner of W" (WSO `lib/accounts/index.ts:271`). At accept time, days later, that fact may be false: the inviter was removed or demoted, or the workspace was renamed. A design that checks authority only at mint time is the same bug as a JWT that carries a role written at sign-in, the exact class in [[2026-10-18-revocation-rolling-jwt-sessions-request-time-authz]]. OpenObserve shipped this as CVE-2025-66223 (CVSS 4.0 8.4, fixed 0.16.0, published 2025-11-29): invitation tokens "never expire", "remain valid even after the invited user is removed", and several invites to one email with different roles stay live at once. It is filed as CWE-613 + CWE-284 [3].

**Expiry is the default, not a feature.** GitHub org invitations expire after 7 days. They became self-expiring on 2020-02-05, and only IdP/SCIM-generated invites are exempt [4][5]. An invite with no TTL is a standing grant to whoever controls that mailbox, for as long as the row exists. That includes a recycled corporate address, or a mailbox the invitee lost to an attacker.

**Consent-to-join vs forced switching.** The forced-switch bug is "sign-in places an existing user in the inviting tenant". It turns any owner into a person who can relocate your teammate, and in WSO that came with that teammate's mailbox-synced client replies. The fix is a separate, explicit, state-changing request. RFC 9110 sec. 9.2.1 defines GET as safe, meaning the client does not request a state change, so a link-click that auto-accepts is wrong by spec. It is also exploitable by mail scanners and CSRF [6] (not re-fetched this run; long-stable text). The OWASP Multi-Tenant cheat sheet's core rule applies directly: "Bind tenant context to a server-verified identity and current tenant membership" and treat client-supplied tenant ids "as selectors only" [2].

**Collisions.** Two tenants invite the same email. The wrong designs are "newest wins", which lets any owner revoke the operator's invite and substitute their own (WSO pre-e2a6e66), and "first sign-in silently picks one". The right design keeps each tenant's invite independent and shows the invitee all of them. A brand-new user with several invites is a real tie that some rule has to break. WSO breaks it as "operator desk wins, else oldest" (`index.ts:112-117`). That is deterministic and cannot be gamed by a later sender, because the oldest invite wins.

**Tenant-name impersonation.** The invitee judges "whose data is this" from a display string the inviter controls. A denylist over that string is a Unicode-confusables problem. UTS #39 (v18.0.0, 2026-08-27) defines two strings as confusable iff `skeleton(X) = skeleton(Y)`, where the skeleton is NFD, then strip Default_Ignorable code points, then map through confusables.txt, then NFD again [1]. A check that just lowercases and deletes non-`[a-z0-9]` is not a skeleton: it deletes the very characters that do the impersonating and compares what is left. The stronger fix is to stop letting the name carry the trust. Render the platform-verified badge from the tenant ID, the way the Microsoft email-claim guidance moves authorization off the mutable `email` claim and onto `oid` [7].

**Identity binding of an email-addressed invite.** An invite keyed on email is only as strong as the IdP's claim that the session owns that email. Google gives `email_verified`. On Entra, an unverified `email` claim lets "any user without a provisioned mailbox... gain unauthorized access by changing their Mail attribute" (the nOAuth class), mainly in multi-tenant apps. The mitigation is the `xms_edov` optional claim, or keying on `oid` [7].

## How this applies to Kenneth's stack

Surface: **Wall Street OS** (the Auctus-backed M&A program's platform), `feat/accounts-connectors` @ cf64513. All three tests ran **through the real exported `lib/accounts/index.ts`**: `node --conditions=react-server --import tsx`, a throwaway `WSO_STATE_DIR`, local docstore, and `WSO_SIGNUP_MODE=open` (so Mallory has her own desk). TTL was split across two processes, because the in-process docstore cache silently ignored a same-process backdate of `accounts.json`, and the first attempt measured nothing. Harness: `%LOCALAPPDATA%\Temp\vision-invite\run.ts` + `ttl.ts`. WSO working tree untouched (`git status` clean).

**Gap 1 - invites never expire (P2).** `Invite` has `createdAt` and no `expiresAt` (`lib/accounts/types.ts:40-49`). No time comparison exists anywhere in the accept path: `joinInvite` at `index.ts:205-207` checks only id, email, accepted and revoked; `upsertOnSignIn` filters at `:113-114`; `decideSignIn` at `policy.ts:65-67`. Measured: an invite backdated to 2025-09-15 shows in the victim's Settings and `joinInvite` returns ACCEPTED. Worse, in **invite mode** `decideSignIn` admits a never-seen email *to the platform* on a stale invite, so a forgotten invite is a standing platform-entry key. Fix (S): `expiresAt = createdAt + 7d` at `index.ts:291-298`, and refuse when `Date.parse(inv.expiresAt) < Date.now()` in all three readers. Expired invites stay visible to the owner as "expired, resend", matching GitHub [4].

**Gap 2 - an invite outlives the inviter's authority (P2; CVE-2025-66223 class).** Mallory invites Co as owner. Co invites X2 as owner. Mallory removes Co (`removeMember` ok). X2 signs in and lands in Mallory's workspace **as owner**. That is an owner seat no current owner chose. `removeMember` (`index.ts:316-333`) never touches invites, and accept (`:122-125`, `:211`) never re-checks `invitedBy`. Static read, not executed: a co-owner about to be removed can pre-mint an owner invite to a second address they control and re-enter after removal. Fix (S): in `removeMember`, also revoke `doc.invites` where `invitedBy === userId && workspaceId === ctx.workspaceId && !acceptedAt`. At accept, require that the inviter still holds an `owner` membership in `inv.workspaceId`, and clamp `inv.role` to the inviter's current role.

**Gap 3 - reserved-name check is not a confusables check (P3; partial mitigant in place).** `renameWorkspace` at `index.ts:342-349` uses `n = s.toLowerCase().replace(/[^a-z0-9]/g, "")`. Measured through the real function: "Operator Desk", "The Operator Desk" and "Operator Desk[U+200B]" are refused. **Accepted:** "Operat[U+043E]r Desk" (Cyrillic o), "Operator D[U+0435]sk" (Cyrillic e), "0perator Desk" (zero), fullwidth "[U+FF2F][U+FF50][U+FF45][U+FF52][U+FF41][U+FF54][U+FF4F][U+FF52] Desk", "Operator's Desk" and "Operators Desk". The Cyrillic one renders identically to the real desk in the Join row (`app/settings/SettingsClient.tsx:78`). The mitigant: the same row prints `from <inviter email>` (`:81`), and that email is IdP-verified. But nothing stops an inviter registering `operatordesk.wso@gmail.com`. This is the same class as the open ledger P3 for `personalWorkspace` (`index.ts:58-62`, "<first>'s desk" never runs the reserved check). Fix (S): add a `verified` badge rendered only when `workspaceId === PRIMARY_WORKSPACE_ID`, in the Join row and the header. Then, if the denylist stays, compare `skeleton(NFKC_Casefold(name))` against the reserved set [1].

**Possible P3, latent (unverified):** `joinInvite` says the "previous workspace stays intact", and `removeMember` 404s on a user whose active workspace is elsewhere (`index.ts:322`). If the old membership row persists, it is inert today, because `contextForEmail` binds to `user.workspaceId` (`:141-145`) and there is no workspace switcher. It would become a seat no owner can remove the day a switcher reads `members`. I did not read `setMembership` to confirm the row persists.

**Checked and clean (do not re-derive):** P1-4 holds: existing users are never moved on sign-in (`index.ts:122`, `isNew && invite` only). Join is session-email-bound (`:205-207`), with 404 on someone else's invite. Invites are workspace-scoped with a 50-open cap and dedupe (`:284-287`). The admin is refused from joining away from the primary (`:210`). Entra nOAuth is handled: email is trusted only single-tenant or with `xms_edov` (`lib/auth/config.ts:64-75`), and unverified email is refused in every mode (`policy.ts:63`).

**Ledger tie-ins.** This grounds three open entries: WSO P3 personal-desk name (2026-10-18), PropSignal invite `token_hash` SELECTable by the invitee (2026-06-29 P3), and PropSignal `/invite/<token>` GET auto-accepts, CSRF-on-GET (2026-06-29 P3). The PropSignal GET is the RFC 9110 violation WSO avoided with POST + `crossSiteDenied()`. For **Alt. Ego**, Brotherhood is the obvious future invite surface; build it with these four properties from day one.

## How this connects to the wiki
- Strengthens: `[[2026-10-18-revocation-rolling-jwt-sessions-request-time-authz]]` - an invite is a deferred authz claim, and it has the same re-derive-at-use rule.
- Strengthens: `[[2026-08-04-unicode-security-human-review-controls]]` - a fourth recurrence of "normalize before you compare", after /network, the revolver guard, and now a tenant-name denylist.
- Strengthens: `[[2026-10-16-tenant-seeding-provenance-allowlist]]` - provenance over denylist, again.
- New page worth writing: `[[invitation-lifecycle-invariants]]` - the 4-property checklist, as a reusable gate for any invite surface (WSO, PropSignal, future Brotherhood).

## Where we're uncertain
- All measurements are on the local docstore backend. The pg backend (7c0e0b6 compare-and-swap) shares the same `updateDoc` mutators, so the logic should be identical (inference), but that path was not run.
- (unverified) That confusables.txt maps DIGIT ZERO to LATIN O. The Cyrillic and fullwidth cases do not depend on it.
- The OWASP ASVS 5.0.0 requirement text for invitation expiry was not retrieved. The cheat-sheet index maps multi-tenant guidance to V8.4. The 7-day figure is GitHub's convention, not a standard.
- Microsoft's `xms_edov` guidance was read via a localized Microsoft Learn copy plus vendor docs. The English page URL redirected.

## If Kenneth wants to push further
- Write `tests/invites.lifecycle.test.ts` in WSO with the three harness cases as regressions. They fail today, and each should fail on the old code (the les-00027 standard).
- A pass on "membership as a state machine": invited, active, suspended, removed, with which transitions each role may drive. That is where the latent dormant-row issue lives.

## Sources

Accessed 2026-10-20. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Unicode Technical Standard #39, Unicode Security Mechanisms, v18.0.0 (rev. 34, 2026-08-27).** https://www.unicode.org/reports/tr39/ - skeleton(), confusable definition, mixed-script and restriction levels. Tier: primary.
2. **OWASP Multi-Tenant Application Security Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html - tenant context bound to server-verified identity + current membership; client tenant ids are selectors only. No invitation-specific guidance. Tier: primary.
3. **CVE-2025-66223 (OpenObserve < 0.16.0).** https://db.gcve.eu/vuln/cve-2025-66223 - non-expiring invites valid after removal; multi-role invites; CVSS 4.0 8.4; CWE-613/284. Tier: primary.
4. **GitHub Docs, Inviting users to join your organization.** https://docs.github.com/en/organizations/managing-membership-in-your-organization/inviting-users-to-join-your-organization - 7-day expiry; SCIM exception (Enterprise Cloud). Tier: primary.
5. **GitHub Changelog 2020-02-05, Self-expiring repository and organization invitations.** https://github.blog/changelog/2020-02-05-self-expiring-repository-and-organization-invitations/ - when expiry became default. Tier: primary.
6. **RFC 9110, HTTP Semantics, sec. 9.2.1 Safe Methods.** https://www.rfc-editor.org/rfc/rfc9110#section-9.2.1 - GET must not be used for state change. Not re-fetched this run. Tier: primary.
7. **Microsoft Learn, Migrate away from using email claims for user identification or authorization.** https://learn.microsoft.com/et-EE/azure/active-directory/develop/migrate-off-email-claim-authorization - Mail-attribute impersonation; `xms_edov`. Localized copy; the English URL redirected. Tier: primary.
8. **Ultron, wall-street-os accounts-connectors (2026-10-15, P1-4) and e2a6e66 re-verify (2026-10-18).** JARVIS/wiki/raw/agents/ultron/ - original hijack and its closure. Tier: primary (own-system).
9. **wall-street-os source @ cf64513.** lib/accounts/index.ts, lib/accounts/types.ts, lib/accounts/policy.ts, lib/auth/config.ts, app/settings/SettingsClient.tsx - read; harness at %LOCALAPPDATA%\Temp\vision-invite\. Tier: primary.

Save to: JARVIS/wiki/raw/agents/vision/2026-10-20-multi-tenant-invitation-design.md - ready to /ingest after save.
