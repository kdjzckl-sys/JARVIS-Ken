// Server-only module: nothing under lib/db is imported by a client component (they import
// types from lib/types.ts only).
//
// One small query surface over two drivers:
//   * PGlite (embedded WASM Postgres) for local dev and the offline tests;
//   * node-postgres for a real Postgres (Supabase) via DATABASE_URL.
// Every query in the app is parameterized ($1, $2, ...). No string-built SQL.

export interface QueryResult<T> {
  rows: T[];
}

export interface Queryable {
  query<T = Record<string, unknown>>(sql: string, params?: unknown[]): Promise<QueryResult<T>>;
}

export interface Db extends Queryable {
  readonly kind: "pglite" | "pg";
  transaction<T>(fn: (tx: Queryable) => Promise<T>): Promise<T>;
  exec(sql: string): Promise<void>;
  close(): Promise<void>;
}

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export function isUuid(value: unknown): value is string {
  return typeof value === "string" && UUID_RE.test(value);
}

/**
 * Run fn as keel_user with keel.user_id set, inside one transaction. RLS then confines every
 * statement to this user's rows, whatever the SQL forgets to filter.
 */
export async function withUser<T>(db: Db, userId: string, fn: (tx: Queryable) => Promise<T>): Promise<T> {
  if (!isUuid(userId)) throw new Error("withUser: userId must be a uuid");
  return db.transaction(async (tx) => {
    await tx.query("select set_config('keel.user_id', $1, true)", [userId]);
    await tx.query("set local role keel_user");
    return fn(tx);
  });
}

/** Owner-level access. Only for sessions, user creation and the worker's user list. */
export async function withService<T>(db: Db, fn: (tx: Queryable) => Promise<T>): Promise<T> {
  return db.transaction(fn);
}

// ---------------------------------------------------------------------------- PGlite

type PGliteLike = {
  query<T>(sql: string, params?: unknown[]): Promise<{ rows: T[] }>;
  exec(sql: string): Promise<unknown>;
  transaction<T>(fn: (tx: { query<R>(sql: string, params?: unknown[]): Promise<{ rows: R[] }> }) => Promise<T>): Promise<T>;
  close(): Promise<void>;
};

export function wrapPglite(pg: PGliteLike): Db {
  return {
    kind: "pglite",
    query: async <T,>(sql: string, params: unknown[] = []) => ({ rows: (await pg.query<T>(sql, params)).rows }),
    exec: async (sql: string) => {
      await pg.exec(sql);
    },
    transaction: <T,>(fn: (tx: Queryable) => Promise<T>) =>
      pg.transaction(async (tx) =>
        fn({ query: async <R,>(sql: string, params: unknown[] = []) => ({ rows: (await tx.query<R>(sql, params)).rows }) }),
      ),
    close: () => pg.close(),
  };
}

export async function openPglite(dataDir?: string): Promise<Db> {
  const { PGlite } = await import("@electric-sql/pglite");
  const pg = dataDir ? await PGlite.create(dataDir) : await PGlite.create();
  return wrapPglite(pg as unknown as PGliteLike);
}

// ---------------------------------------------------------------------------- node-postgres

export async function openPg(connectionString: string): Promise<Db> {
  const { default: pg } = await import("pg");
  const pool = new pg.Pool({ connectionString, max: 3, idleTimeoutMillis: 10_000 });
  return {
    kind: "pg",
    query: async <T,>(sql: string, params: unknown[] = []) => {
      const r = await pool.query(sql, params);
      return { rows: r.rows as T[] };
    },
    exec: async (sql: string) => {
      await pool.query(sql);
    },
    transaction: async <T,>(fn: (tx: Queryable) => Promise<T>) => {
      const client = await pool.connect();
      try {
        await client.query("begin");
        const out = await fn({
          query: async <R,>(sql: string, params: unknown[] = []) => {
            const r = await client.query(sql, params);
            return { rows: r.rows as R[] };
          },
        });
        await client.query("commit");
        return out;
      } catch (err) {
        await client.query("rollback").catch(() => undefined);
        throw err;
      } finally {
        client.release();
      }
    },
    close: () => pool.end(),
  };
}
