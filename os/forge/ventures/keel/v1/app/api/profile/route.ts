import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { json, unauthorized } from "@/lib/http/guard";
import { listFacts } from "@/lib/profile/repo";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

/** "What Keel knows about you": the signed-in user's own derived facts, under RLS. */
export async function GET(req: NextRequest) {
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  return json({ ok: true, facts: await listFacts(await getDb(), session.userId) });
}
