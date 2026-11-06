import { createHash, randomBytes } from "node:crypto";
import { type Db, withService, withUser } from "../db/client";
import {
  encryptToken,
  parseKeyRing,
  safeEqual,
  sealJson,
  tokenAad,
  unsealJson,
} from "../crypto/tokens";
import { createSession } from "./session";

// Google sign-in + connect, one consent: identity (openid email) plus READ-ONLY mail and calendar.
// Keel never sends and never writes: Approve hands a pre-filled Gmail compose window to the user,
// who presses send in Gmail (lib/send/handoff.ts). So the token can't send, modify, draft, label or
// delete mail, and can't create or move events. OFF unless KEEL_GOOGLE_OAUTH_ENABLED=true and every
// secret is set (lib/config.ts). Nothing here has been run against Google; the tests drive it with
// an injected fetch.
//
// For the Google Cloud OAuth client (type: Web application): ONE CLIENT PER ENVIRONMENT, each with
// exactly ONE authorized redirect URI and no JavaScript origins (ultron S3 / V11-11):
//   localhost client:  http://localhost:3070/api/auth/google/callback   (External, Testing, owner as sole test user)
//   production client: https://<prod-domain>/api/auth/google/callback   (created at the deploy gate, not before)
// Never list both URIs under one client: a localhost secret must not be able to complete a prod sign-in.
//   Scopes: GOOGLE_SCOPES below. gmail.readonly is RESTRICTED (verification + CASA before
//   production; Testing mode allows up to 100 named test users). calendar.readonly is sensitive.

export const GOOGLE_SCOPES = [
  "openid",
  "email",
  "https://www.googleapis.com/auth/gmail.readonly",
  "https://www.googleapis.com/auth/calendar.readonly",
] as const;

const REQUIRED_GRANTED = GOOGLE_SCOPES.filter((s) => s.startsWith("https://"));
/**
 * Every scope a token may carry. Google reports `email` back as userinfo.email. Anything else (a
 * send or write scope left over from an earlier consent, say gmail.send) means the token can do
 * more than Keel ever uses, so it is revoked and the sign-in refused.
 */
const ALLOWED_GRANTED: ReadonlySet<string> = new Set<string>([...GOOGLE_SCOPES, "https://www.googleapis.com/auth/userinfo.email"]);

/**
 * Is a space-separated scope string Google returned exactly the read-only grant? Used at the
 * callback AND on every token refresh (ultron V11-1), so the two can never drift apart.
 */
/** The distinct scopes in a space-separated scope string, in the order Google listed them. */
export function grantedScopes(scope: string | undefined): string[] {
  return [...new Set((scope ?? "").split(/\s+/).filter(Boolean))];
}

export function scopeViolation(scope: string | undefined): "missing_scopes" | "excess_scopes" | null {
  const granted = new Set(grantedScopes(scope));
  if (!REQUIRED_GRANTED.every((s) => granted.has(s))) return "missing_scopes";
  if ([...granted].some((s) => !ALLOWED_GRANTED.has(s))) return "excess_scopes";
  return null;
}

export const GOOGLE_CALLBACK_PATH = "/api/auth/google/callback";
export const GOOGLE_AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth";
export const GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token";
export const GOOGLE_REVOKE_URL = "https://oauth2.googleapis.com/revoke";
export const OAUTH_COOKIE = "keel_oauth";
const STATE_PURPOSE = "google-oauth-state";
const STATE_TTL_SECONDS = 600;

interface OAuthState {
  state: string;
  verifier: string;
  nonce: string;
}

export function redirectUri(env: NodeJS.ProcessEnv): string {
  return new URL(GOOGLE_CALLBACK_PATH, env.KEEL_APP_URL).toString();
}

function b64url(buf: Buffer): string {
  return buf.toString("base64url");
}

export function buildAuthStart(env: NodeJS.ProcessEnv, now = new Date()): { url: string; cookie: string } {
  const st: OAuthState = {
    state: b64url(randomBytes(32)),
    verifier: b64url(randomBytes(32)),
    nonce: b64url(randomBytes(16)),
  };
  const url = new URL(GOOGLE_AUTH_URL);
  url.searchParams.set("client_id", env.GOOGLE_CLIENT_ID ?? "");
  url.searchParams.set("redirect_uri", redirectUri(env));
  url.searchParams.set("response_type", "code");
  url.searchParams.set("scope", GOOGLE_SCOPES.join(" "));
  url.searchParams.set("state", st.state);
  url.searchParams.set("nonce", st.nonce);
  url.searchParams.set("code_challenge", b64url(createHash("sha256").update(st.verifier).digest()));
  url.searchParams.set("code_challenge_method", "S256");
  url.searchParams.set("access_type", "offline");
  url.searchParams.set("prompt", "consent");
  // No include_granted_scopes: it would fold scopes granted under an earlier client config (say
  // gmail.send) into this token. The callback refuses any token carrying more than GOOGLE_SCOPES.
  return { url: url.toString(), cookie: sealJson(env.KEEL_COOKIE_SECRET ?? "", STATE_PURPOSE, st, STATE_TTL_SECONDS, now) };
}

