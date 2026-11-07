import { type Db, openPg, openPglite } from "./client";
import { resolvePgliteDir } from "./datadir";
import { acquireDataDirLock } from "./lock";
import { migrate } from "./migrate";

export { isUuid, withService, withUser } from "./client";
export type { Db, Queryable } from "./client";

// Process-wide database handle. Kept on globalThis so Next's dev reloads reuse it.
//   DATABASE_URL set      -> node-postgres (Neon, pooled endpoint). Never auto-migrated.
//   otherwise              -> PGlite at KEEL_PGLITE_DIR (default .keel-data, gitignored),
//                             migrated on open. 'memory://' gives a throwaway database.
// On Vercel, PGlite is refused: serverless instances do not share a disk.

type Holder = { __keelDb?: Promise<Db> };

async function open(): Promise<Db> {
  const url = process.env.DATABASE_URL;
  if (url) return openPg(url);
  if (process.env.VERCEL === "1") {
    throw new Error("DATABASE_URL is required on Vercel; PGlite is for local dev and tests only.");
  }
  const raw = process.env.KEEL_PGLITE_DIR ?? ".keel-data";
  // On disk only inside the keel package, where its .gitignore covers it (lib/db/datadir.ts, V11-13).
  const dir = raw === "memory://" ? undefined : resolvePgliteDir(raw);
  if (dir) acquireDataDirLock(dir);
  const db = await openPglite(dir);
  await migrate(db);
  return db;
}

export function getDb(): Promise<Db> {
  const g = globalThis as Holder;
  if (!g.__keelDb) {
    g.__keelDb = open().catch((err) => {
      g.__keelDb = undefined;
      throw err;
    });
  }
  return g.__keelDb;
}

/** Tests only: drop the cached handle so the next getDb() opens a fresh database. */
export async function resetDbForTests(): Promise<void> {
  const g = globalThis as Holder;
  const current = g.__keelDb;
  g.__keelDb = undefined;
  if (current) await (await current).close().catch(() => undefined);
}
