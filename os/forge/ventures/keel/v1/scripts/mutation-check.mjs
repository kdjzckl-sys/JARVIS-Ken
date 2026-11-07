// Proves the suite can fail: break each invariant (a deliberate mutation of the source or the
// migration), run the matching tests, expect RED, then restore the original file byte for byte.
//
// It mutates a THROWAWAY COPY of the project in the OS temp dir, never the working tree: this repo
// has an auto-commit hook on a timer, and an in-place run once let it commit two mutants
// (bcd32e9b, 820aad68) before the restore landed. node_modules is linked into the copy as a
// junction and unlinked (not recursively deleted) before the copy is removed.
//
//   npm run test:mutations                 all mutations
//   npm run test:mutations -- --only=a1,c1 a subset
//
// Exit code 1 if any mutation SURVIVED (tests stayed green) or could not be applied.
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { DEPLOY_PREP_MUTATIONS } from "./mutations-deploy-prep.mjs";
import { PHONE_MUTATIONS } from "./mutations-phone.mjs";
import { MORNING_MUTATIONS } from "./mutations-morning.mjs";

const SOURCE = process.cwd();
// The copy sits one level down (<tmp>/keel-mutants-x/v1) with the brand kit beside it (<tmp>/keel-mutants-x/brand):
// tests/brand-ui.test.ts reads ../brand, and without it every brand-ui test fails, so ui1/ui2 were "caught" for
// the wrong reason (ANVIL 2026-11-07). `--baseline` proves every test file is GREEN on the unmutated copy.
const PARENT = fs.mkdtempSync(path.join(os.tmpdir(), "keel-mutants-"));
const ROOT = path.join(PARENT, "v1");
fs.mkdirSync(ROOT);
if (fs.existsSync(path.join(SOURCE, "..", "brand"))) fs.cpSync(path.join(SOURCE, "..", "brand"), path.join(PARENT, "brand"), { recursive: true });
// scripts/ too: tests/idempotency.test.ts reads scripts/worker-once.ts (N-2), and without it every
// mutant would be "caught" by that test for the wrong reason.
// public/ too: tests/service-worker.test.ts runs public/sw.js.
// deploy/ + vercel.json too: tests/cron-worker.test.ts runs the Worker and reads both trigger configs.
for (const d of ["lib", "app", "components", "tests", "supabase", "content", "scripts", "public", "deploy"]) {
  if (fs.existsSync(path.join(SOURCE, d))) fs.cpSync(path.join(SOURCE, d), path.join(ROOT, d), { recursive: true });
}
// .gitignore too: tests/datadir.test.ts reads it, and without it every q-mutant would be "caught" for the wrong reason.
for (const f of ["vitest.config.ts", "tsconfig.json", "package.json", ".gitignore", "vercel.json"]) fs.copyFileSync(path.join(SOURCE, f), path.join(ROOT, f));
const NODE_MODULES_LINK = path.join(ROOT, "node_modules");
fs.symlinkSync(path.join(SOURCE, "node_modules"), NODE_MODULES_LINK, "junction");
function cleanup() {
  try {
    fs.unlinkSync(NODE_MODULES_LINK); // removes the link only, never the target
  } catch {
    /* already gone */
  }
  if (!fs.existsSync(NODE_MODULES_LINK)) fs.rmSync(PARENT, { recursive: true, force: true });
}
process.on("exit", cleanup);
const VITEST = path.join(ROOT, "node_modules", "vitest", "vitest.mjs");
const MIGRATION = "supabase/migrations/20261029000100_keel_core.sql";
const FIXES = "supabase/migrations/20261030000100_keel_gate_fixes.sql";
const V11 = "supabase/migrations/20261101000100_keel_v11_personal.sql";
const GCONN = "lib/connectors/google.ts";
const HANDOFF_BRANCH = `  if (isRealSource(a.source)) return { ...(await handOffApproval(deps.db, ctx, decisionId, a.approvalId)), executor: deps.executor.name };`;

