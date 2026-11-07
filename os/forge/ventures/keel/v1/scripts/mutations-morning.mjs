// Mutants for the 2026-11-07 morning pass (STARK-MORNING-PASS-BRIEF items 1-6, ultron's 11-07 gate P2-1 and
// P3-1..P3-4), imported by scripts/mutation-check.mjs. Same shape: each edit's `find` must match exactly once.

const PUB = "scripts/publish-repo.mjs";
const PT = ["tests/publish-repo.test.ts"];
const POLL = "lib/client/poll.ts";
const SYNC_T = ["tests/phone-sync.test.ts"];
const SO_ROUTE = "app/api/auth/signout-all/route.ts";
const SO_T = ["tests/signout-all.test.ts"];
const CW_T = ["tests/cron-worker.test.ts"];
const CA = "scripts/ca-bundle.mjs";
const PE_T = ["tests/prod-env.test.ts"];

export const MORNING_MUTATIONS = [
  // ---- item 1, P2-1: publish-repo.mjs
  {
    id: "pr7",
    invariant: "P2-1 the remote is parsed at the host (mutant: the old unanchored substring match)",
    tests: PT,
    edits: [
      {
        file: PUB,
        find: String.raw`/^(?:https:\/\/github\.com\/|git@github\.com:|ssh:\/\/git@github\.com\/)([A-Za-z0-9-]+)\/([A-Za-z0-9._-]+?)(?:\.git)?\/?$/i`,
        replace: String.raw`/github\.com[:/]+([^/\s]+)\/([^/\s]+?)(?:\.git)?\/?$/i`,
      },
    ],
  },
  {
    id: "pr8",
    invariant: "P2-1 every push URL is checked, not just the fetch URL (mutant: push URLs dropped)",
    tests: PT,
    edits: [{ file: PUB, find: "  return [fetchUrl, ...pushUrls];", replace: "  return [fetchUrl];" }],
  },
  {
    id: "pr9",
    invariant: "P2-1 a non-empty folder that is not a repo is refused (mutant: it is git-inited and committed)",
    tests: PT,
    edits: [{ file: PUB, find: "  if (entries.length > 0) {", replace: "  if (false) {" }],
  },
  {
    id: "pr10",
    invariant: "P2-1 the index must equal the tracked list before a commit (mutant: the check is skipped)",
    tests: PT,
    edits: [{ file: PUB, find: "  if (bad) throw new PublishStop(`${bad}; nothing committed.`);", replace: "  void bad;" }],
  },
  {
    id: "pr11",
    invariant: "P2-1 *.env is refused by path, so keel-prod.env never publishes (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  if (base.endsWith(".env")) return "env file (*.env)";\n`, replace: `` }],
  },
  {
    id: "pr12",
    invariant: "P2-1 .dev.vars* is refused by path (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  if (base.startsWith(".dev.vars")) return "Worker secrets file (.dev.vars)";\n`, replace: `` }],
  },
  {
    id: "pr13",
    invariant: "P2-1 anything under .wrangler/ is refused by path (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  if (parts.includes(".wrangler")) return "wrangler state (.wrangler)";\n`, replace: `` }],
  },
  {
    id: "pr14",
    invariant: "P2-1 a Google client secret (GOCSPX-) is refused by content (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  ["Google OAuth client secret (GOCSPX-)", /GOCSPX-[A-Za-z0-9_-]{10,}/],\n`, replace: `` }],
  },
  {
    id: "pr15",
    invariant: "P2-1 a postgres URL with a password is refused by content (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: "  [\"Postgres URL with a password\", /postgres(?:ql)?:\\/\\/[^\\s:@/'\"`]+:[^\\s@/'\"`]{4,}@/i],\n", replace: `` }],
  },
  {
    id: "pr16",
    invariant: "P2-1 a Neon password (npg_) is refused by content (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  ["Neon password (npg_)", /npg_[A-Za-z0-9]{8,}/],\n`, replace: `` }],
  },
  {
    id: "pr17",
    invariant: "P2-1 the URLs are read again right before the push (mutant: the re-check is skipped)",
    tests: PT,
    edits: [{ file: PUB, find: "  if (v !== \"ok\") throw new PublishStop(`${v} ${committed ? \"Committed locally\" : \"Nothing new committed\"}, NOT pushed.`);", replace: "  void v;" }],
  },
  // ---- item 2, P3-1: the console poll's idle backoff
  {
    id: "pl1",
    invariant: "P3-1 an untouched visible tab stops the 30 s check after 10 minutes (mutant: it polls forever)",
    tests: SYNC_T,
    edits: [{ file: POLL, find: "  return now - lastUseAt < IDLE_AFTER_MS;", replace: "  return true;" }],
  },
  {
    id: "pl2",
    invariant: "P3-1 the console's interval asks the clock first (mutant: the unconditional 30 s check is back)",
    tests: SYNC_T,
    edits: [{ file: "components/Console.tsx", find: "      if (activity.shouldPoll(Date.now())) void check();", replace: "      void check();" }],
  },
  {
    id: "pl3",
    invariant: "P3-1 focus checks at once and counts as use (mutant: focus no longer touches the clock)",
    tests: SYNC_T,
    edits: [{ file: "components/Console.tsx", find: "    const onFocus = () => {\n      activity.touch(Date.now());\n", replace: "    const onFocus = () => {\n" }],
  },
  {
    id: "pl4",
    invariant: "P3-1 the first input after an idle stretch checks at once (mutant: it waits for the next tick)",
    tests: SYNC_T,
    edits: [{ file: POLL, find: "      const wasIdle = !inUse(last, now);", replace: "      const wasIdle = false;" }],
  },
  // ---- item 3, P3-2: sign out everywhere
  {
    id: "so1",
    invariant: "P3-2 sign-out-everywhere ends the caller's sessions only (mutant: the user_id predicate is gone)",
    tests: SO_T,
    edits: [
      {
        file: "lib/auth/session.ts",
        find: "where user_id = $1 and revoked_at is null returning id",
        replace: "where revoked_at is null and $1::uuid is not null returning id",
      },
    ],
  },
  {
    id: "so2",
    invariant: "P3-2 sign-out-everywhere is same-origin only (mutant: the origin check is gone)",
    tests: SO_T,
    edits: [{ file: SO_ROUTE, find: "  if (!isSameOrigin(req)) return forbidden();\n", replace: "" }],
  },
  {
    id: "so3",
    invariant: "P3-2 sign-out-everywhere clears this browser's cookie (mutant: the cookie stays)",
    tests: SO_T,
    edits: [{ file: SO_ROUTE, find: "  clearSessionCookie(res);\n", replace: "" }],
  },
  {
    id: "so4",
    invariant: "P3-2 sign-out-everywhere needs the JSON confirm (mutant: any body ends every session)",
    tests: SO_T,
    edits: [{ file: SO_ROUTE, find: "  if (!Confirm.safeParse(await readJson(req)).success) {", replace: "  if (false) {" }],
  },
  {
    id: "so5",
    invariant: "P3-2 Remove's copy is honest (mutant: the old 'no longer pushes' line is back)",
    tests: SO_T,
    edits: [
      {
        file: "app/api/push/devices/[id]/route.ts",
        find: `const REMOVED_MESSAGE = "Removed. Keel stops pushing to that device until that device opens Settings again. Lost the phone? Sign out everywhere.";`,
        replace: `const REMOVED_MESSAGE = "Removed. Keel no longer pushes to that device.";`,
      },
    ],
  },
  // ---- item 4: Vercel Schedules is the trigger (ultron's x1 still guards the Bearer check itself)
  {
    id: "vs1",
    invariant: "the schedule sends GET, the one method the route answers (mutant: requestMethod dropped, so POST)",
    tests: CW_T,
    edits: [{ file: "vercel.json", find: `      "path": "/api/cron/worker",\n      "requestMethod": "GET"\n`, replace: `      "path": "/api/cron/worker"\n` }],
  },
  {
    id: "vs2",
    invariant: "the schedule is every 15 minutes, the Hobby floor (mutant: */5, which Hobby deletes)",
    tests: CW_T,
    edits: [{ file: "vercel.json", find: `"schedule": "*/15 * * * *"`, replace: `"schedule": "*/5 * * * *"` }],
  },
  {
    id: "cr1",
    invariant: "P3-3 the scheduler gets { ok } only (mutant: the user count is back in the body)",
    tests: ["tests/boundary.test.ts"],
    edits: [
      {
        file: "app/api/cron/worker/route.ts",
        find: "  return NextResponse.json({ ok: results.every((r) => r.status !== \"error\") }, {",
        replace: "  return NextResponse.json({ ok: results.every((r) => r.status !== \"error\"), users: results.length }, {",
      },
    ],
  },
  {
    id: "cw7",
    invariant: "the fallback Worker waits past the route's 60 s maxDuration (mutant: the old 55 s abort)",
    tests: CW_T,
    edits: [{ file: "deploy/cron-worker/worker.js", find: "export const TIMEOUT_MS = 70_000;", replace: "export const TIMEOUT_MS = 55_000;" }],
  },
  // ---- item 6, P3-4: the CA bundle
  {
    id: "ca1",
    invariant: "P3-4 each root in the bundle must match its pinned SHA-256 (mutant: the fingerprint check is gone)",
    tests: PE_T,
    edits: [{ file: CA, find: "    if (cert.fingerprint256 !== roots[i].sha256) return `${roots[i].cn}: SHA-256 does not match its pin`;\n", replace: "" }],
  },
  {
    id: "ca2",
    invariant: "P3-4 KEEL_DB_CA_PEM carries X1 and X2 (mutant: X1 only, the single-root pin)",
    tests: PE_T,
    edits: [{ file: CA, find: `export const CA_BUNDLE = ISRG_ROOTS.map((r) => r.pem).join("\\n");`, replace: "export const CA_BUNDLE = ISRG_ROOTS[0].pem;" }],
  },
  {
    id: "ca3",
    invariant: "P3-4 prod-env refuses to write when the bundle fails its pins (mutant: the refusal is skipped)",
    tests: PE_T,
    edits: [{ file: "scripts/prod-env.mjs", find: "if (caProblem) fail(", replace: "if (false) fail(" }],
  },
  {
    id: "ca4",
    invariant: "P3-3 prod-env ends with the Sensitive + delete reminder (mutant: the reminder is gone)",
    tests: PE_T,
    edits: [{ file: "scripts/prod-env.mjs", find: "mark every variable Sensitive, and DELETE ${out}.", replace: "keep ${out} safe." }],
  },
  {
    id: "pv1",
    invariant: "privacy.md lists no Cloudflare processor while the Worker is undeployed (mutant: the old line is back)",
    tests: ["tests/personal.test.ts"],
    edits: [
      {
        file: "content/privacy.md",
        find: " Vercel also runs the 15-minute timer that starts each read.\n",
        replace:
          " Vercel also runs the 15-minute timer that starts each read.\n- **Cloudflare** runs the 15-minute timer that starts each read. It only calls Keel and gets back a status code.\n",
      },
    ],
  },
];
