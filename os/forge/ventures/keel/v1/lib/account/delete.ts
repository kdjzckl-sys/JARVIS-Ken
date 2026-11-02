import { revokeGoogleToken } from "../auth/google";
import { decryptToken, parseKeyRing, tokenAad } from "../crypto/tokens";
import { type Db, isUuid, withService, withUser } from "../db/client";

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
  "keel.worker_runs",
  "keel.google_connections",
] as const;

export async function deleteEverything(db: Db, userId: string, deps: { env: NodeJS.ProcessEnv; fetch: typeof fetch }): Promise<DeleteResult> {
  if (!isUuid(userId)) throw new Error("deleteEverything: bad user id");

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
