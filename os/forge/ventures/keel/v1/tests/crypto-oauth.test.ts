import { createHash, randomBytes } from "node:crypto";
import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { GOOGLE_CALLBACK_PATH, GOOGLE_SCOPES, buildAuthStart, completeCallback } from "@/lib/auth/google";
import { resolveSession } from "@/lib/auth/session";
import { decryptToken, encryptToken, parseKeyRing, sealJson, tokenAad, unsealJson } from "@/lib/crypto/tokens";
import { type Db, withService } from "@/lib/db/client";
import { freshDb } from "./helpers";

// Token encryption at rest, the sealed OAuth-state cookie, and the Google callback, all offline.
// Keys below are generated per run; none is real.

const key1 = randomBytes(32).toString("base64");
const key2 = randomBytes(32).toString("base64");
const USER = "6f1d2c3b-4a59-4e6f-8a7b-9c0d1e2f3a4b";
const OTHER = "0a1b2c3d-4e5f-4a6b-8c7d-9e0f1a2b3c4d";

describe("token encryption at rest", () => {
  it("round-trips, and the ciphertext does not contain the token", () => {
    const ring = parseKeyRing(`1:${key1}`);
    const blob = encryptToken(ring, "ya29.secret-access-token", tokenAad(USER, "access_token_enc"));
    expect(blob.includes(Buffer.from("secret-access-token"))).toBe(false);
    expect(decryptToken(ring, blob, tokenAad(USER, "access_token_enc"))).toBe("ya29.secret-access-token");
  });

  it("is bound to its user and column (AAD): a copied blob will not open", () => {
    const ring = parseKeyRing(`1:${key1}`);
    const blob = encryptToken(ring, "t", tokenAad(USER, "access_token_enc"));
    expect(() => decryptToken(ring, blob, tokenAad(OTHER, "access_token_enc"))).toThrow();
    expect(() => decryptToken(ring, blob, tokenAad(USER, "refresh_token_enc"))).toThrow();
  });

  it("detects tampering and unknown keys", () => {
    const ring = parseKeyRing(`1:${key1}`);
    const blob = encryptToken(ring, "t", "aad");
    const tampered = Buffer.from(blob);
    tampered[tampered.length - 1] = (tampered[tampered.length - 1] ?? 0) ^ 1;
    expect(() => decryptToken(ring, tampered, "aad")).toThrow();
    expect(() => decryptToken(parseKeyRing(`2:${key2}`), blob, "aad")).toThrow(/not in KEEL_TOKEN_KEYS/);
  });

  it("rotates: the newest key encrypts, older keys still decrypt", () => {
    const old = encryptToken(parseKeyRing(`1:${key1}`), "old", "aad");
    const both = parseKeyRing(`1:${key1},2:${key2}`);
    expect(both.current).toBe(2);
    expect(decryptToken(both, old, "aad")).toBe("old");
    expect(encryptToken(both, "new", "aad")[1]).toBe(2);
  });

  it("rejects malformed key rings", () => {
    expect(() => parseKeyRing(undefined)).toThrow();
    expect(() => parseKeyRing("1:short")).toThrow(/32 bytes/);
    expect(() => parseKeyRing("nonsense")).toThrow();
  });
});

describe("sealed cookies", () => {
  const secret = randomBytes(32).toString("hex");
  it("round-trip, expire, and refuse tampering or the wrong purpose", () => {
    const now = new Date("2026-10-29T12:00:00Z");
    const sealed = sealJson(secret, "p", { a: 1 }, 600, now);
    expect(unsealJson(secret, "p", sealed, now)).toEqual({ a: 1 });
    expect(unsealJson(secret, "p", sealed, new Date(now.getTime() + 601_000))).toBeNull();
    expect(unsealJson(secret, "other", sealed, now)).toBeNull();
    expect(unsealJson(secret, "p", `${sealed.slice(0, -2)}AA`, now)).toBeNull();
    expect(unsealJson(randomBytes(32).toString("hex"), "p", sealed, now)).toBeNull();
  });
});

