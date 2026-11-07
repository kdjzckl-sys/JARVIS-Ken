import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { json, unauthorized } from "@/lib/http/guard";
import { listDevices } from "@/lib/push/devices";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

/** Settings > Devices: the signed-in user's own push devices (labels and dates, never an endpoint). */
export async function GET(req: NextRequest) {
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  return json({ ok: true, devices: await listDevices(await getDb(), session.userId) });
}
