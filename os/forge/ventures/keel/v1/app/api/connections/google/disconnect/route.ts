import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { DisconnectBusyError, disconnectGoogle } from "@/lib/connections";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Disconnect Google: revoke at Google, delete the stored tokens, purge held message bodies. The
// queue and profile stay. Same-origin JSON POST with an explicit confirm, like Delete everything.
export async function POST(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const body = (await readJson(req)) as { confirm?: unknown } | null;
  if (!body || body.confirm !== "disconnect") {
    return json({ ok: false, code: "bad_request", message: 'Send { "confirm": "disconnect" }.' }, 400);
  }
  try {
    const r = await disconnectGoogle(await getDb(), session.userId, { env: process.env, fetch });
    return json({ ok: true, revoked: r.revoked });
  } catch (err) {
    if (err instanceof DisconnectBusyError) return json({ ok: false, code: "busy", message: err.message }, 409);
    throw err;
  }
}
