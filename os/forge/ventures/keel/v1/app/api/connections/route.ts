import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { connectionsView } from "@/lib/connections";
import { getDb } from "@/lib/db";
import { json, unauthorized } from "@/lib/http/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// The Connections screen's data: status, last sync, the Testing-mode expiry and the scopes actually
// granted. Never a token, never an encrypted blob.
export async function GET(req: NextRequest) {
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  return json({ ok: true, connections: await connectionsView(await getDb(), session.userId, new Date()) });
}
