import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { json, unauthorized } from "@/lib/http/guard";
import { queueVersion } from "@/lib/queue/sync";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// The cheap poll behind "connect to computer": each device asks every 30 s while visible (and at
// once on focus) whether the queue changed, and loads /api/queue only when it did. Three small
// queries under RLS; no model call, no Google call; the answer is a hash and nothing else.
// Cache-Control: private, no-store (lib/http/guard.ts json()).
export async function GET(req: NextRequest) {
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  return json({ version: await queueVersion(await getDb(), session.userId, new Date()) });
}
