import fs from "node:fs/promises";
import path from "node:path";
import type { Db } from "./client";

// Applies supabase/migrations/*.sql to an embedded PGlite database (local dev and tests).
// It refuses a real Postgres: production schema changes are applied to Neon one file at a time,
// as keel_owner, after ultron's gate (DEPLOY-READY section 3). This runner never touches a remote
// database. The folder keeps its supabase/ name; nothing here depends on Supabase.

const FILE_RE = /^\d{14}_[a-z0-9_]+\.sql$/;

export function migrationsDir(): string {
  return process.env.KEEL_MIGRATIONS_DIR ?? path.join(process.cwd(), "supabase", "migrations");
}

export async function migrate(db: Db, dir: string = migrationsDir()): Promise<string[]> {
  if (db.kind !== "pglite") {
    throw new Error("migrate() only runs against PGlite. Apply migrations to Neon by hand, in name order, as keel_owner (DEPLOY-READY section 3).");
  }
  await db.exec(
    "create schema if not exists keel_migrations;" +
      "create table if not exists keel_migrations.applied (name text primary key, applied_at timestamptz not null default now());",
  );
  const files = (await fs.readdir(dir)).filter((f) => FILE_RE.test(f)).sort();
  const done = new Set((await db.query<{ name: string }>("select name from keel_migrations.applied")).rows.map((r) => r.name));
  const applied: string[] = [];
  for (const file of files) {
    if (done.has(file)) continue;
    const sql = await fs.readFile(path.join(dir, file), "utf8");
    // `file` matched FILE_RE ([0-9a-z_.] only), so inlining it as a literal is safe.
    try {
      await db.exec(`begin;\n${sql}\n;\ninsert into keel_migrations.applied(name) values ('${file}');\ncommit;`);
    } catch (err) {
      await db.exec("rollback").catch(() => undefined);
      throw new Error(`migration ${file} failed: ${(err as Error).message}`);
    }
    applied.push(file);
  }
  return applied;
}
