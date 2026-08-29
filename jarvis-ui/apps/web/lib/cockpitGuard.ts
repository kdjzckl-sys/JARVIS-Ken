import { NextResponse } from "next/server";
import { COCKPIT_HEADER, COCKPIT_HEADER_VALUE } from "./cockpitFetch";

/**
 * CSRF guard for state-changing cockpit route handlers.
 *
 * The jarvis-ui cockpit is a LAN/Tailscale honor-system surface. Its API routes
 * carry no user credential, but they hold ambient authority — network position
 * to reach loopback-bound daemons/buses, server-held API keys, and local
 * filesystem writes. That makes every state-changing `route.ts` CSRF-drivable:
 * a hostile web page the cockpit browser visits can `fetch()` a same-origin
 * route and make the SERVER perform the side effect. SameSite cookies do nothing
 * here (no cookie is involved); the defense is a forced CORS preflight.
 *
 * Call this FIRST THING in any POST/PUT/DELETE that mutates state or triggers a
 * side effect. Returns a 403 NextResponse to short-circuit, or `null` to proceed.
 *
 * Two layers:
 *   1. Custom-header check (PRIMARY, unconditional, load-bearing). A request
 *      MUST carry `x-jarvis-cockpit: 1`. Because that header is not
 *      CORS-safelisted, a cross-origin caller's browser must first send a
 *      preflight OPTIONS the server never approves (we send no permissive CORS
 *      headers) — so the real request is never dispatched. Only a same-origin
 *      (or explicitly CORS-allowed) caller can get a header-bearing request
 *      through. The VALUE ("1") is a presence check, not a secret — security
 *      comes from the preflight it forces, not from being unguessable.
 *
 *   2. Origin check (defense-in-depth, FAIL CLOSED). Unlike /api/handle — which
 *      fails OPEN on Origin-absent and on JARVIS_COCKPIT_ORIGIN-unset — these
 *      state-changing routes are hardened to never silently degrade the Origin
 *      layer to nothing:
 *        - A legitimate same-origin cockpit POST ALWAYS carries an `Origin`
 *          header (browsers attach Origin to every non-GET/HEAD request), so a
 *          state-changing request with NO Origin is rejected. This does not
 *          break real cockpit calls, which always send it.
 *        - If `JARVIS_COCKPIT_ORIGIN` is set, Origin must match it exactly.
 *        - If it is NOT set, we fall back to a same-origin check derived from
 *          the request `Host` header (the same posture Next.js uses for Server
 *          Actions). This keeps the Origin layer meaningful without config,
 *          rather than no-op'ing when the env var is missing.
 *
 * Note: layer 1 alone already blocks the cross-origin attack this defends
 * against; layer 2 is the independent second control the brief calls for so the
 * two do not collapse into one carrying the whole defense.
 */
export function requireCockpitRequest(req: Request): NextResponse | null {
  // 1. PRIMARY — forced-preflight custom header. Unconditional.
  if (req.headers.get(COCKPIT_HEADER) !== COCKPIT_HEADER_VALUE) {
    return forbidden();
  }

  // 2. Defense-in-depth — Origin, fail closed.
  const origin = req.headers.get("origin");
  if (!origin) {
    // Real browser POSTs always send Origin; absence => not a cockpit call.
    return forbidden();
  }

  // JARVIS_COCKPIT_ORIGIN accepts a COMMA-SEPARATED allowlist, because the
  // cockpit legitimately has more than one origin: the desk opens it at
  // http://localhost:3001 and the phone reaches the same server over Tailscale
  // at http://<box>.<tailnet>.ts.net:8080. Pinned to a single value, every
  // state-changing POST from the phone 403s — the speed dialer's phone half
  // could dial but never log an outcome.
  //
  // This stays fail-closed and is NOT a relaxation: entries are compared with
  // exact string equality, there is no wildcard, no suffix match, and no
  // reflection of the request's own Origin. Adding an origin here is a
  // deliberate act, and the tailnet is already the auth boundary for this
  // surface (see docs/phone-tailscale-cockpit-setup.md — Funnel stays off).
  const allowed = (process.env.JARVIS_COCKPIT_ORIGIN || "")
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean);
  if (allowed.length > 0) {
    return allowed.includes(origin) ? null : forbidden();
  }

  // No allowlist configured — derive same-origin expectation from Host so the
  // Origin check still has teeth (Server-Action-style Origin-vs-Host compare).
  const host = req.headers.get("host");
  if (!host || originHost(origin) !== host) {
    return forbidden();
  }
  return null;
}

function forbidden(): NextResponse {
  return NextResponse.json({ ok: false, error: "forbidden" }, { status: 403 });
}

/** Host (host:port) of an Origin value, or null if it isn't a parseable URL. */
function originHost(origin: string): string | null {
  try {
    return new URL(origin).host;
  } catch {
    return null;
  }
}
