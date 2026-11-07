// Mutants for the 2026-11-06 deploy-prep pass (STARK-DEPLOY-PREP-BRIEF tasks 1-7), imported by
// scripts/mutation-check.mjs. Same shape: each edit's `find` must match exactly once.

const WORKER = "deploy/cron-worker/worker.js";
const PRODENV = "scripts/prod-env.mjs";
const SUB = "app/api/push/subscribe/route.ts";

export const DEPLOY_PREP_MUTATIONS = [
  // ---- task 1 + 2: the Cloudflare Worker trigger
  {
    id: "cw1",
    invariant: "cron worker sends the Bearer secret (mutant: no Authorization header)",
    tests: ["tests/cron-worker.test.ts"],
    edits: [{ file: WORKER, find: "      headers: { Authorization: `Bearer ${secret}` },", replace: "      headers: {}," }],
  },
  {
    id: "cw2",
    invariant: "cron worker never logs the URL (mutant: the status line carries it)",
    tests: ["tests/cron-worker.test.ts"],
    edits: [{ file: WORKER, find: "  log(`keel-cron: status ${res.status}`);", replace: "  log(`keel-cron: status ${res.status} ${url}`);" }],
  },
  {
    id: "cw3",
    invariant: "cron worker sends the secret over https only (mutant: http allowed)",
    tests: ["tests/cron-worker.test.ts"],
    edits: [{ file: WORKER, find: `  if (url.protocol !== "https:") {`, replace: `  if (false) {` }],
  },
  {
    id: "cw4",
    invariant: "cron worker never follows a redirect with the secret (mutant: redirects followed)",
    tests: ["tests/cron-worker.test.ts"],
    edits: [{ file: WORKER, find: `      redirect: "manual",`, replace: `      redirect: "follow",` }],
  },
  {
    id: "cw5",
    invariant: "a network error is logged by name only (mutant: its message, which carries the host)",
    tests: ["tests/cron-worker.test.ts"],
    edits: [{ file: WORKER, find: "    log(`keel-cron: request failed (${name})`);", replace: "    log(`keel-cron: request failed (${name}) ${err.message}`);" }],
  },
  {
    // Rewritten 2026-11-07 (morning pass): the trigger is now vercel.json `schedules`; the legacy `crons`
    // block must stay out (Hobby refuses */15 there, and both together run the pass twice).
    id: "cw6",
    invariant: "vercel.json has no legacy crons block beside the schedule (mutant: the */15 cron is back)",
    tests: ["tests/cron-worker.test.ts"],
    edits: [
      {
        file: "vercel.json",
        find: `  "schedules": {\n`,
        replace: `  "crons": [{ "path": "/api/cron/worker", "schedule": "*/15 * * * *" }],\n  "schedules": {\n`,
      },
    ],
  },
  // ---- task 3: production secrets file
  {
    id: "pe1",
    invariant: "prod-env never overwrites an existing file (mutant: existence check gone, plain write)",
    tests: ["tests/prod-env.test.ts"],
    edits: [
      { file: PRODENV, find: "if (fs.existsSync(out)) fail(", replace: "if (false) fail(" },
      { file: PRODENV, find: `{ mode: 0o600, flag: "wx" }`, replace: `{ mode: 0o600 }` },
    ],
  },
  {
    id: "pe2",
    invariant: "prod-env prints names only (mutant: prints the cron secret)",
    tests: ["tests/prod-env.test.ts"],
    edits: [
      {
        file: PRODENV,
        find: "console.log(`prod-env: wrote ${entries.length} names to ${out}`);",
        replace: "console.log(`prod-env: wrote ${entries.length} names to ${out} ${entries.find(([k]) => k === \"CRON_SECRET\")[1]}`);",
      },
    ],
  },
  {
    id: "pe3",
    invariant: "prod-env never writes a DEPLOY-READY section 2 name (mutant: KEEL_DEV_LOGIN=true written)",
    tests: ["tests/prod-env.test.ts"],
    edits: [
      { file: PRODENV, find: `  ["KEEL_MODEL_PROVIDER", "anthropic"],`, replace: `  ["KEEL_MODEL_PROVIDER", "anthropic"],\n  ["KEEL_DEV_" + "LOGIN", "true"],` },
      { file: PRODENV, find: `  if (FORBIDDEN.includes(name) || name.startsWith("NEXT_PUBLIC_")) fail(`, replace: `  if (false) fail(` },
    ],
  },
  {
    id: "pe4",
    invariant: "prod-env writes outside the repo only (mutant: the inside-the-repo refusal gone)",
    tests: ["tests/prod-env.test.ts"],
    edits: [{ file: PRODENV, find: "  if (inside(out, root)) fail(", replace: "  if (false) fail(" }],
  },
  {
    // Rewritten 2026-11-07 (morning pass, P3-4): the PEM is now the X1 + X2 bundle from scripts/ca-bundle.mjs.
    id: "pe5",
    invariant: "prod-env's KEEL_DB_CA_PEM is the pinned ISRG X1 + X2 bundle (mutant: the check gone and the PEM truncated)",
    tests: ["tests/prod-env.test.ts"],
    edits: [
      { file: PRODENV, find: "if (caProblem) fail(", replace: "if (false) fail(" },
      { file: PRODENV, find: `  ["KEEL_DB_CA_PEM", CA_BUNDLE.replace(/\\n/g, "\\\\n")],`, replace: `  ["KEEL_DB_CA_PEM", "-----BEGIN CERTIFICATE-----"],` },
    ],
  },
  // ---- task 4: the Neon transport
  {
    id: "db1",
    invariant: "DATABASE_URL may not carry channel_binding (mutant: the parameter is let through)",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/db/client.ts", find: ` || k.toLowerCase() === "channel_binding",`, replace: `,` }],
  },
  {
    id: "db2",
    invariant: "SCRAM channel binding is on with TLS (mutant: never set)",
    tests: ["tests/boundary.test.ts"],
    edits: [{ file: "lib/db/client.ts", find: "  config.enableChannelBinding = true;\n", replace: "" }],
  },
  // ---- task 5: ultron D-2, D-3
  {
    id: "d2a",
    invariant: "D-2: an account holds at most 10 push devices (mutant: no cap)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: SUB, find: "  return (r.rows[0]?.n ?? 0) >= MAX_SUBSCRIPTIONS_PER_USER;", replace: "  return r.rows.length < 0;" }],
  },
  {
    id: "d2b",
    invariant: "D-2: notifyUser starts no send that could outlive the deadline (mutant: check gone)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: "lib/push/sender.ts", find: "      if (opts.deadlineAt !== undefined && wall() + SEND_TIMEOUT_MS > opts.deadlineAt) break;\n", replace: "" }],
  },
  {
    id: "d2c",
    invariant: "D-2: the scheduled pushes pass the cron deadline to notifyUser (mutant: dropped)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: "lib/push/schedule.ts", find: "p.payload, now, { deadlineAt: opts.deadlineAt, clock: wall });", replace: "p.payload, now);" }],
  },
  {
    id: "d2d",
    invariant: "D-2: the worker's drafted push passes the pass deadline (mutant: dropped)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: "lib/worker/pass.ts", find: "now, { deadlineAt: deps.deadlineAt })) > 0;", replace: "now)) > 0;" }],
  },
  {
    id: "d2e",
    invariant: "D-2: a refused device takes nothing from another account (mutant: the pre-check before the cross-user delete gone)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: SUB, find: "  if (await atDeviceCap(db, session.userId, endpoint, false)) return tooManyDevices();", replace: "  void atDeviceCap;" }],
  },
  {
    id: "d3a",
    invariant: "D-3: a subscription under another VAPID key is a mismatch (mutant: lengths only)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: "lib/client/device.ts", find: `  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return "mismatch";`, replace: `` }],
  },
  {
    id: "d3b",
    invariant: "D-3: settings drops a stale subscription instead of re-posting it (mutant: branch never taken)",
    tests: ["tests/notifications.test.ts"],
    edits: [{ file: "components/NotificationSettings.tsx", find: `vapidPublicKey) === "mismatch") {`, replace: `vapidPublicKey) === "never") {` }],
  },
  // ---- task 7: the deploy repo
  {
    id: "pr1",
    invariant: "publish-repo refuses kdjzckl-sys/keel by name (mutant: the named refusal gone)",
    tests: ["tests/publish-repo.test.ts"],
    edits: [{ file: "scripts/publish-repo.mjs", find: "  if (slug && REFUSED_REMOTES.includes(slug)) return", replace: "  if (false) return" }],
  },
  {
    id: "pr2",
    invariant: "publish-repo pushes only to kdjzckl-sys/keel-app (mutant: any GitHub remote)",
    tests: ["tests/publish-repo.test.ts"],
    edits: [{ file: "scripts/publish-repo.mjs", find: "  if (slug !== EXPECTED_REMOTE) return", replace: "  if (!slug) return" }],
  },
  {
    id: "pr3",
    invariant: "publish-repo refuses a PEM private key (mutant: rule gone)",
    tests: ["tests/publish-repo.test.ts"],
    edits: [{ file: "scripts/publish-repo.mjs", find: `  ["PEM private key", /-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----/],\n`, replace: `` }],
  },
  {
    id: "pr4",
    invariant: "publish-repo refuses every env file but .env.example (mutant: env files pass)",
    tests: ["tests/publish-repo.test.ts"],
    edits: [{ file: "scripts/publish-repo.mjs", find: `  if (base.startsWith(".env") && base !== ".env.example") return "env file";`, replace: `` }],
  },
  {
    id: "pr5",
    invariant: "publish-repo copies only the keel folder's tracked files (mutant: any path)",
    tests: ["tests/publish-repo.test.ts"],
    edits: [{ file: "scripts/publish-repo.mjs", find: "    if (!t.startsWith(prefix)) continue;", replace: "    void prefix;" }],
  },
  {
    id: "pr6",
    invariant: "publish-repo's working copy sits outside JARVIS (mutant: inside always false)",
    tests: ["tests/publish-repo.test.ts"],
    edits: [{ file: "scripts/publish-repo.mjs", find: `  return rel === "" || (!rel.startsWith("..") && !path.isAbsolute(rel));`, replace: `  return rel === null;` }],
  },
  // ---- task 6: phone-width tabs
  {
    id: "ui1",
    invariant: "at phone width the third tab fits: the age chip is hidden (mutant: it shows)",
    tests: ["tests/brand-ui.test.ts"],
    edits: [{ file: "app/globals.css", find: "  .tab-age { display: none; }\n", replace: "" }],
  },
  {
    id: "ui2",
    invariant: "an overflowing tab strip shows it scrolls (mutant: data-more-right never set)",
    tests: ["tests/brand-ui.test.ts"],
    edits: [{ file: "components/Console.tsx", find: `      el.toggleAttribute("data-more-right", el.scrollLeft < max - 1);`, replace: `      void max;` }],
  },
];