const MUTATIONS = [
  {
    id: "a1",
    invariant: "(a) no execution without an approval: the app check removed, mutant calls the executor directly",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: "lib/send/executor.ts",
        find: `  if (!isUuid(decisionId) || !isUuid(approvalId)) return deny("approval_invalid");`,
        replace: `  if (!isUuid(decisionId)) return deny("approval_invalid");`,
      },
      {
        file: "lib/send/executor.ts",
        find: `    if (!approval) return { go: false, result: deny("approval_invalid") };`,
        replace: `    if (!approval) return { go: true, executionId: "mutant-no-approval", effect: effectFor((await tx.query("select draft from keel.decisions where id = $1", [decisionId])).rows[0].draft) };`,
      },
    ],
  },
  {
    id: "a2",
    invariant: "(a) approval bound to the acting session",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: "lib/send/executor.ts",
        find: `        where id = $1 and decision_id = $2 and user_id = $3 and session_id = $4`,
        replace: `        where id = $1 and decision_id = $2 and user_id = $3 and $4::uuid is not null`,
      },
    ],
  },
  {
    id: "a3",
    invariant: "(a) approval is single-use (replay)",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: "lib/send/executor.ts",
        find: `          and consumed_at is null and expires_at > now()`,
        replace: `          and expires_at > now()`,
      },
    ],
  },
  {
    id: "a4",
    invariant: "(a) approval belongs to the acting user: app filter, session binding AND approvals RLS removed",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: "lib/send/executor.ts",
        find: `        where id = $1 and decision_id = $2 and user_id = $3 and session_id = $4`,
        replace: `        where id = $1 and decision_id = $2 and $3::uuid is not null and $4::uuid is not null`,
      },
      {
        file: MIGRATION,
        find: `create policy approvals_own_select on keel.approvals for select to keel_user
  using (user_id = (select keel.current_user_id()));`,
        replace: `create policy approvals_own_select on keel.approvals for select to keel_user
  using (true);`,
      },
      {
        file: MIGRATION,
        find: `create policy approvals_own_update on keel.approvals for update to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));`,
        replace: `create policy approvals_own_update on keel.approvals for update to keel_user
  using (true)
  with check (true);`,
      },
    ],
  },
  {
    id: "a5",
    invariant: "(a) KEEL_SEND_ENABLED must be true",
    tests: ["tests/send-invariant.test.ts"],
    edits: [{ file: "lib/send/executor.ts", find: `    if (!deps.sendEnabled()) {`, replace: `    if (false) {` }],
  },
  {
    id: "a6",
    invariant: "(a) the approved draft version is the one executed",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: "lib/send/executor.ts",
        find: `    if (decision.draft_version !== approval.draft_version) return`,
        replace: `    if (false) return`,
      },
    ],
  },
  {
    id: "a7",
    invariant: "(a) a draft with a [[fill: ...]] blank cannot be sent",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: "lib/send/executor.ts",
        find: `    if (FILL_IN_RE.test(draftBody(decision.draft))) return`,
        replace: `    if (false) return`,
      },
    ],
  },
  {
    id: "b1",
    invariant: "(b) a rerun does not reprocess finished items",
    tests: ["tests/idempotency.test.ts"],
    edits: [
      {
        file: "lib/worker/pass.ts",
        find: `             where user_id = $1 and processed_at is null`,
        replace: `             where user_id = $1`,
      },
    ],
  },
  {
    id: "c1",
    invariant: "(c) inbound text never reaches the system role",
    tests: ["tests/injection.test.ts"],
    edits: [
      {
        file: "lib/model/prompts.ts",
        find: `    system: SYSTEM_PROMPTS.triage,`,
        replace: `    system: (SYSTEM_PROMPTS.triage + "\\n" + (input.body ?? "")),`,
      },
    ],
  },
  {
    id: "c2",
    invariant: "(c) Ollama: inbound text sent as a system message",
    tests: ["tests/injection.test.ts"],
    edits: [
      {
        file: "lib/model/ollama.ts",
        find: `            { role: "user", content: userContent(req) },`,
        replace: `            { role: "system", content: userContent(req) },`,
      },
    ],
  },
  {
    id: "c3",
    invariant: "(c) coordinator spec: the Cf category filter (tags, isolates, soft hyphen)",
    tests: ["tests/injection.test.ts"],
    edits: [
      {
        file: "lib/sanitize/untrusted.ts",
        find: String.raw`const CATEGORY_RE = /[\p{Cc}\p{Cf}\p{Cs}\p{Co}\p{Cn}]/u;`,
        replace: String.raw`const CATEGORY_RE = /[\p{Cc}\p{Cs}\p{Co}\p{Cn}]/u;`,
      },
    ],
  },
  {
    id: "c4",
    invariant: "(c) invisible code points outside Cc/Cf/Cs/Co/Cn (variation selectors, CGJ, fillers)",
    tests: ["tests/injection.test.ts"],
    edits: [
      {
        file: "lib/sanitize/untrusted.ts",
        find: `  for (const [lo, hi] of EXTRA_INVISIBLE) if (cp >= lo && cp <= hi) return true;`,
        replace: `  for (const [lo, hi] of EXTRA_INVISIBLE) if (false && cp >= lo && cp <= hi) return true;`,
      },
    ],
  },
  {
    id: "d1",
    invariant: "(d) the budget guard pauses at the cap",
    tests: ["tests/budget.test.ts"],
    edits: [
      {
        file: "lib/budget/guard.ts",
        find: `    return this.spentUsd + estimateUsd <= this.capUsd;`,
        replace: `    return true;`,
      },
    ],
  },
  {
    id: "r1",
    invariant: "RLS: a user sees only their own decisions",
    tests: ["tests/rls.test.ts"],
    edits: [
      {
        file: MIGRATION,
        find: `create policy decisions_own_select on keel.decisions for select to keel_user
  using (user_id = (select keel.current_user_id()));`,
        replace: `create policy decisions_own_select on keel.decisions for select to keel_user
  using (true);`,
      },
    ],
  },
  {
    id: "x1",
    invariant: "cron route needs the secret",
    tests: ["tests/boundary.test.ts"],
    edits: [
      {
        file: "lib/http/cron.ts",
        find: `  return safeEqual(authorization.slice("Bearer ".length), secret) ? "ok" : "unauthorized";`,
        replace: `  return "ok";`,
      },
    ],
  },
  {
    id: "x2",
    invariant: "push endpoints allowlisted (SSRF)",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/push/validate.ts", find: `    PUSH_HOST_RES.some((re) => re.test(url.hostname))`, replace: `    true` }],
  },
  {
    id: "x3",
    invariant: "Ollama is loopback-only (Class A)",
    tests: ["tests/boundary.test.ts"],
    edits: [
      {
        file: "lib/model/ollama.ts",
        find: `  if (!LOOPBACK_HOSTS.has(url.hostname) || url.username || url.password) {`,
        replace: `  if (false) {`,
      },
    ],
  },

  // ---------------------------------------------------------------- ultron phase-1 gate fixes (2026-10-30)
  {
    id: "x4",
    invariant: "P2-1 dev tools off when ANY Vercel system variable is set (mutant: only VERCEL=1 counts)",
    tests: ["tests/boundary.test.ts"],
    edits: [
      {
        file: "lib/config.ts",
        find: `  if (env.VERCEL || env.VERCEL_ENV || env.VERCEL_URL) return false;`,
        replace: `  if (env.VERCEL === "1") return false;`,
      },
    ],
  },
  {
    id: "x5",
    invariant: "P2-1 dev tools off when Google sign-in is configured",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/config.ts", find: `  if (googleOAuthEnabled(env)) return false;`, replace: `  if (false) return false;` }],
  },
  {
    id: "x6",
    invariant: "P2-1 dev tools off when KEEL_APP_URL is not loopback",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/config.ts", find: `  return LOOPBACK_APP_HOSTS.has(host);`, replace: `  return true;` }],
  },
  {
    id: "t1",
    invariant: "P2-2 production refuses a DB pool without KEEL_DB_CA_PEM",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/db/client.ts", find: `    if (production) throw`, replace: `    if (false) throw` }],
  },
  {
    id: "t2",
    invariant: "P2-2 a DATABASE_URL carrying ssl* parameters is refused",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/db/client.ts", find: `  if (conflicting.length > 0) {`, replace: `  if (false) {` }],
  },
  {
    id: "t3",
    invariant: "P2-2 TLS is verified (rejectUnauthorized: true)",
    tests: ["tests/boundary.test.ts"],
    edits: [
      {
        file: "lib/db/client.ts",
        find: `  config.ssl = { ca, rejectUnauthorized: true };`,
        replace: `  config.ssl = { ca, rejectUnauthorized: false as true };`,
      },
    ],
  },
  {
    id: "a8",
    invariant: "P3-1 a malformed [[ fill marker still blocks the send (mutant: the old strict pattern)",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: "lib/types.ts",
        find: String.raw`export const FILL_IN_RE = /\[\[\s*fill\b/i;`,
        replace: String.raw`export const FILL_IN_RE = /\[\[fill:[^\]]{0,200}\]\]/i;`,
      },
    ],
  },
  {
    id: "a9",
    invariant: "DB: one live execution per decision (partial unique index)",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: MIGRATION,
        find: `create unique index executions_one_live_per_decision on keel.executions(decision_id)`,
        replace: `create index executions_one_live_per_decision on keel.executions(decision_id)`,
      },
    ],
  },
  {
    id: "a10",
    invariant: "two approvals from two sessions, spent at once: the open-status check (app half)",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: "lib/send/executor.ts",
        find: `    if (!decision || !["pending", "held", "failed"].includes(decision.status)) {`,
        replace: `    if (!decision) {`,
      },
    ],
  },
  {
    id: "p1",
    invariant: "P3-5 provenance, app half: the fake executor runs fixture-born effects only",
    tests: ["tests/send-invariant.test.ts"],
    edits: [
      {
        file: "lib/send/executor.ts",
        find: `    if (!sourceAllowed(deps.executor.name, decision.source ?? "")) return`,
        replace: `    if (false) return`,
      },
    ],
  },
  {
    id: "p2",
    invariant: "P3-5 provenance, DB half: executions_provenance_guard",
    tests: ["tests/send-invariant.test.ts"],
    edits: [{ file: FIXES, find: `  if not (new.executor = 'fake' and src = 'fixture') then`, replace: `  if false then` }],
  },
  {
    id: "u1",
    invariant: "P2-5 copy follows the wired executor (mutant: every executor gets the fake wording)",
    tests: ["tests/console-logic.test.ts"],
    edits: [{ file: "lib/copy.ts", find: `  return executor !== "fake";`, replace: `  return false;` }],
  },
  {
    id: "u2",
    invariant: "P2-4 draft claims not visible on the card are flagged",
    tests: ["tests/console-logic.test.ts"],
    edits: [{ file: "lib/claims.ts", find: `    if (seen.has(c.key) || listed.has(c.key)) continue;`, replace: `    continue;` }],
  },
  {
    id: "u3",
    invariant: "P2-4 a display name can't carry address syntax",
    tests: ["tests/console-logic.test.ts"],
    edits: [
      {
        file: "lib/sanitize/untrusted.ts",
        find: String.raw`  return cleanSingleLine(raw, limit).replace(/[<>@]+/g, " ").replace(/\s+/g, " ").trim();`,
        replace: `  return cleanSingleLine(raw, limit);`,
      },
    ],
  },
  {
    id: "u4",
    invariant: "P2-4 the address leads the sender line (mutant: name first)",
    tests: ["tests/console-logic.test.ts"],
    edits: [{ file: "lib/worker/pass.ts", find: '  return name ? `${addr} (${name})` : addr;', replace: '  return name ? `${name} <${addr}>` : addr;' }],
  },
  {
    id: "u5",
    invariant: "P2-5 the console never hard-codes the fake wording",
    tests: ["tests/console-logic.test.ts"],
    edits: [
      {
        file: "components/Console.tsx",
        find: '  return `${what} ${effectSuffix(executor, sendEnabled, d.kind)}`;',
        replace: '  return `${what} Phase 1: a fake executor records it, and nothing actually leaves Keel.`;',
      },
    ],
  },
  {
    id: "k1",
    invariant: "P2-3 only organized or accepted events can force a calendar move",
    tests: ["tests/calendar.test.ts"],
    edits: [
      {
        file: "lib/worker/calendar.ts",
        find: `  const sorted = events.filter(holdsTime).sort((a, b) => a.start.getTime() - b.start.getTime());`,
        replace: `  const sorted = [...events].sort((a, b) => a.start.getTime() - b.start.getTime());`,
      },
      { file: "lib/worker/calendar.ts", find: `isCommitment(e) && overlaps(moving, e)`, replace: `overlaps(moving, e)` },
    ],
  },
  {
    id: "k2",
    invariant: "P2-3 the conflicting event's title never reaches the attendee note",
    tests: ["tests/calendar.test.ts"],
    edits: [
      {
        file: "lib/worker/pass.ts",
        find: `          eventDescription: item.body_text,`,
        replace: `          eventDescription: item.body_text,\n          otherTitle: p.other.title,`,
      },
      {
        file: "lib/model/prompts.ts",
        find: `      { label: "ATTENDEES", value: input.attendees.join(", "), limit: EVENT_TEXT_MAX },`,
        replace: `      { label: "OTHER_EVENT_TITLE", value: (input as { otherTitle?: string }).otherTitle, limit: NAME_MAX },\n      { label: "ATTENDEES", value: input.attendees.join(", "), limit: EVENT_TEXT_MAX },`,
      },
    ],
  },
  {
    id: "k3",
    invariant: "P2-3 a calendar note carrying a link is refused",
    tests: ["tests/calendar.test.ts"],
    edits: [
      {
        file: "lib/worker/pass.ts",
        find: `    if (containsLink(body)) return settle(deps, userId, item, "draft_has_link");`,
        replace: `    if (false) return settle(deps, userId, item, "draft_has_link");`,
      },
    ],
  },
  {
    id: "o1",
    invariant: "P3-2 a Google identity links on sub only (mutant: the email branch is back)",
    tests: ["tests/crypto-oauth.test.ts"],
    edits: [
      {
        file: "lib/auth/google.ts",
        find: `    if (bySub.rows[0]) return bySub.rows[0].id;\n    const ins = await tx.query<{ id: string }>(`,
        replace: `    if (bySub.rows[0]) return bySub.rows[0].id;\n    const byEmail = await tx.query<{ id: string }>("update keel.users set google_sub = $2 where email = $1 and google_sub is null returning id", [email, sub]);\n    if (byEmail.rows[0]) return byEmail.rows[0].id;\n    const ins = await tx.query<{ id: string }>(`,
      },
    ],
  },
  {
    id: "w1",
    invariant: "P3-4 one running worker pass per user (unique index)",
    tests: ["tests/idempotency.test.ts"],
    edits: [
      {
        file: FIXES,
        find: `create unique index worker_runs_one_running_per_user on keel.worker_runs(user_id)`,
        replace: `create index worker_runs_one_running_per_user on keel.worker_runs(user_id)`,
      },
    ],
  },
  {
    id: "w2",
    invariant: "P3-4 no model call starts unless its worst case ends before the deadline",
    tests: ["tests/idempotency.test.ts"],
    edits: [
      {
        file: "lib/worker/pass.ts",
        find: `      deps.deadlineAt === undefined || Date.now() + calls * (provider.worstCaseMs ?? 0) <= deps.deadlineAt;`,
        replace: `      true;`,
      },
    ],
  },
  {
    id: "w3",
    invariant: "P3-4 a pass that died while running is reaped, so the user isn't blocked forever",
    tests: ["tests/idempotency.test.ts"],
    edits: [
      {
        file: "lib/worker/pass.ts",
        find: `and started_at < $2::timestamptz - $3::interval`,
        replace: `and started_at < $2::timestamptz - interval '1000 years' and $3::interval is not null`,
      },
    ],
  },
  {
    id: "w4",
    invariant: "P3-4 an Anthropic call's worst case fits inside the cron maxDuration (mutant: the old 60 s timeout)",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/model/anthropic.ts", find: `export const ANTHROPIC_TIMEOUT_MS = 25_000;`, replace: `export const ANTHROPIC_TIMEOUT_MS = 60_000;` }],
  },

  // ---------------------------------------------------------------- v1.1: personalized, drafts-only (2026-11-01)
  {
    id: "x7",
    invariant: "N-1 dev tools need KEEL_APP_URL present (mutant: unset passes, the old behaviour)",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/config.ts", find: `  if (!env.KEEL_APP_URL) return false;`, replace: `  if (!env.KEEL_APP_URL) return true;` }],
  },
  {
    id: "s1",
    invariant: "read-only scopes: no send scope is ever requested (mutant: gmail.send is back)",
    tests: ["tests/crypto-oauth.test.ts"],
    edits: [
      {
        file: "lib/auth/google.ts",
        find: `  "https://www.googleapis.com/auth/calendar.readonly",\n] as const;`,
        replace: `  "https://www.googleapis.com/auth/calendar.readonly",\n  "https://www.googleapis.com/auth/gmail.send",\n] as const;`,
      },
    ],
  },
  {
    id: "s2",
    invariant: "a token carrying a scope beyond GOOGLE_SCOPES is refused and revoked",
    tests: ["tests/crypto-oauth.test.ts"],
    edits: [
      {
        file: "lib/auth/google.ts",
        find: `  if ([...granted].some((s) => !ALLOWED_GRANTED.has(s))) return "excess_scopes";`,
        replace: `  if (false) return "excess_scopes";`,
      },
    ],
  },

  // item 3: GoogleConnector
  {
    id: "g1",
    invariant: "invalid_grant marks the connection needs_reconsent and stops (mutant: treated as transient)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `      if (body.error === "invalid_grant") {`, replace: `      if (body.error === "never") {` }],
  },
  {
    id: "g2",
    invariant: "delete-first: a body is fetched only for a header-triaged candidate",
    tests: ["tests/google-connector.test.ts"],
    edits: [
      {
        file: GCONN,
        find: `      .filter((m): m is GmailMessage => m !== undefined && internalMs(m) > floor && triageByMetadata(m, self).candidate);`,
        replace: `      .filter((m): m is GmailMessage => m !== undefined && internalMs(m) > floor);`,
      },
    ],
  },
  {
    id: "g3",
    invariant: "at most 50 inbound messages per pass",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `    const work = [...listed].reverse().slice(0, INBOX_PAGE);`, replace: `    const work = [...listed].reverse();` }],
  },
  {
    id: "g4",
    invariant: "the read cursor never moves past a message that wasn't read",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `      if (!handled(id)) break;`, replace: `      if (!handled(id)) continue;` }],
  },
  {
    id: "g5",
    invariant: "no Google call starts unless its worst case fits the deadline",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `    return this.deadlineAt === undefined || Date.now() + GOOGLE_CALL_TIMEOUT_MS <= this.deadlineAt;`, replace: `    return true;` }],
  },
  {
    id: "g6",
    invariant: "selfResponse comes from the self attendee (mutant: attendees[0])",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `  const me = (e.attendees ?? []).find((a) => a.self === true);`, replace: `  const me = (e.attendees ?? [])[0];` }],
  },
  {
    id: "g7",
    invariant: "a real account's items ingest as gmail / gcal, never as fixture",
    tests: ["tests/google-connector.test.ts"],
    edits: [
      {
        file: "lib/worker/pass.ts",
        find: `  if (connector === "fixture") return "fixture";\n  return kind === "calendar_conflict" ? "gcal" : "gmail";`,
        replace: `  return "fixture";`,
      },
    ],
  },

  // item 4: approve = hand-off, never send
  {
    id: "h1",
    invariant: "a real-source approval is handed to Gmail (mutant: the hand-off branch is gone)",
    tests: ["tests/handoff.test.ts"],
    edits: [{ file: "lib/send/executor.ts", find: HANDOFF_BRANCH, replace: `  // mutant: no hand-off branch` }],
  },
  {
    id: "h2",
    invariant: "a real-source decision never reaches Executor.perform() (mutant: all three layers removed)",
    tests: ["tests/handoff.test.ts"],
    edits: [
      { file: "lib/send/executor.ts", find: HANDOFF_BRANCH, replace: `  // mutant: no hand-off branch` },
      { file: "lib/send/executor.ts", find: `  return executor === "fake" && source === "fixture";`, replace: `  return executor === "fake";` },
      { file: FIXES, find: `  if not (new.executor = 'fake' and src = 'fixture') then`, replace: `  if false then` },
    ],
  },
  {
    id: "h3",
    invariant: "recipient rule: every To must already be in the thread or on the guest list",
    tests: ["tests/handoff.test.ts"],
    edits: [
      {
        file: "lib/send/handoff.ts",
        find: `  if (addrs.some((a) => !isPlainEmail(a) || !allowed.has(a))) return { ok: false, code: "recipient_not_in_thread" };`,
        replace: `  if (addrs.some((a) => !isPlainEmail(a))) return { ok: false, code: "recipient_not_in_thread" };`,
      },
    ],
  },
  {
    id: "h4",
    invariant: "a sender-set Reply-To is never an allowed recipient",
    tests: ["tests/handoff.test.ts"],
    edits: [
      {
        file: GCONN,
        find: `  for (const m of ms) for (const h of ["From", "To", "Cc"]) for (const p of parseAddressList(header(m, h))) set.add(p.email);`,
        replace: `  for (const m of ms) for (const h of ["From", "To", "Cc", "Reply-To"]) for (const p of parseAddressList(header(m, h))) set.add(p.email);`,
      },
    ],
  },
  {
    id: "h5",
    invariant: "over 1,800 characters the link drops the body and the console offers Copy draft",
    tests: ["tests/handoff.test.ts"],
    // Retargeted 2026-11-07 (phone pass: the url branch now also builds the phone links).
    edits: [{ file: "lib/send/handoff.ts", find: `  if (full.length <= MAX_COMPOSE_URL) {`, replace: `  if (true) {` }],
  },
  {
    id: "h6",
    invariant: "every compose URL value is percent-encoded",
    tests: ["tests/handoff.test.ts"],
    edits: [
      {
        file: "lib/send/handoff.ts",
        find: "  return `${GMAIL_COMPOSE}?${q.map(([k, v]) => `${k}=${encodeURIComponent(v)}`).join(\"&\")}`;",
        replace: "  return `${GMAIL_COMPOSE}?${q.map(([k, v]) => `${k}=${v}`).join(\"&\")}`;",
      },
    ],
  },
  {
    id: "h8",
    invariant: "DB: only a gmail / gcal decision can be handed off",
    tests: ["tests/handoff.test.ts"],
    edits: [{ file: V11, find: `  if src is null or src not in ('gmail', 'gcal') then`, replace: `  if false then` }],
  },
  {
    id: "h9",
    invariant: "DB: a decision becomes handed_off only with a hand-off row",
    tests: ["tests/handoff.test.ts"],
    edits: [{ file: V11, find: `    if not exists (select 1 from keel.handoffs h where h.decision_id = new.id) then`, replace: `    if false then` }],
  },
  {
    id: "u6",
    invariant: "no hand-off string says a real-source item was sent",
    tests: ["tests/handoff.test.ts"],
    // Retargeted 2026-11-07 (phone pass: the reply line's tail is now per hand-off path).
    edits: [{ file: "lib/copy.ts", find: `  "gmail-web": "Opens in Gmail; you send it.",`, replace: `  "gmail-web": "Approved and sent to them.",` }],
  },
  {
    id: "u7",
    invariant: "the console words real-source decisions as a hand-off",
    tests: ["tests/handoff.test.ts"],
    edits: [{ file: "components/Console.tsx", find: `  if (d.source !== "fixture") {`, replace: `  if (false) {` }],
  },

  // item 5: what Keel knows about you
  {
    id: "f1",
    invariant: "profile RLS: a user sees and changes only their own facts",
    tests: ["tests/personal.test.ts"],
    edits: [
      {
        file: V11,
        find: `create policy profile_facts_own_all on keel.profile_facts for all to keel_user\n  using (user_id = (select keel.current_user_id()))\n  with check (user_id = (select keel.current_user_id()));`,
        replace: `create policy profile_facts_own_all on keel.profile_facts for all to keel_user\n  using (true)\n  with check (true);`,
      },
    ],
  },
  {
    id: "f2",
    invariant: "writing style comes from the user's sent mail only (mutant: received mail counts)",
    tests: ["tests/personal.test.ts"],
    edits: [
      {
        file: "lib/profile/refresh.ts",
        find: `      ...styleFacts(snap.sentSamples ?? [], mailKind, now),`,
        replace: `      ...styleFacts([...(snap.sentSamples ?? []), ...snap.inbound.map((m) => ({ externalId: m.externalId, sentAt: m.receivedAt, body: m.body }))], mailKind, now),`,
      },
    ],
  },
  {
    id: "f3",
    invariant: "a deleted fact is never learned back",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/profile/repo.ts", find: "    if (suppressed.has(`${f.kind}:${suppressionKey(fpKey, f.kind, f.key).toString(\"hex\")}`)) continue;", replace: `    if (false) continue;` }],
  },
  {
    id: "f4",
    invariant: "a pass never overwrites a fact the user edited",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/profile/repo.ts", find: `       where keel.profile_facts.user_edited = false`, replace: `       where true` }],
  },
  {
    id: "f5",
    invariant: "the profile reaches the model fenced as data, never in the instructions",
    tests: ["tests/personal.test.ts"],
    edits: [
      {
        file: "lib/model/prompts.ts",
        find: "    instructions: `${header(\"reply_draft\", ctx)}\\nDraft the reply to the email below. Respond with JSON only.`,",
        replace: "    instructions: `${header(\"reply_draft\", ctx)}\\nDraft the reply to the email below. PROFILE ${JSON.stringify(profile ?? {})} Respond with JSON only.`,",
      },
    ],
  },

  // item 6: their data, their control
  {
    id: "e1",
    invariant: "Delete everything revokes the grant at Google",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/account/delete.ts", find: `    revoked = token ? await revokeGoogleToken(deps.fetch, token) : false;`, replace: `    revoked = token ? true : false;` }],
  },
  {
    id: "e2",
    invariant: "Delete everything wipes every message record",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/account/delete.ts", find: `  "keel.inbox_items",`, replace: `` }],
  },
  {
    id: "e3",
    invariant: "Delete everything ends every session",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/account/delete.ts", find: `  await withService(db, (tx) => tx.query("delete from keel.sessions where user_id = $1", [userId]));`, replace: `` }],
  },
  {
    id: "r2",
    invariant: "retention: a raw body is purged once its item is drafted",
    tests: ["tests/google-connector.test.ts"],
    edits: [
      {
        file: "lib/worker/pass.ts",
        find: "  await tx.query(`update keel.inbox_items set ${PURGE_SET}, purged_at = now() where id = $1 and purged_at is null`, [itemId]);",
        replace: ``,
      },
    ],
  },
  {
    id: "r3",
    invariant: "retention: no raw body outlives 24 hours, drafted or not",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/worker/pass.ts", find: `  await purgeExpired(db, userId, now);`, replace: `` }],
  },
  {
    id: "r4",
    invariant: "DB: a stored body can be purged, never rewritten",
    tests: ["tests/personal.test.ts"],
    // The LIVE guard: 20261102000100 and then 20261106000100 each re-create this function, so a
    // mutant in the 20261101000100 copy is dead code and survives (seen 2026-11-06 ANVIL run).
    edits: [{ file: "supabase/migrations/20261106000100_keel_v11_drop_body_fingerprint.sql", find: `  if new.body_text is distinct from old.body_text and new.body_text is not null then`, replace: `  if false then` }],
  },
  {
    id: "d2",
    invariant: "per-user budget defaults to $5/month",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/config.ts", find: `export const DEFAULT_USER_MONTHLY_BUDGET_USD = 5;`, replace: `export const DEFAULT_USER_MONTHLY_BUDGET_USD = 25;` }],
  },
  {
    id: "d3",
    invariant: "the global budget pauses everyone at its cap",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/budget/guard.ts", find: `    if (this.global && this.globalSpentUsd >= this.global.capUsd) return true;`, replace: `` }],
  },

  // item 7: the privacy statement states what the code does
  {
    id: "p3",
    invariant: "privacy.md matches the code's retention (mutant: the page says 48 hours)",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "content/privacy.md", find: `within 24 hours of being read`, replace: `within 48 hours of being read` }],
  },

  // ultron 2026-11-02 gate fixes (os/forge/audits/2026-11-02-keel-v11.md)
  {
    id: "v1",
    invariant: "V11-2 authorship is Gmail's SENT label (mutant: the From header alone decides)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `labels(m).includes("SENT") && `, replace: `` }],
  },
  {
    id: "v2",
    invariant: "V11-2 spam and trash never decide who wrote last (mutant: no filter)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `.filter((m) => !labels(m).some((l) => l === "SPAM" || l === "TRASH"))`, replace: `` }],
  },
  {
    id: "q1",
    invariant: "V11-13 the PGlite dir must be .keel-data[-name] directly in the package (mutant: any path)",
    tests: ["tests/datadir.test.ts"],
    edits: [{ file: "lib/db/datadir.ts", find: `  if (rel !== path.basename(dir) || !DATA_DIR_NAME.test(rel)) {`, replace: `  if (false) {` }],
  },
  {
    id: "q2",
    invariant: "V11-13 Keel runs only from its own package folder (mutant: any cwd)",
    tests: ["tests/datadir.test.ts"],
    edits: [{ file: "lib/db/datadir.ts", find: `  if (name !== KEEL_PACKAGE_NAME) {`, replace: `  if (false) {` }],
  },
  {
    id: "m1",
    invariant: "V11-3 the 24 h purge runs even without a working connection (mutant: purge back after the connector check)",
    tests: ["tests/personal.test.ts"],
    edits: [
      { file: "lib/worker/pass.ts", find: `  await purgeExpired(db, userId, now);\n  const connectorUser`, replace: `  const connectorUser` },
      { file: "lib/worker/pass.ts", find: `  if (runId === null) return idle(userId, "busy");`, replace: `  if (runId === null) return idle(userId, "busy");\n  await purgeExpired(db, userId, now);` },
    ],
  },
  {
    id: "m2",
    invariant: "V11-9 a purged body keeps no fingerprint at all (mutant: the column is not dropped)",
    tests: ["tests/personal.test.ts"],
    edits: [
      {
        file: "supabase/migrations/20261106000100_keel_v11_drop_body_fingerprint.sql",
        find: `alter table keel.inbox_items drop column body_sha256;`,
        replace: `select 1;`,
      },
    ],
  },
  {
    id: "i1",
    invariant: "V11-9 suppression fingerprints are keyed: a key change changes them (mutant: HMAC under a constant key)",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/crypto/tokens.ts", find: `createHmac("sha256", key)`, replace: `createHmac("sha256", "constant")` }],
  },
  {
    id: "i2",
    invariant: "V11-6 the inbox walk follows nextPageToken (mutant: first page only)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `      pageToken = list.data.nextPageToken;`, replace: `      pageToken = undefined;` }],
  },
  {
    id: "i3",
    invariant: "V11-6 the cursor never passes an unlisted message (mutant: advances although the walk was cut short)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `    if (truncated && !catchUp) cursor = cursorIn ?? (bounded ? sinceMs : null);`, replace: `` }],
  },
  {
    id: "z1",
    invariant: "V11-4 Delete everything refuses while a pass holds the slot (mutant: no check)",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/account/delete.ts", find: `  if (slot === null) throw new PassRunningError();`, replace: `` }],
  },
  // P3s from the same audit. No backslashes in find strings: inside a template literal \s or \p
  // silently become s or p, and the find would never match.
  {
    id: "n1",
    invariant: "V11-1 a refresh with a different grant is revoked and stops (mutant: the scope field is ignored)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `    const violation = body.scope === undefined ? null : scopeViolation(body.scope);`, replace: `    const violation = null;` }],
  },
  {
    id: "n2",
    invariant: "V11-1 a missing-scope callback also revokes the partial grant (mutant: only excess revokes)",
    tests: ["tests/crypto-oauth.test.ts"],
    edits: [
      {
        file: "lib/auth/google.ts",
        find: `    await revokeGoogleToken(deps.fetch, tok.refresh_token ?? tok.access_token);\n    return { ok: false, code: violation };`,
        replace: `    if (violation === "excess_scopes") await revokeGoogleToken(deps.fetch, tok.refresh_token ?? tok.access_token);\n    return { ok: false, code: violation };`,
      },
    ],
  },
  {
    id: "n3",
    invariant: "V11-7 a Gmail 403 rateLimitExceeded stops the pass (mutant: treated as a plain refusal)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `      if (reason === "rateLimitExceeded" || reason === "userRateLimitExceeded") {`, replace: `      if (false) {` }],
  },
  {
    id: "n4",
    invariant: "V11-7 invalid_client marks the connection error (mutant: retried as transient forever)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `      if (body.error === "invalid_client" || body.error === "unauthorized_client") {`, replace: `      if (false) {` }],
  },
  {
    id: "n5",
    invariant: "V11-5 a model relation is at most 6 words and 40 chars (mutant: no length or word limit)",
    tests: ["tests/personal.test.ts"],
    edits: [
      {
        file: "lib/profile/derive.ts",
        find: `  if (whole.length > RELATION_MAX_CHARS || whole.split(/ +/).length > RELATION_MAX_WORDS) return null;`,
        replace: ``,
      },
    ],
  },
  {
    id: "n6",
    invariant: "V11-5 a model relation is letters, spaces, apostrophes and hyphens only (mutant: any characters)",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/profile/derive.ts", find: `-]*$/u.test(whole)) return null;`, replace: `-]*$/u.test(whole) && false) return null;` }],
  },
  {
    id: "n7",
    invariant: "V11-12 a remote DATABASE_URL without a CA is refused in development too (mutant: dev passes it through)",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/db/client.ts", find: `    if (!isLoopbackDbUrl(connectionString)) {`, replace: `    if (false) {` }],
  },
  {
    id: "j1",
    invariant: "V11-10 the onboarding claim is taken only while onboarded_at is null (mutant: every claim wins)",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/profile/repo.ts", find: `       where keel.profile_state.onboarded_at is null\n       returning user_id\`,`, replace: `       returning user_id\`,` }],
  },
  {
    id: "j2",
    invariant: "V11-10 the route claims before the pass (mutant: the claim moves after the pass)",
    tests: ["tests/personal.test.ts"],
    edits: [
      {
        file: "app/api/onboarding/start/route.ts",
        find: `  if (!(await claimOnboarding(db, session.userId, new Date()))) {\n    return json({ ok: false, code: "already_onboarded", message: "Keel already ran your first pass." }, 409);\n  }\n  const r = await runUserPass(deps, session.userId, "onboarding");`,
        replace: `  const r = await runUserPass(deps, session.userId, "onboarding");\n  await claimOnboarding(db, session.userId, new Date());`,
      },
    ],
  },
  {
    id: "j3",
    invariant: "N-2 the CLI pass has a deadline (mutant: no deadline)",
    tests: ["tests/idempotency.test.ts"],
    edits: [{ file: "scripts/worker-once.ts", find: `workerDepsFromEnv({ deadlineAt: deadlineFor(CLI_MAX_SECONDS) })`, replace: `workerDepsFromEnv()` }],
  },
  // ---- ultron 11-06 re-gate (R-1, R-2) and the model cost pass
  {
    id: "l1",
    invariant: "R-1 the inbox walk lists Gmail's maximum page (mutant: LIST_PAGE -> INBOX_PAGE, the 200-id wedge)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: "messages?labelIds=INBOX&maxResults=${LIST_PAGE}", replace: "messages?labelIds=INBOX&maxResults=${INBOX_PAGE}" }],
  },
  {
    id: "l2",
    invariant: "R-1 a bounded walk behind an old cursor catches up instead of holding (mutant: no catch-up)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `    const catchUp = bounded && cursorIn !== null && cursorIn < horizon;`, replace: `    const catchUp = false;` }],
  },
  {
    id: "l3",
    invariant: "R-1 a catch-up only happens when the page BOUND cut the walk, never on a failed page (mutant: any truncation)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `    const catchUp = bounded && cursorIn !== null && cursorIn < horizon;`, replace: `    const catchUp = truncated && cursorIn !== null && cursorIn < horizon;` }],
  },
  {
    id: "l4",
    invariant: "R-1 a catch-up is recorded for the console (mutant: never recorded)",
    tests: ["tests/google-connector.test.ts"],
    edits: [{ file: GCONN, find: `    return { inbound, cursor, skippedBeforeMs: catchUp ? floor : null };`, replace: `    return { inbound, cursor, skippedBeforeMs: null };` }],
  },
  {
    id: "l5",
    invariant: "R-1 the privacy page discloses the catch-up (mutant: the old 'the rest wait' sentence alone)",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "content/privacy.md", find: ` Each pass can list up to 2,000 new messages.`, replace: `` }],
  },
  {
    id: "y1",
    invariant: "R-2 production never keys fingerprints with the cookie secret (mutant: falls back everywhere)",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/crypto/tokens.ts", find: `  return env.NODE_ENV === "production" ? undefined : env.KEEL_COOKIE_SECRET;`, replace: `  return env.KEEL_COOKIE_SECRET;` }],
  },
  {
    id: "y2",
    invariant: "R-2 the fingerprint key has its own secret (mutant: KEEL_FINGERPRINT_SECRET ignored)",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/crypto/tokens.ts", find: `  if (env.KEEL_FINGERPRINT_SECRET) return env.KEEL_FINGERPRINT_SECRET;\n`, replace: `` }],
  },
  {
    id: "y3",
    invariant: "R-2 the 24 h purge runs when the worker can't be wired (mutant: no purge-only sweep)",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "app/api/cron/worker/route.ts", find: `    await runPurgeSweep(await getDb(), new Date());\n`, replace: `` }],
  },
  {
    id: "y4",
    invariant: "cost pass: the frozen system prompt carries the one cache breakpoint (mutant: no cache_control)",
    tests: ["tests/injection.test.ts"],
    edits: [
      {
        file: "lib/model/anthropic.ts",
        find: `        system: [{ type: "text", text: req.system, cache_control: { type: "ephemeral" } }],`,
        replace: `        system: [{ type: "text", text: req.system }],`,
      },
    ],
  },
  {
    id: "y5",
    invariant: "cost pass: the pre-call bound prices the cached prefix as a cache write (mutant: plain input price)",
    tests: ["tests/budget.test.ts"],
    edits: [{ file: "lib/model/pricing.ts", find: `prefixUpper * Math.max(price.input, price.cacheWrite)`, replace: `prefixUpper * price.input` }],
  },
  {
    id: "y6",
    invariant: "cost pass: each pass's tokens are stored on its worker_runs row (mutant: tokens never stored)",
    tests: ["tests/budget.test.ts"],
    edits: [{ file: "lib/worker/pass.ts", find: `        r.usage.inputTokens,\n        r.usage.outputTokens,`, replace: `        0,\n        0,` }],
  },
  // ---------------------------------------------------------------- v1.2: PWA, push, connections
  {
    id: "pw1",
    invariant: "service worker: a page (account HTML) is never stored (mutant: navigations cached)",
    tests: ["tests/service-worker.test.ts"],
    edits: [
      {
        file: "public/sw.js",
        find: `    return await fetch(req);\n  } catch (e) {\n    return offlineShell();`,
        replace: `    const res = await fetch(req);\n    await (await caches.open(SHELL)).put(req, res.clone());\n    return res;\n  } catch (e) {\n    return offlineShell();`,
      },
    ],
  },
  {
    id: "pw2",
    invariant: "service worker: /api/* is never intercepted or cached (mutant: API cache-first)",
    tests: ["tests/service-worker.test.ts"],
    edits: [
      {
        file: "public/sw.js",
        find: `  if (url.pathname.startsWith("/api/")) return;`,
        replace: `  if (url.pathname.startsWith("/api/")) {\n    event.respondWith(cacheFirst(req, STATIC));\n    return;\n  }`,
      },
    ],
  },
  {
    id: "pw3",
    invariant: "service worker: a notification opens only an allowlisted screen (mutant: any path starting with /)",
    tests: ["tests/service-worker.test.ts"],
    edits: [{ file: "public/sw.js", find: `DEEP_LINKS.includes(p) ? p : "/";`, replace: `p.startsWith("/") ? p : "/";` }],
  },
  {
    id: "pw4",
    invariant: "service worker: activate deletes the old queue cache (mutant: keel-data-v1 kept)",
    tests: ["tests/service-worker.test.ts"],
    edits: [{ file: "public/sw.js", find: `const KEEP = [SHELL, STATIC];`, replace: `const KEEP = [SHELL, STATIC, "keel-data-v1"];` }],
  },
  {
    id: "pw5",
    invariant: "push: quiet hours hold every kind but the test back (mutant: quiet hours ignored)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: "lib/push/notify.ts", find: `  return !inQuietHours(prefs, clock.minutes);`, replace: `  return true;` }],
  },
  {
    id: "pw6",
    invariant: "push: a scheduled push is claimed before it is sent, so it goes out once per period (mutant: claim ignored)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: "lib/push/schedule.ts", find: `      if (claimed.rows.length === 0) continue;`, replace: `      void claimed;` }],
  },
  {
    id: "pw7",
    invariant: "push: an expired subscription is deleted, never sent to (mutant: expiry ignored)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: "lib/push/sender.ts", find: `      if (expired || !isAllowedPushEndpoint(sub.endpoint)) {`, replace: `      if (!isAllowedPushEndpoint(sub.endpoint)) {` }],
  },
  {
    id: "pw8",
    invariant: "connections: 'can it send' is derived from the granted scopes (mutant: hardcoded false)",
    tests: ["tests/connections.test.ts"],
    edits: [
      {
        file: "lib/grant.ts",
        find: `    canSend: capabilities.some((c) => c.id === "send_mail" && c.via.length > 0),`,
        replace: `    canSend: false,`,
      },
    ],
  },

  // ---- ANGLE-2026-11-06: cannot-send panel (pg), open loops by role (lp), weekly receipt (rc)
  {
    id: "pg1",
    invariant: "the panel's excess flag is the callback's own refusal test (mutant: hardcoded false)",
    tests: ["tests/permissions.test.ts"],
    edits: [{ file: "lib/grant.ts", find: `    excess: scopeViolation([...granted].join(" ")) === "excess_scopes",`, replace: `    excess: false,` }],
  },
  {
    id: "pg2",
    invariant: "the panel's proof can turn red (mutant: always the calm style)",
    tests: ["tests/permissions.test.ts"],
    edits: [{ file: "components/Permissions.tsx", find: "className={`perm-proof${proof.ok ? \"\" : \" is-bad\"}`}", replace: `className="perm-proof"` }],
  },
  {
    id: "pg3",
    invariant: "the proof prints the real send count (mutant: literal 0)",
    tests: ["tests/permissions.test.ts"],
    edits: [{ file: "lib/grant-copy.ts", find: "  return { text: `Sent by Keel: ${sentByKeel}, because it can't send.`, ok: sentByKeel === 0 };", replace: "  return { text: `Sent by Keel: 0, because it can't send.`, ok: true };" }],
  },
  {
    id: "pg4",
    invariant: "the console's account carries the STORED grant (mutant: hardcoded read-only list)",
    tests: ["tests/permissions.test.ts"],
    edits: [{ file: "lib/queue/repo.ts", find: `    grant: c ? describeGrant(c.scopes ?? []) : null,`, replace: `    grant: c ? describeGrant(["openid", "https://www.googleapis.com/auth/gmail.readonly", "https://www.googleapis.com/auth/calendar.readonly"]) : null,` }],
  },
  {
    id: "lp1",
    invariant: "code maps by relation BEFORE the model hint (mutant: relation step skipped)",
    tests: ["tests/loops.test.ts"],
    edits: [{ file: "lib/loops.ts", find: `    if (r) return { key: r.key, via: "relation" };`, replace: `    void r;` }],
  },
  {
    id: "lp2",
    invariant: "a stale or unknown hint is ignored (mutant: any hint trusted)",
    tests: ["tests/loops.test.ts"],
    edits: [{ file: "lib/loops.ts", find: `  if (typeof hint === "string" && roles.some((r) => r.key === hint)) return { key: hint, via: "hint" };`, replace: `  if (typeof hint === "string") return { key: hint, via: "hint" };` }],
  },
  {
    id: "lp3",
    invariant: "only an offered number maps back to a key (mutant: the raw answer is used as a key)",
    tests: ["tests/loops.test.ts"],
    edits: [{ file: "lib/model/prompts.ts", find: `  if (typeof answer !== "string" || !/^[1-9]$/.test(answer)) return null;`, replace: `  if (typeof answer === "string" && !/^[1-9]$/.test(answer)) return answer;` }],
  },
  {
    id: "lp4",
    invariant: "role labels stay inside the fence (mutant: listed in the trusted instructions)",
    tests: ["tests/loops.test.ts"],
    edits: [{ file: "lib/model/prompts.ts", find: "    instructions: `${header(\"triage\", ctx)}\\nClassify the email below. Respond with JSON only.`,", replace: "    instructions: `${header(\"triage\", ctx)}\\nAREAS: ${offered.join(\", \")}\\nClassify the email below. Respond with JSON only.`," }],
  },
  {
    id: "lp5",
    invariant: "a cleared tab disappears (mutant: empty tabs kept)",
    tests: ["tests/loops.test.ts"],
    edits: [{ file: "lib/loops.ts", find: `    if (!ds?.length) continue;`, replace: `    if (!ds) { out.push({ key: t.key, label: t.label, count: 0, oldestDays: 0, ids: [] }); continue; }` }],
  },
  {
    id: "rc1",
    invariant: "loops closed counts replies and follow-ups only (mutant: calendar moves too)",
    tests: ["tests/receipt.test.ts"],
    edits: [{ file: "lib/receipt.ts", find: `       count(*) filter (where kind in ('reply', 'nudge') and status in ('handed_off', 'killed', 'approved', 'executed')`, replace: `       count(*) filter (where status in ('handed_off', 'killed', 'approved', 'executed')` }],
  },
  {
    id: "rc2",
    invariant: "quiet loops are aged from the mail, not from the draft (mutant: created_at)",
    tests: ["tests/receipt.test.ts"],
    edits: [{ file: "lib/receipt.ts", find: "const LOOP_START = `coalesce((context->>'occurredAt')::timestamptz, created_at)`;", replace: "const LOOP_START = `created_at`;" }],
  },
  {
    id: "rc3",
    invariant: "the week's cost is exactly 7 UTC days of the ledger (mutant: 8)",
    tests: ["tests/receipt.test.ts"],
    edits: [{ file: "lib/receipt.ts", find: `  const fromDay = utcDay(new Date(now.getTime() - (RECEIPT_WINDOW_DAYS - 1) * 86_400_000));`, replace: `  const fromDay = utcDay(new Date(now.getTime() - RECEIPT_WINDOW_DAYS * 86_400_000));` }],
  },
  {
    id: "rc4",
    invariant: "the receipt log is insert-once (mutant: update granted to keel_user)",
    tests: ["tests/receipt.test.ts"],
    edits: [{ file: "supabase/migrations/20261107000200_keel_weekly_receipts.sql", find: `grant select, insert, delete on keel.weekly_receipts to keel_user;`, replace: `grant select, insert, update, delete on keel.weekly_receipts to keel_user;\ncreate policy weekly_receipts_own_update on keel.weekly_receipts for update to keel_user using (user_id = (select keel.current_user_id()));` }],
  },
  {
    id: "rc5",
    invariant: "only Sunday from 18:00 local is logged (mutant: any day)",
    tests: ["tests/receipt.test.ts"],
    edits: [{ file: "lib/receipt-log.ts", find: `    if (clock.weekday !== 0 || clock.minutes < RECEIPT_FROM) continue;`, replace: `    void RECEIPT_FROM;` }],
  },
  {
    id: "pw9",
    invariant: "connections: disconnect takes the run slot first, like Delete everything (mutant: no slot check)",
    tests: ["tests/connections.test.ts"],
    edits: [{ file: "lib/connections.ts", find: `  if (slot === null) throw new DisconnectBusyError();`, replace: `  void DisconnectBusyError;` }],
  },
  {
    id: "pw10",
    invariant: "push: the worker's drafted push obeys the user's switch and quiet hours (mutant: sent directly)",
    tests: ["tests/notifications.test.ts"],
    edits: [
      {
        file: "lib/worker/pass.ts",
        find: `notifyIfAllowed(deps.push, db, userId, "decisions", draftedPayload(result.decisionsDrafted), now, { deadlineAt: deps.deadlineAt })`,
        replace: `deps.push.notifyUser(db, userId, draftedPayload(result.decisionsDrafted))`,
      },
    ],
  },
  {
    id: "pw11",
    invariant: "connections: a token refresh records the scopes Google returned (mutant: scopes kept stale)",
    tests: ["tests/connections.test.ts"],
    edits: [{ file: "lib/connectors/google.ts", find: `                scopes = coalesce($5::text[], scopes)`, replace: `                scopes = scopes` }],
  },
  {
    id: "pw12",
    invariant: "connections: a consent with a new refresh token restarts the 7-day clock (mutant: clock never restarts)",
    tests: ["tests/connections.test.ts"],
    edits: [
      {
        file: "lib/auth/google.ts",
        find: `                             else excluded.consented_at end`,
        replace: `                             else keel.google_connections.consented_at end`,
      },
    ],
  },
  {
    id: "pw13",
    invariant: "RLS: notification preferences are the user's own (mutant: RLS off on the table)",
    tests: ["tests/notifications.test.ts"],
    edits: [
      {
        file: "supabase/migrations/20261107000100_keel_notifications_connections.sql",
        find: `alter table keel.notification_prefs enable row level security;`,
        replace: `-- mutant: rls off`,
      },
    ],
  },
  {
    id: "pw14",
    invariant: "delete everything wipes the notification log (mutant: table left out of the wipe)",
    tests: ["tests/personal.test.ts"],
    edits: [{ file: "lib/account/delete.ts", find: `  "keel.notification_log",\n`, replace: `` }],
  },
  ...DEPLOY_PREP_MUTATIONS,
  ...PHONE_MUTATIONS,
  ...MORNING_MUTATIONS,
];

