import { NextResponse } from "next/server";

// Request guards for state-changing routes. Cookies are SameSite=Lax; on top of that every
// mutation must come from this origin (Origin header, or Sec-Fetch-Site: same-origin) and carry a
// JSON body, which a cross-site form cannot produce.

/**
 * The origins this server answers as. With KEEL_APP_URL set (required in production) it is that
 * one origin. Without it (local runs), both the URL Next reports and the Host the browser used:
 * behind `next start -H 127.0.0.1`, req.url says localhost while the browser says 127.0.0.1. A
 * cross-site page controls neither the Origin nor the Host header of the victim's request, so
 * comparing the two still refuses cross-site writes.
 */
export function allowedOrigins(req: Request, env: NodeJS.ProcessEnv = process.env): string[] {
  if (env.KEEL_APP_URL) return [new URL(env.KEEL_APP_URL).origin];
  const u = new URL(req.url);
  const out = [u.origin];
  const host = req.headers.get("host");
  const proto = (req.headers.get("x-forwarded-proto") ?? u.protocol.replace(":", "")).split(",")[0]!.trim();
  if (host && /^[A-Za-z0-9.:[\]-]{1,255}$/.test(host) && (proto === "http" || proto === "https")) out.push(`${proto}://${host}`);
  return out;
}

export function isSameOrigin(req: Request, env: NodeJS.ProcessEnv = process.env): boolean {
  const site = req.headers.get("sec-fetch-site");
  if (site && site !== "same-origin") return false;
  const origin = req.headers.get("origin");
  if (!origin) return site === "same-origin";
  return allowedOrigins(req, env).includes(origin);
}

export function json(data: unknown, status = 200): NextResponse {
  return NextResponse.json(data, { status, headers: { "Cache-Control": "private, no-store" } });
}

export function forbidden(): NextResponse {
  return json({ ok: false, code: "forbidden", message: "Cross-site request refused." }, 403);
}

export function unauthorized(): NextResponse {
  return json({ ok: false, code: "no_session", message: "Sign in first." }, 401);
}

export function notFound(): NextResponse {
  return new NextResponse("Not found", { status: 404, headers: { "Cache-Control": "no-store" } });
}

/** Parse a small JSON body; null if it is not JSON or too large. */
export async function readJson(req: Request, maxBytes = 16_384): Promise<unknown | null> {
  const type = req.headers.get("content-type") ?? "";
  if (!type.toLowerCase().startsWith("application/json")) return null;
  const text = await req.text();
  if (Buffer.byteLength(text) > maxBytes) return null;
  try {
    return JSON.parse(text) as unknown;
  } catch {
    return null;
  }
}
