import { revokeGoogleToken } from "../auth/google";
import { decryptToken, parseKeyRing, tokenAad } from "../crypto/tokens";
import { type Db, isUuid, withService, withUser } from "../db/client";
import { claimRunSlot } from "../worker/pass";

// "Delete everything": the user's own control, one tap plus a typed confirm.
//
//   1. Revoke the Google grant at oauth2.googleapis.com/revoke (the refresh token if there is one,
//      else the access token). Keel can't read their mail again until they sign in again.
//   2. Wipe, as keel_user under RLS (their own rows only): the profile and its suppressions, the
//      queue (decisions; approvals, executions and hand-offs go with them), inbox items, push
//      subscriptions, worker runs and the Google connection with its encrypted tokens.
//   3. End every session they have (service: keel_user has no access to sessions).
//
// Kept, and said so on the privacy page: the account row (email, for the pilot allowlist) and the
// per-day model cost ledger (token counts and dollars, no content), so cost per user stays
// measurable. The wipe runs even if Google doesn't confirm the revoke; the result says which.

export interface DeleteResult {
  /** true: Google confirmed. false: it didn't (remove Keel at myaccount.google.com/permissions). null: nothing was connected. */
  revoked: boolean | null;
}

export const WIPED_TABLES = [
  "keel.profile_facts",
  "keel.profile_suppressions",
  "keel.profile_state",
  "keel.decisions",
  "keel.inbox_items",
  "keel.push_subscriptions",
  "keel.notification_prefs",
  "keel.notification_log",
  "keel.weekly_receipts",
  "keel.worker_runs",
  "keel.google_connections",
] as const;

/** A pass is running for this user. Nothing was revoked or deleted; the route answers 409. */
export class PassRunningError extends Error {
  constructor() {
    super("Keel is reading your account right now. Nothing was deleted; try again in a minute.");
    this.name = "PassRunningError";
  }
}

export async function deleteEverything(
  db: Db,
  userId: string,
  deps: { env: NodeJS.ProcessEnv; fetch: typeof fetch; now?: () => Date },
): Promise<DeleteResult> {
  if (!isUuid(userId)) throw new Error("deleteEverything: bad user id");

  // 0. Take the user's one running-pass slot FIRST (ultron V11-4). A pass already in flight could
  //    otherwise write mail, drafts and facts back after the wipe. While Delete holds the slot no
  //    pass can start; if a pass holds it, refuse before anything is revoked or wiped. The wipe
  //    below removes the slot row together with every other worker run.
  const slot = await claimRunSlot(db, userId, "delete", (deps.now ?? (() => new Date()))());
  if (slot === null) throw new PassRunningError();
  try {
    return await revokeAndWipe(db, userId, deps);
  } catch (err) {
    // Free the slot so a failed delete doesn't block the user's passes for STALE_RUN.
    await withUser(db, userId, (tx) =>
      tx.query("update keel.worker_runs set status = 'error', finished_at = now(), error = 'delete everything failed' where id = $1", [slot]),
    ).catch(() => undefined);
    throw err;
  }
}

async function revokeAndWipe(db: Db, userId: string, deps: { env: NodeJS.ProcessEnv; fetch: typeof fetch }): Promise<DeleteResult> {
  const conn = await withUser(db, userId, (tx) =>
    tx.query<{ access_token_enc: Uint8Array; refresh_token_enc: Uint8Array | null }>(
      "select access_token_enc, refresh_token_enc from keel.google_connections where user_id = $1",
      [userId],
    ),
  );
  let revoked: boolean | null = null;
  const row = conn.rows[0];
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
    // Table names are the constants above, never input.
    for (const t of WIPED_TABLES) await tx.query(`delete from ${t} where user_id = $1`, [userId]);
  });
  await withService(db, (tx) => tx.query("delete from keel.sessions where user_id = $1", [userId]));
  return { revoked };
}
