// WebAuthn ceremonies over GET only (the app has no non-GET handlers by rule).
// The browser sends the ceremony response in a request HEADER, not the URL, so
// it never lands in request logs; a custom header also forces a CORS preflight
// on any cross-origin attempt. Every verify also requires Sec-Fetch-Site:
// same-origin and the 5-minute, HMAC-signed challenge cookie. It is single-use by the client only:
// nothing server-side records it as spent, so a captured cookie+assertion pair replays for up to
// 5 minutes. Accepted (ultron 10-22 P3-1): whoever can capture both can take the session cookie anyway.
//
// One passkey, Kenneth only. No credential database: the enrolled credential
// lives in the COCKPIT_PASSKEY env var, so the store stays read-only. The
// signature counter cannot be persisted without a writable store; it is checked
// against the enrolled value only (synced passkeys report 0 anyway).

import {
  generateAuthenticationOptions,
  generateRegistrationOptions,
  verifyAuthenticationResponse,
  verifyRegistrationResponse,
} from "@simplewebauthn/server";
import type { AuthenticationResponseJSON, RegistrationResponseJSON } from "@simplewebauthn/server";
import { NextResponse, type NextRequest } from "next/server";
import { authEnv, type AuthEnv } from "./env";
import {
  b64url,
  CHALLENGE_COOKIE,
  CHALLENGE_TTL_S,
  constantTimeEqual,
  cookieAttrs,
  mintChallenge,
  mintSession,
  openChallenge,
  SESSION_COOKIE,
  SESSION_TTL_S,
  unb64url,
} from "./session";

const MAX_HEADER = 16 * 1024;

function json(body: unknown, status = 200): NextResponse {
  return NextResponse.json(body, { status, headers: { "Cache-Control": "no-store" } });
}

function clearChallenge(res: NextResponse): NextResponse {
  res.cookies.set(CHALLENGE_COOKIE, "", cookieAttrs(0, "strict"));
  return res;
}

function sameOrigin(req: NextRequest): boolean {
  return req.headers.get("sec-fetch-site") === "same-origin";
}

function decodeHeader<T>(req: NextRequest, name: string): T | null {
  const v = req.headers.get(name);
  if (!v || v.length > MAX_HEADER || !/^[A-Za-z0-9_-]+$/.test(v)) return null;
  try {
    const parsed = JSON.parse(new TextDecoder().decode(unb64url(v)));
    return typeof parsed === "object" && parsed !== null ? (parsed as T) : null;
  } catch {
    return null;
  }
}

function enrollGate(req: NextRequest, env: AuthEnv | null): NextResponse | null {
  if (!env) return json({ error: "not_configured" }, 503);
  if (env.passkey || !env.enrollToken) return json({ error: "enrollment_closed" }, 403);
  const tok = req.headers.get("x-cockpit-enroll-token") ?? "";
  if (!constantTimeEqual(tok, env.enrollToken)) return json({ error: "bad_token" }, 401);
  return null;
}

// ------------------------------------------------------------------ login

export async function loginOptions(): Promise<NextResponse> {
  const env = authEnv();
  if (!env) return json({ error: "not_configured" }, 503);
  if (!env.passkey) return json({ error: "not_enrolled" }, 404);
  const options = await generateAuthenticationOptions({
    rpID: env.rpId,
    allowCredentials: [{ id: env.passkey.id, transports: env.passkey.transports }],
    userVerification: "required",
    timeout: 60_000,
  });
  const res = json(options);
  res.cookies.set(CHALLENGE_COOKIE, await mintChallenge(env, "login", options.challenge), cookieAttrs(CHALLENGE_TTL_S, "strict"));
  return res;
}

