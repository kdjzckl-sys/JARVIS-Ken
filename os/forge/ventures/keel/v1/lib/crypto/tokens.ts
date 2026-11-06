import { createCipheriv, createDecipheriv, createHash, createHmac, hkdfSync, randomBytes, timingSafeEqual } from "node:crypto";

// AES-256-GCM for OAuth tokens at rest, plus a sealed-cookie helper for OAuth state.
//
// Token blob layout: [format=1][keyId][iv:12][tag:16][ciphertext]
// Keys: KEEL_TOKEN_KEYS="1:<base64 32 bytes>,2:<base64 32 bytes>". The highest id encrypts; any
// listed id decrypts, so rotation is: add a new id, re-encrypt, then drop the old one.
// Rotation reads the key id from EACH blob (tokenKeyId(blob)), never from
// google_connections.token_key_id: after a re-consent that returns no new refresh token, the kept
// refresh blob can be under an older key than the column says (ultron P3-3). No re-encryption
// script exists yet; write it before the first rotation.
// AAD binds each blob to its row and column: a ciphertext copied to another user will not open.

const FORMAT = 1;

export interface KeyRing {
  current: number;
  keys: Map<number, Buffer>;
}

export function parseKeyRing(raw: string | undefined): KeyRing {
  if (!raw) throw new Error("KEEL_TOKEN_KEYS is not set");
  const keys = new Map<number, Buffer>();
  for (const part of raw.split(",").map((s) => s.trim()).filter(Boolean)) {
    const m = /^(\d{1,3}):([A-Za-z0-9+/=_-]+)$/.exec(part);
    if (!m) throw new Error("KEEL_TOKEN_KEYS entries must look like <id>:<base64 key>");
    const id = Number(m[1]);
    const key = Buffer.from(m[2] as string, "base64");
    if (id < 1 || id > 255) throw new Error("token key ids must be 1-255");
    if (key.length !== 32) throw new Error(`token key ${id} must be 32 bytes`);
    keys.set(id, key);
  }
  if (keys.size === 0) throw new Error("KEEL_TOKEN_KEYS has no keys");
  return { current: Math.max(...keys.keys()), keys };
}

export function tokenAad(userId: string, column: "access_token_enc" | "refresh_token_enc"): string {
  return `keel:v1:google_connections:${userId}:${column}`;
}

export function encryptToken(ring: KeyRing, plaintext: string, aad: string): Buffer {
  const key = ring.keys.get(ring.current);
  if (!key) throw new Error("current token key missing");
  const iv = randomBytes(12);
  const cipher = createCipheriv("aes-256-gcm", key, iv);
  cipher.setAAD(Buffer.from(aad, "utf8"));
  const ct = Buffer.concat([cipher.update(plaintext, "utf8"), cipher.final()]);
  return Buffer.concat([Buffer.from([FORMAT, ring.current]), iv, cipher.getAuthTag(), ct]);
}

export function decryptToken(ring: KeyRing, blob: Uint8Array, aad: string): string {
  const buf = Buffer.from(blob);
  if (buf.length < 2 + 12 + 16 + 1 || buf[0] !== FORMAT) throw new Error("token blob: bad format");
  const key = ring.keys.get(buf[1] as number);
  if (!key) throw new Error(`token blob: key ${buf[1]} not in KEEL_TOKEN_KEYS`);
  const decipher = createDecipheriv("aes-256-gcm", key, buf.subarray(2, 14));
  decipher.setAAD(Buffer.from(aad, "utf8"));
  decipher.setAuthTag(buf.subarray(14, 30));
  return Buffer.concat([decipher.update(buf.subarray(30)), decipher.final()]).toString("utf8");
}

export function tokenKeyId(blob: Uint8Array): number {
  return Buffer.from(blob)[1] ?? 0;
}

// ---------------------------------------------------------------------------- helpers

export function sha256(input: string | Uint8Array): Buffer {
  return createHash("sha256").update(input).digest();
}

export function randomToken(bytes = 32): string {
  return randomBytes(bytes).toString("base64url");
}

/** Constant-time string compare (hashes first, so unequal lengths leak nothing). */
export function safeEqual(a: string, b: string): boolean {
  return timingSafeEqual(sha256(a), sha256(b));
}

