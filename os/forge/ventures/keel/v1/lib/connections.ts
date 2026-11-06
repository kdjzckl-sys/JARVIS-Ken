import { revokeGoogleToken } from "./auth/google";
import { googleOAuthEnabled, googleTestingMode } from "./config";
import { decryptToken, parseKeyRing, tokenAad } from "./crypto/tokens";
import { type Db, type Queryable, isUuid, withUser } from "./db/client";
import { TESTING_TOKEN_LIFE_MS, accessClock } from "./google-access";
import { type GrantView, describeGrant } from "./grant";
import { sentByKeelTx } from "./receipt";
import { claimRunSlot } from "./worker/pass";

// The Connections screen: what Keel is connected to, what the grant can actually do, and the
// connect / reconnect / disconnect controls. One real connection exists: Google (Gmail read-only and
// Calendar read-only, one consent). Nothing here is a placeholder for a connector that isn't built.
//
// "Keel cannot send" is shown, not asserted: the capability lines are DERIVED from the stored scopes
// by lib/grant.ts (tests/connections.test.ts and tests/permissions.test.ts pin that).

export { type Capability, type GrantView, describeGrant, grantProof } from "./grant";

export type ConnectionStatus = "active" | "needs_reconsent" | "revoked" | "error";

export interface GoogleConnectionView {
  email: string;
  status: ConnectionStatus;
  lastSyncAt: string | null;
  consentedAt: string;
  /** Testing-mode clients only: when Google ends this grant (7 days after consent). */
  accessEndsAt: string | null;
  /** True from day 5 of the 7 until the grant ends: show the re-consent banner. */
  reconsentSoon: boolean;
  grant: GrantView;
}

export interface ConnectionsView {
  kind: "google" | "fixture";
  /** Can this server start a Google consent at all (OAuth configured)? */
  googleAvailable: boolean;
  google: GoogleConnectionView | null;
  /** Executions by a real executor, all time (lib/receipt.ts). */
  sentByKeel: number;
}

function iso(v: Date | string | null): string | null {
  return v === null ? null : new Date(v).toISOString();
}

export async function connectionsViewTx(tx: Queryable, userId: string, now: Date, env: NodeJS.ProcessEnv): Promise<ConnectionsView> {
  const c = (
    await tx.query<{
      google_email: string;
      status: ConnectionStatus;
      scopes: string[];
      last_sync_at: Date | string | null;
      consented_at: Date | string;
    }>("select google_email, status, scopes, last_sync_at, consented_at from keel.google_connections where user_id = $1", [userId])
  ).rows[0];
  const u = (await tx.query<{ google_sub: string | null }>("select google_sub from keel.users where id = $1", [userId])).rows[0];
  const testing = googleTestingMode(env);
  let google: GoogleConnectionView | null = null;
  if (c) {
    const consented = new Date(c.consented_at);
    // The end date shows whenever the client is in Testing mode; the clock only runs while active.
    const ends = testing ? new Date(consented.getTime() + TESTING_TOKEN_LIFE_MS) : null;
    const clock = accessClock({ status: c.status, consentedAt: consented }, testing, now);
    google = {
      email: c.google_email,
      status: c.status,
      lastSyncAt: iso(c.last_sync_at),
      consentedAt: consented.toISOString(),
      accessEndsAt: ends ? ends.toISOString() : null,
      reconsentSoon: clock?.bannerDue ?? false,
      grant: describeGrant(c.scopes),
    };
  }
  return {
    kind: c || u?.google_sub ? "google" : "fixture",
    googleAvailable: googleOAuthEnabled(env),
    google,
    sentByKeel: await sentByKeelTx(tx, userId),
  };
}

export async function connectionsView(db: Db, userId: string, now: Date, env: NodeJS.ProcessEnv = process.env): Promise<ConnectionsView> {
  return withUser(db, userId, (tx) => connectionsViewTx(tx, userId, now, env));
}

/** A pass is reading this account right now; nothing was revoked. */
export class DisconnectBusyError extends Error {
  constructor() {
    super("Keel is reading your account right now. Nothing changed; try again in a minute.");
    this.name = "DisconnectBusyError";
  }
}

export interface DisconnectResult {
  /** true: Google confirmed the revoke. false: it didn't. null: nothing was connected. */
  revoked: boolean | null;
}

/**
 * Disconnect Google, short of Delete everything: revoke the grant at Google, delete the stored
 * tokens, and purge every message body still held (the 24 h purge would get them anyway). The
 * queue, the profile and the account stay, so the user can reconnect and pick up. Takes the run
 * slot first, like Delete everything (V11-4), so no pass in flight writes mail after the revoke.
 */
export async function disconnectGoogle(
  db: Db,
  userId: string,
  deps: { env: NodeJS.ProcessEnv; fetch: typeof fetch; now?: () => Date },
): Promise<DisconnectResult> {
  if (!isUuid(userId)) throw new Error("disconnectGoogle: bad user id");
  const now = (deps.now ?? (() => new Date()))();
  const slot = await claimRunSlot(db, userId, "disconnect", now);
  if (slot === null) throw new DisconnectBusyError();
  let ok = false;
  try {
    const row = (
      await withUser(db, userId, (tx) =>
        tx.query<{ access_token_enc: Uint8Array; refresh_token_enc: Uint8Array | null }>(
          "select access_token_enc, refresh_token_enc from keel.google_connections where user_id = $1",
          [userId],
        ),
      )
    ).rows[0];
    let revoked: boolean | null = null;
    if (row) {
      let token: string | null = null;
      try {
        const ring = parseKeyRing(deps.env.KEEL_TOKEN_KEYS);
        token = row.refresh_token_enc
          ? decryptToken(ring, row.refresh_token_enc, tokenAad(userId, "refresh_token_enc"))
          : decryptToken(ring, row.access_token_enc, tokenAad(userId, "access_token_enc"));
      } catch {
        token = null;
      }
      revoked = token ? await revokeGoogleToken(deps.fetch, token) : false;
    }
    await withUser(db, userId, async (tx) => {
      await tx.query("delete from keel.google_connections where user_id = $1", [userId]);
      // Mail read but not yet drafted from goes entirely, so a reconnect reads it fresh (ingest
      // dedups by message id, so a kept row would block it forever). What a decision points at
      // keeps its row and loses its body.
      await tx.query(
        `delete from keel.inbox_items i where i.user_id = $1 and i.processed_at is null
            and not exists (select 1 from keel.decisions d where d.inbox_item_id = i.id)`,
        [userId],
      );
      await tx.query(
        `update keel.inbox_items set body_text = null, purged_at = $2::timestamptz,
                processed_at = coalesce(processed_at, $2::timestamptz), outcome = coalesce(outcome, 'disconnected')
          where user_id = $1 and purged_at is null`,
        [userId, now.toISOString()],
      );
    });
    ok = true;
    return { revoked };
  } finally {
    await withUser(db, userId, (tx) =>
      tx.query("update keel.worker_runs set status = $2, finished_at = $3::timestamptz, error = $4 where id = $1", [
        slot,
        ok ? "ok" : "error",
        now.toISOString(),
        ok ? null : "disconnect failed",
      ]),
    ).catch(() => undefined);
  }
}