export async function loginVerify(req: NextRequest): Promise<NextResponse> {
  const env = authEnv();
  if (!env) return json({ error: "not_configured" }, 503);
  if (!env.passkey) return json({ error: "not_enrolled" }, 404);
  if (!sameOrigin(req)) return json({ error: "cross_site" }, 403);
  const challenge = await openChallenge(env, "login", req.cookies.get(CHALLENGE_COOKIE)?.value);
  const response = decodeHeader<AuthenticationResponseJSON>(req, "x-cockpit-assertion");
  if (!challenge || !response) return clearChallenge(json({ error: "bad_request" }, 400));
  if (typeof response.id !== "string" || !constantTimeEqual(response.id, env.passkey.id)) {
    return clearChallenge(json({ error: "unknown_credential" }, 401));
  }
  let verified = false;
  try {
    const r = await verifyAuthenticationResponse({
      response,
      expectedChallenge: challenge,
      expectedOrigin: env.origin,
      expectedRPID: env.rpId,
      credential: {
        id: env.passkey.id,
        publicKey: unb64url(env.passkey.publicKey),
        counter: env.passkey.counter,
        transports: env.passkey.transports,
      },
      requireUserVerification: true,
    });
    verified = r.verified;
  } catch {
    verified = false;
  }
  if (!verified) return clearChallenge(json({ error: "not_verified" }, 401));
  const res = clearChallenge(json({ ok: true }));
  res.cookies.set(SESSION_COOKIE, await mintSession(env, env.passkey.id), cookieAttrs(SESSION_TTL_S, "lax"));
  return res;
}

export function logout(req: NextRequest): NextResponse {
  const url = req.nextUrl.clone();
  url.pathname = "/login";
  url.search = "";
  const res = NextResponse.redirect(url, 303);
  res.cookies.set(SESSION_COOKIE, "", cookieAttrs(0, "lax"));
  res.headers.set("Cache-Control", "no-store");
  return res;
}

// ------------------------------------------------------------------ enrollment

export async function enrollOptions(req: NextRequest): Promise<NextResponse> {
  const env = authEnv();
  const refused = enrollGate(req, env);
  if (refused || !env) return refused ?? json({ error: "not_configured" }, 503);
  const userID = new Uint8Array(16);
  crypto.getRandomValues(userID);
  const options = await generateRegistrationOptions({
    rpName: "Cockpit",
    rpID: env.rpId,
    userName: "owner",
    userDisplayName: "Owner",
    userID,
    attestationType: "none",
    authenticatorSelection: { residentKey: "preferred", userVerification: "required" },
    timeout: 120_000,
  });
  const res = json(options);
  res.cookies.set(CHALLENGE_COOKIE, await mintChallenge(env, "enroll", options.challenge), cookieAttrs(CHALLENGE_TTL_S, "strict"));
  return res;
}

export async function enrollVerify(req: NextRequest): Promise<NextResponse> {
  const env = authEnv();
  const refused = enrollGate(req, env);
  if (refused || !env) return refused ?? json({ error: "not_configured" }, 503);
  if (!sameOrigin(req)) return json({ error: "cross_site" }, 403);
  const challenge = await openChallenge(env, "enroll", req.cookies.get(CHALLENGE_COOKIE)?.value);
  const response = decodeHeader<RegistrationResponseJSON>(req, "x-cockpit-attestation");
  if (!challenge || !response) return clearChallenge(json({ error: "bad_request" }, 400));
  try {
    const r = await verifyRegistrationResponse({
      response,
      expectedChallenge: challenge,
      expectedOrigin: env.origin,
      expectedRPID: env.rpId,
      requireUserVerification: true,
    });
    if (!r.verified) return clearChallenge(json({ error: "not_verified" }, 401));
    const c = r.registrationInfo.credential;
    // Public material only. Kenneth pastes this JSON into COCKPIT_PASSKEY, then
    // deletes COCKPIT_ENROLL_TOKEN; enrollment refuses from then on.
    return clearChallenge(json({
      COCKPIT_PASSKEY: JSON.stringify({ id: c.id, publicKey: b64url(c.publicKey), counter: c.counter, transports: c.transports ?? [] }),
    }));
  } catch {
    return clearChallenge(json({ error: "not_verified" }, 401));
  }
}
