// Server-only module: nothing under lib/db is imported by a client component (they import
// types from lib/types.ts only).
//
// One small query surface over two drivers:
//   * PGlite (embedded WASM Postgres) for local dev and the offline tests;
//   * node-postgres for a real Postgres (Neon in production) via DATABASE_URL.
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

export interface PgPoolConfig {
  connectionString: string;
  max: number;
  idleTimeoutMillis: number;
  ssl?: { ca: string; rejectUnauthorized: true };
  /** SCRAM-SHA-256-PLUS when the server offers it (Neon does): the login is bound to this TLS session. */
  enableChannelBinding?: true;
}

const PEM_CERT_RE = /-----BEGIN CERTIFICATE-----[\s\S]+?-----END CERTIFICATE-----/;

/**
 * Connection-string parameters that would decide the transport instead of the code: node-postgres
 * turns ssl* into TLS settings that override `ssl`, and channel_binding is libpq's spelling of what
 * `enableChannelBinding` sets here. Neon's console string carries sslmode=require&channel_binding=require;
 * both come off before it goes into DATABASE_URL.
 */
function tlsParamsIn(connectionString: string): string[] {
  const q = connectionString.indexOf("?");
  if (q === -1) return [];
  return [...new URLSearchParams(connectionString.slice(q + 1)).keys()].filter(
    (k) => k.toLowerCase().startsWith("ssl") || k.toLowerCase() === "uselibpqcompat" || k.toLowerCase() === "channel_binding",
  );
}

/**
 * The connection string is the boundary, so its transport is pinned in code, not left to
 * whatever query string it carries. In production (NODE_ENV=production, or on Vercel) TLS is
 * verified against KEEL_DB_CA_PEM (for Neon: Let's Encrypt's ISRG Root X1, PEM text; literal "\n" accepted)
 * with rejectUnauthorized: true, and it throws when the CA is missing or malformed. node-postgres
 * merges connection-string parameters OVER this object, so a DATABASE_URL carrying any ssl*
 * parameter (sslmode=disable would silently win) is refused. Outside production a CA, if set, is
 * used the same way; without one the string is passed as is (a local Postgres).
 */
/** localhost / 127.0.0.1 / ::1 only. Anything unparseable counts as remote (fail closed). */
function isLoopbackDbUrl(connectionString: string): boolean {
  try {
    const host = new URL(connectionString).hostname.replace(/^\[|\]$/g, "");
    return host === "localhost" || host === "127.0.0.1" || host === "::1";
  } catch {
    return false;
  }
}

export function pgPoolConfig(connectionString: string, env: NodeJS.ProcessEnv = process.env): PgPoolConfig {
  const config: PgPoolConfig = { connectionString, max: 3, idleTimeoutMillis: 10_000 };
  const production = env.NODE_ENV === "production" || !!env.VERCEL;
  const rawCa = env.KEEL_DB_CA_PEM?.trim();
  if (!rawCa) {
    if (production) throw new Error("KEEL_DB_CA_PEM is required in production: the database connection must verify TLS.");
    // Outside production only a LOCAL Postgres may go without a verified CA (ultron V11-12): a remote
    // project would carry real mail rows with no TLS guarantee, whatever NODE_ENV says.
    if (!isLoopbackDbUrl(connectionString)) {
      throw new Error("A remote DATABASE_URL needs KEEL_DB_CA_PEM even in development: the connection must verify TLS.");
    }
    return config;
  }
  const ca = rawCa.replace(/\\n/g, "\n");
  if (!PEM_CERT_RE.test(ca)) throw new Error("KEEL_DB_CA_PEM is not a PEM certificate.");
  const conflicting = tlsParamsIn(connectionString);
  if (conflicting.length > 0) {
    throw new Error(`DATABASE_URL must not carry TLS parameters (${conflicting.join(", ")}); TLS is configured in code.`);
  }
  config.ssl = { ca, rejectUnauthorized: true };
  config.enableChannelBinding = true;
  return config;
}

export async function openPg(connectionString: string, env: NodeJS.ProcessEnv = process.env): Promise<Db> {
  const { default: pg } = await import("pg");
  const pool = new pg.Pool(pgPoolConfig(connectionString, env));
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