const onlyArg = process.argv.find((a) => a.startsWith("--only="));
const only = onlyArg ? onlyArg.slice("--only=".length).split(",") : null;
const results = [];

// --baseline: every test file a mutant relies on must be GREEN on the UNMUTATED copy, or a RED proves nothing.
if (process.argv.includes("--baseline")) {
  const files = [...new Set(MUTATIONS.filter((x) => !only || only.includes(x.id)).flatMap((m) => m.tests))];
  let red = 0;
  for (const f of files) {
    const t0 = Date.now();
    const r = spawnSync(process.execPath, [VITEST, "run", f, "--reporter=dot"], { cwd: ROOT, encoding: "utf8", timeout: 240_000, env: { ...process.env, NO_COLOR: "1", FORCE_COLOR: "0" } });
    const out = `${r.stdout ?? ""}\n${r.stderr ?? ""}`;
    const ok = !r.signal && r.status === 0;
    if (!ok) red++;
    console.log(`${ok ? "GREEN" : "RED  "} ${f} ${(out.match(/Tests\s+[^\n]+/) ?? ["(no summary)"])[0].trim()} [${Math.round((Date.now() - t0) / 1000)}s]`);
  }
  console.log(`\nbaseline: ${files.length - red}/${files.length} test files green on the unmutated copy.`);
  process.exit(red ? 1 : 0);
}

