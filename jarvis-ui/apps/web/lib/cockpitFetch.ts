/**
 * Client-side fetch wrapper for state-changing cockpit API calls.
 *
 * Attaches the non-safelisted `x-jarvis-cockpit: 1` header. Because that header
 * is not CORS-safelisted, the browser is REQUIRED to send a CORS preflight for
 * any cross-origin attempt — a preflight our server never approves — so a
 * hostile web page on the tailnet cannot drive these routes. That forced
 * preflight is the load-bearing CSRF control; it is enforced server-side by
 * `requireCockpitRequest` (lib/cockpitGuard.ts).
 *
 * Use this for EVERY POST/PUT/DELETE to a guarded route. A guarded route with a
 * plain `fetch()` caller (no header) is a broken feature — the server 403s it.
 *
 * This module is intentionally free of any `next/server` import so it is safe to
 * bundle into client components.
 */
export const COCKPIT_HEADER = "x-jarvis-cockpit";
export const COCKPIT_HEADER_VALUE = "1";

export function cockpitFetch(
  input: RequestInfo | URL,
  init: RequestInit = {},
): Promise<Response> {
  const headers = new Headers(init.headers);
  headers.set(COCKPIT_HEADER, COCKPIT_HEADER_VALUE);
  return fetch(input, { ...init, headers });
}
