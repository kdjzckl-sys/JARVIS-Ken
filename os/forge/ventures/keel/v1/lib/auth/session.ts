import { type Db, isUuid, withService } from "../db/client";
import { randomToken, sha256 } from "../crypto/tokens";

// App-owned sessions. The cookie carries an opaque 256-bit token; the database stores only its
// sha256. Approvals reference sessions.id, which is what "tied to the user's session" means.

export const SESSION_TTL_DAYS = 30;

export interface SessionInfo {
  userId: string;
  sessionId: string;
}

export function sessionCookieName(env: NodeJS.ProcessEnv = process.env): string {
  return env.NODE_ENV === "production" ? "__Host-keel_session" : "keel_session";
}

export async function createSession(
  db: Db,
  userId: string,
  userAgent: string | null,
  now = new Date(),
): Promise<{ token: string; sessionId: string; expiresAt: Date }> {
  if (!isUuid(userId)) throw new Error("createSession: bad user id");
  const token = randomToken(32);
  const expiresAt = new Date(now.getTime() + SESSION_TTL_DAYS * 86_400_000);
  const r = await withService(db, (tx) =>
    tx.query<{ id: string }>(
      "insert into keel.sessions (user_id, token_hash, created_at, expires_at, user_agent) values ($1, $2, $3::timestamptz, $4::timestamptz, $5) returning id",
      [userId, sha256(token), now.toISOString(), expiresAt.toISOString(), userAgent ? userAgent.slice(0, 512) : null],
    ),
  );
  return { token, sessionId: r.rows[0]!.id, expiresAt };
}

export async function resolveSession(db: Db, token: string | undefined | null): Promise<SessionInfo | null> {
  if (!token || token.length < 40 || token.length > 64 || !/^[A-Za-z0-9_-]+$/.test(token)) return null;
  const r = await withService(db, (tx) =>
    tx.query<{ id: string; user_id: string }>(
      "select id, user_id from keel.sessions where token_hash = $1 and revoked_at is null and expires_at > now()",
      [sha256(token)],
    ),
  );
  const row = r.rows[0];
  return row ? { userId: row.user_id, sessionId: row.id } : null;
}

export async function revokeSession(db: Db, sessionId: string): Promise<void> {
  if (!isUuid(sessionId)) return;
  await withService(db, (tx) => tx.query("update keel.sessions set revoked_at = now() where id = $1 and revoked_at is null", [sessionId]));
}

/**
 * Sign out everywhere (ultron 2026-11-07 P3-2): revoke every live session of this user, the caller's
 * own included, so a lost phone's 30-day cookie stops working. Service access, because keel_user has no
 * grant on sessions at all; the user id in the WHERE is the only scope, so it must be the session's own.
 * Returns how many sessions it ended.
 */
export async function revokeAllSessions(db: Db, userId: string): Promise<number> {
  if (!isUuid(userId)) return 0;
  const r = await withService(db, (tx) =>
    tx.query<{ id: string }>("update keel.sessions set revoked_at = now() where user_id = $1 and revoked_at is null returning id", [userId]),
  );
  return r.rows.length;
}

/** Dev sign-in only ever touches this fictional user. */
export async function ensureFixtureUser(db: Db, user: { email: string; displayName: string; timezone: string }): Promise<string> {
  const r = await withService(db, (tx) =>
    tx.query<{ id: string }>(
      `insert into keel.users (email, display_name, timezone) values ($1, $2, $3)
       on conflict (email) do update set display_name = excluded.display_name
       returning id`,
      [user.email, user.displayName, user.timezone],
    ),
  );
  return r.rows[0]!.id;
}
