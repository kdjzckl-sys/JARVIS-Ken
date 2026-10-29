// Local CLI: run ONE worker pass, the same code the cron route runs.
//   npm run worker:once                 every user in the local database
//   npm run worker:once -- --seed       create the fixture user first if the database is empty
// Uses DATABASE_URL if set, else the local PGlite directory (stop `next dev` first: PGlite is
// single-process, and the lockfile refuses a second opener). Prints counts only, never content.
import fs from "node:fs";
import { ensureFixtureUser } from "../lib/auth/session";
import { FIXTURE_USER } from "../lib/connectors/fixture";
import { getDb, withService } from "../lib/db";
import { workerDepsFromEnv } from "../lib/runtime";
import { runWorkerPass } from "../lib/worker/pass";

async function main(): Promise<number> {
  if (fs.existsSync(".env.local")) process.loadEnvFile(".env.local");
  const db = await getDb();
  try {
    if (process.argv.includes("--seed")) {
      const n = await withService(db, (tx) => tx.query<{ n: number }>("select count(*)::int as n from keel.users"));
      if (Number(n.rows[0]?.n ?? 0) === 0) await ensureFixtureUser(db, FIXTURE_USER);
    }
    const results = await runWorkerPass(await workerDepsFromEnv(), "cli");
    for (const r of results) {
      console.log(
        JSON.stringify({
          user: r.userId,
          status: r.status,
          itemsSeen: r.itemsSeen,
          itemsNew: r.itemsNew,
          drafted: r.decisionsDrafted,
          modelCalls: r.modelCalls,
          costUsd: Number(r.costUsd.toFixed(6)),
          pushSent: r.pushSent,
          ...(r.error ? { error: r.error } : {}),
        }),
      );
    }
    if (results.length === 0) console.log("No users yet. Sign in once, or run with --seed to create the fixture user.");
    return results.some((r) => r.status === "error") ? 1 : 0;
  } finally {
    await db.close();
  }
}

main().then(
  (code) => process.exit(code),
  (err) => {
    console.error((err as Error).message);
    process.exit(1);
  },
);
