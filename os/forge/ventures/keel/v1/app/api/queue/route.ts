import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { json, unauthorized } from "@/lib/http/guard";
import { queueViewFor } from "@/lib/queue/view";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  return json(await queueViewFor(session.userId));
}