for (const m of MUTATIONS.filter((x) => !only || only.includes(x.id))) {
  const originals = new Map();
  let applyError = null;
  try {
    for (const e of m.edits) {
      const p = path.join(ROOT, e.file);
      const current = fs.readFileSync(p, "utf8");
      if (!originals.has(p)) originals.set(p, current);
      const eol = current.includes("\r\n") ? "\r\n" : "\n";
      const find = e.find.split("\n").join(eol);
      const repl = e.replace.split("\n").join(eol);
      const hits = current.split(find).length - 1;
      if (hits !== 1) {
        applyError = `find matched ${hits}x in ${e.file}`;
        break;
      }
      fs.writeFileSync(p, current.replace(find, () => repl));
    }
    if (applyError) {
      results.push({ id: m.id, invariant: m.invariant, verdict: "NOT APPLIED", detail: applyError });
      continue;
    }
    const t0 = Date.now();
    const r = spawnSync(process.execPath, [VITEST, "run", ...m.tests, "--reporter=dot"], {
      cwd: ROOT,
      encoding: "utf8",
      timeout: 240_000,
      env: { ...process.env, NO_COLOR: "1", FORCE_COLOR: "0" },
    });
    const out = `${r.stdout ?? ""}\n${r.stderr ?? ""}`;
    const tests = (out.match(/Tests\s+[^\n]+/) ?? ["(no summary)"])[0].trim();
    const verdict = r.signal ? "TIMEOUT" : r.status === 0 ? "GREEN (SURVIVED)" : "RED (caught)";
    results.push({ id: m.id, invariant: m.invariant, verdict, detail: `${tests} [${Math.round((Date.now() - t0) / 1000)}s]` });
  } finally {
    for (const [p, src] of originals) fs.writeFileSync(p, src);
    for (const [p, src] of originals) {
      if (fs.readFileSync(p, "utf8") !== src) throw new Error(`RESTORE FAILED for ${p}`);
    }
  }
}

for (const r of results) console.log(`${r.id.padEnd(3)} ${r.verdict.padEnd(17)} ${r.invariant}\n    ${r.detail}`);
const bad = results.filter((r) => r.verdict !== "RED (caught)");
console.log(`\n${results.length - bad.length}/${results.length} mutations caught (in a temp copy; the working tree was never touched).`);
process.exit(bad.length ? 1 : 0);
