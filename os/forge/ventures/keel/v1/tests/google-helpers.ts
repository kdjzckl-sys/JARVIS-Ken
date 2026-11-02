import { randomBytes } from "node:crypto";
import { createSession } from "@/lib/auth/session";
import { encryptToken, parseKeyRing, tokenAad } from "@/lib/crypto/tokens";
import { type Db, withService, withUser } from "@/lib/db/client";
import { SELF } from "./fixtures/google";
import { T0 } from "./helpers";

// A user with their own (fake) Google connection: encrypted tokens under a throwaway test key ring.

export const NOW = T0.getTime();
/** 09:00 in New York on T0's day (EDT, UTC-4). */
export const DAY_START = Date.parse("2026-10-29T13:00:00.000Z");

export const GOOGLE_ENV = {
  KEEL_TOKEN_KEYS: `1:${randomBytes(32).toString("base64")}`,
  GOOGLE_CLIENT_ID: "test-client.apps.googleusercontent.com",
  GOOGLE_CLIENT_SECRET: "test-client-secret",
} as unknown as NodeJS.ProcessEnv;

export async function makeGoogleUser(db: Db, opts: { accessExpiresAt?: Date; email?: string } = {}) {
  const email = opts.email ?? SELF;
  const u = await withService(db, (tx) =>
    tx.query<{ id: string }>("insert into keel.users (email, display_name, google_sub, timezone) values ($1, 'Founder', $2, 'America/New_York') returning id", [
      email,
      `sub-${email}`,
    ]),
  );
  const userId = u.rows[0]!.id;
  const ring = parseKeyRing(GOOGLE_ENV.KEEL_TOKEN_KEYS);
  await withUser(db, userId, (tx) =>
    tx.query(
      `insert into keel.google_connections (user_id, google_sub, google_email, scopes, access_token_enc, refresh_token_enc, token_key_id, access_token_expires_at)
       values ($1, $2, $3, $4, $5, $6, 1, $7::timestamptz)`,
      [
        userId,
        `sub-${email}`,
        email,
        ["openid", "https://www.googleapis.com/auth/gmail.readonly", "https://www.googleapis.com/auth/calendar.readonly"],
        encryptToken(ring, "ya29.cached-access", tokenAad(userId, "access_token_enc")),
        encryptToken(ring, "1//refresh-token", tokenAad(userId, "refresh_token_enc")),
        (opts.accessExpiresAt ?? new Date(NOW + 3_600_000)).toISOString(),
      ],
    ),
  );
  const s = await createSession(db, userId, "vitest");
  return { userId, sessionId: s.sessionId, email };
}
