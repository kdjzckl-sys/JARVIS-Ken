# Vercel cockpit v1: build brief (ANVIL → stark)

**Kenneth (2026-10-22, via JARVIS inbox/routed/2026-10-22-vercel-cockpit-build.md):** "build the vercel dashboard and make the ux different".
**Governing ruling (binding, read it fully first):** os/forge/audits/2026-10-21-cockpit-offbox-state-classes.md (ultron, UNBLOCKED-WITH-CONDITIONS).
**Gates:** ultron re-gates the exporter, schema, canary and auth, then Kenneth approves the deploy. **No `vercel deploy --prod`, no real store writes and no real data in any preview before both.**

## ANVIL's decisions (the ruling left these open)
- **Store: Neon, a NEW separate project** (never the Alt. Ego DB), with two roles. `cockpit_writer` (box) gets INSERT on `snapshots` and `heartbeats` only. `cockpit_reader` (Vercel) gets SELECT on a `latest` view only. Ship the SQL as `store/schema.sql` + `store/roles.sql`. Do NOT create the Neon project or roles. Creating cloud resources is Kenneth's step, and the exporter runs against a local file sink until then.
- **Cadence:** heartbeat every 5 min (`{generated_at, seq, export_ok, error_code}`), snapshot every 15 min. Ship a Windows scheduled-task installer that refuses without `--install` (do not install). The banner goes amber at 15 min and red at 60.
- **Auth: one WebAuthn passkey, Kenneth only, nothing shared.**
  - Enrollment is gated by a one-time `COCKPIT_ENROLL_TOKEN` env. It outputs the credential (id + public key) as JSON, which Kenneth pastes into a Vercel env var (`COCKPIT_PASSKEY`). After that, enrollment refuses whenever `COCKPIT_PASSKEY` is set.
  - The page keeps no credential database, so the reader DB stays read-only.
  - Use `@simplewebauthn/server` and `/browser`, exact-pinned.
  - Session: a `__Host-` cookie, HttpOnly, Secure, SameSite=Lax, 12 h, signed with `COCKPIT_SESSION_SECRET`.
  - **Fail closed** if any auth env var is missing.
  - Check auth in middleware AND in every data-loading server component and route.
  - Write a test: an anonymous GET and an `RSC: 1` request on every route must return none of a seeded canary.
- **No actioning at all:** no forms, no non-GET route handlers, no server actions. Add a CI-style grep test that fails if any appear. The Vercel side holds only the read-only DB credential.

## Exporter (Class C, on the box): `exporter/`
- Python stdlib only. It builds the snapshot ONLY from structured sources, field by field, per the ruling's table: fleet status, loop health, north star (no dollars, BALLAST = non_negotiables_held/total only), KPI counts, the brief skeleton counts, approval pending counts, calendar 48 h busy blocks (category enum assigned box-side, no titles), the structured markets data, and actions-ledger lane state.
- If a source is missing, its section is `null` with `source_ts: null`. Never zeros.
- **Closed schema:** `schema/snapshot.schema.json` with `additionalProperties: false` everywhere, enums, numbers and timestamps only. Validate on export (refuse the push on any violation). The Vercel side re-validates on read and renders "no valid state" on failure.
- **Backstop:** run the serialized bytes through the revolver egress guard (bin/revolver), plus exact-substring markers built from live Class A stores (deals.json addresses, the suppression list, contact names under areas/network/, today's calendar titles). Any hit refuses the push and writes an escalation line. Also test with a canary that is KNOWN to fail.
- `seq` only ever increases. Retention: the latest snapshot plus 7 days of heartbeats.
- Sinks: `--sink file:<path>` (default, for tests and the preview) and `--sink neon` (reads `COCKPIT_WRITER_URL`; refuses without it). **Never run the neon sink in this build.**

## Web app: `web/` (Next.js App Router + TS + Tailwind + Framer; exact-pinned deps; dark)
**UX direction, deliberately unlike /dash and jarvis-ui: "Signal board".**
- Phone-first, one column, a 3-second glance.
- Top: one giant state line ("Moving" / "Quiet since 14:05" / "Down since 13:20") on a full-bleed color field (calm / amber / red), plus the snapshot age.
- Below it, each OS is a horizontal lane: codename, its north-star number in large numerals against its target, and a 24 h tick strip of agent runs (ok / fail ticks).
- Then send-lane state, as kill-switch pills and cap gauges. Then today's 48 h busy blocks as a thin timeline bar. Then markets as a quiet footer strip.
- Tap any lane for a bottom-sheet drill-down.
- Typography-led, big numerals, no card grid, no sidebar.
- Labels are hardcoded in the app, never taken from data.
- Respect reduced motion. Must look right at 390 px width.
- It renders from the latest valid snapshot, with a "no valid state" screen when there is none.
- **Local preview only:** `npm run dev` against the file sink, using a FAKE fixture snapshot (no real data).

## Where and how
- Everything lands in `os/forge/cockpit-vercel/` (exporter/, schema/, store/, web/, tests/).
- No `.vercel` link, no deploy, no env set on Vercel, no Neon project created.
- Run every command from a SUBSHELL. Never use a persistent cd: it breaks the repo hooks.
- Check `df -h /c` and free RAM before `npm install` / `next build`; stop if disk is under 2 GB.
- Write `REPORT.md` incrementally: decisions, files, test results, the exact steps Kenneth must do (Neon project + roles, passkey enroll, Vercel env vars), and open questions for ultron.
- Ship complete: no placeholders, no TODOs. You never self-certify security; ultron gates.