export type CallbackFailure =
  | "denied"
  | "state_missing"
  | "state_mismatch"
  | "token_exchange_failed"
  | "id_token_invalid"
  | "email_unverified"
  | "missing_scopes"
  | "excess_scopes"
  | "not_allowed"
  | "account_conflict";

export type CallbackResult =
  | { ok: true; userId: string; sessionToken: string; expiresAt: Date }
  | { ok: false; code: CallbackFailure };

interface TokenResponse {
  access_token?: string;
  expires_in?: number;
  refresh_token?: string;
  scope?: string;
  id_token?: string;
  token_type?: string;
}

interface IdClaims {
  iss?: string;
  aud?: string | string[];
  exp?: number;
  nonce?: string;
  sub?: string;
  email?: string;
  email_verified?: boolean | string;
}

/**
 * The ID token comes straight from Google's token endpoint over TLS, in exchange for our code and
 * client secret, so per OIDC Core 3.1.3.7 the TLS channel authenticates the issuer and the
 * signature check is not required. iss, aud, exp and nonce are still checked.
 */
function decodeIdToken(idToken: string): IdClaims | null {
  const parts = idToken.split(".");
  if (parts.length !== 3) return null;
  try {
    return JSON.parse(Buffer.from(parts[1] as string, "base64url").toString("utf8")) as IdClaims;
  } catch {
    return null;
  }
}

export interface CallbackDeps {
  db: Db;
  env: NodeJS.ProcessEnv;
  fetch: typeof fetch;
  now?: Date;
  userAgent?: string | null;
}