describe("Google OAuth (offline, injected fetch)", () => {
  let db: Db;
  const env = {
    KEEL_APP_URL: "http://localhost:3070",
    GOOGLE_CLIENT_ID: "test-client.apps.googleusercontent.com",
    GOOGLE_CLIENT_SECRET: "test-client-secret",
    KEEL_COOKIE_SECRET: randomBytes(32).toString("hex"),
    KEEL_TOKEN_KEYS: `1:${key1}`,
    KEEL_ALLOWED_EMAILS: "kenneth.test@example.com",
  } as unknown as NodeJS.ProcessEnv;
  const now = new Date();

  beforeAll(async () => {
    db = await freshDb();
  });
  afterAll(async () => {
    await db.close();
  });

  function idToken(claims: Record<string, unknown>): string {
    const enc = (o: object) => Buffer.from(JSON.stringify(o)).toString("base64url");
    return `${enc({ alg: "RS256", typ: "JWT" })}.${enc(claims)}.sig`;
  }

  function start() {
    const s = buildAuthStart(env, now);
    const url = new URL(s.url);
    return { cookie: s.cookie, url, state: url.searchParams.get("state")!, nonce: url.searchParams.get("nonce")! };
  }

  function tokenEndpoint(claims: Record<string, unknown>, scope = GOOGLE_SCOPES.join(" ")) {
    const seen: URLSearchParams[] = [];
    const fake = (async (_url: RequestInfo | URL, init?: RequestInit) => {
      seen.push(new URLSearchParams(String(init?.body)));
      return new Response(
        JSON.stringify({
          access_token: "ya29.test-access",
          refresh_token: "1//test-refresh",
          expires_in: 3599,
          scope,
          token_type: "Bearer",
          id_token: idToken(claims),
        }),
        { status: 200, headers: { "content-type": "application/json" } },
      );
    }) as typeof fetch;
    return { fake, seen };
  }

  const goodClaims = (nonce: string) => ({
    iss: "https://accounts.google.com",
    aud: env.GOOGLE_CLIENT_ID,
    exp: Math.floor(now.getTime() / 1000) + 3600,
    nonce,
    sub: "1234567890",
    email: "kenneth.test@example.com",
    email_verified: true,
  });

  // v1.1: read-only. Keel never sends or writes, so no gmail.send, gmail.compose or calendar.events.
  it("requests exactly the documented read-only scopes, PKCE S256, offline access, and the fixed callback", () => {
    expect([...GOOGLE_SCOPES]).toEqual([
      "openid",
      "email",
      "https://www.googleapis.com/auth/gmail.readonly",
      "https://www.googleapis.com/auth/calendar.readonly",
    ]);
    expect(GOOGLE_SCOPES.some((s) => /gmail\.(send|compose|modify|insert)|mail\.google\.com|calendar\.events|calendar$/.test(s))).toBe(false);
    expect(GOOGLE_CALLBACK_PATH).toBe("/api/auth/google/callback");
    const { url } = start();
    expect(url.origin + url.pathname).toBe("https://accounts.google.com/o/oauth2/v2/auth");
    expect(url.searchParams.get("redirect_uri")).toBe("http://localhost:3070/api/auth/google/callback");
    expect(url.searchParams.get("scope")).toBe(GOOGLE_SCOPES.join(" "));
    expect(url.searchParams.get("code_challenge_method")).toBe("S256");
    expect(url.searchParams.get("access_type")).toBe("offline");
    // Earlier grants (say gmail.send) are never folded into the new token.
    expect(url.searchParams.has("include_granted_scopes")).toBe(false);
  });

  it("refuses and revokes a token that carries a send or write scope left over from an earlier consent", async () => {
    const s = start();
    const revoked: string[] = [];
    const fake = (async (url: RequestInfo | URL, init?: RequestInit) => {
      if (String(url) === "https://oauth2.googleapis.com/revoke") {
        revoked.push(new URLSearchParams(String(init?.body)).get("token") ?? "");
        return new Response("", { status: 200 });
      }
      return new Response(
        JSON.stringify({
          access_token: "ya29.test-access",
          refresh_token: "1//test-refresh",
          expires_in: 3599,
          scope: `${GOOGLE_SCOPES.join(" ")} https://www.googleapis.com/auth/gmail.send`,
          token_type: "Bearer",
          id_token: idToken(goodClaims(s.nonce)),
        }),
        { status: 200, headers: { "content-type": "application/json" } },
      );
    }) as typeof fetch;
    expect(await completeCallback({ db, env, fetch: fake, now }, { code: "c", state: s.state, error: null }, s.cookie)).toEqual({
      ok: false,
      code: "excess_scopes",
    });
    expect(revoked).toEqual(["1//test-refresh"]);
    const conns = await withService(db, (tx) => tx.query<{ n: number }>("select count(*)::int as n from keel.google_connections"));
    expect(conns.rows[0]!.n).toBe(0);
  });

  it("refuses a denied consent, a missing or mismatched state", async () => {
    const s = start();
    const { fake } = tokenEndpoint(goodClaims(s.nonce));
    const deps = { db, env, fetch: fake, now };
    expect(await completeCallback(deps, { code: "c", state: s.state, error: "access_denied" }, s.cookie)).toEqual({ ok: false, code: "denied" });
    expect(await completeCallback(deps, { code: "c", state: s.state, error: null }, undefined)).toEqual({ ok: false, code: "state_missing" });
    expect(await completeCallback(deps, { code: "c", state: "forged", error: null }, s.cookie)).toEqual({ ok: false, code: "state_mismatch" });
  });

  it("refuses an ID token for another client, with a wrong nonce, or an unverified email", async () => {
    for (const [patch, code] of [
      [{ aud: "someone-else" }, "id_token_invalid"],
      [{ nonce: "wrong" }, "id_token_invalid"],
      [{ iss: "https://evil.example.com" }, "id_token_invalid"],
      [{ exp: Math.floor(now.getTime() / 1000) - 10 }, "id_token_invalid"],
      [{ email_verified: false }, "email_unverified"],
    ] as const) {
      const s = start();
      const { fake } = tokenEndpoint({ ...goodClaims(s.nonce), ...patch });
      expect(await completeCallback({ db, env, fetch: fake, now }, { code: "c", state: s.state, error: null }, s.cookie)).toEqual({ ok: false, code });
    }
  });

  it("refuses when the user unticks a mail or calendar scope, and when the email is not allowlisted", async () => {
    let s = start();
    let ep = tokenEndpoint(goodClaims(s.nonce), "openid email https://www.googleapis.com/auth/gmail.readonly");
    expect(await completeCallback({ db, env, fetch: ep.fake, now }, { code: "c", state: s.state, error: null }, s.cookie)).toEqual({
      ok: false,
      code: "missing_scopes",
    });
    // V11-1: the partial grant is ended at Google, not left live.
    expect(ep.seen.filter((p) => p.has("token")).map((p) => p.get("token"))).toEqual(["1//test-refresh"]);
    s = start();
    ep = tokenEndpoint({ ...goodClaims(s.nonce), email: "stranger@example.com" });
    expect(await completeCallback({ db, env, fetch: ep.fake, now }, { code: "c", state: s.state, error: null }, s.cookie)).toEqual({
      ok: false,
      code: "not_allowed",
    });
    s = start();
    ep = tokenEndpoint(goodClaims(s.nonce));
    const noAllowlist = { ...env, KEEL_ALLOWED_EMAILS: "" } as NodeJS.ProcessEnv;
    expect(await completeCallback({ db, env: noAllowlist, fetch: ep.fake, now }, { code: "c", state: s.state, error: null }, s.cookie)).toEqual({
      ok: false,
      code: "not_allowed",
    });
  });

  // P3-2: `sub` is the only link key. A pre-existing row with the same email is never claimed.
  it("never attaches a Google identity to an existing row by email", async () => {
    const pre = await withService(db, (tx) =>
      tx.query<{ id: string }>("insert into keel.users (email, display_name) values ('kenneth.test@example.com', 'Pre-created') returning id"),
    );
    const preId = pre.rows[0]!.id;
    const s = start();
    const { fake } = tokenEndpoint(goodClaims(s.nonce));
    expect(await completeCallback({ db, env, fetch: fake, now }, { code: "c", state: s.state, error: null }, s.cookie)).toEqual({
      ok: false,
      code: "account_conflict",
    });
    const row = await withService(db, (tx) =>
      tx.query<{ google_sub: string | null }>("select google_sub from keel.users where id = $1", [preId]),
    );
    expect(row.rows[0]!.google_sub).toBeNull();
    const conns = await withService(db, (tx) =>
      tx.query<{ n: number }>("select count(*)::int as n from keel.google_connections where user_id = $1", [preId]),
    );
    expect(conns.rows[0]!.n).toBe(0);
    // Clean up so the happy path below starts from no user.
    await withService(db, (tx) => tx.query("delete from keel.users where id = $1", [preId]));
  });

  it("happy path: PKCE verifier matches, tokens are stored encrypted, and a session is issued", async () => {
    const s = start();
    const { fake, seen } = tokenEndpoint(goodClaims(s.nonce));
    const r = await completeCallback({ db, env, fetch: fake, now }, { code: "auth-code", state: s.state, error: null }, s.cookie);
    expect(r.ok).toBe(true);
    if (!r.ok) return;
    const verifier = seen[0]!.get("code_verifier")!;
    expect(createHash("sha256").update(verifier).digest("base64url")).toBe(s.url.searchParams.get("code_challenge"));
    expect(seen[0]!.get("redirect_uri")).toBe("http://localhost:3070/api/auth/google/callback");

    const row = await withService(db, (tx) =>
      tx.query<{ access_token_enc: Uint8Array; refresh_token_enc: Uint8Array; scopes: string[] }>(
        "select access_token_enc, refresh_token_enc, scopes from keel.google_connections where user_id = $1",
        [r.userId],
      ),
    );
    const ring = parseKeyRing(env.KEEL_TOKEN_KEYS);
    const enc = Buffer.from(row.rows[0]!.access_token_enc);
    expect(enc.includes(Buffer.from("ya29.test-access"))).toBe(false);
    expect(decryptToken(ring, enc, tokenAad(r.userId, "access_token_enc"))).toBe("ya29.test-access");
    expect(decryptToken(ring, row.rows[0]!.refresh_token_enc, tokenAad(r.userId, "refresh_token_enc"))).toBe("1//test-refresh");
    expect(await resolveSession(db, r.sessionToken)).toMatchObject({ userId: r.userId });
  });
});