// ---------------------------------------------------------------------------- keyed fingerprints

/**
 * The key behind every stored fingerprint (ultron V11-9), HKDF'd under its OWN label so it is
 * unrelated to the cookie-sealing key. Fails closed: no secret, no fingerprint, and no fact is
 * deleted or learned without one.
 *
 * Its secret is KEEL_FINGERPRINT_SECRET (ultron R-2), not the cookie secret: rotating the cookie
 * secret after a suspected leak must not silently re-key every suppression, or every fact a user
 * deleted is learned back on the next refresh. NEVER rotate KEEL_FINGERPRINT_SECRET without
 * re-keying keel.profile_suppressions. Outside production only, an unset KEEL_FINGERPRINT_SECRET
 * falls back to KEEL_COOKIE_SECRET, so a local data dir made before R-2 keeps its suppressions.
 */
export class FingerprintKeyError extends Error {}

export function fingerprintKey(secret: string | undefined): Buffer {
  if (!secret || Buffer.byteLength(secret) < 32) {
    throw new FingerprintKeyError("KEEL_FINGERPRINT_SECRET (outside production: or KEEL_COOKIE_SECRET) must be at least 32 bytes");
  }
  return Buffer.from(hkdfSync("sha256", secret, "keel-fingerprint-v1", "profile-suppression", 32));
}

/** The fingerprint secret from env: its own variable; the cookie secret only outside production. */
export function fingerprintSecret(env: NodeJS.ProcessEnv): string | undefined {
  if (env.KEEL_FINGERPRINT_SECRET) return env.KEEL_FINGERPRINT_SECRET;
  return env.NODE_ENV === "production" ? undefined : env.KEEL_COOKIE_SECRET;
}

export function fingerprintKeyFromEnv(env: NodeJS.ProcessEnv = process.env): Buffer {
  return fingerprintKey(fingerprintSecret(env));
}

/** HMAC-SHA256 of `kind:value` under the fingerprint key: only the secret's holder can confirm a guess. */
export function fingerprint(key: Uint8Array, kind: string, value: string): Buffer {
  if (key.length !== 32) throw new Error("fingerprint key must be 32 bytes");
  return createHmac("sha256", key).update(`${kind}:${value}`, "utf8").digest();
}

// ---------------------------------------------------------------------------- sealed cookies

function sealKey(secret: string, purpose: string): Buffer {
  if (!secret || Buffer.byteLength(secret) < 32) throw new Error("KEEL_COOKIE_SECRET must be at least 32 bytes");
  return Buffer.from(hkdfSync("sha256", secret, "keel-seal-v1", purpose, 32));
}

export function sealJson(secret: string, purpose: string, value: object, ttlSeconds: number, now = new Date()): string {
  const key = sealKey(secret, purpose);
  const iv = randomBytes(12);
  const cipher = createCipheriv("aes-256-gcm", key, iv);
  cipher.setAAD(Buffer.from(purpose, "utf8"));
  const body = JSON.stringify({ v: value, exp: Math.floor(now.getTime() / 1000) + ttlSeconds });
  const ct = Buffer.concat([cipher.update(body, "utf8"), cipher.final()]);
  return Buffer.concat([iv, cipher.getAuthTag(), ct]).toString("base64url");
}

export function unsealJson<T>(secret: string, purpose: string, sealed: string | undefined, now = new Date()): T | null {
  if (!sealed || sealed.length > 4096) return null;
  try {
    const buf = Buffer.from(sealed, "base64url");
    if (buf.length < 29) return null;
    const decipher = createDecipheriv("aes-256-gcm", sealKey(secret, purpose), buf.subarray(0, 12));
    decipher.setAAD(Buffer.from(purpose, "utf8"));
    decipher.setAuthTag(buf.subarray(12, 28));
    const body = JSON.parse(Buffer.concat([decipher.update(buf.subarray(28)), decipher.final()]).toString("utf8")) as {
      v: T;
      exp: number;
    };
    if (typeof body.exp !== "number" || body.exp < Math.floor(now.getTime() / 1000)) return null;
    return body.v;
  } catch {
    return null;
  }
}
