// Signed cookies (Web Crypto HMAC-SHA256). Edge- and Node-safe.
//
// Session: __Host-cockpit = b64url(json).b64url(hmac), 12 h, bound to the
// enrolled credential id so replacing COCKPIT_PASSKEY ends every session.
// Challenge: __Host-cockpit-chal, 5 min, single use (cleared on verify),
// SameSite=Strict, bound to its purpose (login | enroll).

import type { AuthEnv } from "./env";

export const SESSION_COOKIE = "__Host-cockpit";
export const CHALLENGE_COOKIE = "__Host-cockpit-chal";
export const SESSION_TTL_S = 12 * 60 * 60;
export const CHALLENGE_TTL_S = 5 * 60;

const enc = new TextEncoder();

export function b64url(bytes: Uint8Array): string {
  let s = "";
  for (const b of bytes) s += String.fromCharCode(b);
  return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

export function unb64url(s: string): Uint8Array<ArrayBuffer> {
  const pad = s.replace(/-/g, "+").replace(/_/g, "/") + "===".slice((s.length + 3) % 4);
  const bin = atob(pad);
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}

async function hmac(secret: string, data: string): Promise<Uint8Array> {
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return new Uint8Array(await crypto.subtle.sign("HMAC", key, enc.encode(data)));
}

function equal(a: Uint8Array, b: Uint8Array): boolean {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a[i] ^ b[i];
  return d === 0;
}

export function constantTimeEqual(a: string, b: string): boolean {
  return equal(enc.encode(a), enc.encode(b));
}

async function seal(secret: string, payload: Record<string, unknown>): Promise<string> {
  const body = b64url(enc.encode(JSON.stringify(payload)));
  return `${body}.${b64url(await hmac(secret, body))}`;
}

async function open(secret: string, token: string | undefined): Promise<Record<string, unknown> | null> {
  if (!token || token.length > 4096) return null;
  const dot = token.indexOf(".");
  if (dot <= 0 || dot !== token.lastIndexOf(".")) return null;
  const body = token.slice(0, dot);
  let sig: Uint8Array;
  try {
    sig = unb64url(token.slice(dot + 1));
  } catch {
    return null;
  }
  if (!equal(sig, await hmac(secret, body))) return null;
  try {
    const v = JSON.parse(new TextDecoder().decode(unb64url(body)));
    return typeof v === "object" && v !== null ? (v as Record<string, unknown>) : null;
  } catch {
    return null;
  }
}

const nowS = () => Math.floor(Date.now() / 1000);

export async function mintSession(env: AuthEnv, credentialId: string): Promise<string> {
  const iat = nowS();
  return seal(env.sessionSecret, { k: "session", sub: "kenneth", cred: credentialId, iat, exp: iat + SESSION_TTL_S });
}

/** True only for an unexpired session bound to the currently enrolled passkey. */
export async function verifySession(env: AuthEnv | null, token: string | undefined): Promise<boolean> {
  if (!env || !env.passkey) return false;
  const p = await open(env.sessionSecret, token);
  if (!p || p.k !== "session" || p.sub !== "kenneth") return false;
  if (typeof p.exp !== "number" || typeof p.iat !== "number") return false;
  const t = nowS();
  if (p.exp <= t || p.iat > t + 60 || p.exp - p.iat > SESSION_TTL_S) return false;
  return typeof p.cred === "string" && constantTimeEqual(p.cred, env.passkey.id);
}

export async function mintChallenge(env: AuthEnv, purpose: "login" | "enroll", challenge: string): Promise<string> {
  const iat = nowS();
  return seal(env.sessionSecret, { k: "chal", purpose, challenge, exp: iat + CHALLENGE_TTL_S });
}

export async function openChallenge(env: AuthEnv, purpose: "login" | "enroll", token: string | undefined): Promise<string | null> {
  const p = await open(env.sessionSecret, token);
  if (!p || p.k !== "chal" || p.purpose !== purpose) return null;
  if (typeof p.exp !== "number" || p.exp <= nowS()) return null;
  return typeof p.challenge === "string" ? p.challenge : null;
}

export function cookieAttrs(maxAge: number, sameSite: "lax" | "strict") {
  return { httpOnly: true, secure: true, sameSite, path: "/", maxAge } as const;
}