export async function completeCallback(
  deps: CallbackDeps,
  params: { code: string | null; state: string | null; error: string | null },
  cookie: string | undefined,
): Promise<CallbackResult> {
  const { env } = deps;
  const now = deps.now ?? new Date();
  if (params.error) return { ok: false, code: "denied" };
  const st = unsealJson<OAuthState>(env.KEEL_COOKIE_SECRET ?? "", STATE_PURPOSE, cookie, now);
  if (!st) return { ok: false, code: "state_missing" };
  if (!params.state || !safeEqual(params.state, st.state)) return { ok: false, code: "state_mismatch" };
  if (!params.code || params.code.length > 2048) return { ok: false, code: "token_exchange_failed" };

  let tok: TokenResponse;
  try {
    const res = await deps.fetch(GOOGLE_TOKEN_URL, {
      method: "POST",
      redirect: "error",
      signal: AbortSignal.timeout(10_000),
      headers: { "content-type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({
        code: params.code,
        client_id: env.GOOGLE_CLIENT_ID ?? "",
        client_secret: env.GOOGLE_CLIENT_SECRET ?? "",
        redirect_uri: redirectUri(env),
        grant_type: "authorization_code",
        code_verifier: st.verifier,
      }).toString(),
    });
    if (!res.ok) return { ok: false, code: "token_exchange_failed" };
    tok = (await res.json()) as TokenResponse;
  } catch {
    return { ok: false, code: "token_exchange_failed" };
  }
  if (!tok.access_token || !tok.id_token || typeof tok.expires_in !== "number") return { ok: false, code: "token_exchange_failed" };

  const claims = decodeIdToken(tok.id_token);
  const aud = Array.isArray(claims?.aud) ? claims?.aud : [claims?.aud];
  if (
    !claims ||
    !["https://accounts.google.com", "accounts.google.com"].includes(claims.iss ?? "") ||
    !aud.includes(env.GOOGLE_CLIENT_ID) ||
    typeof claims.exp !== "number" ||
    claims.exp * 1000 < now.getTime() ||
    !claims.nonce ||
    !safeEqual(claims.nonce, st.nonce) ||
    typeof claims.sub !== "string" ||
    typeof claims.email !== "string"
  ) {
    return { ok: false, code: "id_token_invalid" };
  }
  if (claims.email_verified !== true && claims.email_verified !== "true") return { ok: false, code: "email_unverified" };

  // Too few or too many scopes: end the grant either way and store nothing. Extra = capability Keel
  // never uses (ultron S1); missing = a partial grant left live at Google for nothing (V11-1).
  const violation = scopeViolation(tok.scope);
  if (violation) {
    await revokeGoogleToken(deps.fetch, tok.refresh_token ?? tok.access_token);
    return { ok: false, code: violation };
  }

  // Pilot allowlist. Unset means nobody: fail closed.
  const email = claims.email.toLowerCase();
  const allowed = (env.KEEL_ALLOWED_EMAILS ?? "").split(",").map((s) => s.trim().toLowerCase()).filter(Boolean);
  if (!allowed.includes(email)) return { ok: false, code: "not_allowed" };

  // `sub` is the ONLY link key (ultron P3-2). A Google identity is never attached to an existing
  // row by email: that is the pre-account-takeover pattern, and any future invite or admin flow
  // that pre-creates users by email would inherit it. An email already held by a row without this
  // sub is refused, not merged. If an invite flow is ever added, it links only rows an admin
  // marked invited.
  const sub = claims.sub;
  const userId = await withService(deps.db, async (tx) => {
    const bySub = await tx.query<{ id: string }>("select id from keel.users where google_sub = $1", [sub]);
    if (bySub.rows[0]) return bySub.rows[0].id;
    const ins = await tx.query<{ id: string }>(
      `insert into keel.users (email, display_name, google_sub) values ($1, $2, $3)
       on conflict do nothing
       returning id`,
      [email, email.split("@")[0], sub],
    );
    if (ins.rows[0]) return ins.rows[0].id;
    // A concurrent callback for the same sub may have just inserted it; that row is still ours.
    const raced = await tx.query<{ id: string }>("select id from keel.users where google_sub = $1", [sub]);
    return raced.rows[0]?.id ?? null;
  });
  if (!userId) return { ok: false, code: "account_conflict" };

  // KEY ROTATION (ultron P3-3): token_key_id below records the key that encrypted the ACCESS
  // token. On a re-consent without a new refresh token, the old refresh blob is kept (coalesce)
  // and may still be under an older key, so the column can't describe both blobs. Any rotation or
  // re-encryption must read the key id from EACH blob (tokenKeyId(blob), lib/crypto/tokens.ts),
  // never from this column, and the re-encryption script has to exist before an old key is
  // dropped. Dropping a key that a refresh blob still uses fails closed: forced re-consent.
  const ring = parseKeyRing(env.KEEL_TOKEN_KEYS);
  const accessEnc = encryptToken(ring, tok.access_token, tokenAad(userId, "access_token_enc"));
  const refreshEnc = tok.refresh_token ? encryptToken(ring, tok.refresh_token, tokenAad(userId, "refresh_token_enc")) : null;
  const expiresAt = new Date(now.getTime() + tok.expires_in * 1000);
  await withUser(deps.db, userId, (tx) =>
    tx.query(
      `insert into keel.google_connections
         (user_id, google_sub, google_email, scopes, access_token_enc, refresh_token_enc, token_key_id, access_token_expires_at, status, consented_at)
       values ($1, $2, $3, $4, $5, $6, $7, $8::timestamptz, 'active', $9::timestamptz)
       on conflict (user_id) do update set
         scopes = excluded.scopes,
         access_token_enc = excluded.access_token_enc,
         refresh_token_enc = coalesce(excluded.refresh_token_enc, keel.google_connections.refresh_token_enc),
         token_key_id = excluded.token_key_id,
         access_token_expires_at = excluded.access_token_expires_at,
         status = 'active',
         -- A Testing-mode refresh token lives 7 days from when Google issued it. Re-consent issues
         -- a new one (prompt=consent) and restarts the clock; a consent without one doesn't.
         consented_at = case when excluded.refresh_token_enc is null then keel.google_connections.consented_at
                             else excluded.consented_at end`,
      [userId, sub, email, grantedScopes(tok.scope), accessEnc, refreshEnc, ring.current, expiresAt.toISOString(), now.toISOString()],
    ),
  );

  const s = await createSession(deps.db, userId, deps.userAgent ?? null, now);
  return { ok: true, userId, sessionToken: s.token, expiresAt: s.expiresAt };
}

/**
 * Revoke a Google grant (an access or refresh token; revoking either ends the whole grant). Used
 * when a token carries more than Keel asked for, and by "Delete everything". Never throws: false
 * means Google didn't confirm it, and the caller says so.
 */
export async function revokeGoogleToken(fetchFn: typeof fetch, token: string): Promise<boolean> {
  try {
    const res = await fetchFn(GOOGLE_REVOKE_URL, {
      method: "POST",
      redirect: "error",
      signal: AbortSignal.timeout(10_000),
      headers: { "content-type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ token }).toString(),
    });
    return res.ok;
  } catch {
    return false;
  }
}
