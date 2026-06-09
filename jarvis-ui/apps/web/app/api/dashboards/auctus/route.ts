import { NextResponse } from "next/server";
import { getAuctusDashboard } from "@/lib/dashboards";

export const dynamic = "force-dynamic";

/**
 * Live Auctus pipeline aggregates for the dashboard card — stage counts +
 * open-pipeline / won value, read straight from Lambo's `deals.json`. Polled by
 * the dashboard client. Fail-soft inside `getAuctusDashboard`, so a
 * missing/malformed store returns the empty shape (hasData:false), never a 500.
 */
export async function GET() {
  const dashboard = await getAuctusDashboard();
  return NextResponse.json({ ok: true, ...dashboard });
}
