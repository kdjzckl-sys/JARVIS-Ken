import { NextResponse } from "next/server";

// Request guards for state-changing routes. Cookies are SameSite=Lax; on top of that every
// mutation must come from this origin (Origin header, or Sec-Fetch-Site: same-origin) and carry a
// JSON body, which a cross-site form cannot produce.

export function expectedOrigin(req: Request, env: NodeJS.ProcessEnv = process.env): string {
  if (env.KEEL_APP_URL) return new URL(env.KEEL_APP_URL).origin;
  return new URL(req.url).origin;
}

export function isSameOrigin(req: Request, env: NodeJS.ProcessEnv = process.env): boolean {
  const site = req.headers.get("sec-fetch-site");
  if (site && site !== "same-origin") return false;
  const origin = req.headers.get("origin");
  if (!origin) return site === "same-origin";
  return origin === expectedOrigin(req, env);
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
