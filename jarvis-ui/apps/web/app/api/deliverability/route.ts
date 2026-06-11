import { NextResponse } from "next/server";
import { getDeliverability } from "@/lib/deliverability";

export const dynamic = "force-dynamic";

/**
 * BMW's email-deliverability report for a business dashboard.
 * `?business=auctus` scopes to that business; `report` is null when BMW hasn't
 * written one yet (the tile then shows an honest "no data" state). Polled by the
 * dashboard client alongside /api/agents and /api/kpis.
 */
export async function GET(req: Request) {
  const business = new URL(req.url).searchParams.get("business") || "";
  const report = await getDeliverability(business);
  return NextResponse.json({ ok: true, report });
}
