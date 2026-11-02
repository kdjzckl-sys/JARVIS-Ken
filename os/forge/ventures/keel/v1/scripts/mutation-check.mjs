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

const SOURCE = process.cwd();
const ROOT = fs.mkdtempSync(path.join(os.tmpdir(), "keel-mutants-"));
for (const d of ["lib", "app", "components", "tests", "supabase", "content"]) {
  if (fs.existsSync(path.join(SOURCE, d))) fs.cpSync(path.join(SOURCE, d), path.join(ROOT, d), { recursive: true });
}
for (const f of ["vitest.config.ts", "tsconfig.json", "package.json"]) fs.copyFileSync(path.join(SOURCE, f), path.join(ROOT, f));
const NODE_MODULES_LINK = path.join(ROOT, "node_modules");
fs.symlinkSync(path.join(SOURCE, "node_modules"), NODE_MODULES_LINK, "junction");
function cleanup() {
  try {
    fs.unlinkSync(NODE_MODULES_LINK); // removes the link only, never the target
  } catch {
    /* already gone */
  }
  if (!fs.existsSync(NODE_MODULES_LINK)) fs.rmSync(ROOT, { recursive: true, force: true });
}
process.on("exit", cleanup);
const VITEST = path.join(ROOT, "node_modules", "vitest", "vitest.mjs");
const MIGRATION = "supabase/migrations/20261029000100_keel_core.sql";
const FIXES = "supabase/migrations/20261030000100_keel_gate_fixes.sql";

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
        find: `  if ([...granted].some((s) => !ALLOWED_GRANTED.has(s))) {`,
        replace: `  if (false) {`,
      },
    ],
  },
];

const onlyArg = process.argv.find((a) => a.startsWith("--only="));
const only = onlyArg ? onlyArg.slice("--only=".length).split(",") : null;
const results = [];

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
