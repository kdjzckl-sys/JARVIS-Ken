# Build the read-only Vercel cockpit, with a UX unlike the current cockpit

**Routed by JARVIS on Kenneth's instruction, 2026-10-22 ~1:20 PM ET.** Owner OS: forge (ANVIL). Builder: stark. Gate: ultron.

## Kenneth's words

> "build the vercel dashboard and make the ux different"

## Scope

This is item 6 of `inbox/routed/2026-10-21-command-channel-v1.md`: the 24/7 read-only cockpit that stays up while the laptop sleeps.

The governing ruling is `os/forge/audits/2026-10-21-cockpit-offbox-state-classes.md` (ultron, **UNBLOCKED-WITH-CONDITIONS**). Build against its allowlist exactly:
- Only counts, enums, timestamps and lane state cross off-box.
- Every value is produced by Class C code from structured sources and checked against a closed schema.
- No free text, names, drafts, recipients, calendar titles, box identifiers or approval actions.
- Anything outside the table is DENY.
- Auth follows the ruling: `__Host-` session cookie, fail closed if the auth env is unset, and no approve button anywhere.

## "Make the UX different"

He wants it visibly different from the existing on-box cockpit (`/dash` and jarvis-ui), not a reskin. The defaults on file are dark and cinematic, with React, TypeScript, Tailwind and Framer. It's a phone-first glance surface: "is the machine alive and moving" in about three seconds, with drill-down second. Pick a distinct direction and say what it is when reporting.

## Gates (unchanged)

- Before deploy: a short ultron re-gate of the exporter, the schema and the auth code.
- **Then Kenneth's explicit deploy approval.** No `vercel deploy --prod` before both.
- Build and preview locally first. A Vercel preview is fine only if it carries no real data.

## Known / unknown

- Known: nothing has been built. No `.vercel` link exists for it. The Vercel MCP is in `.mcp.json`.
- Unknown: the push cadence and the store (KV/Blob/Edge Config). ANVIL picks them within the ruling and states them.
